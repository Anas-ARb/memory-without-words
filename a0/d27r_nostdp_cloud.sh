#!/bin/bash
# Report-only D27r re-run with set-1 pair STDP off on the plastic day (owner 2026-11-01: "Use server if you have to").
# S10c B01, arms B and T, seeds 101 to 105: 10 jobs on neura-1, a 1% smoke first. Results: results/d27r/nostdp1_*/;
# STATUS and DONE in results/d27r_nostdp/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/d27r_nostdp"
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
"$PY" -c "import sys; sys.path.insert(0, '.'); from a0 import d27r_nostdp as N; N.use(); from a0 import d27r as R; R.run_seed(101, 'B', 0.01)" \
  > "$OUT/smoke.log" 2>&1 || { STATUS="FAILED: smoke"; exit 6; }
say "smoke passed; 10 runs"
for s in 101 102 103 104 105; do for a in B T; do echo "$s $a"; done; done | \
  xargs -P 10 -L 1 bash -c '"$PY" -m a0.d27r_nostdp run --seed $0 --arm $1 > "'"$OUT"'/run_s$0_$1.log" 2>&1 || echo "run $0 $1 exited $?"' \
  > "$OUT/xargs.log" 2>&1
n=$(ls "$REPO"/results/d27r/nostdp1_*/w1_s*_*.json 2>/dev/null | wc -l)
if grep -q "exited" "$OUT/xargs.log" || [ "$n" != 10 ]; then STATUS="FAILED: $n of 10 result files"; exit 4; fi
if grep -l Traceback "$OUT"/run_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
"$PY" -m a0.d27r_nostdp evaluate > "$OUT/evaluate.log" 2>&1
STATUS="DONE: ten runs and the evaluation (exit $?)"
