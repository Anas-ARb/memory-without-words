#!/bin/bash
# S10c package gains on the Q6 base, option C (owner 2026-11-03): step 4b's protocol (s+- at +-0.1, i4cm+- at +-0.05, R 8,
# gain-measure mode) with --q6; seeds 101, 102, 104, 105 set the reference, 103 held out (103 i4cm is D47 step 5's file,
# joined at home). check-gen, D38 guard, a 1% smoke, then 9 jobs, at most 8 at a time (3.27 GB peak each, 32 GB server).
# Each job's start and end time (UTC epoch) goes to times.txt: the first server timing of step-4 jobs. Results: results/q6g/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/q6g"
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
"$PY" -m a0.d36 check-gen > "$OUT/check_gen.log" 2>&1 || { STATUS="FAILED: check-gen"; exit 3; }
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 guard"; exit 8; }
"$PY" -m a0.d46_step4 job --seed 101 --pair i4cm --scale 0.01 --step-i 0.05 --q6 --out "$OUT/smoke" > "$OUT/smoke.log" 2>&1 || { STATUS="FAILED: smoke"; exit 6; }
say "guard and smoke passed; 9 jobs, 8 at a time"
for js in "101 s" "101 i4cm" "102 s" "102 i4cm" "104 s" "104 i4cm" "105 s" "105 i4cm" "103 s"; do echo "$js"; done | \
  xargs -P 8 -L 1 bash -c 'echo "$0 $1 start $(date +%s)" >> "$OUT/times.txt"; "$PY" -m a0.d46_step4 job --seed $0 --pair $1 --step-i 0.05 --q6 --out "$OUT" > "$OUT/job_s$0_$1.log" 2>&1; rc=$?; echo "$0 $1 end $(date +%s) rc $rc" >> "$OUT/times.txt"; [ $rc = 0 ] || echo "job $0 $1 exited $rc"' \
  > "$OUT/xargs.log" 2>&1
n=$(ls "$OUT"/f2_s10?_*.json 2>/dev/null | wc -l)
if grep -q "exited" "$OUT/xargs.log" || [ "$n" != 9 ]; then STATUS="FAILED: $n of 9 result files"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: q6 gains finished"
