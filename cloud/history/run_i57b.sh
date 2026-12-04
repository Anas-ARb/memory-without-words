#!/bin/bash
# Item 57 takeover (owner 18 Nov: cap raised 0.90 -> 1.20 EUR, "we don't want to break the study and lose data because of
# the cost limit"). The running launcher run_i57.sh fixed its money cap at start; it is stopped with SIGKILL (no teardown),
# and this one attaches to the same server and jobs: same log, money counted from the ORIGINAL start (T0 argument), the
# server's own deadline kept, keepalive, wait, fetch, delete (job_end, every exit path). The jobs are never touched.
#   bash run_i57b.sh <original T0 epoch>
A0=/d/PP/cell-place-memory-a0
HERE=/d/PP/neura-cloud
T0_ORIG=${1:?original T0 epoch}
export JOB_CAP_EUR=1.20
export JOB_SERVER=neura-x
export JOB_RATE=0.5216
export JOB_UP="false"
export JOB_DOWN="bash $HERE/ccx.sh down"
export NEURA_SERVER=neura-x
export JOB_ALLOW_LIVE=1
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N=i57
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/i57_cloud/full"
JOB_PROGRESS_GLOB="$R/results/$N/job_*.log"
JOB_UNITS=5
job_fetch() {
  job_pull $R/results $N $A0/results/i57_cloud/results
}
job_begin $N 95
[ -n "$(job_ip)" ] || { jsay "takeover: no $JOB_SERVER exists: nothing to attach to"; exit 2; }
JOB_T0=$T0_ORIG
JOB_DEADLINE=$(S "cat /run/neura/deadline") || { jsay "takeover: cannot read the server deadline"; exit 2; }
jsay "takeover: attached to $JOB_SERVER, money from $(date -d @$JOB_T0 +%H:%M:%S), cap $JOB_CAP_EUR EUR, server deadline $(date -d @$JOB_DEADLINE +%H:%M)"
S "touch /run/neura/keepalive"
job_ka_start
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries"; exit 5; }
jsay "$N done"
