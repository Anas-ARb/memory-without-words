#!/bin/bash
# Item 71 Stage 1 (reviewer 23 Nov 09:30; PC, 0 EUR): resume-to-day-10 checks and timing for the update test.
#  A: 1%, straight 10 lived days, state saved at day 5.      B: 1%, 5 lived days, state saved at day 5 (as the full-scale states were).
#  C: 1%, resume B's day-5 state to day 10.  ckpt_check A vs C: a --days 5 state resumes to exactly the straight 10-day floats.
#  D: full scale, resume the saved w1170 s117 day-5 state (results/i69b_cloud) to day 10: wall time per day (Stage 2 cost).
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i71s1"
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
export NEURA_WORLD_DIR="$REPO/results/worlds"
git rev-parse HEAD > "$OUT/COMMIT"
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
BASE="--kind r6a --trigger d36a --cap 12 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50 --dg-gate hard:p5:g6"
GATE="--rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25 --save-replay"
say() { echo "$(date '+%H:%M:%S') $*" >> "$OUT/run.log"; }
say "A start"; NEURA_SAVE_STATE=5 "$PY" -m a0.d47 job $BASE $GATE --days 10 --world 1170 --seed 117 --scale 0.01 --out "$OUT/A" > "$OUT/A.log" 2>&1; say "A rc=$?"
say "B start"; NEURA_SAVE_STATE=5 "$PY" -m a0.d47 job $BASE $GATE --days 5 --world 1170 --seed 117 --scale 0.01 --out "$OUT/B" > "$OUT/B.log" 2>&1; say "B rc=$?"
SB=$(ls "$OUT"/B/*_state_d5.pkl 2>/dev/null | head -n 1)
say "C start ($SB)"; NEURA_LOAD_STATE="$SB" "$PY" -m a0.d47 job $BASE $GATE --days 10 --world 1170 --seed 117 --scale 0.01 --out "$OUT/C" > "$OUT/C.log" 2>&1; say "C rc=$?"
"$PY" -m a0.ckpt_check "$OUT/A" "$OUT/C" > "$OUT/check_A_C.json" 2>&1; say "ckpt_check A vs C rc=$? $(cat "$OUT/check_A_C.json")"
SF=$(ls "$REPO"/results/i69b_cloud/results/i69b/rm_1170_117/*_s117_state_d5.pkl | head -n 1)
say "D start"; NEURA_LOAD_STATE="$SF" "$PY" -m a0.d47 job $BASE $GATE --days 10 --world 1170 --seed 117 --out "$OUT/D" > "$OUT/D.log" 2>&1; say "D rc=$?"
grep -l Traceback "$OUT"/*.log && say "TRACEBACK"
say "DONE"
