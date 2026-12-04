#!/bin/bash
# CF diagnostic (owner 2026-11-03, DEVIATIONS CF): e 7%, Q6c, Q6b, salience gain on eligibility; arms g66, g37, g1;
# D47 R6a form, D36a trigger, core-mute probes, seeds 115 to 118, 4 days (12 jobs) plus one T1-S job per arm (seed 115),
# 8 at a time. check-gen, D38 guard, a 1% smoke per arm first. Results: results/cf/; STATUS, DONE.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/cf"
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
for a in g66 g37 g1; do
  "$PY" -m a0.d47 job --kind r6a --seed 115 --scale 0.01 --out "$OUT/smoke" --trigger d36a --cf $a --mute-core d36a > "$OUT/smoke_$a.log" 2>&1 || { STATUS="FAILED: smoke $a"; exit 6; }
done
say "guard and smokes passed; 12 R6a jobs and 3 T1-S jobs, 8 at a time"
{ for a in g66 g37 g1; do for s in 115 116 117 118; do echo "r6a $a $s"; done; done; for a in g66 g37 g1; do echo "t1 $a 115"; done; } |   xargs -P 8 -L 1 bash -c 'echo "$0 $1 $2 start $(date +%s)" >> "$OUT/times.txt"
    if [ "$0" = r6a ]; then "$PY" -m a0.d47 job --kind r6a --seed $2 --out "$OUT" --trigger d36a --cf $1 --mute-core d36a > "$OUT/job_$1_s$2.log" 2>&1; rc=$?
    else "$PY" -I a0/sweep_ca3.py --tag cf_t1_$1 --cf $1 --seed $2 > "$OUT/sweep_t1_$1.log" 2>&1; rc=$?; cp results/sweep_ca3/cf_t1_$1.json "$OUT/" 2>/dev/null; fi
    echo "$0 $1 $2 end $(date +%s) rc $rc" >> "$OUT/times.txt"; [ $rc = 0 ] || echo "job $0 $1 $2 exited $rc"'   > "$OUT/xargs.log" 2>&1
n=$(ls "$OUT"/r6a_q10_q5_q6*_s11?.json "$OUT"/r6a_q10_q5_q6*_s11?_percell.npz 2>/dev/null | wc -l)
nt=$(ls "$OUT"/cf_t1_*.json 2>/dev/null | wc -l)
say "result files: $n of 24 (R6a json and npz), $nt of 3 T1-S"
if grep -q "exited" "$OUT/xargs.log" || [ "$n" != 24 ] || [ "$nt" != 3 ]; then STATUS="FAILED: $n of 24 R6a files, $nt of 3 T1-S"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log "$OUT"/sweep_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: CF test finished"
