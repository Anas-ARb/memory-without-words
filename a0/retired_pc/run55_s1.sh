#!/usr/bin/env bash
# Item 55 S1 (audits/2026-11-13_item55_declared.md): w1170 s117, Item 53 S1 arguments with --dend-cap.
# PC memory fits 2 jobs: wave A = IL + ddc and L1 + ddc (the pass lines), then wave B = se + ddc (reported beside).
set -u
cd /d/PP/cell-place-memory-a0
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
O=results/dendcap_55_pc
mkdir -p "$O"
export NEURA_WORLD_DIR="D:/PP/cell-place-memory-a0/results/worlds" PYTHONHASHSEED=0 OMP_NUM_THREADS=1 \
  OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
L1="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --world 1170 --cf g66d50 --seed 117 --dend-cap"
date
"$PY" -m a0.d47 job --kind r6a --trigger d36a --cf g66 --world 1170 --days 5 --rp --iltd --pc1 --seed 117 --dend-cap \
  --out "$O/ilw_117" > "$O/job_ilw.log" 2>&1 &
P1=$!
"$PY" -m a0.d47 job $L1 --dg-gate hard:p5:g6 --out "$O/ref_L1w_117" > "$O/job_ref.log" 2>&1 &
P2=$!
echo "wave A pids $P1 $P2"
wait $P1; echo "il rc=$?"
wait $P2; echo "ref rc=$?"
date
"$PY" -m a0.d47 job $L1 --dg-gate hard:p5:g6:se --out "$O/se_L1w_117" > "$O/job_se.log" 2>&1 &
P3=$!
echo "wave B pid $P3"
wait $P3; echo "se rc=$?"
date
