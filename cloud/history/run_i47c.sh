#!/bin/bash
# Item 47c: the 47b se gate on the 6 remaining 45c seeds + a g1 control (audits/2026-11-13_item47c_declared.md): 1% gate, then 7 jobs at once.
# The work runs detached on the server (setsid nohup); the server deadline enforces the cap even if this PC process is stopped.
# jobkit's single-instance lock and live-server refusal apply (reviewer 12 Nov 23:10).
# Expected 72 min = 1.2 h x 0.2452 = 0.29 EUR. job_begin 85.
# Money cap 0.45 EUR (inside the declared 0.80). Worst case: the money cap, 0.45 EUR.
A0=/d/PP/cell-place-memory-a0
export JOB_CAP_EUR=0.45
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N=c2se_47c
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/c2se_47c_cloud/full"
JOB_PROGRESS_GLOB="$R/results/$N/job_*.log"
JOB_UNITS=5
job_fetch() {
  job_pull $R/results $N $A0/results/c2se_47c_cloud/results
}
job_begin $N 85
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
[ -e "$A0/results/c2se_47c_cloud" ] && { jsay "results/c2se_47c_cloud already exists (an earlier run?): refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119 results/c2se_47b_cloud/results/c2se_47b/smoke/se_L1_119 results/ca3sel_45c_cloud/results/ca3sel_45c/job_ref_L1_s127.log"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/$N && cat COMMIT && ls results/worlds | head -3" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/i47c_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 60
S "test -f $R/results/$N/DONE || pgrep -fc '[i]47c_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries"; exit 5; }
jsay "$N done"
