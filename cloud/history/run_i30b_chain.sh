#!/bin/bash
# Item 30b after Item 29 (one server at a time): waits for i29's exit file, an empty Hetzner list and a clean stage-a0 tree.
H=/d/PP/neura-cloud
while [ ! -f $H/i29.exit ]; do sleep 60; done
for i in $(seq 1 30); do [ -z "$(/d/PP/neura-brain-v2/venv/Scripts/python.exe $H/hcloud.py list 2>/dev/null)" ] && break; sleep 30; done
[ -z "$(/d/PP/neura-brain-v2/venv/Scripts/python.exe $H/hcloud.py list 2>/dev/null)" ] || { echo "$(date +%H:%M:%S) [chain30b] a server still exists after i29: not starting" >> $H/i30b.log; exit 2; }
for i in $(seq 1 20); do [ -z "$(git -C /d/PP/cell-place-memory-a0 status --porcelain --untracked-files=no)" ] && break; sleep 30; done
echo "$(date +%H:%M:%S) [chain30b] i29 done ($(cat $H/i29.exit)); starting Item 30b on neura-1" >> $H/i30b.log
bash $H/run_i30b.sh
