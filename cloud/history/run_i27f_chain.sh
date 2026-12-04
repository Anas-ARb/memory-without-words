#!/bin/bash
# Item 27b follow-up after Item 29 (one server at a time): waits for i29's exit file, an empty Hetzner list and a clean stage-a0 tree.
H=/d/PP/neura-cloud
while [ ! -f $H/i29.exit ]; do sleep 60; done
for i in $(seq 1 20); do [ -z "$(/d/PP/neura-brain-v2/venv/Scripts/python.exe $H/hcloud.py list 2>/dev/null)" ] && break; sleep 30; done
[ -z "$(/d/PP/neura-brain-v2/venv/Scripts/python.exe $H/hcloud.py list 2>/dev/null)" ] || { echo "$(date +%H:%M:%S) [chain27f] a server still exists after i29: not starting" >> $H/i27f.log; exit 2; }
for i in $(seq 1 20); do [ -z "$(git -C /d/PP/cell-place-memory-a0 status --porcelain --untracked-files=no)" ] && break; sleep 30; done
echo "$(date +%H:%M:%S) [chain27f] i29 done ($(cat $H/i29.exit)); starting the 27b follow-up on neura-1" >> $H/i27f.log
bash $H/run_i27f.sh
