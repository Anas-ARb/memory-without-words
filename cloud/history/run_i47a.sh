#!/bin/bash
# Item 47a log-only gate-condition wave (audits/2026-11-12_item47a_declared.md): 1% bit-identity gate, then 3 jobs at once.
# The work runs detached on the server (setsid nohup); the server's own deadline enforces the cap even if this PC process is stopped.
# Expected 76 min = 1.27 h x 0.2452 = 0.31 EUR. job_begin 80 -> limit 160 min.
# Money cap 0.33 EUR = item cap 0.40 - 0.03 (reaped attempt 1) - 0.04 (gate stop attempt 3): about 71 min incl. fetch margin.
# Worst case: the money cap, 0.40 EUR.
A0=/d/PP/cell-place-memory-a0
export JOB_CAP_EUR=0.33
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N=dgtlog_47a
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/dgtlog_47a_cloud/full"
JOB_PROGRESS_GLOB="$R/results/$N/job_*.log"
JOB_UNITS=5
job_fetch() {
  job_pull $R/results $N $A0/results/dgtlog_47a_cloud/results
}
job_begin $N 80
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/$N && cat COMMIT && ls results/worlds | head -3" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/i47a_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 60
S "test -f $R/results/$N/DONE || pgrep -fc '[i]47a_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries"; exit 5; }
jsay "$N done"
