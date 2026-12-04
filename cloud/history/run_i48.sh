#!/bin/bash
# Item 48 Stage 1: se + --w-ca3i-ca3 6.25, 7 seeds on the server (audits/2026-11-13_item48_declared.md): 1% gate, then 7 jobs at once.
# The work runs detached on the server (setsid nohup); the server deadline enforces the cap even if this PC process is stopped.
# jobkit's single-instance lock and live-server refusal apply (reviewer 12 Nov 23:10).
# Expected 74 min = 1.23 h x 0.2452 = 0.30 EUR. job_begin 85.
# Money cap 0.40 EUR (reviewer Item 48 (2)). Worst case: the money cap, 0.40 EUR.
A0=/d/PP/cell-place-memory-a0
export JOB_CAP_EUR=0.40
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N=ii48_s1
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/ii48_s1_cloud/full"
JOB_PROGRESS_GLOB="$R/results/$N/job_*.log"
JOB_UNITS=5
job_fetch() {
  job_pull $R/results $N $A0/results/ii48_s1_cloud/results
}
job_begin $N 85
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
[ -e "$A0/results/ii48_s1_cloud" ] && { jsay "results/ii48_s1_cloud already exists (an earlier run?): refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119 results/c2se_47b_cloud/results/c2se_47b/smoke/se_L1_119 results/ca3sel_45c_cloud/results/ca3sel_45c/job_ref_L1_s127.log results/w2_cloud/results/w2/r6a_q10_q5_q6_a36_cfg66_w1170_d5_pc1_rp_il_s117.json results/w2_cloud/results/w2/r6a_q10_q5_q6_a36_cfg66_w1170_d5_pc1_rp_il_s117_run.json results/i31_cloud/results/i31/ilw_119/r6a_q10_q5_q6_a36_cfg66_w1170_d5_pc1_rp_il_s119.json results/i31_cloud/results/i31/ilw_119/r6a_q10_q5_q6_a36_cfg66_w1170_d5_pc1_rp_il_s119_run.json results/i31_cloud/results/i31/il_128/r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_s128.json results/i31_cloud/results/i31/il_128/r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_s128_run.json"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/$N && cat COMMIT && ls results/worlds | head -3" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/i48_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 60
S "test -f $R/results/$N/DONE || pgrep -fc '[i]48_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries"; exit 5; }
jsay "$N done"
