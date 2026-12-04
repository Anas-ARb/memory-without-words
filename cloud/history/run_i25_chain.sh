#!/bin/bash
# Item 25 half 2 after half 1 on neura-1 (2026-11-09 13:05: Hetzner refused a second cpx62, "shared core limit exceeded").
# Waits for half 1's launcher to finish (its exit file), checks the Hetzner list is empty, then runs half 2 on neura-1.
H=/d/PP/neura-cloud
rm -f $H/i25_2.exit
while [ ! -f $H/i25_1.exit ]; do sleep 60; done
for i in $(seq 1 20); do [ -z "$(/d/PP/neura-brain-v2/venv/Scripts/python.exe $H/hcloud.py list 2>/dev/null)" ] && break; sleep 30; done
echo "$(date +%H:%M:%S) [chain] half 1 done ($(cat $H/i25_1.exit)); list: '$(/d/PP/neura-brain-v2/venv/Scripts/python.exe $H/hcloud.py list 2>/dev/null)'; starting half 2 on neura-1" >> $H/i25_2.log
for i in $(seq 1 20); do [ -z "$(git -C /d/PP/cell-place-memory-a0 status --porcelain --untracked-files=no)" ] && break; sleep 30; done
I25_SERVER=neura-1 bash $H/run_i25.sh 2
