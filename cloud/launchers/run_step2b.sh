#!/bin/bash
# Step 2B launcher (audits/2026-12-04_step2b_declared.md): one cpx62; states built on the server; scorer on the server.
# The rest rungs write no "day" lines, so the progress monitor is NOT used: fixed limit 2 x 55 min = 110 min, which is
# 110 / 60 x 0.2452 = 0.45 EUR, the declared cap.
#   bash cloud/launchers/run_step2b.sh
source "$(dirname "${BASH_SOURCE[0]}")/../jobkit.sh"
A0="$CPM_REPO"
R="$CPM_REMOTE"
N="step2b"
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/${N}_cloud/full"
# results without the 1.2 GB state files (kept on the server only for the rungs)
job_fetch() {
  S "touch /run/neura/keepalive; cd $R/results && tar -cf - --exclude='*_state_d5.pkl' --exclude='*_state_d*.pkl' $N" > "$A0/results/.pull_$N.tar" \
    && mkdir -p "$A0/results/${N}_cloud/results" && tar -xf "$A0/results/.pull_$N.tar" -C "$A0/results/${N}_cloud/results" && rm -f "$A0/results/.pull_$N.tar" && JOB_FETCHED=1
}
job_begin $N 55
[ -z "$(git -C "$A0" status --porcelain --untracked-files=no)" ] || { jsay "uncommitted changes: refusing"; exit 3; }
[ -e "$A0/results/${N}_cloud" ] && { jsay "results/${N}_cloud already exists: refusing"; exit 3; }
C=$(git -C "$A0" rev-parse HEAD)
EXTRAS="results/worlds results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119"
job_up
S "touch /run/neura/keepalive"
(cd "$A0" && git -c core.autocrlf=false archive --format=tar $C) | S "rm -rf $R && mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd "$A0" && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && nproc && free -g | head -2" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/step2b_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 60
S "test -f $R/results/$N/DONE || pgrep -fc '[s]tep2b_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed"; exit 5; }
jsay "$N done: $(cat $A0/results/${N}_cloud/results/$N/STATUS 2>/dev/null)"
