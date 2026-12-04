#!/bin/bash
# D5v on neura-1 (owner 2026-10-31): build checks B1 to B3, the 2-day smoke, and the 10-day arm A only if the smoke
# says GO (audits/2026-10-31_d5v_vogels_declaration.md). Expected about 100 min, so the hard limit is 200 min. Any exit
# (success, failure, crash, kill) brings results/d5v home and takes the server down (jobkit.sh).
source /d/PP/neura-cloud/jobkit.sh
CPM=/d/PP/cell-place-memory
R=/srv/PP/cell-place-memory
job_fetch() {
  mkdir -p $CPM/results/d5v_cloud
  S "cd $R && tar -cf - results/d5v" | tar -xf - -C $CPM/results/d5v_cloud && jsay "results/d5v home in $CPM/results/d5v_cloud"
}
job_begin d5v 100
job_up
S "touch /run/neura/keepalive"
C=$(git -C $CPM rev-parse HEAD)
[ -z "$(git -C $CPM status --porcelain --untracked-files=no tune vendor)" ] || { jsay "tune/ or vendor/ has uncommitted changes: refusing"; exit 3; }
(cd $CPM && git -c core.autocrlf=false archive --format=tar HEAD) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $CPM && tar -cf - results/d5_cloud2/results/d5/day0.json) | S "mkdir -p $R/results/d5 && tar -xf - -C /tmp && cp /tmp/results/d5_cloud2/results/d5/day0.json $R/results/d5/day0.json"
S "cd $R && grep -c \$'\r' tune/d5v.py; cat COMMIT; test -x build/venv-d5/bin/python && echo venv-ok" >> "$JOB_LOG" 2>&1
S "cd $R && rm -rf results/d5v && mkdir -p results/d5v && (setsid nohup bash -c 'PY=build/venv-d5/bin/python; O=results/d5v;
  \$PY tune/d5v.py checks > \$O/checks.log 2>&1 && \$PY tune/d5v.py smoke > \$O/smoke.log 2>&1;
  \$PY tune/d5v.py full > \$O/full.log 2>&1;
  touch \$O/DONE' > /dev/null 2>&1 &)"
sleep 90
S "pgrep -fc '[d]5v.py'" >> "$JOB_LOG" 2>&1 || { jsay "d5v did not start"; exit 4; }
jsay "d5v running (commit $C)"
job_wait "test -f $R/results/d5v/DONE" 60 || exit 124
job_fetch
jsay "d5v done"
