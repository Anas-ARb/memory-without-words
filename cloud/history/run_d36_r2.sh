#!/bin/bash
# D36 R2 on neura-1 (owner 2026-11-01: PC first, neura-1 by the 20-minute rule, full safety set). Sends stage-a0 (LF),
# runs a0/d36_r2_cloud.sh, brings results/d36 home, then down. Expected about 30 min, so the hard limit is 60 min.
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
R=/srv/PP/cell-place-memory
job_fetch() {
  mkdir -p $A0/results/d36_r2_cloud
  S "cd $R && tar -cf - results/d36 results/d36_r2" | tar -xf - -C $A0/results/d36_r2_cloud && \
    jsay "R2 home in $A0/results/d36_r2_cloud"
}
job_begin d36_r2 30
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
S "cd $R && rm -rf results/d36 results/d36_r2 && cat COMMIT" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/d36_r2_cloud.sh > results_d36_r2_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/d36_r2/DONE || pgrep -fc '[d]36_r2_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "d36_r2_cloud.sh did not start"; S "tail -20 $R/results_d36_r2_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "D36 R2 running (commit $C)"
job_wait "test -f $R/results/d36_r2/DONE" 60 || exit 124
S "cat $R/results/d36_r2/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "D36 R2 done"
