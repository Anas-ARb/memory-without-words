#!/bin/bash
# Stage A0b cloud waves, attempt 2 (DEVIATIONS.md D6 to D6h and A0b; audits/2026-10-31_stage_a0_plan.md section 5.3
# steps 6 and 7; audits/2026-10-31_a0b_floor_and_gate_review.md section 5).
# Mechanism only, synthetic data. Not a Stage A result and not progress on test 7.
# Runs from the repository root it lives in (expected /srv/PP/cell-place-memory); touches nothing outside it except
# the venv it makes under build/ and installing g++ if it is missing. Never touches /srv/PP/neura-brain-v2 or neura-runs.
#
#   cd /srv/PP/cell-place-memory && nohup bash a0/cloud_wave.sh > results_a0_cloud.log 2>&1 &
#
# Everything goes to results/a0b/ (A0b item 7): attempt 1's results/a0/, its sealed file included, is never touched.
# Steps (each gate stops the script; results/a0b/STATUS says why; results/a0b/DONE is touched at the very end, always):
#   0. venv build/venv-a0 (Python 3.11 via uv if present, else python3 -m venv) from requirements.txt; env.txt
#   1. numba compile warm-up (one process, so 15 jobs do not race on the cache)
#   2. the D6h selection re-run (world logs only) and compared with the committed a0/selection_a0.json
#   3. wave 1, the world-1 pipeline rerun: main, then its plasticity-off control frozen at the main's L (A0b item 5)
#   3b. determinism check (A0b item 7): days 1 to 4 of w1_s101_main equal attempt 1's (a0/attempt1_w1_days.json)
#   4. a0.score pipeline: guards and counts only; recall sealed in a NEW file results/a0b/sealed/w1_recall_a0b.*;
#      stop by A0b item 3 (G1 in main or control, a harness check, G2 in main intact, control intact, L0 or L2)
#   5. waves 2 to 5: the 60 A0 runs on the D6h worlds, 15 in parallel, each control after its paired main
#   6. a0.score report: guards first, then recall, with the D6f sensitivity column (results/a0b/a0_report.*)
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
case "$REPO" in
  /srv/PP/neura-brain-v2*|*neura-runs*|*neura-brain*) echo "refusing to run inside $REPO"; exit 1 ;;
esac
[ -f "$REPO/a0/runner.py" ] && [ -f "$REPO/cpm/circuit.py" ] && [ -f "$REPO/requirements.txt" ] \
  || { echo "not the cell-place-memory repo with A0"; exit 1; }
cd "$REPO"

export A0_RESULTS=results/a0b
OUT="$REPO/$A0_RESULTS"
if [ -f "$OUT/DONE" ]; then echo "$OUT already holds a finished attempt: use a new results folder"; exit 1; fi
mkdir -p "$OUT" "$REPO/build"
WORKERS="${A0_WORKERS:-15}"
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

# ---- 0. environment
if ! command -v g++ >/dev/null 2>&1; then
  say "installing g++ (numba does not need it; kept for parity with the D5 image)"
  DEBIAN_FRONTEND=noninteractive apt-get update -q && DEBIAN_FRONTEND=noninteractive apt-get install -y -q g++ || true
fi
VENV="$REPO/build/venv-a0"
PY="$VENV/bin/python"
UV="$(command -v uv || true)"
[ -z "$UV" ] && [ -x /root/.local/bin/uv ] && UV=/root/.local/bin/uv
if [ ! -x "$PY" ]; then
  if [ -n "$UV" ]; then
    say "creating $VENV (Python 3.11 via uv)"
    "$UV" venv --python 3.11 "$VENV"
  else
    say "creating $VENV (python3 -m venv)"
    python3 -m venv "$VENV"
  fi
fi
if [ -n "$UV" ]; then
  "$UV" pip install --python "$PY" -q -r requirements.txt
else
  "$PY" -m pip install -q -r requirements.txt
fi
{ echo "repo commit: $(git -C "$REPO" rev-parse HEAD 2>/dev/null || echo 'unknown (not a git checkout)')"
  echo "git status:"; git -C "$REPO" status --short 2>/dev/null || true
  echo "code sha256 (LF):"; "$PY" -c "import json; from a0 import runner as A; print(json.dumps(A.code_hashes(), indent=1))"
  echo "params sha256: $("$PY" -c "from a0 import runner as A; print(A.load_params()[1])")"
  echo "python: $("$PY" --version 2>&1)"; "$PY" -m pip freeze 2>/dev/null || "$UV" pip freeze --python "$PY"
  echo "host: $(uname -a)"; echo "cpus: $(nproc)"; free -g | head -2; echo "workers: $WORKERS"; } > "$OUT/env.txt"
say "environment ready ($(nproc) CPUs, $WORKERS workers)"

# ---- 1. numba warm-up (compile once into the cache)
say "numba warm-up"
"$PY" - <<'EOF'
import numpy as np
from cpm import circuit as C
c = C.Circuit(10, 9, C.default_params(), seed=0)
c.set_place(np.full(10, 40.0))
c.run(5.0, plastic=True)
c.run(5.0, plastic=False, bins=True)
print("numba compiled")
EOF

# ---- 2. count step (world logs only), compared with the committed record
say "count step"
"$PY" -m a0.count_items --select-from 11 --json "$OUT/selection.json" > "$OUT/counts.log" 2>&1 || {
  STATUS="STOPPED: the D6h selection did not complete on the server (see $OUT/counts.log)"; exit 1; }
"$PY" - "$OUT/selection.json" <<'EOF' || { STATUS="STOPPED: the server's D6h selection differs from the committed a0/selection_a0.json (seeds, counts or world hashes)"; exit 1; }
import json, sys
a = json.load(open(sys.argv[1]))
b = json.load(open("a0/selection_a0.json"))
key = lambda s: [(c["seed"], c["world_sha256"], sorted(c["counts"].items())) for c in s["chosen"]]
same = key(a) == key(b) and sorted(a["rejected"]) == sorted(b["rejected"])
print("D6h selection matches the committed record:", [c["seed"] for c in a["chosen"]] if same else "MISMATCH")
print("server numpy", a["provenance"]["numpy"], "/ committed", b["provenance"]["numpy"])
sys.exit(0 if same else 1)
EOF

# ---- 3. wave 1: world-1 pipeline rerun under A0b
say "wave 1: world-1 pipeline rerun (main, then plasticity-off at the main's L; seed 101)"
"$PY" -m a0.run_wave --jobs pipeline --workers 2 || say "a pipeline process failed (see $OUT/w1_*.log)"

# ---- 3b. determinism check against attempt 1 (A0b item 7)
say "determinism check: days 1 to 4 of w1_s101_main against attempt 1"
if ! "$PY" -m a0.score determinism --log "$OUT/w1_s101_main.log" > "$OUT/w1_determinism.log" 2>&1; then
  cat "$OUT/w1_determinism.log"
  STATUS="STOPPED: HARNESS FAULT, the world-1 rerun's days 1 to 4 differ from attempt 1's (A0b item 7)"
  exit 3
fi
cat "$OUT/w1_determinism.log"

# ---- 4. guards and counts only; world-1 recall sealed
say "scoring the pipeline (guards and counts only; recall sealed)"
if ! "$PY" -m a0.score pipeline > "$OUT/w1_pipeline_score.log" 2>&1; then
  cat "$OUT/w1_pipeline_score.log"
  STATUS="STOPPED by A0b item 3: the world-1 pipeline failed G1, a harness check, or G2 in a core state; no A0 run on the D6h worlds"
  exit 2
fi
cat "$OUT/w1_pipeline_score.log"
say "sealed world-1 recall (A0b) sha256: $(cat "$OUT/sealed/w1_recall_a0b.sealed.sha256")"

# ---- 5. waves 2 to 5: the 60 A0 runs
say "waves 2 to 5: 60 A0 runs, $WORKERS in parallel"
WAVE_RC=0
"$PY" -m a0.run_wave --jobs a0 --workers "$WORKERS" || WAVE_RC=$?

# ---- 6. score (guards first, then recall)
say "scoring the D6h worlds"
"$PY" -m a0.score report --worlds $("$PY" -c "from a0.worlds import a0_worlds; print(*a0_worlds())") > "$OUT/a0_report.log" 2>&1 || {
  STATUS="FAILED: the A0 report did not run (see $OUT/a0_report.log)"; exit 1; }
if [ "$WAVE_RC" -ne 0 ]; then
  STATUS="DONE WITH PROCESS FAILURES: see $OUT/wave_a0.json; report written"
else
  STATUS="DONE: 2 pipeline runs and 60 A0 runs; report in $OUT/a0_report.md (neuro-auditor review before any claim)"
fi
say "done"
