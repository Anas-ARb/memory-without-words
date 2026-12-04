#!/bin/bash
# CP2 test on neura-1 (owner 2026-11-04, DEVIATIONS CP2): arms a, b, c x seeds 115 to 118 on world 1001, 5 lived days,
# 12 jobs 8 at a time; progress-aware limit (JOB_UNITS 5; 2 EUR cap). Ships stage-a0, worlds and results/d21;
# runs a0/cp2_cloud.sh; brings results/cp2 home (run files included), then down.
# Expected about 2 h: two rounds of jobs (CP jobs 51 to 55 min measured with probes), plus boot, guard, smokes, teardown.
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/cp2"
JOB_FETCH_LOCAL="$A0/results/cp2_cloud/full"
JOB_PROGRESS_GLOB="$R/results/cp2/job_*.log"
JOB_UNITS=5
job_fetch() {
  mkdir -p $A0/results/cp2_cloud
  S "cd $R && tar -cf - results/cp2" | tar -xf - -C $A0/results/cp2_cloud && jsay "CP2 test home in $A0/results/cp2_cloud"
}
job_begin cp2 130
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json"
# owner standing rule 2026-11-04: 1% smokes from a clean export of exactly what ships, before any server
PRE_EXTRAS="$EXTRAS" bash $A0/a0/preflight_smoke.sh $C \
  "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g66 --world 1001 --days 5 --cp2" \
  "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g66 --s3norm-off --world 1001 --days 5 --cp2" \
  "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g1 --world 1001 --days 5 --cp2" >> "$JOB_LOG" 2>&1 \
  || { jsay "preflight smoke from the clean export failed: refusing (see $JOB_LOG)"; exit 7; }
jsay "preflight smokes passed from a clean export of $C"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/cp2 && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/cp2_cloud.sh > results_cp2_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/cp2/DONE || pgrep -fc '[c]p2_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_cp2_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "CP2 test running (commit $C)"
job_wait "test -f $R/results/cp2/DONE" 60 || exit $?
S "cat $R/results/cp2/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "CP2 test done"
