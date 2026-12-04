#!/usr/bin/env bash
# Item 61 round 2 (reviewer ruling 19 Nov: start if round 1 gives a clear decision-rule result and the PC is stable):
# w1170 s117 with --probecells: sd50 (Item 47d arguments) and ii6.25 (Item 48 arguments). PC, 2 jobs, 0 EUR.
set -u
cd /d/PP/cell-place-memory-a0
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
O=results/pcl_61_pc
mkdir -p "$O"
export NEURA_WORLD_DIR="D:/PP/cell-place-memory-a0/results/worlds" PYTHONHASHSEED=0 OMP_NUM_THREADS=1 \
  OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
B="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --world 1170 --cf g66d50 --seed 117 --probecells"
date
"$PY" -m a0.d47 job $B --w-ca3i-ca3 6.0 --dg-gate hard:p5:g6:sd50 --out "$O/sd50_117" > "$O/job_sd50_117.log" 2>&1 &
P1=$!
"$PY" -m a0.d47 job $B --w-ca3i-ca3 6.25 --dg-gate hard:p5:g6:se --out "$O/ii_117" > "$O/job_ii_117.log" 2>&1 &
P2=$!
echo "pids $P1 $P2"
wait $P1; echo "sd50 rc=$?"
wait $P2; echo "ii rc=$?"
date
