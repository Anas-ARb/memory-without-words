#!/bin/bash
# TC test (owner 2026-11-04, DEVIATIONS TC): two-population consolidation on RP + IL. Arms: a g66 i s3, b g66 ii s3,
# c g66 i s34, d g66 ii s34, e to h the same with g1; seeds 115 to 118 (32 jobs, TC_PAR at a time: 8 on cpx62, 16 on
# CCX43). World 1001, 5 lived days, day-5 probes (upper, steady, PC1 partial). check-gen, D38 guard, 1% smoke per arm.
# Results: results/tc/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/tc"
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
arm_args() { case "$1" in a) echo "--cf g66 --tc s3";; b) echo "--cf g66 --s3norm-off --tc s3";; c) echo "--cf g66 --tc s34";; d) echo "--cf g66 --s3norm-off --tc s34";;
  e) echo "--cf g1 --tc s3";; f) echo "--cf g1 --s3norm-off --tc s3";; g) echo "--cf g1 --tc s34";; h) echo "--cf g1 --s3norm-off --tc s34";; esac; }
export -f arm_args
ARMS="${TC_ARMS:-a b c d e f g h}"
PAR="${TC_PAR:-8}"
NA=$(echo $ARMS | wc -w)
# TC_JOBS (2026-11-04, OOM rerun): an explicit "arm seed,arm seed,..." list overrides ARMS x seeds 115 to 118
if [ -n "${TC_JOBS:-}" ]; then JOBLIST=$(echo "$TC_JOBS" | tr "," "\n"); ARMS=$(echo "$JOBLIST" | cut -d" " -f1 | sort -u | tr "\n" " ");
else JOBLIST=$(for a in $ARMS; do for s in 115 116 117 118; do echo "$a $s"; done; done); fi
NJ=$(echo "$JOBLIST" | grep -c .)
for a in $ARMS; do
  "$PY" -m a0.d47 job --kind r6a --seed 115 --scale 0.01 --out "$OUT/smoke" --trigger d36a $(arm_args $a) --world 1001 --days 5 --rp --iltd --pc1 > "$OUT/smoke_$a.log" 2>&1 || { STATUS="FAILED: smoke $a"; exit 6; }
done
say "guard and smokes passed; arms $ARMS, $NJ jobs, $PAR at a time"
echo "$JOBLIST" | \
  xargs -P $PAR -L 1 bash -c 'echo "$0 $1 start $(date +%s)" >> "$OUT/times.txt"; "$PY" -m a0.d47 job --kind r6a --seed $1 --out "$OUT" --trigger d36a $(arm_args $0) --world 1001 --days 5 --rp --iltd --pc1 > "$OUT/job_$0_s$1.log" 2>&1; rc=$?; echo "$0 $1 end $(date +%s) rc $rc" >> "$OUT/times.txt"; [ $rc = 0 ] || echo "job $0 $1 exited $rc"' \
  > "$OUT/xargs.log" 2>&1
n=$(ls "$OUT"/r6a_q10_q5_q6*_s11?.json "$OUT"/r6a_q10_q5_q6*_s11?_percell.npz 2>/dev/null | wc -l)
if grep -q "exited" "$OUT/xargs.log" || [ "$n" != $((NJ * 2)) ]; then STATUS="FAILED: $n of $((NJ * 2)) result files"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: TC test finished"
