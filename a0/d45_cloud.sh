#!/bin/bash
# D45 R-a + R-b on neura-1 (owner 2026-11-02): check-gen, gated D38 guard, a 1% smoke, then 8 S10c 4-day B01 jobs with
# q10_set4_static (R-a seeds 111 to 114 gated; R-b 101 to 104 report-only) in one wave. The evaluation runs at home
# (R-b's identity needs R6a's records). Results: results/d45/; STATUS and DONE there.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/d45"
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
"$PY" -m a0.d45 job --seed 111 --scale 0.01 > "$OUT/smoke.log" 2>&1 || { STATUS="FAILED: smoke"; exit 6; }
say "guard and smoke passed; 8 jobs"
printf "111\n112\n113\n114\n101\n102\n103\n104\n" | \
  xargs -P 8 -I{} bash -c '"$PY" -m a0.d45 job --seed {} > "'"$OUT"'/job_s{}.log" 2>&1 || echo "job {} exited $?"' > "$OUT/xargs.log" 2>&1
n=$(ls "$OUT"/r6a_q10_s1??.json 2>/dev/null | wc -l)
if grep -q "exited" "$OUT/xargs.log" || [ "$n" != 8 ]; then STATUS="FAILED: $n of 8 result files"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: R-a and R-b finished"
