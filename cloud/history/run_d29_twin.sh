#!/bin/bash
# D29 twin (i) on neura-1 (owner 2026-11-01: "twin (i) at S10c (set 4 off on days 3 and 4, 4 seeds, neura-1 under the
# safety set)"). Sends branch stage-a0 (LF), runs a0/d29_twin_cloud.sh, brings the four runs home, then down.
# Expected about 48 min, so the hard limit is 96 min.
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
CPM=/d/PP/cell-place-memory
R=/srv/PP/cell-place-memory
job_fetch() {
  mkdir -p $CPM/results/d29_twin_cloud
  S "cd $R && tar -cf - results/d29_twin results/s10c_retune/confirm/B01S4OFF_s101_d4_summary.json results/s10c_retune/confirm/B01S4OFF_s102_d4_summary.json results/s10c_retune/confirm/B01S4OFF_s103_d4_summary.json results/s10c_retune/confirm/B01S4OFF_s104_d4_summary.json results_d29_twin_cloud.log" | \
    tar -xf - -C $CPM/results/d29_twin_cloud && jsay "twin (i) home in $CPM/results/d29_twin_cloud"
}
job_begin d29_twin 48
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
S "cd $R && rm -rf results/d29_twin results/s10c_retune/confirm/B01S4OFF_* && grep -c \$'\r' a0/d29_twin_cloud.sh; cat COMMIT; ls build" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/d29_twin_cloud.sh > results_d29_twin_cloud.log 2>&1 &)"
sleep 90
S "pgrep -fc '[d]29_twin_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "d29_twin_cloud.sh did not start"; S "tail -20 $R/results_d29_twin_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "D29 twin running (commit $C)"
job_wait "test -f $R/results/d29_twin/DONE" 60 || exit 124
S "cat $R/results/d29_twin/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "D29 twin done"
