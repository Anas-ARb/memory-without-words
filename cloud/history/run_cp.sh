#!/bin/bash
# CP test on neura-1 (owner 2026-11-03, DEVIATIONS CP): g66 and g1 on world 1001, 5 lived days, completion probe,
# seeds 115 to 118, one wave of 8; progress-aware limit (JOB_UNITS 5; 2 EUR cap). Ships stage-a0, worlds (w1001 incl.) and
# results/d21; runs a0/cp_cloud.sh; brings results/cp home (run files included), then down.
# Expected about 70 min: CF R6a 30 to 31 min per 4 days measured -> about 39 min for 5, plus probes (estimate +15 to 25 min), boot, guard, smokes, teardown.
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/cp"
JOB_FETCH_LOCAL="$A0/results/cp_cloud/full"
JOB_PROGRESS_GLOB="$R/results/cp/job_*.log"
JOB_UNITS=5
job_fetch() {
  mkdir -p $A0/results/cp_cloud
  S "cd $R && tar -cf - results/cp" | tar -xf - -C $A0/results/cp_cloud && jsay "CP test home in $A0/results/cp_cloud"
}
job_begin cp 80
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/cp && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/cp_cloud.sh > results_cp_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/cp/DONE || pgrep -fc '[c]p_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_cp_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "CP test running (commit $C)"
job_wait "test -f $R/results/cp/DONE" 60 || exit $?
S "cat $R/results/cp/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "CP test done"
