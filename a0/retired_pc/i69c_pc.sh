#!/bin/bash
# Item 69c (audits/2026-11-20_item69c_declared.md): Rung 1 again with band floor 10% (NEURA_BAND_LO=0.10), PC, 0 EUR,
# on the saved day-5 states (results/i69b_cloud), dev seeds w1170 s117 and s119, 2 jobs at once.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i69c"
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
export NEURA_WORLD_DIR="$REPO/results/worlds"
export NEURA_BAND_LO=0.10
git rev-parse HEAD > "$OUT/COMMIT"
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
L1="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50 --dg-gate hard:p5:g6"
S="$REPO/results/i69b_cloud/results/i69b"
run() {
  f=$(ls "$S"/rm_1170_$1/*_s$1_state_d5.pkl)
  echo "$(date '+%H:%M:%S') s$1 start" >> "$OUT/run.log"
  NEURA_SAVE_STATE= NEURA_LOAD_STATE="$f" "$PY" -m a0.rest69_rung1 "$OUT/i69c_s$1.json" -- job $L1 --rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25 --save-replay --world 1170 --seed $1 --out "$OUT/scratch_$1" > "$OUT/i69c_s$1.log" 2>&1
  echo "$(date '+%H:%M:%S') s$1 rc=$?" >> "$OUT/run.log"
}
run 117 & sleep 30; run 119 & wait
grep -l Traceback "$OUT"/i69c_s*.log && echo TRACEBACK >> "$OUT/run.log"
echo "$(date '+%H:%M:%S') DONE" >> "$OUT/run.log"
