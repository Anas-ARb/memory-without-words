#!/bin/bash
# D35 (h') diagnostic on neura-1 (owner 2026-11-01, report-only). Sends stage-a0 (LF) plus results/pkg/checks/hp.json
# (the diagnostic reads the (h') input rate from it), runs a0/d35_hpdiag_cloud.sh, brings the result home, then down.
# Expected about 15 min, so the hard limit is 30 min.
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
R=/srv/PP/cell-place-memory
job_fetch() {
  mkdir -p $A0/results/d35_hpdiag_cloud
  S "cd $R && tar -cf - results/pkg/diag results/d35_hpdiag" | tar -xf - -C $A0/results/d35_hpdiag_cloud && \
    jsay "diagnostic home in $A0/results/d35_hpdiag_cloud"
}
job_begin d35_hpdiag 15
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/pkg/checks/hp.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/d35_hpdiag results/pkg/diag && cat COMMIT && ls results/pkg/checks/hp.json" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/d35_hpdiag_cloud.sh > results_d35_hpdiag_cloud.log 2>&1 &)"
sleep 60
S "test -f $R/results/d35_hpdiag/DONE || pgrep -fc '[d]35_hpdiag_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "d35_hpdiag_cloud.sh did not start"; S "tail -20 $R/results_d35_hpdiag_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "D35 (h') diagnostic running (commit $C)"
job_wait "test -f $R/results/d35_hpdiag/DONE" 30 || exit 124
S "cat $R/results/d35_hpdiag/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "D35 (h') diagnostic done"
