#!/bin/bash
# D5 arms rerun (2026-10-30 23:45). The first arms died at day 1's sleep (PopulationRateMonitor.reinit() is not
# implemented in brian2); fixed in tune/d5_check.py and smoke-tested over all 10 days at 1% durations on the PC.
# Day 0 (day0.json, TUNING_LOG entry) and the pilot stay as they are: only arms A, B, C and evaluate run again.
LOG=/d/PP/neura-cloud/run_d5.log
KH=/d/PP/neura-cloud/known_hosts
S() { ssh -i ~/.ssh/neura_hetzner -o BatchMode=yes -o UserKnownHostsFile=$KH -o StrictHostKeyChecking=accept-new root@2.31.43.212 "$@"; }
say() { echo "$(date +%H:%M:%S) $*" >> $LOG; }
CPM=/d/PP/cell-place-memory
R=/srv/PP/cell-place-memory
say "arms rerun: sending the fixed d5_check.py"
tr -d '\r' < $CPM/tune/d5_check.py | S "cat > $R/tune/d5_check.py && grep -c 'n0 = len(rm.rate_' $R/tune/d5_check.py" >> $LOG 2>&1
S "pkill -f '[d]5_run_cloud'; pkill -f '[d]5_check.py arm'; cd $R/results/d5 && mkdir -p failed_1 && mv -f arm_*.log arm_*.json failed_1/ 2>/dev/null; true"
S "cd $R && (setsid nohup bash -c 'PY=build/venv-d5/bin/python; O=results/d5;
  for a in A B C; do \$PY tune/d5_check.py arm --arm \$a > \$O/arm_\$a.log 2>&1 & done; wait;
  \$PY tune/d5_check.py evaluate > \$O/evaluate.log 2>&1; echo D5 ARMS DONE >> \$O/evaluate.log' > /dev/null 2>&1 &)"
sleep 90
S "pgrep -fc '[d]5_check.py arm'" >> $LOG 2>&1
say "arms started"
for i in $(seq 1 300); do
  S "grep -q 'D5 ARMS DONE' $R/results/d5/evaluate.log 2>/dev/null" && break
  S "pgrep -f '[d]5_check.py' > /dev/null" || { say "no d5 process and no DONE: stopped"; break; }
  sleep 60
done
mkdir -p $CPM/results/d5_cloud
S "cd $R && tar -cf - --exclude='*.npz' results/d5 TUNING_LOG.md" | tar -xf - -C $CPM/results/d5_cloud
say "results home in $CPM/results/d5_cloud"
bash /d/PP/neura-cloud/cloud.sh down >> $LOG 2>&1
say "d5 night done"
