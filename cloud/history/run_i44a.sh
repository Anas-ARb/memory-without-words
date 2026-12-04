#!/bin/bash
# Item 44a server checks (audits/2026-11-11_item44a_build.md): CA2 flag-off identity at 1%, g calibration, CA2-on 1% smoke.
# The work runs detached on the server (setsid nohup); the server's own deadline enforces the cap even if this PC process is stopped.
# Expected about 20 min work + 10 min boot/setup = 0.5 h x 0.2452 = 0.12 EUR. job_begin 30 -> limit 60 min.
# Money cap set to 0.30 EUR (not jobkit's 2 EUR default): the progress-aware limit cannot extend past it.
# Worst case: server hard stop = limit + 20 min = 80 min = 1.33 h x 0.2452 = 0.33 EUR.
A0=/d/PP/cell-place-memory-a0
export JOB_CAP_EUR=0.30
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N=ca2_44a
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/ca2_44a_cloud/full"
job_fetch() {
  job_pull $R/results $N $A0/results/ca2_44a_cloud/results
}
job_begin $N 30
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/$N && cat COMMIT && ls results/worlds | head -3" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/i44a_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 60
S "test -f $R/results/$N/DONE || pgrep -fc '[i]44a_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries"; exit 5; }
jsay "$N done"
