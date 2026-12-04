#!/bin/bash
# CA3 sweep pass 2 on neura-1 (owner 2026-11-03: the PC ran out of memory, run it on the server): P1a + H2, and P1b and
# P1c with mean-holding offsets; A36 base, S10c, seed 115, D39 T1-S protocol (a0/sweep_ca3.py). Report only.
# check-gen, D38 guard, then the 3 arms in parallel. Results: results/sweep_ca3/; STATUS, DONE.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/sweep_ca3"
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
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 guard"; exit 8; }
say "guard passed; 3 arms"
run_arm() {
  local tag=$1; shift
  echo "$tag start $(date +%s)" >> "$OUT/times.txt"
  "$PY" -I a0/sweep_ca3.py --tag "$tag" "$@" > "$OUT/job_$tag.log" 2>&1
  local rc=$?
  echo "$tag end $(date +%s) rc $rc" >> "$OUT/times.txt"
  [ $rc = 0 ] || echo "job $tag exited $rc" >> "$OUT/xargs.log"
}
run_arm p1a_h2 --p1 0.05,8 --h 2.0,3.0 --off -0.85 &
run_arm p1b_off --p1 0.1,16 --off 0.7 &
run_arm p1c_off --p1 0.2,16 --off 1.6 &
wait
n=$(ls "$OUT"/p1a_h2.json "$OUT"/p1b_off.json "$OUT"/p1c_off.json 2>/dev/null | wc -l)
if grep -q "exited" "$OUT/xargs.log" 2>/dev/null || [ "$n" != 3 ]; then STATUS="FAILED: $n of 3 result files"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: sweep pass 2 finished"
