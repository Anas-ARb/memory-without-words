#!/bin/bash
# Item 74 Step 1 + (b) (audits/2026-12-04_item74b_declared.md): 6 jobs, 10 days, one cpx62, scorer on the server.
#   JOB_CAP_EUR=1.00 bash run_i74b.sh
A0=/d/PP/cell-place-memory-a0
export JOB_CAP_EUR=${JOB_CAP_EUR:?set JOB_CAP_EUR}
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N="i74b"
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/${N}_cloud/full"
JOB_PROGRESS_GLOB="$R/results/$N/job_*.log"
JOB_UNITS=10
job_fetch() {
  job_pull $R/results $N $A0/results/${N}_cloud/results
}
job_begin $N 175
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
[ -e "$A0/results/${N}_cloud" ] && { jsay "results/${N}_cloud already exists (an earlier run?): refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
I71=$(cd $A0 && ls results/i71s2_cloud/results/i71s2/{c,t}_{1170_117,1170_119,1001_128}/*.{npz,json} | grep -v -e '_run.json' -e '_percell.npz')
IL5="results/w2_cloud/results/w2/r6a_q10_q5_q6_a36_cfg66_w1170_d5_pc1_rp_il_s117.json results/i31_cloud/results/i31/ilw_119/r6a_q10_q5_q6_a36_cfg66_w1170_d5_pc1_rp_il_s119.json results/i31_cloud/results/i31/il_128/r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_s128.json"
EXTRAS="results/worlds results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119 $IL5 $I71"
[ "$(echo $I71 | wc -w)" = 30 ] || { jsay "expected 30 Item 71 files, found $(echo $I71 | wc -w): refusing"; exit 3; }
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/$N && cat COMMIT && ls results/worlds | head -3 && nproc" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/i74b_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 60
S "test -f $R/results/$N/DONE || pgrep -fc '[i]74b_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries"; exit 5; }
jsay "$N done"
