#!/usr/bin/env bash
# Item 61 round 1 (audits/2026-11-18_item61_declared.md): w1170 s117 with --probecells: L1, se, se + hb. PC, 3 jobs, 0 EUR.
set -u
cd /d/PP/cell-place-memory-a0
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
O=results/pcl_61_pc
mkdir -p "$O"
export NEURA_WORLD_DIR="D:/PP/cell-place-memory-a0/results/worlds" PYTHONHASHSEED=0 OMP_NUM_THREADS=1 \
  OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
B="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --world 1170 --cf g66d50 --seed 117 --probecells"
date
"$PY" -m a0.d47 job $B --dg-gate hard:p5:g6 --out "$O/l_117" > "$O/job_l_117.log" 2>&1 &
P1=$!
"$PY" -m a0.d47 job $B --dg-gate hard:p5:g6:se --out "$O/se_117" > "$O/job_se_117.log" 2>&1 &
P2=$!
"$PY" -m a0.d47 job $B --dg-gate hard:p5:g6:se --hb --out "$O/sehb_117" > "$O/job_sehb_117.log" 2>&1 &
P3=$!
echo "pids $P1 $P2 $P3"
wait $P1; echo "l rc=$?"
wait $P2; echo "se rc=$?"
wait $P3; echo "sehb rc=$?"
date
