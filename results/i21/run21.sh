#!/usr/bin/env bash
# Item 21 runner (audits/2026-11-09_item21_declared.md). Max 4 jobs with (b): chain A (21a1 then 21a2) one at a time during (b);
# chain B (21b1, 21b2 together) only after the (b) wave has written all 6 keep files.
cd /d/PP/cell-place-memory-a0
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0 NEURA_WORLD_DIR=$PWD/results/worlds
P=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
O=results/i21
B="--kind r6a --trigger d36a --cap 12 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --seed 115 --cf g66d50"
run() { echo "$(date) start $1"; $P -m a0.d47 job $B --dg-gate "$2" --out $O/$1 > $O/$1.log 2>&1; echo "$(date) end $1 rc $?"; }
( run a1 hard:p5; run a2 hard:p5:visit ) &
( while [ "$(ls results/ib/*/*_keep.json 2>/dev/null | wc -l)" -lt 6 ]; do sleep 60; done
  run b1 hard:t1 & run b2 hard:t2 & wait ) &
wait
echo "$(date) all done"; grep -c Traceback $O/a1.log $O/a2.log $O/b1.log $O/b2.log
