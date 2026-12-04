#!/usr/bin/env bash
# Item 53 S1 relaunch of the L1 + dend and se + dend jobs (the first launch line lost its variables to a shell
# precedence error; the IL + dend job had finished). Same arguments as declared.
set -u
cd /d/PP/cell-place-memory-a0
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
O=results/dend_53_pc
mkdir -p "$O"
export NEURA_WORLD_DIR="D:/PP/cell-place-memory-a0/results/worlds" PYTHONHASHSEED=0 OMP_NUM_THREADS=1 \
  OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
L1="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --world 1170 --cf g66d50 --seed 117 --dend"
date
"$PY" -m a0.d47 job $L1 --dg-gate hard:p5:g6 --out "$O/ref_L1w_117" > "$O/job_ref.log" 2>&1 &
P1=$!
"$PY" -m a0.d47 job $L1 --dg-gate hard:p5:g6:se --out "$O/se_L1w_117" > "$O/job_se.log" 2>&1 &
P2=$!
echo "pids $P1 $P2"
wait $P1; echo "ref rc=$?"
wait $P2; echo "se rc=$?"
date
