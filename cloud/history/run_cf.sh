#!/bin/bash
# CF diagnostic on neura-1 (owner 2026-11-03, DEVIATIONS CF): arms g66, g37, g1 x seeds 115 to 118 (12 R6a jobs) plus 3 T1-S,
# 8 at a time; progress-aware limit (JOB_UNITS 4; 2 EUR cap). Ships stage-a0, worlds and results/d21; runs a0/cf_cloud.sh;
# brings results/cf home (run files included), then down.
# Expected about 75 min: two rounds of R6a jobs (8-job wave 27 to 46 min measured incl. Q6b), T1-S about 10 min, plus boot, guard, smokes, teardown.
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/cf"
JOB_FETCH_LOCAL="$A0/results/cf_cloud/full"
JOB_PROGRESS_GLOB="$R/results/cf/job_*.log"
JOB_UNITS=4
job_fetch() {
  mkdir -p $A0/results/cf_cloud
  S "cd $R && tar -cf - results/cf" | tar -xf - -C $A0/results/cf_cloud && jsay "CF test home in $A0/results/cf_cloud"
}
job_begin cf 80
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/cf && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/cf_cloud.sh > results_cf_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/cf/DONE || pgrep -fc '[c]f_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_cf_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "CF test running (commit $C)"
job_wait "test -f $R/results/cf/DONE" 60 || exit $?
S "cat $R/results/cf/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "CF test done"
