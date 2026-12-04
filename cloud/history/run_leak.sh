#!/bin/bash
# LEAK (owner queue 2026-11-08 Item 10): gate leak eps 0, 0.1, 0.25, 0.5 x seeds 115 to 118; about 1.0 h, about 0.25 EUR; cap 2 EUR.
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/leak"
JOB_FETCH_LOCAL="$A0/results/leak_cloud/full"
JOB_PROGRESS_GLOB="$R/results/leak/job_*.log"
JOB_UNITS=5
job_fetch() {
  mkdir -p $A0/results/leak_cloud
  S "cd $R && tar -cf - results/leak" | tar -xf - -C $A0/results/leak_cloud && jsay "LEAK home in $A0/results/leak_cloud"
}
job_begin leak 100
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json"
# owner standing rule 2026-11-04: 1% smokes from a clean export of exactly what ships, before any server
PRE_EXTRAS="$EXTRAS" bash $A0/a0/preflight_smoke.sh $C \
  "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g66d50 --gate-leak 0 --cap 12 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --memory-gate" \
  "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g66d50 --gate-leak 0.25 --cap 12 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --memory-gate" >> "$JOB_LOG" 2>&1 \
  || { jsay "preflight smoke from the clean export failed: refusing (see $JOB_LOG)"; exit 7; }
jsay "preflight smokes passed from a clean export of $C"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/leak && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/leak_cloud.sh > results_leak_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/leak/DONE || pgrep -fc '[l]eak_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_leak_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "LEAK running (commit $C)"
job_wait "test -f $R/results/leak/DONE" 60 || exit $?
S "cat $R/results/leak/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "LEAK done"
