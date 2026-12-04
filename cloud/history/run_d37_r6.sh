#!/bin/bash
# D37 R6 and R6a on neura-1 (owner 2026-11-02). Ships stage-a0 (LF), the PC-built worlds (D38), and results/d21 (d27r.py
# reads its folder at import); runs a0/d37_r6_cloud.sh; brings results/d37_r6 home (job folder only), then down.
# Expected about 45 min, so the hard limit is 90 min.
source /d/PP/neura-cloud/jobkit.sh
A0=/d/PP/cell-place-memory-a0
R=/srv/PP/cell-place-memory
JOB_FETCH_REMOTE="$R/results/d37_r6"
JOB_FETCH_LOCAL="$A0/results/d37_r6_cloud/full"
job_fetch() {
  mkdir -p $A0/results/d37_r6_cloud
  S "cd $R && tar -cf - results/d37_r6" | tar -xf - -C $A0/results/d37_r6_cloud && jsay "R6 home in $A0/results/d37_r6_cloud"
}
job_begin d37_r6 45
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/d37_r6 && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/d37_r6_cloud.sh > results_d37_r6_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/d37_r6/DONE || pgrep -fc '[d]37_r6_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_d37_r6_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "D37 R6 running (commit $C)"
job_wait "test -f $R/results/d37_r6/DONE" 60 || exit 124
S "cat $R/results/d37_r6/STATUS" >> "$JOB_LOG" 2>&1
job_fetch
jsay "D37 R6 done"
