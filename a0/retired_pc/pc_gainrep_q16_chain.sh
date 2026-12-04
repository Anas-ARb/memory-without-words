#!/bin/bash
# PC chain (owner 2026-11-03): (1) per-repetition check, i4cm+-0.05 on 101 and 105, Q6 base, 2 jobs in parallel (3.27 GB
# each); then a0.gain_reps; (2) Q16 cliff sweep on seed 105, Q6 base, cuts 0, -4.9, -6, -7.5, -9.5% (report only).
# Start only after the diagnostic's results are home. AION2 (and Unreal) checked before each step and every 60 s.
# Expected: (1) about 45 to 50 min; (2) about 18 min (D46 sweep: S1 335 s + about 146 s per arm). Log: results/pcchain.log.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
LOG="$REPO/results/pcchain.log"
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
say() { echo "$(date +%H:%M:%S) $*" >> "$LOG"; }
busy() { "$PY" -c "from a0 import d13; b = d13.busy(); print(' '.join(b))" 2>/dev/null; }
stop() { say "STOP: $1"; echo "$1" > "$REPO/results/pcchain.STATUS"; exit "${2:-1}"; }
watch_pids() {   # watch_pids NAME PID...: end them and stop if AION2 or Unreal starts
  local nm=$1; shift
  while :; do
    local alive=0; for p in "$@"; do kill -0 $p 2>/dev/null && alive=1; done
    [ $alive = 0 ] && return 0
    sleep 60
    b=$(busy)
    if [ -n "$b" ]; then
      for p in "$@"; do taskkill //F //T //PID $(cat /proc/$p/winpid 2>/dev/null || echo $p) >/dev/null 2>&1 || kill $p; done
      stop "STOPPED: $b during $nm (saved repetitions kept)" 10
    fi
  done
}
OUT="$REPO/results/gainrep"
mkdir -p "$OUT"
b=$(busy); [ -n "$b" ] && stop "REFUSED before the per-rep jobs: $b running" 9
say "start per-rep jobs 101 and 105"
pids=()
for s in 101 105; do
  ( echo "$s i4cm start $(date +%s)" >> "$OUT/times.txt"
    "$PY" -m a0.d46_step4 job --seed $s --pair i4cm --step-i 0.05 --q6 --out "$OUT" > "$OUT/job_s${s}_i4cm.log" 2>&1
    echo "$s i4cm end $(date +%s) rc $?" >> "$OUT/times.txt" ) &
  pids+=($!)
done
watch_pids per-rep "${pids[@]}"
grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1 && stop "FAILED: traceback in a per-rep job" 5
grep -q "rc [1-9]" "$OUT/times.txt" && stop "FAILED: a per-rep job exited non-zero" 4
"$PY" -m a0.gain_reps --dir "$OUT" > "$OUT/gain_reps.log" 2>&1 || stop "FAILED: gain_reps" 4
say "per-rep done; analysis in results/gain_reps.json"
b=$(busy); [ -n "$b" ] && stop "REFUSED before Q16: $b running" 9
say "start Q16 sweep, seed 105, Q6 base"
"$PY" -m a0.d46_margin --seed 105 --q6 --cuts 0,0.0487706,0.06,0.075,0.0951626 --out "$REPO/results/q16" > "$REPO/results/q16.log" 2>&1 &
watch_pids q16 $!
grep -q Traceback "$REPO/results/q16.log" && stop "FAILED: traceback in Q16" 5
say "Q16 done: results/q16/sweep.json"
echo "DONE" > "$REPO/results/pcchain.STATUS"
