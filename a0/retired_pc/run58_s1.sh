#!/usr/bin/env bash
# Item 58 S1 pilot (audits/2026-11-18_item58_declared.md): se + --hb on w1170 s117, one PC job, 0 EUR.
set -u
cd /d/PP/cell-place-memory-a0
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
O=results/hb_58_pc
mkdir -p "$O"
export NEURA_WORLD_DIR="D:/PP/cell-place-memory-a0/results/worlds" PYTHONHASHSEED=0 OMP_NUM_THREADS=1 \
  OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
date
"$PY" -m a0.d47 job --kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 \
  --w-ca3i-ca3 6.0 --world 1170 --cf g66d50 --seed 117 --dg-gate hard:p5:g6:se --hb --out "$O/se_hb_117" > "$O/job_se_hb_117.log" 2>&1
echo "se_hb rc=$?"
date
