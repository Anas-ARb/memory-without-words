#!/bin/bash
# D27r on neura-1 (owner 2026-11-01: "run D27r now (PC if 7 jobs fit, otherwise neura-1 under the safety set)").
# Sends branch stage-a0 (LF), runs a0/d27r_cloud.sh (single-cell check, T vs BTSP-off at S10c, ten counted jobs),
# brings results/d27r and results/d27r_logs home, then down. Expected about 45 min, so the hard limit is 90 min.
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
CPM=/d/PP/cell-place-memory
R=/srv/PP/cell-place-memory
job_fetch() {
  mkdir -p $CPM/results/d27r_cloud
  S "cd $R && tar -cf - results/d27r results/d27r_logs results_d27r_cloud.log" | tar -xf - -C $CPM/results/d27r_cloud && \
    jsay "results/d27r home in $CPM/results/d27r_cloud"
}
job_begin d27r 45
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
S "cd $R && rm -rf results/d27r results/d27r_logs && grep -c \$'\r' a0/d27r_cloud.sh a0/d27r.py; cat COMMIT; nproc; free -g | head -2; ls build" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/d27r_cloud.sh > results_d27r_cloud.log 2>&1 &)"
sleep 90
S "pgrep -fc '[d]27r_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "d27r_cloud.sh did not start"; S "tail -20 $R/results_d27r_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "D27r running (commit $C)"
job_wait "test -f $R/results/d27r_logs/DONE" 60 || exit 124
S "cat $R/results/d27r_logs/STATUS; tail -5 $R/results_d27r_cloud.log" >> "$JOB_LOG" 2>&1
job_fetch
jsay "D27r done"
