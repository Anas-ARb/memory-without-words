#!/bin/bash
# Q6b test on neura-1 (owner 2026-11-03, DEVIATIONS Q6b): D47 R6a form, D36a trigger, set-3 BTSP with the presynaptic
# threshold, seeds 115 to 118, one wave (ARMS env: thr, or 'thr nothr'); progress-aware limit (JOB_UNITS 4; 2 EUR cap).
# Ships stage-a0 (LF), the worlds and results/d21; runs a0/q6b_cloud.sh; brings results/q6b home (run files included), then down.
# Expected about 55 min: 8 Q6b jobs in one wave (A36 8-job wave 27 min measured), then 3 T1-S jobs (514 s measured), plus boot, guard, smokes, teardown.
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/q6b"
JOB_FETCH_LOCAL="$A0/results/q6b_cloud/full"
JOB_PROGRESS_GLOB="$R/results/q6b/job_*.log"
JOB_UNITS=4
job_fetch() {
  mkdir -p $A0/results/q6b_cloud
  S "cd $R && tar -cf - results/q6b" | tar -xf - -C $A0/results/q6b_cloud && jsay "Q6b test home in $A0/results/q6b_cloud"
}
job_begin q6b 60
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/q6b && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (ARMS=\"${ARMS:-thr nothr}\" setsid nohup bash a0/q6b_cloud.sh > results_q6b_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/q6b/DONE || pgrep -fc '[q]6b_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_q6b_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "Q6b test running (commit $C)"
job_wait "test -f $R/results/q6b/DONE" 60 || exit $?
S "cat $R/results/q6b/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "Q6b test done"
