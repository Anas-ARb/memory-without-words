#!/bin/bash
# Resume of run_d5.sh (2026-10-30 23:00): the first try sent CRLF files (git archive with core.autocrlf=true) and the
# script died at 'set -o pipefail'; its wait loop never ended because 'pgrep -f d5_run_cloud.sh' matched its own ssh
# command. The repo is already resent with LF; this starts the run, waits, brings results home, then down.
LOG=/d/PP/neura-cloud/run_d5.log
KH=/d/PP/neura-cloud/known_hosts
S() { ssh -i ~/.ssh/neura_hetzner -o BatchMode=yes -o UserKnownHostsFile=$KH -o StrictHostKeyChecking=accept-new root@2.31.43.212 "$@"; }
say() { echo "$(date +%H:%M:%S) $*" >> $LOG; }
CPM=/d/PP/cell-place-memory
say "resume: repo resent with LF, starting d5"
S "cd /srv/PP/cell-place-memory && (setsid nohup bash tune/d5_run_cloud.sh > results_d5_cloud.log 2>&1 &)"
say "d5 started"
sleep 120
for i in $(seq 1 360); do
  S "test -f /srv/PP/cell-place-memory/results/d5/verdict.json || ! pgrep -f '[d]5_run_cloud' > /dev/null" 2>/dev/null && break
  sleep 60
done
S "tail -20 /srv/PP/cell-place-memory/results_d5_cloud.log" >> $LOG 2>&1
mkdir -p $CPM/results/d5_cloud
S "cd /srv/PP/cell-place-memory && tar -cf - results/d5 results_d5_cloud.log TUNING_LOG.md" | tar -xf - -C $CPM/results/d5_cloud
say "results home in $CPM/results/d5_cloud"
bash /d/PP/neura-cloud/cloud.sh down >> $LOG 2>&1
say "d5 night done"
