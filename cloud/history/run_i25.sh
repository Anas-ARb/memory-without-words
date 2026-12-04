#!/bin/bash
# Item 25 (owner queue 2026-11-09; audits/2026-11-09_item25_declared.md): online group-argmax gate, two halves of 8 jobs on two cpx62 servers
# (half 1 on neura-1, half 2 on neura-2; owner rule 2026-11-04: over 8 jobs, split across two servers). About 80 min, about 0.33 EUR per half.
#   bash run_i25.sh 1    or    bash run_i25.sh 2
HALF=${1:?half 1 or 2}
A0=/d/PP/cell-place-memory-a0
if [ "$HALF" = 2 ] && [ -z "${I25_SERVER:-}" ]; then export NEURA_SERVER=neura-2 JOB_SERVER=neura-2; fi
# 2026-11-09 13:05: Hetzner refused neura-2 ("shared core limit exceeded"); run_i25_chain.sh runs half 2 on neura-1 after half 1
if [ -n "${I25_SERVER:-}" ]; then export NEURA_SERVER=$I25_SERVER JOB_SERVER=$I25_SERVER; fi
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N=i25_$HALF
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/i25_cloud/full_$HALF"
JOB_PROGRESS_GLOB="$R/results/$N/job_*.log"
JOB_UNITS=5
job_fetch() {
  job_pull $R/results $N $A0/results/i25_cloud/results
}
job_begin $N 80
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json"
BASE="--kind r6a --scale 0.01 --trigger d36a --cap 12 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 4.5"
if [ "$HALF" = 1 ]; then SMOKE="$BASE --seed 119 --cf g66d50 --dg-gate hard:p5:g5"; else SMOKE="$BASE --seed 120 --cf g1 --ref-arm g66d50 --dg-gate hard:p5:g5"; fi
PRE_EXTRAS="$EXTRAS" bash $A0/a0/preflight_smoke.sh $C "$SMOKE" >> "$JOB_LOG" 2>&1 || { jsay "preflight smoke from the clean export failed: refusing (see $JOB_LOG)"; exit 7; }
jsay "preflight smoke passed from a clean export of $C"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/$N && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/i25_cloud.sh $HALF > results_${N}_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/$N/DONE || pgrep -fc '[i]25_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries (the down step snapshots the disk with the results)"; exit 5; }
jsay "$N done"
