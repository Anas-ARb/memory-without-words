#!/bin/bash
# Item 29 after the i27 wave (one server at a time; review 18:55): waits for i27's exit file, an empty Hetzner list and a clean stage-a0 tree.
H=/d/PP/neura-cloud
while [ ! -f $H/i27.exit ]; do sleep 60; done
for i in $(seq 1 20); do [ -z "$(/d/PP/neura-brain-v2/venv/Scripts/python.exe $H/hcloud.py list 2>/dev/null)" ] && break; sleep 30; done
[ -z "$(/d/PP/neura-brain-v2/venv/Scripts/python.exe $H/hcloud.py list 2>/dev/null)" ] || { echo "$(date +%H:%M:%S) [chain29] a server still exists after i27: not starting" >> $H/i29.log; exit 2; }
for i in $(seq 1 20); do [ -z "$(git -C /d/PP/cell-place-memory-a0 status --porcelain --untracked-files=no)" ] && break; sleep 30; done
echo "$(date +%H:%M:%S) [chain29] i27 done ($(cat $H/i27.exit)); starting Item 29 on neura-1" >> $H/i29.log
bash $H/run_i29.sh
