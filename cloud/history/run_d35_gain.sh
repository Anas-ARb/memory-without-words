#!/bin/bash
# D35 check (f') on neura-1 (owner 2026-11-01 approved R = 8; the PC is above the 70% RAM rule with its own apps).
# Sends branch stage-a0 (LF), runs a0/d35_gain_cloud.sh, brings the nine gain files home, then down.
# Expected about 30 min, so the hard limit is 60 min.
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
R=/srv/PP/cell-place-memory
job_fetch() {
  mkdir -p $A0/results/d35_gain_cloud
  S "cd $R && tar -cf - results/pkg/checks results/d35_gain" | tar -xf - -C $A0/results/d35_gain_cloud && \
    jsay "(f') home in $A0/results/d35_gain_cloud"
}
job_begin d35_gain 30
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
S "cd $R && rm -rf results/d35_gain results/pkg/checks/f2_gain_* && grep -c \$'\r' a0/d35_gain_cloud.sh; cat COMMIT" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/d35_gain_cloud.sh > results_d35_gain_cloud.log 2>&1 &)"
sleep 90
S "pgrep -fc '[d]35_gain_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "d35_gain_cloud.sh did not start"; S "tail -20 $R/results_d35_gain_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "D35 (f') running (commit $C)"
job_wait "test -f $R/results/d35_gain/DONE" 60 || exit 124
S "cat $R/results/d35_gain/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "D35 (f') done"
