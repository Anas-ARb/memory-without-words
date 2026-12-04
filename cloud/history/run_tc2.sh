#!/bin/bash
# TC test on neura-1 (owner 2026-11-04, DEVIATIONS CX): no decay for plateau-made changes on RP + IL, two bases x g66/g1 x seeds 115 to 118 (16 jobs, 8 at a
# time); progress-aware limit (JOB_UNITS 5; 2 EUR cap). Clean-export preflight smokes first (owner rule). Ships stage-a0,
# worlds and results/d21; brings results/tc home, then down.
# Expected about 3.6 h on cpx62: four rounds of 8 (CX measured 1.62 h for two), plus boot; about 0.88 EUR; cap 2 EUR.
A0=/d/PP/cell-place-memory-a0
# TC rerun (2026-11-04 21:16 false stall at the round-3 boundary, jobkit_progress fixed): the g1 arms e f g h only, the
# same commit as the first part (700612e), cap 1.5 EUR so the run total stays under 2 EUR (first part about 0.50 EUR).
export JOB_CAP_EUR=1.5
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/tc"
JOB_FETCH_LOCAL="$A0/results/tc_cloud2/full"
JOB_PROGRESS_GLOB="$R/results/tc/job_*.log"
JOB_UNITS=5
job_fetch() {
  mkdir -p $A0/results/tc_cloud2
  S "cd $R && tar -cf - results/tc" | tar -xf - -C $A0/results/tc_cloud2 && jsay "TC g1 rerun home in $A0/results/tc_cloud2"
}
job_begin tc2 120
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=700612e17215a86440e61ce59a63284556107b32   # pinned: the first part's commit
EXTRAS="results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json"
# owner standing rule 2026-11-04: 1% smokes from a clean export of exactly what ships, before any server
PRE_EXTRAS="$EXTRAS" bash $A0/a0/preflight_smoke.sh $C \
  "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g1 --world 1001 --days 5 --rp --iltd --tc s34 --pc1" \
  "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g1 --s3norm-off --world 1001 --days 5 --rp --iltd --tc s3 --pc1" >> "$JOB_LOG" 2>&1 \
  || { jsay "preflight smoke from the clean export failed: refusing (see $JOB_LOG)"; exit 7; }
jsay "preflight smokes passed from a clean export of $C"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/tc && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (TC_ARMS='e f g h' setsid nohup bash a0/tc_cloud.sh > results_tc_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/tc/DONE || pgrep -fc '[t]c_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_tc_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "TC test running (commit $C)"
job_wait "test -f $R/results/tc/DONE" 60 || exit $?
S "cat $R/results/tc/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "TC test done"
