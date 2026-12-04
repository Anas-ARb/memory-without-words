#!/bin/bash
# S10c package gains on the Q6 base, option C (owner 2026-11-03), on neura-1 with the progress-aware limit (standing rule
# 2026-11-02): JOB_PROGRESS_GLOB and JOB_UNITS (17 units per step-4 job: S1 + 16 repetitions); kill only on a stall or
# the 1 EUR cap. Ships stage-a0 (LF), the PC-built worlds (D38) and results/d21; runs a0/q6g_cloud.sh; brings results/q6g
# home, then down. Expected about 1.7 to 2.2 h (9 jobs, 8 at a time, step-4 job length on the server not yet measured).
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/q6g"
JOB_FETCH_LOCAL="$A0/results/q6g_cloud/full"
JOB_PROGRESS_GLOB="$R/results/q6g/job_*.log"
JOB_UNITS=17
job_fetch() {
  mkdir -p $A0/results/q6g_cloud
  S "cd $R && tar -cf - results/q6g" | tar -xf - -C $A0/results/q6g_cloud && jsay "q6 gains home in $A0/results/q6g_cloud"
}
job_begin q6g 120
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/q6g && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/q6g_cloud.sh > results_q6g_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/q6g/DONE || pgrep -fc '[q]6g_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_q6g_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "q6 gains running (commit $C)"
job_wait "test -f $R/results/q6g/DONE" 60 || exit $?
S "cat $R/results/q6g/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "q6 gains done"
