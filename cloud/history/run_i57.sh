#!/bin/bash
# Item 57 (audits/2026-11-18_item57_declared.md): one CCX43 run (neura-x), cap 0.90 EUR. Identity check, then 15 jobs.
A0=/d/PP/cell-place-memory-a0
HERE=/d/PP/neura-cloud
export JOB_CAP_EUR=0.90
export JOB_SERVER=neura-x
export JOB_RATE=0.5216
export JOB_UP="bash $HERE/ccx.sh up"
export JOB_DOWN="bash $HERE/ccx.sh down"
export NEURA_SERVER=neura-x
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N=i57
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/i57_cloud/full"
JOB_PROGRESS_GLOB="$R/results/$N/job_*.log"
JOB_UNITS=5
job_fetch() {
  job_pull $R/results $N $A0/results/i57_cloud/results
}
job_begin $N 95
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
[ -e "$A0/results/i57_cloud" ] && { jsay "results/i57_cloud already exists (an earlier run?): refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119 results/dendcap_55_pc/smoke_ddc_119 results/ca3sel_45c_cloud/results/ca3sel_45c/job_ref_L1_s127.log"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/$N && cat COMMIT && ls results/worlds | head -3 && nproc" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/i57_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 60
S "test -f $R/results/$N/DONE || pgrep -fc '[i]57_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries"; exit 5; }
jsay "$N done"
