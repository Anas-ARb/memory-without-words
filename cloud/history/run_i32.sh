#!/bin/bash
# Item 32 (audits/2026-11-10_item32_declared.md): line 8 on L1 with doses P/A and control C on 9 seeds; about 208 min / 0.85 EUR slow, 117 min / 0.48 fast; cap 2.
# The pull excludes state files (they stay on the server and the snapshot until a clean finish removes them).
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N=i32
JOB_FETCH_REMOTE=""
JOB_FETCH_LOCAL=""
JOB_PROGRESS_GLOB="$R/results/$N/job_*.log"
JOB_UNITS=5
job_fetch() {
  local t="$A0/results/i32_cloud/.pull_i32.tar"
  mkdir -p "$A0/results/i32_cloud/results"
  for try in 1 2 3; do
    S "touch /run/neura/keepalive" >/dev/null 2>&1
    if S "tar -C $R/results --exclude='*_state_d*.pkl' -cf - $N" > "$t" && tar -tf "$t" >/dev/null 2>&1 && tar -xf "$t" -C "$A0/results/i32_cloud/results"; then
      rm -f "$t"; JOB_FETCHED=1; jsay "pulled $N home without states (try $try)"; return 0
    fi
    jsay "pull of $N failed (try $try)"; sleep 30
  done
  rm -f "$t"; return 1
}
job_begin $N 400
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json"
BASE="--kind r6a --scale 0.01 --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --world 1001 --cf g66d50"
FREE=$(powershell -NoProfile -c "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,1)" | tr -d '\r')
if awk -v f="$FREE" 'BEGIN { exit !(f >= 4.0) }'; then
  PRE_EXTRAS="$EXTRAS" bash $A0/a0/preflight_smoke.sh $C "$BASE --seed 115" "$BASE --seed 116" >> "$JOB_LOG" 2>&1 || { jsay "preflight smoke from the clean export failed: refusing (see $JOB_LOG)"; exit 7; }
  jsay "preflight smokes passed from a clean export of $C"
else
  jsay "PC has only ${FREE} GB free (owner rule 08:31: do not load the PC): the 1% smokes run on the server from the same clean export, before the wave (a0/i32_cloud.sh)"
fi
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/$N && cat COMMIT" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/i32_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/$N/DONE || pgrep -fc '[i]32_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries (the down step snapshots the disk with the results)"; exit 5; }
jsay "$N done"
