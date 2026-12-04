#!/bin/bash
# Memory root-cause wave (owner 2026-11-06): one TC base-i g66 seed 115 job in 4 instrumented arms, 4 at a time. Harness only.
# arms: control, trace, trim (gc + malloc_trim after every plastic window), env (glibc allocator variables).
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/memroot"
mkdir -p "$OUT"
[ -f "$OUT/DONE" ] && { echo "finished attempt present: refusing"; exit 1; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
export NEURA_WORLD_DIR="$REPO/results/worlds"
say() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }
STATUS="started"
finish() { rc=$?; [ "$STATUS" = "started" ] && STATUS="FAILED: exit $rc"; echo "$STATUS" > "$OUT/STATUS"; say "STATUS: $STATUS"; date -u > "$OUT/DONE"; }
trap finish EXIT
VENV="$REPO/build/venv-s10c"; PY="$VENV/bin/python"
UV="$(command -v uv || true)"; [ -z "$UV" ] && [ -x /root/.local/bin/uv ] && UV=/root/.local/bin/uv
if [ ! -x "$PY" ]; then if [ -n "$UV" ]; then "$UV" venv --python 3.11 "$VENV"; else python3 -m venv "$VENV"; fi; fi
if [ -n "$UV" ]; then "$UV" pip install --python "$PY" -q -r requirements.txt; else "$PY" -m pip install -q -r requirements.txt; fi
export PY OUT
"$PY" -m a0.d36 check-gen > "$OUT/check_gen.log" 2>&1 || { STATUS="FAILED: check-gen"; exit 3; }
"$PY" -m a0.mem_root --arm trace --out "$OUT/smoke" --scale 0.01 > "$OUT/smoke.log" 2>&1 || { STATUS="FAILED: smoke"; exit 6; }
say "smoke passed; 4 arms"
run_arm() {
  arm=$1
  echo "$arm start $(date +%s)" >> "$OUT/times.txt"
  if [ "$arm" = env ]; then export MALLOC_ARENA_MAX=1 MALLOC_MMAP_THRESHOLD_=131072 MALLOC_TRIM_THRESHOLD_=131072 MALLOC_TOP_PAD_=0; fi
  "$PY" -m a0.mem_root --arm "$arm" --out "$OUT" > "$OUT/job_$arm.log" 2>&1 &
  pid=$!
  while kill -0 $pid 2>/dev/null; do echo "$(date +%s) $(awk '/VmRSS/{r=$2}/VmHWM/{h=$2}END{print r,h}' /proc/$pid/status 2>/dev/null)" >> "$OUT/rss_$arm.txt"; sleep 5; done
  wait $pid; rc=$?
  echo "$arm end $(date +%s) rc $rc" >> "$OUT/times.txt"
  [ $rc = 0 ] || echo "arm $arm exited $rc" >> "$OUT/fail.txt"
}
for arm in control trace trim env; do run_arm $arm & done
wait
if [ -f "$OUT/fail.txt" ]; then STATUS="FAILED: $(cat "$OUT/fail.txt" | tr '\n' ' ')"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: memroot finished"
