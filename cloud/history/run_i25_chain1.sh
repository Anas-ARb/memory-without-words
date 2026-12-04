#!/bin/bash
# Item 25 half 1 rerun on neura-1 after half 2 (2026-11-09 13:12): the first half-1 launcher died at 13:06 (bash syntax error, rc 2)
# because run_i25.sh was edited while it ran. Waits for half 2's exit file, an empty Hetzner list and a clean stage-a0 tree.
H=/d/PP/neura-cloud
while [ ! -f $H/i25_2.exit ]; do sleep 60; done
for i in $(seq 1 20); do [ -z "$(/d/PP/neura-brain-v2/venv/Scripts/python.exe $H/hcloud.py list 2>/dev/null)" ] && break; sleep 30; done
for i in $(seq 1 20); do [ -z "$(git -C /d/PP/cell-place-memory-a0 status --porcelain --untracked-files=no)" ] && break; sleep 30; done
mv -f $H/i25_1.log $H/i25_1_try1.log 2>/dev/null; rm -f $H/i25_1.exit
echo "$(date +%H:%M:%S) [chain1] half 2 done ($(cat $H/i25_2.exit)); starting half 1 rerun on neura-1" >> $H/i25_1.log
bash $H/run_i25.sh 1
