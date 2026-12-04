#!/bin/bash
# Item 26 after Item 25 half 1 on neura-1: waits for half 1's exit file (written by its launcher at the end), an empty Hetzner list and a clean
# stage-a0 tree, then runs Item 26.
H=/d/PP/neura-cloud
while [ ! -f $H/i25_1.exit ]; do sleep 60; done
for i in $(seq 1 20); do [ -z "$(/d/PP/neura-brain-v2/venv/Scripts/python.exe $H/hcloud.py list 2>/dev/null)" ] && break; sleep 30; done
for i in $(seq 1 20); do [ -z "$(git -C /d/PP/cell-place-memory-a0 status --porcelain --untracked-files=no)" ] && break; sleep 30; done
echo "$(date +%H:%M:%S) [chain26] Item 25 half 1 done ($(cat $H/i25_1.exit)); starting Item 26 on neura-1" >> $H/i26.log
bash $H/run_i26.sh
