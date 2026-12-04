#!/bin/bash
# CX test on neura-1 (owner 2026-11-04, DEVIATIONS CX): no decay for plateau-made changes on RP + IL, two bases x g66/g1 x seeds 115 to 118 (16 jobs, 8 at a
# time); progress-aware limit (JOB_UNITS 5; 2 EUR cap). Clean-export preflight smokes first (owner rule). Ships stage-a0,
# worlds and results/d21; brings results/cx home, then down.
# Expected about 2 h: two rounds of jobs (IL measured 1.68 h, 0.41 EUR), plus boot, guard, smokes, teardown.
A0=/d/PP/cell-place-memory-a0
export NEURA_SERVER=neura-2 JOB_SERVER=neura-2   # owner 2026-11-04: a second server takes the g1 arms (c d)
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/cx"
JOB_FETCH_LOCAL="$A0/results/cx_cloud2/full"
JOB_PROGRESS_GLOB="$R/results/cx/job_*.log"
JOB_UNITS=5
job_fetch() {
  mkdir -p $A0/results/cx_cloud2
  S "cd $R && tar -cf - results/cx" | tar -xf - -C $A0/results/cx_cloud2 && jsay "CX g1 half home in $A0/results/cx_cloud2"
}
job_begin cx2 75
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json"
# owner standing rule 2026-11-04: 1% smokes from a clean export of exactly what ships, before any server
PRE_EXTRAS="$EXTRAS" bash $A0/a0/preflight_smoke.sh $C \
  "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g1 --world 1001 --days 5 --rp --iltd --cx --pc1" \
  "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g1 --s3norm-off --world 1001 --days 5 --rp --iltd --cx --pc1" >> "$JOB_LOG" 2>&1 \
  || { jsay "preflight smoke from the clean export failed: refusing (see $JOB_LOG)"; exit 7; }
jsay "preflight smokes passed from a clean export of $C"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/cx && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (CX_ARMS='c d' setsid nohup bash a0/cx_cloud.sh > results_cx_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/cx/DONE || pgrep -fc '[c]x_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_cx_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "CX test running (commit $C)"
job_wait "test -f $R/results/cx/DONE" 60 || exit $?
S "cat $R/results/cx/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "CX test done"
