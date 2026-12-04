#!/bin/bash
# Item 27b follow-up, second attempt (i27g): i27f failed because the day-5 states were saved by commit 48f87ad9 and the HEAD code
# (a0/dgt.py with Item 29's mixed rule) has 14 more closure slots, so every resume refused ("slots with no place"). This ships the i27
# code itself (48f87ad9) plus a0/i27f_cloud.sh from HEAD; output stays in results/i27f on the server. About 100 min, about 0.41 EUR; cap 2.
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N=i27g
CODE=48f87ad9f30655153e9b90d4d673ea8398e76159
JOB_FETCH_REMOTE="$R/results/i27f"
JOB_FETCH_LOCAL="$A0/results/i27g_cloud/full"
JOB_PROGRESS_GLOB="$R/results/i27f/job_*.log"
JOB_UNITS=1
job_fetch() {
  job_pull $R/results i27f $A0/results/i27g_cloud/results
}
job_begin $N 130
# review 2026-11-10 02:15: a resume must run on the commit that saved the state; refuse before booting if they differ
SAVED=$(grep -o 'i27 running (commit [0-9a-f]*' /d/PP/neura-cloud/i27.log | tail -1 | awk '{print $NF}')
[ "$SAVED" = "$CODE" ] || { jsay "state commit check: states saved by '$SAVED', this wave ships '$CODE': refusing"; exit 3; }
jsay "state commit check passed: states saved by $SAVED, shipping $CODE"
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
H=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json"
BASE="--kind r6a --scale 0.01 --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 4.5 --cf g66d50 --world 1001"
PRE_EXTRAS="$EXTRAS" bash $A0/a0/preflight_smoke.sh $CODE "$BASE --seed 115 --dg-gate hard:p5:g6" >> "$JOB_LOG" 2>&1 || { jsay "preflight smoke from the clean export failed: refusing (see $JOB_LOG)"; exit 7; }
jsay "preflight smoke passed from a clean export of $CODE (the i27 code); script a0/i27f_cloud.sh from $H"
job_up
S "touch /run/neura/keepalive"
S "ls /srv/PP/i27_states/k6 /srv/PP/i27_states/k5 | grep -c state_d5.pkl" >> "$JOB_LOG" 2>&1
(cd $A0 && git -c core.autocrlf=false archive --format=tar $CODE) | S "mkdir -p $R && tar -xf - -C $R && echo $CODE > $R/COMMIT"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $H a0/i27f_cloud.sh) | S "cd $R && tar -xf -"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/i27f && cat COMMIT && grep -c gKo a0/dgt.py; ls a0/i27f_cloud.sh" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/i27f_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/i27f/DONE || pgrep -fc '[i]27f_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (code $CODE)"
job_wait "test -f $R/results/i27f/DONE" 60 || exit $?
S "cat $R/results/i27f/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries (the down step snapshots the disk with the results)"; exit 5; }
jsay "$N done"
