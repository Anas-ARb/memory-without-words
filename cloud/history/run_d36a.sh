#!/bin/bash
# D36a on neura-1 (owner 2026-11-01): R2 re-run (the D10 record) then R3's cloud part (B1a, B1b) if R2 passes.
# Sends stage-a0 (LF) plus the reference files B1a and B1b compare against (results/ is not in git), runs
# a0/d36a_cloud.sh, brings results home, then down. Expected about 100 min, so the hard limit is 200 min.
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
R=/srv/PP/cell-place-memory
job_fetch() {
  mkdir -p $A0/results/d36a_cloud
  S "cd $R && tar -cf - results/d36 results/d36a" | tar -xf - -C $A0/results/d36a_cloud && \
    jsay "D36a home in $A0/results/d36a_cloud"
}
job_begin d36a 100
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json \
  results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_T.json \
  results/s10c_retune/cloud/B01_s101_d4_summary.json results/s10c_retune/check_build.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/d36 results/d36a && cat COMMIT && ls results/d21/*/w1_s101_B.json results/s10c_retune/cloud/B01_s101_d4_summary.json" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/d36a_cloud.sh > results_d36a_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/d36a/DONE || pgrep -fc '[d]36a_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "d36a_cloud.sh did not start"; S "tail -20 $R/results_d36a_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "D36a running (commit $C)"
job_wait "test -f $R/results/d36a/DONE" 60 || exit 124
S "cat $R/results/d36a/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "D36a done"
