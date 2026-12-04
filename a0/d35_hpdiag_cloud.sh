#!/bin/bash
# D35 (h') diagnostic on neura-1 (owner 2026-11-01, report-only; the PC is above the 70% RAM rule with its own apps):
# a0/d35_hp_diag.py, 48 single-cell runs and 6 reference reads, 16 processes. Result: results/pkg/diag/hp_diag.json;
# STATUS and DONE in results/d35_hpdiag/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/d35_hpdiag"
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
"$PY" -m a0.pkg check-gen > "$OUT/check_gen.log" 2>&1 || { STATUS="FAILED: check-gen"; exit 3; }
DIAG_JOBS=16 "$PY" -m a0.d35_hp_diag > "$OUT/diag.log" 2>&1 || { STATUS="FAILED: diag exit $?"; exit 4; }
[ -f "$REPO/results/pkg/diag/hp_diag.json" ] || { STATUS="FAILED: no result file"; exit 5; }
STATUS="DONE: (h') diagnostic finished"
