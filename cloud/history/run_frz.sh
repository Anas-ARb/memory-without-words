#!/bin/bash
# Redistribution diagnostic on neura-1 (owner 2026-11-03): arms B and F, seeds 115 to 118, 8 jobs in one wave, with the
# progress-aware limit (JOB_UNITS 4 lived days; kill only on a stall or the 2 EUR cap). Waits until the q6g launcher has
# exited (the gains wave is not cut). Ships stage-a0 (LF), the PC-built worlds (D38) and results/d21; runs a0/frz_cloud.sh;
# brings results/frz home (*_run.json excluded, *_percell.npz kept), then down. Expected about 70 min (option A: 1.13 h).
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
job_wait_exit q6g "${WAIT_SINCE:-$(date +%s)}" >/dev/null   # owner 2026-11-03: wait on the exit status, not a log line
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/frz"
JOB_FETCH_LOCAL="$A0/results/frz_cloud/full"
JOB_PROGRESS_GLOB="$R/results/frz/job_*.log"
JOB_UNITS=4
job_fetch() {
  mkdir -p $A0/results/frz_cloud
  S "cd $R && tar -cf - --exclude='*_run.json' results/frz" | tar -xf - -C $A0/results/frz_cloud && jsay "freeze diagnostic home in $A0/results/frz_cloud"
}
job_begin frz 70
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/frz && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/frz_cloud.sh > results_frz_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/frz/DONE || pgrep -fc '[f]rz_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_frz_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "freeze diagnostic running (commit $C)"
job_wait "test -f $R/results/frz/DONE" 60 || exit $?
S "cat $R/results/frz/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "freeze diagnostic done"
