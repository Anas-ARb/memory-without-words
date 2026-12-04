#!/bin/bash
# D29 twin (i) on neura-1 (DEVIATIONS.md D29 item 2): B01 with set 4 never active (B01S4OFF), seeds 101 to 104, lived
# days 1 to 4, the confirmation harness. Results: results/s10c_retune/confirm/B01S4OFF_*; STATUS and DONE in
# results/d29_twin/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/d29_twin"
mkdir -p "$OUT" "$REPO/results/s10c_retune/confirm"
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
say "twin (i): B01S4OFF, seeds 101 to 104, days 1 to 4"
for s in 101 102 103 104; do echo "$s"; done | xargs -P 4 -L 1 bash -c '"$PY" -m a0.s10c run --cand B01S4OFF --seed $0 --days 4 --confirm > "'"$OUT"'/run_s$0.log" 2>&1 || echo "run $0 exited $?"'
STATUS="DONE: twin (i) four runs finished (compare at home)"
