#!/bin/bash
# Item 38 (audits/2026-11-11_item38_declared.md): identity + content gates with the core-drive stop rule, then 18 jobs in 2 rounds on neura-1; about 0.14 EUR if it stops at the gate, 2.3 h / 0.56 EUR fast, 4.6 h / 1.13 slow if the wave runs; cap 2.
A0=/d/PP/cell-place-memory-a0
source /d/PP/neura-cloud/jobkit.sh
R=/srv/PP/cell-place-memory
N=i38
JOB_FETCH_REMOTE="$R/results/$N"
JOB_FETCH_LOCAL="$A0/results/i38_cloud/full"
JOB_PROGRESS_GLOB="$R/results/$N/job_*.log"
JOB_UNITS=5
job_fetch() {
  job_pull $R/results $N $A0/results/i38_cloud/results
}
job_begin $N 520
[ -z "$(git -C $A0 status --porcelain --untracked-files=no)" ] || { jsay "stage-a0 has uncommitted changes: refusing"; exit 3; }
C=$(git -C $A0 rev-parse HEAD)
EXTRAS="results/worlds results/d21/98c467467a2d1c0c3b4f072568eea9358bc8f27993052fec3e41c7ad06be6138/w1_s101_B.json results/i36b_cloud/results/i36b/gate"
BASE="--kind r6a --scale 0.01 --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7 --cf g66d50 --w-ca3i-ca3 6.0"
FREE=$(powershell -NoProfile -c "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,1)" | tr -d '\r')
if awk -v f="$FREE" 'BEGIN { exit !(f >= 4.0) }'; then
  PRE_EXTRAS="$EXTRAS" NEURA_CA1LEARN=1 NEURA_CA1REC=1 NEURA_CA1L_CAP=6.7 NEURA_CA1L_CONS=1 NEURA_CA1L_DRIVE=1 bash $A0/a0/preflight_smoke.sh $C "$BASE --world 1001 --seed 127" "$BASE --world 1170 --seed 119" >> "$JOB_LOG" 2>&1 || { jsay "preflight smoke from the clean export failed: refusing (see $JOB_LOG)"; exit 7; }
  jsay "preflight smokes passed from a clean export of $C (CA1 learning with the Item 38 sub-flags and recorder on)"
else
  jsay "PC has only ${FREE} GB free (owner rule 08:31): the checks run on the server from the same clean export (the 1-day gates in a0/i38_cloud.sh)"
fi
job_up
S "touch /run/neura/keepalive"
(cd $A0 && git -c core.autocrlf=false archive --format=tar $C) | S "mkdir -p $R && tar -xf - -C $R && echo $C > $R/COMMIT"
(cd $A0 && tar -cf - $EXTRAS) | S "cd $R && tar -xf -"
S "cd $R && rm -rf results/$N && cat COMMIT && ls results/worlds" >> "$JOB_LOG" 2>&1
S "cd $R && (setsid nohup bash a0/i38_cloud.sh > results_${N}_cloud.log 2>&1 &)"
sleep 90
S "test -f $R/results/$N/DONE || pgrep -fc '[i]38_cloud.sh'" >> "$JOB_LOG" 2>&1 || { jsay "script did not start"; S "tail -20 $R/results_${N}_cloud.log" >> "$JOB_LOG"; exit 4; }
jsay "$N running (commit $C)"
job_wait "test -f $R/results/$N/DONE" 60 || exit $?
S "cat $R/results/$N/STATUS" >> "$JOB_LOG" 2>&1
job_fetch || { jsay "results copy failed after 3 tries (the down step snapshots the disk with the results)"; exit 5; }
jsay "$N done"
