#!/bin/bash
# A0c on neura-1 (DEVIATIONS.md A0c item 11 step 4). Exploratory; no recall score (D11).
# Runs from the repository root it lives in (expected /srv/PP/cell-place-memory). Results: results/a0c/; STATUS says
# why it stopped; DONE is touched at the very end, always. Refuses to start if results/a0c/DONE exists.
#
#   cd /srv/PP/cell-place-memory && A0B_DIR=results/a0b nohup bash a0/a0c_cloud.sh > results_a0c_cloud.log 2>&1 &
#
#   0. venv build/venv-a0 from requirements.txt (numpy 2.4.6 as A0b); env.txt
#   1. integrity: circuit version 80c1c1fa and the item 2 pinned files (a0/a0c.py checks them before every run)
#   2. wave 1: the five 3b plasticity-off runs (seed 101, one per world), 5 workers
#   3. the 3b comparison against the A0b control files in $A0B_DIR; any difference stops (harness fault)
#   4. wave 2: the 25 main runs, 15 workers
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
case "$REPO" in
  /srv/PP/neura-brain-v2*|*neura-runs*|*neura-brain*) echo "refusing to run inside $REPO"; exit 1 ;;
esac
[ -f "$REPO/a0/a0c.py" ] && [ -f "$REPO/cpm/circuit_d13.py" ] || { echo "not the cell-place-memory repo with A0c"; exit 1; }
cd "$REPO"
OUT="$REPO/results/a0c"
A0B_DIR="${A0B_DIR:-results/a0b}"
if [ -f "$OUT/DONE" ]; then echo "$OUT holds a finished attempt: refusing to start"; exit 1; fi
mkdir -p "$OUT" "$REPO/build"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export PYTHONHASHSEED=0
say() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }
STATUS="started"
finish() {
  rc=$?
  [ "$STATUS" = "started" ] && STATUS="FAILED: script exited with code $rc before finishing (see the log)"
  echo "$STATUS" > "$OUT/STATUS"
  say "STATUS: $STATUS"
  date -u +%Y-%m-%dT%H:%M:%SZ > "$OUT/DONE"
}
trap finish EXIT

VENV="$REPO/build/venv-a0"
PY="$VENV/bin/python"
UV="$(command -v uv || true)"
[ -z "$UV" ] && [ -x /root/.local/bin/uv ] && UV=/root/.local/bin/uv
if [ ! -x "$PY" ]; then
  if [ -n "$UV" ]; then "$UV" venv --python 3.11 "$VENV"; else python3 -m venv "$VENV"; fi
fi
if [ -n "$UV" ]; then "$UV" pip install --python "$PY" -q -r requirements.txt; else "$PY" -m pip install -q -r requirements.txt; fi
{ echo "repo commit: $(git -C "$REPO" rev-parse HEAD 2>/dev/null || echo 'unknown (not a git checkout)')"
  echo "python: $("$PY" --version 2>&1)"; "$PY" -m pip freeze 2>/dev/null || true
  echo "host: $(uname -a)"; echo "cpus: $(nproc)"; free -g | head -2; } > "$OUT/env.txt"

say "integrity: version and pinned files"
"$PY" -c "from a0 import a0c; import json; print(json.dumps(a0c.integrity(), indent=1))" > "$OUT/integrity.json" || {
  STATUS="STOPPED: A0c items 1 and 2 integrity failed (version or pinned files); nothing run"; exit 1; }

say "numba warm-up"
"$PY" - <<'EOF'
import numpy as np
from a0 import d13
from cpm.circuit_d13 import D13Circuit
p, _ = d13.load_params()
c = D13Circuit(10, 9, p, seed=0)
c.set_place(np.full(10, 40.0))
c.set4_gain = 1.0
c.run(5.0, plastic=True)
c.run(5.0, plastic=False, bins=True)
print("numba compiled")
EOF

[ -d "$A0B_DIR" ] && [ -f "$A0B_DIR/w12_s101_plastoff.json" ] || {
  STATUS="STOPPED: the A0b control files are not in $A0B_DIR (needed for the 3b comparison)"; exit 1; }

say "wave 1: five 3b plasticity-off runs"
"$PY" -m a0.a0c_wave --jobs 3b --workers 5 || say "a 3b process failed (see $OUT/*_plastoff.log)"

say "3b comparison"
if ! "$PY" -m a0.a0c_verify 3b --a0b-dir "$A0B_DIR" --a0c-dir "$OUT" --out "$OUT/check_3b.json" > "$OUT/check_3b.log" 2>&1; then
  cat "$OUT/check_3b.log"
  STATUS="STOPPED: HARNESS FAULT, check 3b found a difference from the A0b controls; the 25 main runs did not start (A0c item 3)"
  exit 3
fi
cat "$OUT/check_3b.log"

say "wave 2: 25 main runs, 15 in parallel"
WAVE_RC=0
"$PY" -m a0.a0c_wave --jobs main --workers 15 || WAVE_RC=$?
if [ "$WAVE_RC" -ne 0 ]; then
  STATUS="DONE WITH PROCESS FAILURES: see $OUT/wave_main.json (a harness fault reruns the same world and seed)"
else
  STATUS="DONE: 5 check-3b runs (equal to A0b) and 25 main runs; analysis on the PC (a0.a0c_trace), auditor review before any statement"
fi
say "done"
