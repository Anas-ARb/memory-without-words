#!/bin/bash
# MG: member gate diagnostic on neura-1 (owner 2026-11-07, DEVIATIONS MG); about 0.75 h, about 0.18 EUR; cap 2 EUR.
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/mg"
JOB_FETCH_LOCAL="$A0/results/mg_cloud/full"
JOB_PROGRESS_GLOB="$R/results/mg/job_*.log"
JOB_UNITS=5
job_fetch() {
  mkdir -p $A0/results/mg_cloud
  S "cd $R && tar -cf - results/mg" | tar -xf - -C $A0/results/mg_cloud && jsay "MG home in $A0/results/mg_cloud"
}
job_begin mg 60
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json"
# owner standing rule 2026-11-04: 1% smokes from a clean export of exactly what ships, before any server
PRE_EXTRAS="$EXTRAS" bash $A0/a0/preflight_smoke.sh $C \
  "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g66 --noise zig --cap 16 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --member-gate" \
  "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g1 --noise zig --cap 8 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --member-gate" >> "$JOB_LOG" 2>&1 \
  || { jsay "preflight smoke from the clean export failed: refusing (see $JOB_LOG)"; exit 7; }
jsay "preflight smokes passed from a clean export of $C"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/mg && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/mg_cloud.sh > results_mg_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/mg/DONE || pgrep -fc '[m]g_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_mg_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "MG running (commit $C)"
job_wait "test -f $R/results/mg/DONE" 60 || exit $?
S "cat $R/results/mg/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "MG done"
