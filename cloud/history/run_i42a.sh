#!/bin/bash
# Item 42a (audits/2026-11-11_item42a_declared.md, amendment 12:55): moved to neura-1 because the PC fell under 4 GB free.
# 36 runs, 12 at once: about 3 rounds x 13 min + setup = about 1 h, about 0.25 EUR; deadline 120 min (0.49 EUR); cap 2.
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N=dg42
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/dg42_cloud/full"
JOB_PROGRESS_GLOB="$R/results/$N/job_*.log"
JOB_UNITS=5
job_fetch() {
  job_pull $R/results $N $A0/results/dg42_cloud/results
}
job_begin $N 120
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds $(cd $A0 && ls results/i38_cloud/results/i38/L1*/*_keep.json | tr '\n' ' ')"
jsay "PC under 4 GB free (owner rule 08:31): the smoke runs on the server from the same clean export (a0/i42a_cloud.sh)"
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/$N && cat COMMIT && ls results/worlds && ls results/i38_cloud/results/i38" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/i42a_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/$N/DONE || pgrep -fc '[i]42a_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries (the down step snapshots the disk with the results)"; exit 5; }
jsay "$N done"
