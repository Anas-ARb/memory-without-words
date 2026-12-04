#!/bin/bash
# IL test on neura-1 (owner 2026-11-04, DEVIATIONS IL): iLTD on RP, two bases x g66/g1 x seeds 115 to 118 (16 jobs, 8 at a
# time); progress-aware limit (JOB_UNITS 5; 2 EUR cap). Clean-export preflight smokes first (owner rule). Ships stage-a0,
# worlds and results/d21; brings results/il home, then down.
# Expected about 2 h: two rounds of jobs (NR jobs about 50 min measured), plus boot, guard, smokes, teardown.
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/il"
JOB_FETCH_LOCAL="$A0/results/il_cloud/full"
JOB_PROGRESS_GLOB="$R/results/il/job_*.log"
JOB_UNITS=5
job_fetch() {
  mkdir -p $A0/results/il_cloud
  S "cd $R && tar -cf - results/il" | tar -xf - -C $A0/results/il_cloud && jsay "IL test home in $A0/results/il_cloud"
}
job_begin il 150
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json"
# owner standing rule 2026-11-04: 1% smokes from a clean export of exactly what ships, before any server
PRE_EXTRAS="$EXTRAS" bash $A0/a0/preflight_smoke.sh $C \
  "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g66 --world 1001 --days 5 --rp --iltd --pc1" \
  "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g66 --s3norm-off --world 1001 --days 5 --rp --iltd --pc1" >> "$JOB_LOG" 2>&1 \
  || { jsay "preflight smoke from the clean export failed: refusing (see $JOB_LOG)"; exit 7; }
jsay "preflight smokes passed from a clean export of $C"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/il && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/il_cloud.sh > results_il_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/il/DONE || pgrep -fc '[i]l_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_il_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "IL test running (commit $C)"
job_wait "test -f $R/results/il/DONE" 60 || exit $?
S "cat $R/results/il/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "IL test done"
