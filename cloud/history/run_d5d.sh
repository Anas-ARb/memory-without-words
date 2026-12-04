#!/bin/bash
# D5 arms (fixed code) run on the 16c server since 23:43. Waits for 'D5 ARMS DONE' (or no d5 process), brings
# results/d5 and TUNING_LOG.md home. NO down here: gate 16c uses the same server and its own job takes it down.
LOG=/d/PP/neura-cloud/run_d5.log
KH=/d/PP/neura-cloud/known_hosts
S() { ssh -i ~/.ssh/neura_hetzner -o BatchMode=yes -o ConnectTimeout=15 -o UserKnownHostsFile=$KH root@2.31.43.212 "$@"; }
say() { echo "$(date +%H:%M:%S) $*" >> $LOG; }
CPM=/d/PP/cell-place-memory
R=/srv/PP/cell-place-memory
say "d5d: watching the arms (no down)"
for i in $(seq 1 240); do
  S "grep -q 'D5 ARMS DONE' $R/results/d5/evaluate.log 2>/dev/null" && break
  S "pgrep -f '[d]5_check.py' > /dev/null" || { say "no d5 process and no DONE"; break; }
  sleep 60
done
mkdir -p $CPM/results/d5_cloud2
S "cd $R && tar -cf - --exclude='*.npz' results/d5 TUNING_LOG.md" | tar -xf - -C $CPM/results/d5_cloud2
S "cat $R/results/d5/evaluate.log" >> $LOG 2>&1
say "d5 arms results home in $CPM/results/d5_cloud2"
