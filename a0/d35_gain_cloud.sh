#!/bin/bash
# D35 check (f') on neura-1 (DEVIATIONS.md D35 item 3, owner decision R = 8): the 800-cell gain read, seeds 101, 102
# and 103, arms s+-, all+-, i4+- (8 repetitions each), 9 jobs (one per seed and arm pair). Results:
# results/pkg/checks/f2_gain_s*_*.json; STATUS and DONE in results/d35_gain/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/d35_gain"
mkdir -p "$OUT" "$REPO/results/pkg/checks"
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
"$PY" -m a0.pkg check-gen > "$OUT/check_gen.log" 2>&1 || { STATUS="FAILED: check-gen"; exit 3; }
"$PY" -m a0.pkg gain --seed 101 --arms "s+,i4-" --smoke > "$OUT/smoke.log" 2>&1 || { STATUS="FAILED: smoke"; exit 6; }
rm -f "$REPO"/results/pkg/checks/smoke_f2_gain_*.json
say "(f'): smoke passed; 3 seeds x 3 arm pairs, R 8"
for s in 101 102 103; do for a in "s+,s-" "all+,all-" "i4+,i4-"; do echo "$s $a"; done; done | \
  xargs -P 9 -L 1 bash -c '"$PY" -m a0.pkg gain --seed $0 --arms $1 > "'"$OUT"'/gain_s$0_${1//,/_}.log" 2>&1 || echo "gain $0 $1 exited $?"' \
  > "$OUT/xargs.log" 2>&1
n=$(ls "$REPO"/results/pkg/checks/f2_gain_s*_*.json 2>/dev/null | wc -l)
if grep -q "exited" "$OUT/xargs.log" || [ "$n" != 9 ]; then STATUS="FAILED: $n of 9 result files"; exit 4; fi
if grep -l Traceback "$OUT"/gain_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: (f') nine gain jobs finished (analyse at home)"
