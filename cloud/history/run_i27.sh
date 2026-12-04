#!/bin/bash
# Item 27b (owner queue 2026-11-09 17:35; audits/2026-11-09_item27_declared.md): one cpx62 wave, 42 full runs + 66 short resumed runs,
# 11 at a time; about 270 min, about 1.10 EUR; cap 2.
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N=i27
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/i27_cloud/full"
JOB_PROGRESS_GLOB="$R/results/$N/job_*.log"
JOB_UNITS=5
job_fetch() {
  job_pull $R/results $N $A0/results/i27_cloud/results
}
job_begin $N 270
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json"
BASE="--kind r6a --scale 0.01 --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 4.5 --cf g66d50"
PRE_EXTRAS="$EXTRAS" bash $A0/a0/preflight_smoke.sh $C "$BASE --world 1001 --seed 119 --dg-gate hard:p5:g6" "$BASE --world 1170 --seed 115 --dg-gate hard:p5:g5" >> "$JOB_LOG" 2>&1 || { jsay "preflight smoke from the clean export failed: refusing (see $JOB_LOG)"; exit 7; }
jsay "preflight smokes passed from a clean export of $C"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/$N && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/i27_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/$N/DONE || pgrep -fc '[i]27_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries (the down step snapshots the disk with the results)"; exit 5; }
jsay "$N done"
