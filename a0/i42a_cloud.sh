#!/bin/bash
# Item 42a on neura-1 (audits/2026-11-11_item42a_declared.md, amendment: PC under 4 GB free at 12:52, owner rule 08:31 and
# "PC blocked: use the server"). 36 runs of a0.dg_grid (4 grid points x 9 jobs), at most 12 at once. Log-only, untrained circuit,
# no shipped code changed. Gate: one smoke run (2 visits, 1 EA group) must finish without a traceback. Results: results/dg42/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/dg42"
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
DG_GRID_SMOKE=2 "$PY" -m a0.dg_grid run 1001 119 4.5 > "$OUT/smoke.log" 2>&1 || { STATUS="FAILED: smoke"; exit 6; }
grep -q Traceback "$OUT/smoke.log" && { STATUS="FAILED: smoke traceback"; exit 6; }
grep -q '"keep_match": true' "$OUT/smoke.log" || { STATUS="FAILED: smoke visit list does not match the Item 38 keep file"; exit 6; }
source "$REPO/a0/wave_lib.sh"
job_cmd() { echo "$PY -m a0.dg_grid run ${1%x*} $2 ${1#*x}"; }     # arm = <world>x<w_ev_dg>
say "guard and smoke passed; 36 runs, at most 12 at once"
for w in 4.5 3.84 3.0 2.0; do for j in "1001 119" "1001 125" "1001 126" "1001 127" "1001 128" "1170 116" "1170 117" "1170 119" "1170 120"; do
  set -- $j; echo "${1}x$w $2"; done; done | run_wave "$OUT" 12 20 3000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
n=$(ls "$OUT"/L1*_w*.npz 2>/dev/null | wc -l)
[ "$n" = 36 ] || { STATUS="FAILED: $n of 36 npz files"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: Item 42a finished"
