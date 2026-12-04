#!/bin/bash
# Redistribution diagnostic (owner 2026-11-03; audits/2026-11-03_redistribution_diagnostic_proposal.md): D47 R6a form, 4 days,
# HN1 on, seeds 115 to 118, arms B (--freeze btsp) and F (--freeze all) from the start of day 2; ON is option A's files.
# check-gen, D38 guard, a 1% smoke per arm (freeze from day 1), then 8 jobs in one wave. Results: results/frz/; STATUS, DONE.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/frz"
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
for m in btsp all; do
  "$PY" -m a0.d47 job --kind r6a --seed 115 --scale 0.01 --out "$OUT/smoke" --freeze $m --freeze-from 1 > "$OUT/smoke_$m.log" 2>&1 || { STATUS="FAILED: smoke $m"; exit 6; }
done
say "guard and smokes passed; 8 jobs"
for m in btsp all; do for s in 115 116 117 118; do echo "$m $s"; done; done | \
  xargs -P 8 -L 1 bash -c 'echo "$0 $1 start $(date +%s)" >> "$OUT/times.txt"; "$PY" -m a0.d47 job --kind r6a --seed $1 --out "$OUT" --freeze $0 > "$OUT/job_$0_s$1.log" 2>&1; rc=$?; echo "$0 $1 end $(date +%s) rc $rc" >> "$OUT/times.txt"; [ $rc = 0 ] || echo "job $0 $1 exited $rc"' \
  > "$OUT/xargs.log" 2>&1
n=$(ls "$OUT"/r6a_q10_q5_q6_frz*_s11?.json "$OUT"/r6a_q10_q5_q6_frz*_s11?_percell.npz 2>/dev/null | wc -l)
if grep -q "exited" "$OUT/xargs.log" || [ "$n" != 16 ]; then STATUS="FAILED: $n of 16 result files (8 json, 8 npz)"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: freeze diagnostic finished"
