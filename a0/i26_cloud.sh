#!/bin/bash
# Item 26 (owner queue 2026-11-09 14:30, audits/2026-11-09_item26_declared.md): online group-argmax gate at K6 on the unseen seeds 117 to 120,
# K7 on 115, 116, g1 controls at K6 on 115 to 118, and a repeat of K6 seed 116 (12-job rule spot-check against Item 25 half 2). DG cores 1.7
# + CA3i 4.5. Eleven jobs in parallel on one cpx62 (12-job rule, 4 GB free-memory guard). Results: results/i26/<arm>_<seed>.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i26"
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
  k6|k7) echo "$PY -m a0.d47 job $B --cf g66d50 --dg-gate hard:p5:g${1#k} --seed $2 --out $OUT/$1_$2";;
  rep) echo "$PY -m a0.d47 job $B --cf g66d50 --dg-gate hard:p5:g6 --seed $2 --out $OUT/rep_$2";;
  g1) echo "$PY -m a0.d47 job $B --cf g1 --ref-arm g66d50 --dg-gate hard:p5:g6 --seed $2 --out $OUT/g1_$2";; esac; }
say "guard passed; 11 jobs"
printf "k6 117\nk6 118\nk6 119\nk6 120\nk7 115\nk7 116\ng1 115\ng1 116\ng1 117\ng1 118\nrep 116\n" | run_wave "$OUT" 11 20 4000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
n=$(ls "$OUT"/*_1*/*_keep.json 2>/dev/null | wc -l)
[ "$n" = 11 ] || { STATUS="FAILED: $n of 11 keep files"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: Item 26 finished"
