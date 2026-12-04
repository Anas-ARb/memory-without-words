#!/bin/bash
# Items 22b s117 + 21c on neura-1 (owner 2026-11-09 08:31, PC low on memory): 2 jobs in parallel; about 75 min, about 0.31 EUR; cap 2 EUR.
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/i22s"
JOB_FETCH_LOCAL="$A0/results/i22s_cloud/full"
JOB_PROGRESS_GLOB="$R/results/i22s/job_*.log"
JOB_UNITS=5
job_fetch() {
  job_pull $R/results i22s $A0/results/i22s_cloud/results
}
job_begin i22s 75
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json"
PRE_EXTRAS="$EXTRAS" bash $A0/a0/preflight_smoke.sh $C "--kind r6a --seed 117 --scale 0.01 --trigger d36a --cf g66d50 --cap 12 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 4.5 --memory-gate" "--kind r6a --seed 115 --scale 0.01 --trigger d36a --cf g66d50 --cap 12 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 4.5 --dg-gate hard:p5" >> "$JOB_LOG" 2>&1 || { jsay "preflight smoke from the clean export failed: refusing (see $JOB_LOG)"; exit 7; }
jsay "preflight smokes passed from a clean export of $C"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/i22s && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/i22s_cloud.sh > results_i22s_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/i22s/DONE || pgrep -fc '[i]22s_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_i22s_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "i22s running (commit $C)"
job_wait "test -f $R/results/i22s/DONE" 60 || exit $?
S "cat $R/results/i22s/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries (the down step snapshots the disk with the results)"; exit 5; }
jsay "i22s done"
