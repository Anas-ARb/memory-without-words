#!/bin/bash
# Q6b test (owner 2026-11-03, DEVIATIONS Q6b): D47 R6a form, D36a trigger, set-3 BTSP (Q6b) with the presynaptic
# threshold (arm thr; arm nothr only if ARMS says so), seeds 115 to 118, 4 days, HN1 on. Paired with A36 seeds 115 to 118.
# check-gen, D38 guard, a 1% smoke per arm, then one wave. Results: results/q6b/; STATUS, DONE.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/q6b"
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
ARMS="${ARMS:-thr nothr}"
export PY OUT
"$PY" -m a0.d36 check-gen > "$OUT/check_gen.log" 2>&1 || { STATUS="FAILED: check-gen"; exit 3; }
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 guard"; exit 8; }
for t in $ARMS; do
  "$PY" -m a0.d47 job --kind r6a --seed 115 --scale 0.01 --out "$OUT/smoke" --trigger d36a --q6b $t > "$OUT/smoke_$t.log" 2>&1 || { STATUS="FAILED: smoke $t"; exit 6; }
done
NJ=$(( $(echo $ARMS | wc -w) * 4 ))
say "guard and smokes passed; $NJ jobs"
for t in $ARMS; do for s in 115 116 117 118; do echo "$t $s"; done; done | \
  xargs -P $NJ -L 1 bash -c 'echo "$0 $1 start $(date +%s)" >> "$OUT/times.txt"; "$PY" -m a0.d47 job --kind r6a --seed $1 --out "$OUT" --trigger d36a --q6b $0 > "$OUT/job_$0_s$1.log" 2>&1; rc=$?; echo "$0 $1 end $(date +%s) rc $rc" >> "$OUT/times.txt"; [ $rc = 0 ] || echo "job $0 $1 exited $rc"' \
  > "$OUT/xargs.log" 2>&1
# set-3 connectivity measurement (owner 2026-11-03, report only, harness params; a0/sweep_ca3.py --rec), D39 T1-S protocol, seed 115,
# after the Q6b wave (memory): p 5.7% and 4% with the weight raised to hold the mean recurrent drive, and p 5.7% unchanged weight
( for spec in "rec057c 0.057,1.754" "rec040c 0.04,2.5" "rec057u 0.057,1.0"; do set -- $spec
    "$PY" -I a0/sweep_ca3.py --tag $1 --rec $2 > "$OUT/sweep_$1.log" 2>&1 &
  done; wait; cp results/sweep_ca3/rec0*.json "$OUT/" 2>/dev/null; echo done > "$OUT/REC_DONE" )
nr=$(ls "$OUT"/rec0*.json 2>/dev/null | wc -l); say "connectivity measurement: $nr of 3 files"
n=$(ls "$OUT"/r6a_q10_q5_q6*_s11?.json "$OUT"/r6a_q10_q5_q6*_s11?_percell.npz 2>/dev/null | wc -l)
if grep -q "exited" "$OUT/xargs.log" || [ "$n" != $((NJ * 2)) ]; then STATUS="FAILED: $n of $((NJ * 2)) result files"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: Q6b test finished"
