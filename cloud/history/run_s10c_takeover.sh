#!/bin/bash
# Takeover guard for the running S10c re-tune (owner 2026-11-01: "keep going, don't stop ... as long as it's not over
# the $10"). The original run_s10c_retune.sh holds its 280-min deadline in memory; this script takes over the same
# duties with a later limit: a new deadline on the server, the DONE wait, results home, then down (jobkit trap on any
# exit, error or interrupt). It does not start or touch the server-side job.
source /d/PP/neura-cloud/jobkit.sh
CPM=/d/PP/cell-place-memory
R=/srv/PP/cell-place-memory
job_fetch() {
  mkdir -p $CPM/results/s10c_retune_cloud
  S "cd $R && tar -cf - results/s10c_retune results_s10c_cloud.log" | tar -xf - -C $CPM/results/s10c_retune_cloud && \
    jsay "results/s10c_retune home in $CPM/results/s10c_retune_cloud"
}
job_begin s10c_retune_takeover 160
[ -n "$(job_ip)" ] || { jsay "no server: nothing to take over"; exit 2; }
S "echo $JOB_DEADLINE > /run/neura/deadline && touch /run/neura/keepalive && cat /run/neura/deadline" >> "$JOB_LOG" 2>&1 \
  && jsay "new server deadline written ($(date -d @$JOB_DEADLINE +%H:%M))"
jsay "took over from run_s10c_retune.sh"
job_wait "test -f $R/results/s10c_retune/DONE" 60 || exit 124
S "cat $R/results/s10c_retune/STATUS; tail -5 $R/results_s10c_cloud.log" >> "$JOB_LOG" 2>&1
job_fetch
jsay "S10c re-tune done"
