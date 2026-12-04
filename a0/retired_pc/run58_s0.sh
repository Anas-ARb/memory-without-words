#!/usr/bin/env bash
# Item 58 S0 (audits/2026-11-18_item58_declared.md): 1% runs, w1001 s119.
# l_off: L1 flag off (compare with the pre-change PC run); se_off: se flag off (compare with the 47b se 1% reference);
# se_hb: se + --hb (clean, prints hb stats at exit through the job json).
set -u
cd /d/PP/cell-place-memory-a0
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
O="$1"
mkdir -p "$O"
export NEURA_WORLD_DIR="D:/PP/cell-place-memory-a0/results/worlds" PYTHONHASHSEED=0 OMP_NUM_THREADS=1 \
  OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
B="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --world 1001 --cf g66d50 --seed 119 --scale 0.01"
date
"$PY" -m a0.d47 job $B --dg-gate hard:p5:g6 --out "$O/l_off" > "$O/l_off.log" 2>&1 &
P1=$!
"$PY" -m a0.d47 job $B --dg-gate hard:p5:g6:se --out "$O/se_off" > "$O/se_off.log" 2>&1 &
P2=$!
"$PY" -m a0.d47 job $B --dg-gate hard:p5:g6:se --hb --out "$O/se_hb" > "$O/se_hb.log" 2>&1 &
P3=$!
wait $P1; echo "l_off rc=$?"
wait $P2; echo "se_off rc=$?"
wait $P3; echo "se_hb rc=$?"
date
