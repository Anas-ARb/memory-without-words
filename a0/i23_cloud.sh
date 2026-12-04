#!/bin/bash
# Item 23 (owner queue 2026-11-09 11:35, audits/2026-11-09_item23_declared.md): 23a = 22b (DG cores 1.7 + CA3i 4.5, oracle gate) on seeds
# 115, 118; 23b = 21c (same cores + DG-tag gate hard:p5) on seeds 116, 117, 118. Five jobs in parallel. Results: results/i23/a_<s>, g_<s>.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i23"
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
source "$REPO/a0/wave_lib.sh"
B="--kind r6a --trigger d36a --cap 12 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --cf g66d50 --dg-instruct core:1.7 --w-ca3i-ca3 4.5"
job_cmd() { case "$1" in
  a) echo "$PY -m a0.d47 job $B --memory-gate --seed $2 --out $OUT/a_$2";;
  g) echo "$PY -m a0.d47 job $B --dg-gate hard:p5 --seed $2 --out $OUT/g_$2";; esac; }
say "guard passed; 5 jobs"
printf "a 115\na 118\ng 116\ng 117\ng 118\n" | run_wave "$OUT" 5 20 4000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
n=$(ls "$OUT"/a_*/*_keep.json "$OUT"/g_*/*_keep.json 2>/dev/null | wc -l)
[ "$n" = 5 ] || { STATUS="FAILED: $n of 5 keep files"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: Item 23 finished"
