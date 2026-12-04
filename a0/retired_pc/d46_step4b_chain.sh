#!/bin/bash
# D46 step 4 re-declared (owner 2026-11-02, DEVIATIONS "D46 step 4 re-declared"): the i4cm+- step is +-0.05 (a 4.9% cut,
# inside the measured edge of -7.5 to -9.5%); s+- keeps its declared +-0.1. Output results/d46/step4b/. Seed 101's s+- is
# D46 step 4's complete file (same pkg version, copied before the chain), so 5 jobs run, one at a time, nothing else on
# the PC. AION2 (and Unreal) checked before every job and every 60 s during it (a0/d13.py busy()), as the D46 step 4 chain.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
OUT="$REPO/results/d46/step4b"
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
busy() { "$PY" -c "from a0 import d13; b = d13.busy(); print(' '.join(b))" 2>/dev/null; }
say() { echo "$(date +%H:%M:%S) $*" >> "$OUT/chain.log"; }
[ -f "$OUT/f2_s101_s.json" ] || { say "seed 101 s+- file missing"; echo "FAILED: no 101 s file" > "$OUT/STATUS"; exit 3; }
for js in "101 i4cm" "102 s" "102 i4cm" "103 s" "103 i4cm"; do
  set -- $js
  b=$(busy); [ -n "$b" ] && { say "REFUSED before job $1 $2: $b running"; echo "REFUSED: $b" > "$OUT/STATUS"; exit 9; }
  say "start $1 $2"
  "$PY" -m a0.d46_step4 job --seed $1 --pair $2 --step-i 0.05 --out "$OUT" >> "$OUT/job_s$1_$2.log" 2>&1 &
  pid=$!
  while kill -0 $pid 2>/dev/null; do
    sleep 60
    b=$(busy)
    if [ -n "$b" ]; then
      say "STOP: $b detected during job $1 $2; ending the job (saved repetitions kept)"
      taskkill //F //T //PID $(cat /proc/$pid/winpid 2>/dev/null || echo $pid) >/dev/null 2>&1 || kill $pid
      echo "STOPPED: $b during $1 $2" > "$OUT/STATUS"; exit 10
    fi
  done
  wait $pid; rc=$?
  grep -q Traceback "$OUT/job_s$1_$2.log" && { say "TRACEBACK in $1 $2"; echo "FAILED: traceback $1 $2" > "$OUT/STATUS"; exit 5; }
  [ $rc = 0 ] || { say "job $1 $2 exited $rc"; echo "FAILED: $1 $2 rc $rc" > "$OUT/STATUS"; exit 4; }
  say "done $1 $2"
done
"$PY" -m a0.d46_step4 analyse --step-i 0.05 --out "$OUT" > "$OUT/analysis.log" 2>&1
rc=$?; say "analysis exit $rc"
grep -q Traceback "$OUT/analysis.log" && { echo "FAILED: traceback in analysis" > "$OUT/STATUS"; exit 5; }
echo "DONE" > "$OUT/STATUS"
