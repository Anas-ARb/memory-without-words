#!/usr/bin/env bash
# Item 55 S0 (audits/2026-11-13_item55_declared.md): 1% runs, the Item 53 S0 setup (L1, w1001 s119).
# off: flag off (compare with Item 53 S0 off); dd: --dend (compare with Item 53 S0 on); ddc: --dend-cap.
set -u
cd /d/PP/cell-place-memory-a0
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
O="$1"
mkdir -p "$O"
export NEURA_WORLD_DIR="D:/PP/cell-place-memory-a0/results/worlds" PYTHONHASHSEED=0 OMP_NUM_THREADS=1 \
  OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
L1="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --world 1001 --cf g66d50 --seed 119 --dg-gate hard:p5:g6 --scale 0.01"
date
"$PY" -m a0.d47 job $L1 --out "$O/off" > "$O/off.log" 2>&1 &
P1=$!
"$PY" -m a0.d47 job $L1 --dend --out "$O/dd" > "$O/dd.log" 2>&1 &
P2=$!
"$PY" -m a0.d47 job $L1 --dend-cap --out "$O/ddc" > "$O/ddc.log" 2>&1 &
P3=$!
wait $P1; echo "off rc=$?"
wait $P2; echo "dd rc=$?"
wait $P3; echo "ddc rc=$?"
date
