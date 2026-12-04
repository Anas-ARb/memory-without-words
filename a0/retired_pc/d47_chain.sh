#!/bin/bash
# D47 chain (DEVIATIONS.md D47 item 5 and its addendum, owner 2026-11-02): runs from stage-a0 with d47 merged; C1 to C6 on the PC; only if they pass: launches step 3
# + O2 on neura-1 (neura-cloud/run_d47.sh, progress-aware jobkit), runs step 2 and then step 5 on the PC, waits for the
# cloud results and runs evaluate3. Any fail stops the chain. AION2 (and Unreal) checked before every PC job and every
# 60 s during it, as the D46 step 4 chain. Log and STATUS in results/d47/.
set -uo pipefail
A0=/d/PP/cell-place-memory-a0
cd "$A0"
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
OUT="$A0/results/d47"
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
say() { echo "$(date +%H:%M:%S) $*" >> "$OUT/chain.log"; }
stop() { say "STOP: $1"; echo "$1" > "$OUT/STATUS"; exit "${2:-1}"; }
busy() { "$PY" -c "from a0 import d13; b = d13.busy(); print(' '.join(b))" 2>/dev/null; }
guarded() {   # guarded NAME LOG CMD...: refuse if busy before, end it and stop if busy during, stop on fail or traceback
  local nm=$1 log=$2; shift 2
  b=$(busy); [ -n "$b" ] && stop "REFUSED before $nm: $b running" 9
  say "start $nm"
  "$@" > "$log" 2>&1 &
  local pid=$!
  while kill -0 $pid 2>/dev/null; do
    sleep 60
    b=$(busy)
    if [ -n "$b" ]; then
      taskkill //F //T //PID $(cat /proc/$pid/winpid 2>/dev/null || echo $pid) >/dev/null 2>&1 || kill $pid
      stop "STOPPED: $b during $nm" 10
    fi
  done
  wait $pid; local rc=$?
  grep -q Traceback "$log" && stop "FAILED: traceback in $nm" 5
  [ $rc = 0 ] || stop "FAILED: $nm rc $rc" 4
  say "done $nm"
}
# owner 2026-11-02 (option 3, after the D46 step 4 FAIL): no wait for step 4 and no step 5 (STEP5=0, the default)
STEP5=${STEP5:-0}
[ "$(git -C "$A0" rev-parse --abbrev-ref HEAD)" = "stage-a0" ] || stop "main tree is not on stage-a0" 12
git -C "$A0" merge-base --is-ancestor d47 HEAD || stop "stage-a0 does not contain d47" 12
say "stage-a0 at $(git -C "$A0" rev-parse --short HEAD); step 5 $STEP5"
guarded checks "$OUT/checks.log" "$PY" -m a0.d47 checks
say "C1 to C6 PASS; launching step 3 + O2 on neura-1"
( bash /d/PP/neura-cloud/run_d47.sh > "$OUT/cloud_launcher.log" 2>&1; echo "launcher exit $?" >> "$OUT/cloud_launcher.log" ) &
cpid=$!
guarded step2 "$OUT/step2.log" "$PY" -m a0.d47 step2
[ "$STEP5" = 1 ] && guarded step5 "$OUT/step5.log" "$PY" -m a0.d47 step5
say "PC steps done; waiting for neura-1"
wait $cpid
say "$(tail -1 "$OUT/cloud_launcher.log")"
CR="$A0/results/d47_cloud/results/d47"
[ -f "$CR/STATUS" ] || stop "FAILED: no cloud STATUS fetched" 13
cs=$(cat "$CR/STATUS"); say "cloud STATUS: $cs"
case "$cs" in DONE*) ;; *) stop "FAILED: cloud $cs" 13 ;; esac
cp "$CR"/s10c_s1??.json "$CR"/world_s1??.json "$CR"/r6a_q10_q5_q6_s1??.json "$OUT"/
"$PY" -m a0.d47 evaluate3 > "$OUT/evaluate3.log" 2>&1; rc=$?
grep -q Traceback "$OUT/evaluate3.log" && stop "FAILED: traceback in evaluate3" 5
[ $rc = 0 ] || stop "FAILED: evaluate3 gated parts (rc $rc)" 4
say "evaluate3 gated PASS"
echo "DONE" > "$OUT/STATUS"
