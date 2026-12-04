#!/bin/bash
# Report-only D27r re-run with set-1 pair STDP off (owner 2026-11-01). Same machine as D27r's own reference (neura-1).
# Sends stage-a0 (LF) plus results/d21 (d27r.py reads its folder at import) and the B01 day-4 summaries, runs
# a0/d27r_nostdp_cloud.sh, brings everything home (full results tree), then down. Expected about 45 min, limit 90.
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/d27r_nostdp"
JOB_FETCH_LOCAL="$A0/results/d27r_nostdp_cloud/full"
job_fetch() {
  mkdir -p $A0/results/d27r_nostdp_cloud
  S "cd $R && tar -cf - results/d27r_nostdp \$(ls -d results/d27r/nostdp1_* 2>/dev/null)" | tar -xf - -C $A0/results/d27r_nostdp_cloud && \
    jsay "re-run home in $A0/results/d27r_nostdp_cloud"
}
job_begin d27r_nostdp 45
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json \
  results/s10c_retune/cloud/B01_s101_d4_summary.json results/s10c_retune/cloud/B01_s102_d4_summary.json \
  results/s10c_retune/cloud/B01_s103_d4_summary.json results/s10c_retune/cloud/B01_s104_d4_summary.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/d27r_nostdp results/d27r/nostdp1_* && cat COMMIT" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/d27r_nostdp_cloud.sh > results_d27r_nostdp_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/d27r_nostdp/DONE || pgrep -fc '[d]27r_nostdp_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_d27r_nostdp_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "D27r no-STDP re-run running (commit $C)"
job_wait "test -f $R/results/d27r_nostdp/DONE" 60 || exit 124
S "cat $R/results/d27r_nostdp/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "D27r no-STDP re-run done"
