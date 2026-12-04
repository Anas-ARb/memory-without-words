#!/bin/bash
# Unattended D5 standalone check on neura-1 (owner 2026-10-30): up, send the cell-place-memory repo (committed tree; no
# build/, results/, keys), run tune/d5_run_cloud.sh, wait for results/d5/verdict.json (or the script's end), bring
# results/d5 and the server's TUNING_LOG.md home, then down.
LOG=/d/PP/neura-cloud/run_d5.log
KH=/d/PP/neura-cloud/known_hosts
S() { ssh -i ~/.ssh/neura_hetzner -o BatchMode=yes -o UserKnownHostsFile=$KH -o StrictHostKeyChecking=accept-new root@2.31.43.212 "$@"; }
say() { echo "$(date +%H:%M:%S) $*" >> $LOG; }
CPM=/d/PP/cell-place-memory
say "up"
bash /d/PP/neura-cloud/cloud.sh up >> $LOG 2>&1 || { say "up failed"; exit 1; }
say "sending cell-place-memory"
(cd $CPM && git archive --format=tar HEAD) | S "mkdir -p /srv/PP/cell-place-memory && tar -xf - -C /srv/PP/cell-place-memory" >> $LOG 2>&1
S "cd /srv/PP/cell-place-memory && (setsid nohup bash tune/d5_run_cloud.sh > results_d5_cloud.log 2>&1 &)"
say "d5 started"
for i in $(seq 1 360); do
  S "test -f /srv/PP/cell-place-memory/results/d5/verdict.json || ! pgrep -f d5_run_cloud.sh > /dev/null" 2>/dev/null && break
  sleep 60
done
S "tail -20 /srv/PP/cell-place-memory/results_d5_cloud.log" >> $LOG 2>&1
mkdir -p $CPM/results/d5_cloud
S "cd /srv/PP/cell-place-memory && tar -cf - results/d5 results_d5_cloud.log TUNING_LOG.md" | tar -xf - -C $CPM/results/d5_cloud
say "results home in $CPM/results/d5_cloud"
bash /d/PP/neura-cloud/cloud.sh down >> $LOG 2>&1
say "d5 night done"
