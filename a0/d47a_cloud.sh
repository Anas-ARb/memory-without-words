#!/bin/bash
# D47 option A on neura-1 (owner 2026-11-02, declared diagnostic under D45): check-gen, D38 guard, a 1% r6a smoke, then the R6a form
# (D37, D45, D46, D47 switches) on new seeds 115 to 122 to 4 days, 8 jobs in one wave. HN1 per-cell files written beside each job.
# Report only; evaluation at home (a0.d47 evaluate-a). Results: results/d47a/; STATUS, DONE.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/d47a"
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
"$PY" -m a0.d47 job --kind r6a --seed 115 --scale 0.01 --out "$OUT" > "$OUT/smoke_r6a.log" 2>&1 || { STATUS="FAILED: smoke r6a"; exit 6; }
say "guard and smoke passed; 8 jobs"
for s in 115 116 117 118 119 120 121 122; do echo "$s"; done | \
  xargs -P 8 -I{} bash -c '"$PY" -m a0.d47 job --kind r6a --seed {} --out "$OUT" > "$OUT/job_r6a_s{}.log" 2>&1 || echo "job r6a {} exited $?"' \
  > "$OUT/xargs.log" 2>&1
n=$(ls "$OUT"/r6a_q10_q5_q6_s1??.json "$OUT"/r6a_q10_q5_q6_s1??_percell.npz 2>/dev/null | wc -l)
if grep -q "exited" "$OUT/xargs.log" || [ "$n" != 16 ]; then STATUS="FAILED: $n of 16 result files (8 json, 8 npz)"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: option A finished"
