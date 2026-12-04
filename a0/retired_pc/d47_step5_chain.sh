#!/bin/bash
# D47 step 5 (P10) on the PC after the re-declared D46 step 4 (owner 2026-11-02): i4cm+-0.05 on held-out seed 103 on the
# Q6 base, K_pop against step 4b's on 103. 1% smoke first, then the job; AION2 (and Unreal) checked before and every 60 s.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
OUT="$REPO/results/d47/step5"
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
busy() { "$PY" -c "from a0 import d13; b = d13.busy(); print(' '.join(b))" 2>/dev/null; }
say() { echo "$(date +%H:%M:%S) $*" >> "$OUT/chain.log"; }
for sc in 0.01 1.0; do
  b=$(busy); [ -n "$b" ] && { say "REFUSED before scale $sc: $b running"; echo "REFUSED: $b" > "$OUT/STATUS"; exit 9; }
  say "start step5 scale $sc"
  "$PY" -m a0.d47 step5 --scale $sc >> "$OUT/job_$sc.log" 2>&1 &
  pid=$!
  while kill -0 $pid 2>/dev/null; do
    sleep 60
    b=$(busy)
    if [ -n "$b" ]; then
      say "STOP: $b detected during scale $sc (saved repetitions kept)"
      taskkill //F //T //PID $(cat /proc/$pid/winpid 2>/dev/null || echo $pid) >/dev/null 2>&1 || kill $pid
      echo "STOPPED: $b during $sc" > "$OUT/STATUS"; exit 10
    fi
  done
  wait $pid; rc=$?
  grep -q Traceback "$OUT/job_$sc.log" && { say "TRACEBACK at scale $sc"; echo "FAILED: traceback $sc" > "$OUT/STATUS"; exit 5; }
  [ "$sc" = 0.01 ] && [ $rc != 0 ] && { echo "FAILED: smoke rc $rc" > "$OUT/STATUS"; exit 4; }
  say "done scale $sc rc $rc"
done
echo "DONE rc $rc" > "$OUT/STATUS"
