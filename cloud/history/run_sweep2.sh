#!/bin/bash
# CA3 sweep pass 2 on neura-1 (owner 2026-11-03): 3 arms in parallel (a0/sweep_cloud.sh), with the
# progress-aware limit (JOB_UNITS 4 lived days; kill only on a stall or the 2 EUR cap).
# Ships stage-a0 (LF), the PC-built worlds (D38) and results/d21; runs a0/sweep_cloud.sh;
# brings results/sweep_ca3 home (*_run.json excluded, *_percell.npz kept), then down. Expected about 25 min (arms measured about 8.5 min each on the PC, plus boot and teardown).
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/sweep_ca3"
JOB_FETCH_LOCAL="$A0/results/sweep_ca3_cloud/full"
JOB_PROGRESS_GLOB="$R/results/sweep_ca3/job_*.log"
JOB_UNITS=1
job_fetch() {
  mkdir -p $A0/results/sweep_ca3_cloud
  S "cd $R && tar -cf - results/sweep_ca3" | tar -xf - -C $A0/results/sweep_ca3_cloud && jsay "sweep pass 2 home in $A0/results/sweep_ca3_cloud"
}
job_begin sweep2 35
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/sweep_ca3 && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/sweep_cloud.sh > results_sweep_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/sweep_ca3/DONE || pgrep -fc '[s]weep_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_sweep_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "sweep pass 2 running (commit $C)"
job_wait "test -f $R/results/sweep_ca3/DONE" 60 || exit $?
S "cat $R/results/sweep_ca3/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "sweep pass 2 done"
