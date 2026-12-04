#!/bin/bash
# D44 pilots on neura-1 (owner 2026-11-02: only 2 PC jobs fit, so the pilots run on the server): check-gen, gated D38
# guard, a 1-day smoke pilot with the block, then the 6 pilots in parallel (104 to 107 varied, 104 and 105 constant),
# each to S8. Results: results/d44/; STATUS and DONE there.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/d44"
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
"$PY" -m a0.d36 check-gen > "$OUT/check_gen_d36.log" 2>&1 || { STATUS="FAILED: check-gen d36"; exit 3; }
"$PY" -m a0.pkg check-gen > "$OUT/check_gen_pkg.log" 2>&1 || { STATUS="FAILED: check-gen pkg"; exit 3; }
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 guard"; exit 8; }
"$PY" -c "from a0 import d44 as Q; Q.run_pilot(104, True, maxd=1, tag='smoke_s104')" > "$OUT/smoke.log" 2>&1 || { STATUS="FAILED: smoke"; exit 6; }
say "guard and smoke passed; 6 pilots"
"$PY" -m a0.d44 pilots --procs 6 > "$OUT/pilots.log" 2>&1
rc=$?
n=$(ls "$OUT"/pilot_s10?.json "$OUT"/pilot_const_s10?.json 2>/dev/null | wc -l)
if [ "$n" != 6 ]; then STATUS="FAILED: $n of 6 pilot files"; exit 4; fi
if grep -q Traceback "$OUT"/pilots.log; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: 6 pilots finished (gate exit $rc)"
