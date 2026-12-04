#!/bin/bash
# D42 R7 + Q7a + R8 on neura-1 (owner 2026-11-02): check-gen, gated D38 guard, smoke of the gain and Q7a paths, then
# 12 gain jobs (seeds 101 to 103 x 4 arm pairs, the i4 common-mode pair included) and Q7a in parallel, then the R8
# analysis (its pass or fail is recorded; the decision comes home). Results: results/d42/; STATUS and DONE there.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/d42"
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
export PY
"$PY" -m a0.d36 check-gen > "$OUT/check_gen_d36.log" 2>&1 || { STATUS="FAILED: check-gen d36"; exit 3; }
"$PY" -m a0.pkg check-gen > "$OUT/check_gen_pkg.log" 2>&1 || { STATUS="FAILED: check-gen pkg"; exit 3; }
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 guard"; exit 8; }
"$PY" -m a0.d42 gain --seed 101 --arms s+,i4cm- --smoke > "$OUT/smoke_gain.log" 2>&1 || { STATUS="FAILED: smoke gain"; exit 6; }
"$PY" -m a0.d42 q7a --smoke > "$OUT/smoke_q7a.log" 2>&1 || { STATUS="FAILED: smoke q7a"; exit 6; }
say "guard and smoke passed; 12 gain jobs and Q7a"
( for s in 101 102 103; do for a in "s+,s-" "all+,all-" "i4+,i4-" "i4cm+,i4cm-"; do echo "gain $s $a"; done; done; echo "q7a 0 x" ) | \
  xargs -P 13 -L 1 bash -c 'if [ "$0" = gain ]; then "$PY" -m a0.d42 gain --seed $1 --arms "$2" > "'"$OUT"'/job_gain_s$1_${2//[,+-]/_}.log" 2>&1 || echo "gain $1 $2 exited $?"; else "$PY" -m a0.d42 q7a > "'"$OUT"'/job_q7a.log" 2>&1 || echo "q7a exited $?"; fi' \
  > "$OUT/xargs.log" 2>&1
n=$(ls "$OUT"/f2_s10?_*.json 2>/dev/null | wc -l)
if grep -q "exited" "$OUT/xargs.log" || [ "$n" != 12 ] || [ ! -f "$OUT/q7a.json" ]; then STATUS="FAILED: $n of 12 gain files or no q7a"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
"$PY" -m a0.d42 fg > "$OUT/fg.log" 2>&1
STATUS="DONE: R7, Q7a and R8 analysis finished (fg exit $?)"
