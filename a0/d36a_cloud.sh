#!/bin/bash
# D36a on neura-1 (owner 2026-11-01, addendum 2 items 3 and 4): the D10 record (R2 re-run, seeds 101 to 110, pass rule
# arms A and C) on the fixed D36a version, then, only if R2 passes, R3's cloud part: B1a arms B and T and B1b (S10c B01
# days 1 to 4), switch off. A 1% smoke first. STATUS and DONE in results/d36a/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/d36a"
mkdir -p "$OUT"
[ -f "$OUT/DONE" ] && { echo "finished attempt present: refusing"; exit 1; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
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
"$PY" -m a0.d36_r2 run --seed 101 --time-scale 0.01 > "$OUT/smoke.log" 2>&1 || { STATUS="FAILED: smoke"; exit 6; }
say "R2: smoke passed; 10 seeds"
for s in 101 102 103 104 105 106 107 108 109 110; do echo "$s"; done | \
  xargs -P 10 -L 1 bash -c '"$PY" -m a0.d36_r2 run --seed $0 > "'"$OUT"'/r2_s$0.log" 2>&1 || echo "run $0 exited $?"' \
  > "$OUT/r2_xargs.log" 2>&1
n=$(ls "$REPO"/results/d36/r2/runs/w1_s*_d10.json 2>/dev/null | wc -l)
if grep -q "exited" "$OUT/r2_xargs.log" || [ "$n" != 10 ]; then STATUS="FAILED: R2 $n of 10 result files"; exit 4; fi
if grep -l Traceback "$OUT"/r2_s*.log >/dev/null 2>&1; then STATUS="FAILED: R2 traceback"; exit 5; fi
if ! "$PY" -m a0.d36_r2 evaluate > "$OUT/r2_evaluate.log" 2>&1; then STATUS="STOPPED: R2 did not pass (arms A and C); R3 cloud part not run"; exit 0; fi
say "R2 passed; R3 cloud part: B1a B, B1a T, B1b"
( "$PY" -m a0.d36 r3-b1a --arm B > "$OUT/b1a_B.log" 2>&1; echo "b1a_B $?" >> "$OUT/r3_rc.log" ) &
( "$PY" -m a0.d36 r3-b1a --arm T > "$OUT/b1a_T.log" 2>&1; echo "b1a_T $?" >> "$OUT/r3_rc.log" ) &
( "$PY" -m a0.d36 r3-b1b > "$OUT/b1b.log" 2>&1; echo "b1b $?" >> "$OUT/r3_rc.log" ) &
wait
if grep -l Traceback "$OUT"/b1*.log >/dev/null 2>&1; then STATUS="FAILED: R3 traceback"; exit 7; fi
STATUS="DONE: R2 passed; R3 cloud part finished ($(tr '\n' ' ' < "$OUT/r3_rc.log"))"
