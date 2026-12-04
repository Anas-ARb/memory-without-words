#!/usr/bin/env bash
# Item 63 part 2 (audits/2026-11-19_item63_declared.md): L1 and se with --probecells on 4 more seeds, 3 PC jobs at a time.
set -u
cd /d/PP/cell-place-memory-a0
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
O=results/pcl_63_pc
mkdir -p "$O"
export NEURA_WORLD_DIR="D:/PP/cell-place-memory-a0/results/worlds" PYTHONHASHSEED=0 OMP_NUM_THREADS=1 \
  OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
B="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50 --probecells"
JOBS=("l 1170 119" "se 1170 119" "l 1001 128" "se 1001 128" "l 1001 127" "se 1001 127" "l 1170 120" "se 1170 120")
run_one() {
  local arm=$1 w=$2 s=$3 gate
  [ "$arm" = l ] && gate="hard:p5:g6" || gate="hard:p5:g6:se"
  "$PY" -m a0.d47 job $B --world "$w" --seed "$s" --dg-gate "$gate" --out "$O/${arm}_${w}_${s}" > "$O/job_${arm}_${w}_${s}.log" 2>&1
  echo "$(date +%H:%M:%S) ${arm}_${w}_${s} rc=$?"
}
date
running=0
for j in "${JOBS[@]}"; do
  if [ -f "$O/STOP" ]; then echo "STOP file: not starting $j or anything after it"; break; fi
  set -- $j
  run_one "$1" "$2" "$3" &
  running=$((running + 1))
  if [ "$running" -ge 3 ]; then wait -n; running=$((running - 1)); fi
  sleep 30
done
wait
date
