#!/bin/bash
# Item 71 Stage 2 takeover (projection about 14:20 to 14:35 vs money cap 14:16 at 0.78 EUR; declared stop-report 0.90 minus 0.02 spent = 0.88;
# owner rule: never lose data to the cost limit). ONLY if the reviewer approves (OWNER_QUEUE question 23 Nov 12:05).
# server and jobs: same log, money from the ORIGINAL start (T0 argument), cap 0.88 EUR, keepalive, wait, fetch, delete. Jobs untouched.
#   bash run_i71s2_t.sh <original T0 epoch>
A0=/d/PP/cell-place-memory-a0
T0_ORIG=${1:?original T0 epoch}
export JOB_CAP_EUR=0.88
export JOB_ALLOW_LIVE=1
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N=i71s2
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/${N}_cloud/full"
JOB_PROGRESS_GLOB="$R/results/$N/job_*.log"
JOB_UNITS=6
job_fetch() {
  job_pull $R/results $N $A0/results/${N}_cloud/results
}
job_begin $N 160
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
