#!/bin/bash
# D36 R2 on neura-1 (owner 2026-11-01: PC first, cloud by the 20-minute rule; PC RAM fits one 800-cell job, so 10
# seeds take about 160 min there against about 27 min here): the D10 positive control on D36, seeds 101 to 110,
# 10 jobs. A 1% smoke run first. Results: results/d36/r2/runs/; STATUS and DONE in results/d36_r2/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/d36_r2"
mkdir -p "$OUT"
[ -f "$OUT/DONE" ] && { echo "finished attempt present: refusing"; exit 1; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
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
"$PY" -m a0.d36_r2 run --seed 101 --time-scale 0.01 > "$OUT/smoke.log" 2>&1 || { STATUS="FAILED: smoke"; exit 6; }
say "R2: smoke passed; 10 seeds"
for s in 101 102 103 104 105 106 107 108 109 110; do echo "$s"; done | \
  xargs -P 10 -L 1 bash -c '"$PY" -m a0.d36_r2 run --seed $0 > "'"$OUT"'/run_s$0.log" 2>&1 || echo "run $0 exited $?"' \
  > "$OUT/xargs.log" 2>&1
n=$(ls "$REPO"/results/d36/r2/runs/w1_s*_d10.json 2>/dev/null | wc -l)
if grep -q "exited" "$OUT/xargs.log" || [ "$n" != 10 ]; then STATUS="FAILED: $n of 10 result files"; exit 4; fi
if grep -l Traceback "$OUT"/run_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
"$PY" -m a0.d36_r2 evaluate > "$OUT/evaluate.log" 2>&1
STATUS="DONE: R2 ten seeds finished (evaluate exit $?)"
