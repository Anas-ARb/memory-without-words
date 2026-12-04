#!/bin/bash
# A36 test on neura-1 (owner 2026-11-03): ON-C (D18) and A36 (D36a trigger), seeds 115 to 118, 8 jobs in one wave; the
# progress-aware limit (JOB_UNITS 4 lived days; kill only on a stall or the 2 EUR cap).
# Ships stage-a0 (LF), the PC-built worlds (D38) and results/d21; runs a0/a36_cloud.sh;
# brings results/a36 home (*_run.json excluded, *_percell.npz kept), then down. Expected about 70 min (measured BTSP-on R6a jobs 56 to 61 min, plus boot and teardown).
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/a36"
JOB_FETCH_LOCAL="$A0/results/a36_cloud/full"
JOB_PROGRESS_GLOB="$R/results/a36/job_*.log"
JOB_UNITS=4
job_fetch() {
  mkdir -p $A0/results/a36_cloud
  S "cd $R && tar -cf - --exclude='*_run.json' results/a36" | tar -xf - -C $A0/results/a36_cloud && jsay "A36 test home in $A0/results/a36_cloud"
}
job_begin a36 70
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/a36 && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/a36_cloud.sh > results_a36_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/a36/DONE || pgrep -fc '[a]36_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_a36_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "A36 test running (commit $C)"
job_wait "test -f $R/results/a36/DONE" 60 || exit $?
S "cat $R/results/a36/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "A36 test done"
