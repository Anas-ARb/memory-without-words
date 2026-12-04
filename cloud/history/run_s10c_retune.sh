#!/bin/bash
# S10c re-tune on neura-1 (owner 2026-11-01: "Option 2: neura-1 under the full cloud safety set"; DEVIATIONS D23 item
# 10, D24, D24a-rev, D24b). Sends branch stage-a0 (LF), sends the PC's A01 seed-101 grid run for the cross-machine
# check, runs a0/s10c_cloud.sh (build check, cross-machine check, stage A, stage B, confirmation), brings
# results/s10c_retune home, then down. Expected about 140 min (setup 7, venv and checks 5, stage A 3 waves, stage B 2
# waves, confirmation 1 to 2 waves), so the hard limit is 280 min.
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
CPM=/d/PP/cell-place-memory
R=/srv/PP/cell-place-memory
job_fetch() {
  mkdir -p $CPM/results/s10c_retune_cloud
  S "cd $R && tar -cf - results/s10c_retune results_s10c_cloud.log" | tar -xf - -C $CPM/results/s10c_retune_cloud && \
    jsay "results/s10c_retune home in $CPM/results/s10c_retune_cloud"
}
job_begin s10c_retune 140
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/s10c_retune/grid/A01_s101_d2.json results/s10c_retune/grid/A01_s101_d2_summary.json) | \
  S "mkdir -p $R/results/s10c_retune/grid && tar -xf - -C $R" && jsay "sent the PC's A01 seed-101 run"
S "cd $R && grep -c \$'\r' a0/s10c_cloud.sh a0/s10c.py; cat COMMIT; rm -f results/s10c_retune/DONE results/s10c_retune/STATUS; nproc; free -g | head -2" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/s10c_cloud.sh > results_s10c_cloud.log 2>&1 &)"
sleep 120
S "pgrep -fc '[s]10c_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "s10c_cloud.sh did not start"; S "tail -20 $R/results_s10c_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "S10c re-tune running (commit $C)"
job_wait "test -f $R/results/s10c_retune/DONE" 60 || exit 124
S "cat $R/results/s10c_retune/STATUS; tail -5 $R/results_s10c_cloud.log" >> "$JOB_LOG" 2>&1
job_fetch
jsay "S10c re-tune done"
