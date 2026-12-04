#!/bin/bash
# Memory root-cause wave (owner 2026-11-06), 4 arms of one job; expected about 1.3 h, about 0.32 EUR; cap 2 EUR.
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/memroot"
JOB_FETCH_LOCAL="$A0/results/memroot_cloud/full"
JOB_PROGRESS_GLOB="$R/results/memroot/job_*.log"
JOB_UNITS=5
job_fetch() {
  mkdir -p $A0/results/memroot_cloud
  S "cd $R && tar -cf - results/memroot" | tar -xf - -C $A0/results/memroot_cloud && jsay "memroot home in $A0/results/memroot_cloud"
}
job_begin memroot 100
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json"
# owner standing rule 2026-11-04: 1% smokes from a clean export of exactly what ships, before any server
PRE_EXTRAS="$EXTRAS" bash $A0/a0/preflight_smoke.sh $C \
  "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g66 --world 1001 --days 5 --rp --iltd --tc s3 --pc1" >> "$JOB_LOG" 2>&1 \
  || { jsay "preflight smoke from the clean export failed: refusing (see $JOB_LOG)"; exit 7; }
jsay "preflight smokes passed from a clean export of $C"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/memroot && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/memroot_cloud.sh > results_memroot_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/memroot/DONE || pgrep -fc '[m]emroot_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_memroot_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "memroot running (commit $C)"
job_wait "test -f $R/results/memroot/DONE" 60 || exit $?
S "cat $R/results/memroot/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "memroot done"
