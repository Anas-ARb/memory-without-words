#!/bin/bash
# Per-repetition check (owner 2026-11-03: i4cm+- on 101 and 105, Q6 base), on neura-1 with the progress-aware limit (standing rule
# 2026-11-02): JOB_PROGRESS_GLOB and JOB_UNITS (17 units per step-4 job: S1 + 16 repetitions); kill only on a stall or
# the 2 EUR cap. Ships stage-a0 (LF), the PC-built worlds (D38) and results/d21; runs a0/gainrep_cloud.sh; brings results/gainrep
# home, then down. Expected about 65 min (measured: a step-4 job 52 to 59 min on the server; plus boot and teardown).
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/gainrep"
JOB_FETCH_LOCAL="$A0/results/gainrep_cloud/full"
JOB_PROGRESS_GLOB="$R/results/gainrep/job_*.log"
JOB_UNITS=17
job_fetch() {
  mkdir -p $A0/results/gainrep_cloud
  S "cd $R && tar -cf - results/gainrep" | tar -xf - -C $A0/results/gainrep_cloud && jsay "per-rep check home in $A0/results/gainrep_cloud"
}
job_begin gainrep 65
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/gainrep && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/gainrep_cloud.sh > results_gainrep_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/gainrep/DONE || pgrep -fc '[g]ainrep_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_gainrep_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "per-rep check running (commit $C)"
job_wait "test -f $R/results/gainrep/DONE" 60 || exit $?
S "cat $R/results/gainrep/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "per-rep check done"
