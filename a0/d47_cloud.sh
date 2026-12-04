#!/bin/bash
# D47 step 3 on neura-1 (owner 2026-11-02): check-gen, gated D38 guard, 1% smokes, then 8 jobs in one wave: 3a T1-S
# and world days on 109 and 110 (S10c, D41 r_on, the Q5 and Q6 switches); 3b the R6a form on 111 to 114 to 4 days (days 1 and 2
# gated; days 3 and 4 a declared base diagnostic, owner O2). Evaluation at home. Results: results/d47/; STATUS, DONE.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/d47"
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
"$PY" -m a0.d36 check-gen > "$OUT/check_gen.log" 2>&1 || { STATUS="FAILED: check-gen"; exit 3; }
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 guard"; exit 8; }
for k in t1 r6a; do
  "$PY" -m a0.d47 job --kind $k --seed 111 --scale 0.01 > "$OUT/smoke_$k.log" 2>&1 || { STATUS="FAILED: smoke $k"; exit 6; }
done
say "guard and smoke passed; 8 jobs"
( for s in 109 110; do echo "t1 $s"; echo "world $s"; done; for s in 111 112 113 114; do echo "r6a $s"; done ) | \
  xargs -P 8 -L 1 bash -c '"$PY" -m a0.d47 job --kind $0 --seed $1 > "'"$OUT"'/job_$0_s$1.log" 2>&1 || echo "job $0 $1 exited $?"' \
  > "$OUT/xargs.log" 2>&1
n=$(ls "$OUT"/s10c_s1??.json "$OUT"/world_s1??.json "$OUT"/r6a_q10_q5_q6_s1??.json 2>/dev/null | wc -l)
if grep -q "exited" "$OUT/xargs.log" || [ "$n" != 8 ]; then STATUS="FAILED: $n of 8 result files"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: step 3 finished"
