#!/bin/bash
# Review 2026-11-10: the 64 recalls run FIRST, then Item 29. The 27b follow-up waits for i27's exit file, an empty list and a clean tree.
H=/d/PP/neura-cloud
while [ ! -f $H/i27.exit ]; do sleep 60; done
for i in $(seq 1 20); do [ -z "$(/d/PP/neura-brain-v2/venv/Scripts/python.exe $H/hcloud.py list 2>/dev/null)" ] && break; sleep 30; done
[ -z "$(/d/PP/neura-brain-v2/venv/Scripts/python.exe $H/hcloud.py list 2>/dev/null)" ] || { echo "$(date +%H:%M:%S) [chain27f] a server still exists after i27: not starting" >> $H/i27f.log; exit 2; }
for i in $(seq 1 20); do [ -z "$(git -C /d/PP/cell-place-memory-a0 status --porcelain --untracked-files=no)" ] && break; sleep 30; done
echo "$(date +%H:%M:%S) [chain27f] i27 done ($(cat $H/i27.exit)); starting the 27b follow-up on neura-1" >> $H/i27f.log
bash $H/run_i27f.sh
