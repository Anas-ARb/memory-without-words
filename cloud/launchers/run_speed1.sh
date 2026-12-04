#!/bin/bash
# Speed 1 launcher (audits/2026-12-04_speed1_declared.md): one cpx62, 7 jobs, scorer on the server.
#   JOB_CAP_EUR=0.70 bash cloud/launchers/run_speed1.sh
export JOB_CAP_EUR=${JOB_CAP_EUR:?set JOB_CAP_EUR}
source "$(dirname "${BASH_SOURCE[0]}")/../jobkit.sh"
A0="$CPM_REPO"
R="$CPM_REMOTE"
N="speed1"
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/${N}_cloud/full"
JOB_PROGRESS_GLOB="$R/results/$N/job_*.log"
JOB_UNITS=5
job_fetch() { job_pull $R/results $N $A0/results/${N}_cloud/results; }
job_begin $N 110
[ -z "$(git -C "$A0" status --porcelain --untracked-files=no)" ] || { jsay "uncommitted changes: refusing"; exit 3; }
[ -e "$A0/results/${N}_cloud" ] && { jsay "results/${N}_cloud already exists: refusing"; exit 3; }
C=$(git -C "$A0" rev-parse HEAD)
REF=$(cd "$A0" && ls results/i67e_cloud/results/i67e/rm_{1170_117,1170_119,1001_128}/*.json results/i67e_cloud/results/i67e/rm_{1170_117,1170_119,1001_128}/*_keep.npz | grep -v '_run.json')
IL="results/w2_cloud/results/w2/r6a_q10_q5_q6_a36_cfg66_w1170_d5_pc1_rp_il_s117.json results/i31_cloud/results/i31/ilw_119/r6a_q10_q5_q6_a36_cfg66_w1170_d5_pc1_rp_il_s119.json results/i31_cloud/results/i31/il_128/r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_s128.json"
EXTRAS="results/worlds results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119 $IL $REF"
[ "$(echo $REF | wc -w)" = 9 ] || { jsay "expected 9 reference files, found $(echo $REF | wc -w): refusing"; exit 3; }
job_up
S "touch /run/neura/keepalive"
(cd "$A0" && git -c core.autocrlf=false archive --format=tar $C) | S "rm -rf $R && mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd "$A0" && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && nproc && free -g | head -2" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/speed1_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 60
S "test -f $R/results/$N/DONE || pgrep -fc '[s]peed1_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries"; exit 5; }
jsay "$N done: $(cat $A0/results/${N}_cloud/results/$N/STATUS 2>/dev/null)"
