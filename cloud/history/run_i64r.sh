#!/bin/bash
# Item 64 RERUN of 4 seeds (reviewer 19 Nov ~09:20; audits/2026-11-19_item64_declared.md): one cpx62 (neura-1) wave, L1 + --rmode G on 5 seeds. Owner cap for the item 1.00 EUR.
#   RMODE_G=1.5 JOB_CAP_EUR=0.60 bash run_i64.sh
A0=/d/PP/cell-place-memory-a0
G=${RMODE_G:?set RMODE_G}
export JOB_CAP_EUR=${JOB_CAP_EUR:?set JOB_CAP_EUR}
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N="i64_g${G}r"
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/${N}_cloud/full"
JOB_PROGRESS_GLOB="$R/results/$N/job_*.log"
JOB_UNITS=5
job_fetch() {
  job_pull $R/results $N $A0/results/${N}_cloud/results
}
job_begin $N 100
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
[ -e "$A0/results/${N}_cloud" ] && { jsay "results/${N}_cloud already exists (an earlier run?): refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/$N && cat COMMIT && ls results/worlds | head -3 && nproc" >> "$JOB_LOG" 2>&1
S "cd $R && (RMODE_G=$G setsid nohup bash a0/i64r_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 60
S "test -f $R/results/$N/DONE || pgrep -fc '[i]64r_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries"; exit 5; }
jsay "$N done"
