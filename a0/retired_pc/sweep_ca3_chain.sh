#!/bin/bash
# CA3 sparse/strong sweep, first pass (owner 2026-11-03, report only, PC, 0 EUR): 6 arms, 2 at a time (RAM: about 3.3 GB
# each, 8 GB free). AION2 (and Unreal) checked before each pair and every 60 s. Log results/sweep_ca3/chain.log.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
OUT="$REPO/results/sweep_ca3"
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
say() { echo "$(date +%H:%M:%S) $*" >> "$OUT/chain.log"; }
busy() { "$PY" -c "from a0 import d13; b = d13.busy(); print(' '.join(b))" 2>/dev/null; }
run_pair() {
  b=$(busy); [ -n "$b" ] && { say "REFUSED: $b running"; echo "REFUSED: $b" > "$OUT/STATUS"; exit 9; }
  pids=()
  for spec in "$@"; do
    tag=${spec%%|*}; args=${spec#*|}
    say "start $tag $args"
    "$PY" -I a0/sweep_ca3.py --tag $tag $args > "$OUT/$tag.log" 2>&1 &
    pids+=($!)
  done
  while :; do
    alive=0; for p in "${pids[@]}"; do kill -0 $p 2>/dev/null && alive=1; done
    [ $alive = 0 ] && break
    sleep 60
    b=$(busy)
    if [ -n "$b" ]; then
      for p in "${pids[@]}"; do taskkill //F //T //PID $(cat /proc/$p/winpid 2>/dev/null || echo $p) >/dev/null 2>&1 || kill $p; done
      say "STOP: $b"; echo "STOPPED: $b" > "$OUT/STATUS"; exit 10
    fi
  done
  for spec in "$@"; do tag=${spec%%|*}; grep -q Traceback "$OUT/$tag.log" && { say "TRACEBACK $tag"; echo "FAILED: $tag" > "$OUT/STATUS"; exit 5; }; say "done $tag"; done
}
run_pair "control|" "h1|--h 1.0,1.5 --off -0.23"
run_pair "h2|--h 2.0,3.0 --off -0.85" "p1a|--p1 0.05,8"
run_pair "p1b|--p1 0.1,16" "p1c|--p1 0.2,16"
echo "DONE pass 1" > "$OUT/STATUS"
say "pass 1 done"
