#!/bin/bash
# Item 71 Stage 2 PC check 2 (0 EUR): exercise the M2 trial loop at 1% on a memory that has a core (NEURA_M2_FORCE=4:bite, test mode only).
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i71s2_smoke"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
export NEURA_WORLD_DIR="$REPO/results/worlds"
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
L1="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50 --dg-gate hard:p5:g6"
GATE="--rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25 --save-replay"
NEURA_M2=test NEURA_M2_DAY0=0 NEURA_M2_FORCE=4:bite "$PY" -m a0.d47 job $L1 $GATE --world 1170 --seed 117 --scale 0.01 --out "$OUT/m2_force" > "$OUT/m2_force.log" 2>&1
echo "$(date '+%H:%M:%S') m2_force rc=$?" >> "$OUT/run.log"
grep -l Traceback "$OUT"/m2_force.log && echo "TRACEBACK" >> "$OUT/run.log"
echo "$(date '+%H:%M:%S') DONE2" >> "$OUT/run.log"
