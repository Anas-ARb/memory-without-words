#!/bin/bash
# D41 on neura-1 (owner 2026-11-02): gated D38 guard, 1% smoke (calibration step on 4 seeds and one confirmation job),
# then the S10c calibration of r_on under the D39 rule (seeds 101, 102, 107, 108, 4 in parallel per step), then T1-S
# confirmation on 109 and 110 in parallel, then evaluate. Results: results/d41/; STATUS and DONE there.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/d41"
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
"$PY" -m a0.d41 calibrate --procs 4 --scale 0.01 > "$OUT/smoke_cal.log" 2>&1 || { STATUS="FAILED: smoke calibrate"; exit 6; }
"$PY" -m a0.d41 confirm --seed 109 --scale 0.01 > "$OUT/smoke_confirm.log" 2>&1 || { STATUS="FAILED: smoke confirm"; exit 6; }
say "guard and smoke passed; calibration"
"$PY" -m a0.d41 calibrate --procs 4 > "$OUT/calibrate.log" 2>&1 || { STATUS="FAILED: calibration did not converge (see calibration.json)"; exit 7; }
[ -f "$OUT/params_d41_s10c.json" ] || { STATUS="FAILED: no params file"; exit 7; }
say "calibrated; confirmation"
printf "109\n110\n" | xargs -P 2 -I{} bash -c '"$PY" -m a0.d41 confirm --seed {} > "'"$OUT"'/job_confirm_s{}.log" 2>&1 || echo "confirm {} exited $?"' > "$OUT/xargs.log" 2>&1
if grep -q "exited" "$OUT/xargs.log"; then STATUS="FAILED: confirmation job"; exit 4; fi
if grep -l Traceback "$OUT"/*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
"$PY" -m a0.d41 evaluate > "$OUT/evaluate.log" 2>&1
STATUS="DONE: D41 finished (evaluate exit $?)"
