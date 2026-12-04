#!/usr/bin/env bash
# Item 42a (audits/2026-11-11_item42a_declared.md): 36 runs (4 grid points x 9 jobs), 3 in parallel on the PC, 0 EUR.
cd /d/PP/cell-place-memory-a0
export NEURA_WORLD_DIR=/d/PP/cell-place-memory-a0/results/worlds
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
mkdir -p results/dg42/logs
date +%s > results/dg42/start
for w in 4.5 3.84 3.0 2.0; do for j in "1001 119" "1001 125" "1001 126" "1001 127" "1001 128" "1170 116" "1170 117" "1170 119" "1170 120"; do echo "$j $w"; done; done |
  xargs -P 3 -L 1 sh -c '"'"$PY"'" -m a0.dg_grid run $0 $1 $2 > results/dg42/logs/r_$0_$1_$2.log 2>&1 || echo "FAIL $0 $1 $2" >> results/dg42/FAILS'
date +%s > results/dg42/end
echo DONE > results/dg42/DONE
