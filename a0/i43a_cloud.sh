#!/bin/bash
# Item 43a on neura-1 (audits/2026-11-11_item43a_declared.md): 36 runs of a0.dg_li (K 1, 1.5, 2.5, 4 x 9 jobs), at most 12 at once,
# K = 1 first. Log-only, untrained circuit, no shipped code changed. Gate: world guard, then a 2-visit smoke at K = 1 with no traceback,
# keep_match true, and gc/ca3 equal to the first 2 visits of 42a's L1_119_w4.5 arrays. Results: results/dg43/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/dg43"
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
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 guard"; exit 8; }
DG_LI_SMOKE=2 "$PY" -m a0.dg_li run 1001 119 1 > "$OUT/smoke.log" 2>&1 || { STATUS="FAILED: smoke"; exit 6; }
grep -q Traceback "$OUT/smoke.log" && { STATUS="FAILED: smoke traceback"; exit 6; }
grep -q '"keep_match": true' "$OUT/smoke.log" || { STATUS="FAILED: smoke visit list does not match the Item 38 keep file"; exit 6; }
"$PY" -c "
import numpy as np,sys
a=np.load('$OUT/smoke/L1_119_k1.npz'); b=np.load('results/dg42_cloud/results/dg42/L1_119_w4.5.npz')
ok=np.array_equal(a['gc'],b['gc'][:2]) and np.array_equal(a['ca3'],b['ca3'][:2])
print('smoke identity vs 42a', ok); sys.exit(0 if ok else 1)" >> "$OUT/smoke.log" 2>&1 || { STATUS="FAILED: smoke not identical to 42a"; exit 7; }
source "$REPO/a0/wave_lib.sh"
job_cmd() { echo "$PY -m a0.dg_li run ${1%x*} $2 ${1#*x}"; }     # arm = <world>x<K>
say "guard, smoke and identity passed; 36 runs, at most 12 at once"
for k in 1 1.5 2.5 4; do for j in "1001 119" "1001 125" "1001 126" "1001 127" "1001 128" "1170 116" "1170 117" "1170 119" "1170 120"; do
  set -- $j; echo "${1}x$k $2"; done; done | run_wave "$OUT" 12 20 3000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
n=$(ls "$OUT"/L1*_k*.npz 2>/dev/null | wc -l)
[ "$n" = 36 ] || { STATUS="FAILED: $n of 36 npz files"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: Item 43a finished"
