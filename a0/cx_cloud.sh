#!/bin/bash
# CX test (owner 2026-11-04, DEVIATIONS CX): no decay for plateau-made changes, on RP + IL, bases i (set-3 normalisation on)
# and ii (off), arms g66 and g1 (a: g66 i, b: g66 ii, c: g1 i, d: g1 ii), world 1001, 5 lived days, day-5 probes (upper,
# steady, PC1 partial); seeds 115 to 118 (16 jobs, 8 at a time). check-gen, D38 guard, a 1% smoke per arm. Results: results/cx/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/cx"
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
arm_args() { case "$1" in a) echo "--cf g66";; b) echo "--cf g66 --s3norm-off";; c) echo "--cf g1";; d) echo "--cf g1 --s3norm-off";; esac; }
export -f arm_args
ARMS="${CX_ARMS:-a b c d}"   # owner 2026-11-04: split across two servers (neura-2 runs "c d")
NA=$(echo $ARMS | wc -w)
for a in $ARMS; do
  "$PY" -m a0.d47 job --kind r6a --seed 115 --scale 0.01 --out "$OUT/smoke" --trigger d36a $(arm_args $a) --world 1001 --days 5 --rp --iltd --cx --pc1 > "$OUT/smoke_$a.log" 2>&1 || { STATUS="FAILED: smoke $a"; exit 6; }
done
say "guard and smokes passed; arms $ARMS, $((NA * 4)) jobs, 8 at a time"
for a in $ARMS; do for s in 115 116 117 118; do echo "$a $s"; done; done | \
  xargs -P 8 -L 1 bash -c 'echo "$0 $1 start $(date +%s)" >> "$OUT/times.txt"; "$PY" -m a0.d47 job --kind r6a --seed $1 --out "$OUT" --trigger d36a $(arm_args $0) --world 1001 --days 5 --rp --iltd --cx --pc1 > "$OUT/job_$0_s$1.log" 2>&1; rc=$?; echo "$0 $1 end $(date +%s) rc $rc" >> "$OUT/times.txt"; [ $rc = 0 ] || echo "job $0 $1 exited $rc"' \
  > "$OUT/xargs.log" 2>&1
n=$(ls "$OUT"/r6a_q10_q5_q6*_s11?.json "$OUT"/r6a_q10_q5_q6*_s11?_percell.npz 2>/dev/null | wc -l)
if grep -q "exited" "$OUT/xargs.log" || [ "$n" != $((NA * 8)) ]; then STATUS="FAILED: $n of $((NA * 8)) result files"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: CX test finished"
