#!/bin/bash
# Stage A0 on neura-1 (owner 2026-10-31, option (a): the D5v safety, no self-delete test). Sends branch stage-a0 of
# cell-place-memory (LF), runs a0/cloud_wave.sh (venv, D6h selection re-run and compared, world-1 pipeline with sealed
# recall, the 60 runs 15 at a time, the report), brings results/a0b home, then down. Expected about 110 min (setup
# 15 min, pipeline 10 to 20, 60 runs 28 to 60, report and sync about 10), so the hard limit is 220 min.
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
CPM=/d/PP/cell-place-memory
R=/srv/PP/cell-place-memory
job_fetch() {
  mkdir -p $CPM/results/a0b_cloud
  S "cd $R && tar -cf - results/a0b" | tar -xf - -C $CPM/results/a0b_cloud && jsay "results/a0b home in $CPM/results/a0b_cloud"
}
job_begin a0b 70
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
S "cd $R && grep -c \$'\r' a0/cloud_wave.sh a0/runner.py; cat COMMIT; rm -rf results/a0b" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/cloud_wave.sh > results_a0_cloud.log 2>&1 &)"
sleep 120
S "pgrep -fc '[c]loud_wave.sh'" >> "$JOB_LOG" 2>&1 || { jsay "cloud_wave.sh did not start"; S "tail -20 $R/results_a0_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "A0 running (commit $C)"
job_wait "test -f $R/results/a0b/DONE" 60 || exit 124
S "cat $R/results/a0b/STATUS; tail -5 $R/results_a0_cloud.log" >> "$JOB_LOG" 2>&1
S "cp $R/results_a0_cloud.log $R/results/a0b/"
job_fetch
jsay "A0 done"
