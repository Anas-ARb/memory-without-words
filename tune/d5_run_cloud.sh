#!/bin/bash
# D5 standalone check on neura-1 (Ubuntu, CPU only), audits/2026-10-30_d5_plan.md sections 3.3 to 3.6.
# Runs in the repository this script lives in; touches nothing outside it except installing g++ if it is missing.
# Never touches /srv/PP/neura-brain-v2 or any neura-runs copy.
#
#   cd <this repo> && nohup bash tune/d5_run_cloud.sh > results_d5_cloud.log 2>&1 &
#
# Steps, in order (each gate stops the script):
#   0. its own venv (build/venv-d5, Python 3.11 via uv) from requirements-d5.txt
#   1. arm C's start matrix: ca3net's offline STDP, regenerated with its own procedure (vendor/ca3net/offline.py,
#      cpp_standalone), in the background
#   2. day 0 calibration (plasticity off): w_pp from the fixed grid; the six rows and the choice are appended to
#      TUNING_LOG.md before day 1; INVALID (i)/(ii) stops here
#   3. timing pilot (first simulated seconds of day 1, arm A, plasticity on, day-0 w_pp); INVALID (iii) above 3 h
#      per arm stops here
#   4. arms A (decides), B and C (reported) in parallel, one single-threaded process each
#   5. the outcome rules (PASS / SPARSEN / RUNAWAY / INVALID): results/d5/verdict.json
# Results: results/d5/ (day0.json, pilot.json, arm_A.json, arm_B.json, arm_C.json, verdict.json, *.log, env.txt).
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
case "$REPO" in
  /srv/PP/neura-brain-v2*|*neura-runs*|*neura-brain*) echo "refusing to run inside $REPO"; exit 1 ;;
esac
[ -f "$REPO/tune/d5_check.py" ] && [ -f "$REPO/requirements-d5.txt" ] || { echo "not the cell-place-memory repo"; exit 1; }
cd "$REPO"

UV=/root/.local/bin/uv
VENV="$REPO/build/venv-d5"
PY="$VENV/bin/python"
OUT="$REPO/results/d5"
mkdir -p "$OUT" "$REPO/build"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export PYTHONHASHSEED=0
say() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }

# ---- 0. environment
if ! command -v g++ >/dev/null 2>&1; then
  say "installing g++ (Cython and cpp_standalone need a C++ compiler)"
  DEBIAN_FRONTEND=noninteractive apt-get update -q && DEBIAN_FRONTEND=noninteractive apt-get install -y -q g++ make
fi
if [ ! -x "$PY" ]; then
  say "creating $VENV (Python 3.11 via uv)"
  "$UV" venv --python 3.11 "$VENV"
fi
"$UV" pip install --python "$PY" -q -r requirements-d5.txt
{ echo "repo commit: $(git -C "$REPO" rev-parse HEAD 2>/dev/null || echo unknown)"
  echo "git status:"; git -C "$REPO" status --short 2>/dev/null || true
  echo "python: $("$PY" --version 2>&1)"; "$UV" pip freeze --python "$PY"
  echo "host: $(uname -a)"; echo "cpus: $(nproc)"; free -g | head -2; } > "$OUT/env.txt"
say "environment ready ($(nproc) CPUs)"

# ---- 1. arm C's start matrix (background)
say "regenerating ca3net's offline matrix for arm C (background)"
nice -n 5 "$PY" -m vendor.ca3net.offline --out "$OUT/wmx_sym_0.5_linear.npz" \
  --build-dir "$REPO/build/d5_stdp_standalone" > "$OUT/offline_wmx.log" 2>&1 &
PID_WMX=$!

# ---- 2. day 0
say "day 0 calibration"
if ! "$PY" tune/d5_check.py calibrate --append-tuning-log > "$OUT/day0.log" 2>&1; then
  say "day 0 INVALID or failed (see $OUT/day0.log); stopping before day 1"
  wait $PID_WMX || true
  "$PY" tune/d5_check.py evaluate > "$OUT/evaluate.log" 2>&1 || true
  exit 1
fi
tail -1 "$OUT/day0.log"

# ---- 3. timing pilot
say "timing pilot"
if ! "$PY" tune/d5_check.py pilot > "$OUT/pilot.log" 2>&1; then
  say "pilot INVALID or failed (see $OUT/pilot.log); stopping before day 1"
  wait $PID_WMX || true
  "$PY" tune/d5_check.py evaluate > "$OUT/evaluate.log" 2>&1 || true
  exit 1
fi
grep -E '"worst_arm_h"' "$OUT/pilot.log" || true

# ---- 4. the three arms
say "arms A and B"
"$PY" tune/d5_check.py arm --arm A > "$OUT/arm_A.log" 2>&1 & PID_A=$!
"$PY" tune/d5_check.py arm --arm B > "$OUT/arm_B.log" 2>&1 & PID_B=$!
PID_C=""
if wait $PID_WMX; then
  say "offline matrix ready; arm C"
  "$PY" tune/d5_check.py arm --arm C > "$OUT/arm_C.log" 2>&1 & PID_C=$!
else
  say "offline matrix FAILED (see $OUT/offline_wmx.log); arm C not run (reported only, the verdict is arm A's)"
fi
RC=0
wait $PID_A || { RC=1; say "arm A process failed (see $OUT/arm_A.log)"; }
wait $PID_B || say "arm B process failed (see $OUT/arm_B.log)"
[ -n "$PID_C" ] && { wait $PID_C || say "arm C process failed (see $OUT/arm_C.log)"; }

# ---- 5. outcome
"$PY" tune/d5_check.py evaluate > "$OUT/evaluate.log" 2>&1 || RC=1
cat "$OUT/evaluate.log"
say "done; results in $OUT"
exit $RC
