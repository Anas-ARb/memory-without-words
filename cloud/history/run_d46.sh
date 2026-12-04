#!/bin/bash
# D46 step 3 on neura-1 (owner 2026-11-02), with the progress-aware limit (standing rule 2026-11-02): JOB_PROGRESS_GLOB
# and JOB_UNITS set, so the deadline follows progress; kill only on a stall or the 1 EUR cap. Ships stage-a0 (LF), the
# PC-built worlds (D38) and results/d21; runs a0/d46_cloud.sh; brings results/d46 home (job folder only), then down.
# Expected about 90 min (4-day S10c jobs measured at about 80 min each in an 8-job wave, plus boot and smoke).
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/d46"
JOB_FETCH_LOCAL="$A0/results/d46_cloud/full"
JOB_PROGRESS_GLOB="$R/results/d46/job_*.log"
JOB_UNITS=4
job_fetch() {
  mkdir -p $A0/results/d46_cloud
  S "cd $R && tar -cf - --exclude='*_run.json' results/d46" | tar -xf - -C $A0/results/d46_cloud && jsay "D46 home in $A0/results/d46_cloud"
}
job_begin d46 90
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/d46 && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/d46_cloud.sh > results_d46_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/d46/DONE || pgrep -fc '[d]46_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_d46_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "D46 step 3 running (commit $C)"
job_wait "test -f $R/results/d46/DONE" 60 || exit $?
S "cat $R/results/d46/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "D46 step 3 done"
