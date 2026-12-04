#!/bin/bash
# Review 2026-11-10: Item 29 runs after the 27b follow-up (i27f). Waits for i27f's exit file, an empty list and a clean tree.
H=/d/PP/neura-cloud
while [ ! -f $H/i27f.exit ]; do sleep 60; done
for i in $(seq 1 20); do [ -z "$(/d/PP/neura-brain-v2/venv/Scripts/python.exe $H/hcloud.py list 2>/dev/null)" ] && break; sleep 30; done
[ -z "$(/d/PP/neura-brain-v2/venv/Scripts/python.exe $H/hcloud.py list 2>/dev/null)" ] || { echo "$(date +%H:%M:%S) [chain29] a server still exists after i27f: not starting" >> $H/i29.log; exit 2; }
for i in $(seq 1 20); do [ -z "$(git -C /d/PP/cell-place-memory-a0 status --porcelain --untracked-files=no)" ] && break; sleep 30; done
echo "$(date +%H:%M:%S) [chain29] i27f done ($(cat $H/i27f.exit)); starting Item 29 on neura-1" >> $H/i29.log
bash $H/run_i29.sh
