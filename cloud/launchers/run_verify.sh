#!/bin/bash
# Containment check launcher (owner 4 Dec), built only on the project's own cloud tools (cloud/).
#   JOB_CAP_EUR=0.15 bash cloud/launchers/run_verify.sh
# Expected: boot 3 min + venv 2 min + 1% smoke 3 to 5 min + copy home 1 min = about 10 min x 0.2452 EUR/h = 0.04 EUR.
export JOB_CAP_EUR=${JOB_CAP_EUR:?set JOB_CAP_EUR}
source "$(dirname "${BASH_SOURCE[0]}")/../jobkit.sh"
A0="$CPM_REPO"
R="$CPM_REMOTE"
N="verify"
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/${N}_cloud/full"
job_fetch() { job_pull $R/results $N $A0/results/${N}_cloud/results; }
job_begin $N 12
[ -z "$(git -C "$A0" status --porcelain --untracked-files=no)" ] || { jsay "uncommitted changes: refusing"; exit 3; }
[ -e "$A0/results/${N}_cloud" ] && { jsay "results/${N}_cloud already exists: refusing"; exit 3; }
C=$(git -C "$A0" rev-parse HEAD)
EXTRAS="results/worlds results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119 $(cd "$A0" && ls -d results/publication/proof_pack_*/data | tail -n 1)"
job_up
S "touch /run/neura/keepalive"
(cd "$A0" && git -c core.autocrlf=false archive --format=tar $C) | S "rm -rf $R && mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd "$A0" && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && (setsid nohup bash a0/verify_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 30
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 30 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries"; exit 5; }
jsay "$N done: $(cat $A0/results/${N}_cloud/results/$N/STATUS 2>/dev/null)"
