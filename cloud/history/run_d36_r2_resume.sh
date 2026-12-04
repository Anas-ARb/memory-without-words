#!/bin/bash
# D36 R2 waiter, resumed (owner 2026-11-01: "don't kill mid test and run keep it going"). The first waiter's 60 min limit
# would have cut the runs; it was stopped without its trap, and this waiter takes over with a new limit (60 min from
# now), the server deadline moved to match. Same fetch and down on every exit.
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
R=/srv/PP/cell-place-memory
job_fetch() {
  mkdir -p $A0/results/d36_r2_cloud
  S "cd $R && tar -cf - results/d36 results/d36_r2" | tar -xf - -C $A0/results/d36_r2_cloud && \
    jsay "R2 home in $A0/results/d36_r2_cloud"
}
JOB_LOG=/d/PP/neura-cloud/d36_r2.log
job_begin d36_r2 30
S "echo $JOB_DEADLINE > /run/neura/deadline && touch /run/neura/keepalive"
jsay "resumed waiter: server deadline moved to $(date -d @$JOB_DEADLINE +%H:%M)"
job_wait "test -f $R/results/d36_r2/DONE" 60 || exit 124
S "cat $R/results/d36_r2/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "D36 R2 done"
