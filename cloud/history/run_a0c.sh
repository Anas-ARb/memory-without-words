#!/bin/bash
# A0c on neura-1 (owner 2026-10-31; DEVIATIONS A0c item 11 step 4): sends branch stage-a0 (LF), makes sure the five A0b
# seed-101 plasticity-off files that check 3b compares against are on the server, runs a0/a0c_cloud.sh (wave 1: five 3b
# runs, the 3b comparison, stop on any difference; wave 2: 25 main runs), brings results/a0c home, then down.
# Expected about 45 min (setup 5, venv and checks 3, wave 1 7, wave 2 25, sync 5), so the hard limit is 90 min.
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
CPM=/d/PP/cell-place-memory
R=/srv/PP/cell-place-memory
job_fetch() {
  mkdir -p $CPM/results/a0c_cloud
  S "cd $R && tar -cf - results/a0c" | tar -xf - -C $CPM/results/a0c_cloud && jsay "results/a0c home in $CPM/results/a0c_cloud"
}
job_begin a0c 45
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
# the five A0b controls that check 3b compares against: from the snapshot if present, else sent from the PC
for w in 12 14 18 19 22; do
  f=w${w}_s101_plastoff.json
  if ! S "test -s $R/results/a0b/$f"; then
    (cd $CPM/results/a0b_cloud/results/a0b && tar -cf - $f) | S "mkdir -p $R/results/a0b && tar -xf - -C $R/results/a0b"
    jsay "sent $f"
  fi
done
S "cd $R/results/a0b && sha256sum w*_s101_plastoff.json" >> "$JOB_LOG" 2>&1
(cd $CPM/results/a0b_cloud/results/a0b && sha256sum w*_s101_plastoff.json) >> "$JOB_LOG" 2>&1
S "cd $R && grep -c \$'\r' a0/a0c_cloud.sh a0/a0c.py; cat COMMIT; rm -rf results/a0c" >> "$JOB_LOG" 2>&1
S "cd $R && (A0B_DIR=results/a0b setsid nohup bash a0/a0c_cloud.sh > results_a0c_cloud.log 2>&1 &)"
sleep 120
S "pgrep -fc '[a]0c_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "a0c_cloud.sh did not start"; S "tail -20 $R/results_a0c_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "A0c running (commit $C)"
job_wait "test -f $R/results/a0c/DONE" 60 || exit 124
S "cat $R/results/a0c/STATUS; tail -5 $R/results_a0c_cloud.log" >> "$JOB_LOG" 2>&1
S "cp $R/results_a0c_cloud.log $R/results/a0c/"
job_fetch
jsay "A0c done"
