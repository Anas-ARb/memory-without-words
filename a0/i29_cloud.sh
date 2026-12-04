#!/bin/bash
# Item 29 (owner queue 2026-11-09 18:55, audits/2026-11-09_item29_declared.md): the mixed-K gate (--dg-gate hard:p5:g5m6) live on the unseen seeds
# 121 to 124, with K5 and K6 on the same seeds and g1 controls for the mixed rule on 121, 122. A 1-day check of g5m6 first. At most 12 jobs at once.
# Results: results/i29/<arm>_<seed>.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i29"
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
"$PY" -m a0.d47 job ${B/--days 5/--days 1} --cf g66d50 --dg-gate hard:p5:g5m6 --seed 121 --out "$OUT/chk" > "$OUT/chk.log" 2>&1 || { STATUS="FAILED: 1-day check"; exit 6; }
grep -q Traceback "$OUT/chk.log" && { STATUS="FAILED: 1-day check traceback"; exit 6; }
"$PY" -c "import json,glob,sys; d=json.load(open(glob.glob('$OUT/chk/*_run.json')[0]))['dgt']; print(d); sys.exit(0 if d.get('gK')==5 and d.get('gKo')==6 and d.get('gtag_frac_mean',0)>0 and d.get('checked',0)>0 else 1)" > "$OUT/chk_dgt.txt" 2>&1 || { STATUS="FAILED: 1-day check counters"; exit 6; }
job_cmd() { case "$1" in
  mx) echo "$PY -m a0.d47 job $B --cf g66d50 --dg-gate hard:p5:g5m6 --seed $2 --out $OUT/mx_$2";;
  k5) echo "$PY -m a0.d47 job $B --cf g66d50 --dg-gate hard:p5:g5 --seed $2 --out $OUT/k5_$2";;
  k6) echo "$PY -m a0.d47 job $B --cf g66d50 --dg-gate hard:p5:g6 --seed $2 --out $OUT/k6_$2";;
  g1) echo "$PY -m a0.d47 job $B --cf g1 --ref-arm g66d50 --dg-gate hard:p5:g5m6 --seed $2 --out $OUT/g1_$2";; esac; }
say "guard and 1-day check passed; 14 jobs, at most 12 at once"
printf "mx 121\nmx 122\nmx 123\nmx 124\nk6 121\nk6 122\nk6 123\nk6 124\nk5 121\nk5 122\nk5 123\nk5 124\ng1 121\ng1 122\n" | run_wave "$OUT" 12 20 4000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
n=$(ls "$OUT"/*_12[1-4]/*_keep.json 2>/dev/null | wc -l)
[ "$n" = 14 ] || { STATUS="FAILED: $n of 14 keep files"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: Item 29 finished"
