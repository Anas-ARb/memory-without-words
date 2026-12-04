#!/bin/bash
# Item 74 Step 0a (audits/2026-12-04_item74a_declared.md): read-only scorer on one cpx62; ships day-5 (i68a) and day-10 (i71s2) files.
#   JOB_CAP_EUR=0.15 bash run_i74a.sh
A0=/d/PP/cell-place-memory-a0
export JOB_CAP_EUR=${JOB_CAP_EUR:?set JOB_CAP_EUR}
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N="i74a"
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/${N}_cloud/full"
job_fetch() {
  job_pull $R/results $N $A0/results/${N}_cloud/results
}
job_begin $N 15
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
[ -e "$A0/results/${N}_cloud" ] && { jsay "results/${N}_cloud already exists (an earlier run?): refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
# only the files the scorer reads (no _run.json, no smoke folders)
EXTRAS=$(cd $A0 && ls results/i68a_cloud/results/i68a/rm_{1170_117,1170_119,1001_128}/*_keep*.{npz,json} \
  results/i71s2_cloud/results/i71s2/{c,t}_{1170_117,1170_119,1001_128}/*_keep*.{npz,json} 2>/dev/null)
[ "$(echo "$EXTRAS" | wc -l)" = 36 ] || { jsay "expected 36 data files, found $(echo "$EXTRAS" | wc -l): refusing"; exit 3; }
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/$N && cat COMMIT && find results -name '*_keep.npz' | wc -l && nproc" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/i74a_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 30
S "test -f $R/results/$N/DONE || pgrep -fc '[i]74a_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 30 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries"; exit 5; }
jsay "$N done"
