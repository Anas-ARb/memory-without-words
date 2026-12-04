#!/usr/bin/env bash
# Item 21c (audits/2026-11-09_item21_declared.md): waits until the Item 22 runner has started all 6 jobs and fewer than 4 study jobs run.
cd /d/PP/cell-place-memory-a0
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0 NEURA_WORLD_DIR=$PWD/results/worlds
P=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
O=results/i22
running() { local n=0; for f in $O/*.start; do k=${f%.start}; [ ! -f $k.end ] && n=$((n+1)); done; echo $n; }
while [ ! -f $O/b_117.start ] || [ "$(running)" -ge 4 ]; do sleep 60; done
echo "$(date) start c (Item 22 running: $(running))"
$P -m a0.d47 job --kind r6a --trigger d36a --cap 12 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --seed 115 --cf g66d50 --dg-gate hard:p5 --w-ca3i-ca3 4.5 --out results/i21/c > results/i21/c.log 2>&1
echo "$(date) end c rc $?"; grep -c Traceback results/i21/c.log
