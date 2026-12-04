#!/bin/bash
# Item 71 Stage 2 PC check 3 (0 EUR): the saved full-scale w1170 s117 day-5 state resumed AT day 5 (its last lived day, allowed by a0/ckpt.py),
# NEURA_M2=test with NEURA_M2_DAY0=0 so M2 = the first other event at each test place from day 1 (real cores): the M2 trial loop runs at full scale.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i71s2_full"; mkdir -p "$OUT"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
export NEURA_WORLD_DIR="$REPO/results/worlds"
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
L1="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50 --dg-gate hard:p5:g6"
GATE="--rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25 --save-replay"
SF=$(ls "$REPO"/results/i69b_cloud/results/i69b/rm_1170_117/*_s117_state_d5.pkl | head -n 1)
echo "$(date '+%H:%M:%S') start" >> "$OUT/run.log"
NEURA_LOAD_STATE="$SF" NEURA_M2=test NEURA_M2_DAY0=0 "$PY" -m a0.d47 job $L1 $GATE --world 1170 --seed 117 --out "$OUT/s117" > "$OUT/s117.log" 2>&1
echo "$(date '+%H:%M:%S') rc=$?" >> "$OUT/run.log"
grep -l Traceback "$OUT"/s117.log && echo TRACEBACK >> "$OUT/run.log"
echo "$(date '+%H:%M:%S') DONE" >> "$OUT/run.log"
