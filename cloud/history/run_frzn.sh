#!/bin/bash
# Arm N on neura-1 (owner 2026-11-03): BTSP on, sum normalisation off from day 2, seeds 115 to 118, 4 jobs in one wave; the
# progress-aware limit (JOB_UNITS 4 lived days; kill only on a stall or the 2 EUR cap).
# Ships stage-a0 (LF), the PC-built worlds (D38) and results/d21; runs a0/frzn_cloud.sh;
# brings results/frzn home (*_run.json excluded, *_percell.npz kept), then down. Expected about 30 min (measured: freeze wave 0.48 h server, jobs about 24 min).
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
# owner 2026-11-03: N does not wait for the PC chain; it starts once the self-delete test is done and no server exists
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/frzn"
JOB_FETCH_LOCAL="$A0/results/frzn_cloud/full"
JOB_PROGRESS_GLOB="$R/results/frzn/job_*.log"
JOB_UNITS=4
job_fetch() {
  mkdir -p $A0/results/frzn_cloud
  S "cd $R && tar -cf - --exclude='*_run.json' results/frzn" | tar -xf - -C $A0/results/frzn_cloud && jsay "arm N home in $A0/results/frzn_cloud"
}
job_begin frzn 40
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/frzn && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/frzn_cloud.sh > results_frzn_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/frzn/DONE || pgrep -fc '[f]rzn_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_frzn_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "arm N running (commit $C)"
job_wait "test -f $R/results/frzn/DONE" 60 || exit $?
S "cat $R/results/frzn/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "arm N done"
