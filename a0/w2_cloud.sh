#!/bin/bash
# W2 (owner queue 2026-11-08 Item 13 line 9, audits/2026-11-08_line9_world_declared.md): arm g66d50 with the memory-level gate on the second
# repeat world 1170 (world 170 + bite@4 and danger@1 on every visit of days 1 to 4; a0/world_repeat2.py). Arms: a g66d50 seeds 115 to 122,
# c g1 control (--ref-arm g66d50) seeds 115 to 118, i IL (cfg66, as il_cloud arm a) seeds 115 to 118. Exact stream, 5 lived days.
# 16 jobs at once, 20 s stagger, guard 2,000 MB. Results: results/w2/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/w2"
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
job_cmd() { case "$1" in
  a) echo "$PY -m a0.d47 job --kind r6a --seed $2 --out $OUT --trigger d36a --cf g66d50 --cap 12 --world 1170 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --memory-gate";;
  c) echo "$PY -m a0.d47 job --kind r6a --seed $2 --out $OUT --trigger d36a --cf g1 --cap 12 --ref-arm g66d50 --world 1170 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --memory-gate";;
  i) echo "$PY -m a0.d47 job --kind r6a --seed $2 --out $OUT --trigger d36a --cf g66 --world 1170 --days 5 --rp --iltd --pc1";; esac; }
"$PY" -m a0.d47 job --kind r6a --seed 115 --scale 0.01 --out "$OUT/smoke" --trigger d36a --cf g66d50 --cap 12 --world 1170 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --memory-gate > "$OUT/smoke_a.log" 2>&1 || { STATUS="FAILED: smoke"; exit 6; }
say "guard and smoke passed; 16 exact jobs, 20 s stagger"
{ for s in 115 116 117 118; do echo "a $s"; echo "c $s"; echo "i $s"; done; for s in 119 120 121 122; do echo "a $s"; done; } | run_wave "$OUT" 16 20 2000 > "$OUT/wave.log" 2>&1
rc=$?
if [ $rc != 0 ]; then STATUS="FAILED: $(tail -n 1 "$OUT/wave.log")"; exit 4; fi
n=$(ls "$OUT"/r6a_q10_q5_q6*_s1[0-9][0-9].json 2>/dev/null | wc -l)
if [ "$n" != 16 ]; then STATUS="FAILED: $n of 16 result files"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: W2 finished"
