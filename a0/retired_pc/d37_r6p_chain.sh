#!/bin/bash
# D37 R6 follow-up on the PC (owner 2026-11-02): one S10c job at a time (PC above 75% with one), seed 102 first.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
OUT="$REPO/results/d37_r6p"
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
"$PY" -m a0.d36 check-gen > "$OUT/check_gen.log" 2>&1 || { echo "FAILED: check-gen" > "$OUT/STATUS"; exit 3; }
for js in "paired 102" "t1x 102" "paired 101" "t1x 101"; do
  set -- $js
  echo "$(date +%H:%M:%S) start $1 $2" >> "$OUT/chain.log"
  "$PY" -m a0.d37_r6p job --kind $1 --seed $2 > "$OUT/job_$1_s$2.log" 2>&1 || { echo "FAILED: $1 $2" > "$OUT/STATUS"; exit 4; }
  grep -q Traceback "$OUT/job_$1_s$2.log" && { echo "FAILED: traceback $1 $2" > "$OUT/STATUS"; exit 5; }
  echo "$(date +%H:%M:%S) done $1 $2" >> "$OUT/chain.log"
done
"$PY" -m a0.d37_r6p evaluate > "$OUT/evaluate.log" 2>&1
echo "DONE" > "$OUT/STATUS"
