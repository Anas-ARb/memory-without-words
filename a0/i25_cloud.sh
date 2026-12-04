#!/bin/bash
# Item 25 (owner queue 2026-11-09, audits/2026-11-09_item25_declared.md): online group-argmax gate (--dg-gate hard:p5:gK) on DG cores 1.7
# + CA3i 4.5. Half 1 (neura-1): K5 on seeds 115 to 120, K4 on 115, 116. Half 2 (neura-2): K6 on 115, 116, g1 controls with K5 on 115 to 120.
# Eight jobs in parallel per half. Results: results/i25_<half>/<arm>_<seed>.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
HALF="${1:?half 1 or 2}"
OUT="$REPO/results/i25_$HALF"
mkdir -p "$OUT"
[ -f "$OUT/DONE" ] && { echo "finished attempt present: refusing"; exit 1; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
export NEURA_WORLD_DIR="$REPO/results/worlds"
say() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }
STATUS="started"
finish() { rc=$?; [ "$STATUS" = "started" ] && STATUS="FAILED: exit $rc"; echo "$STATUS" > "$OUT/STATUS"; say "STATUS: $STATUS"; date -u > "$OUT/DONE"; }
trap finish EXIT
VENV="$REPO/build/venv-s10c"; PY="$VENV/bin/python"
UV="$(command -v uv || true)"; [ -z "$UV" ] && [ -x /root/.local/bin/uv ] && UV=/root/.local/bin/uv
if [ ! -x "$PY" ]; then if [ -n "$UV" ]; then "$UV" venv --python 3.11 "$VENV"; else python3 -m venv "$VENV"; fi; fi
if [ -n "$UV" ]; then "$UV" pip install --python "$PY" -q -r requirements.txt; else "$PY" -m pip install -q -r requirements.txt; fi
export PY OUT
"$PY" -m a0.d36 check-gen > "$OUT/check_gen.log" 2>&1 || { STATUS="FAILED: check-gen"; exit 3; }
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 guard"; exit 8; }
source "$REPO/a0/wave_lib.sh"
B="--kind r6a --trigger d36a --cap 12 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 4.5"
job_cmd() { case "$1" in
  k4|k5|k6) echo "$PY -m a0.d47 job $B --cf g66d50 --dg-gate hard:p5:g${1#k} --seed $2 --out $OUT/$1_$2";;
  g1) echo "$PY -m a0.d47 job $B --cf g1 --ref-arm g66d50 --dg-gate hard:p5:g5 --seed $2 --out $OUT/g1_$2";; esac; }
if [ "$HALF" = 1 ]; then LIST="k5 115\nk5 116\nk5 117\nk5 118\nk5 119\nk5 120\nk4 115\nk4 116\n"; else LIST="k6 115\nk6 116\ng1 115\ng1 116\ng1 117\ng1 118\ng1 119\ng1 120\n"; fi
# 1-day full-scale check of the gK path first (the PC check was stopped by low memory on 2026-11-09): must run with no traceback and
# show the argmax tag in use (gK 5, gtag_frac_mean > 0)
"$PY" -m a0.d47 job ${B/--days 5/--days 1} --cf g66d50 --dg-gate hard:p5:g5 --seed 115 --out "$OUT/chk" > "$OUT/chk.log" 2>&1 || { STATUS="FAILED: 1-day check"; exit 6; }
grep -q Traceback "$OUT/chk.log" && { STATUS="FAILED: 1-day check traceback"; exit 6; }
"$PY" -c "import json,glob,sys; d=json.load(open(glob.glob('$OUT/chk/*_run.json')[0]))['dgt']; print(d); sys.exit(0 if d.get('gK')==5 and d.get('gtag_frac_mean',0)>0 and d.get('checked',0)>0 else 1)" > "$OUT/chk_dgt.txt" 2>&1 || { STATUS="FAILED: 1-day check counters"; exit 6; }
rm -rf "$OUT/chk/"*_state_d*.pkl
say "guard passed; half $HALF, 8 jobs"
printf "$LIST" | run_wave "$OUT" 8 20 4000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
n=$(ls "$OUT"/*_1*/*_keep.json 2>/dev/null | wc -l)
[ "$n" = 8 ] || { STATUS="FAILED: $n of 8 keep files"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: Item 25 half $HALF finished"
