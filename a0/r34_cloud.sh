#!/bin/bash
# R34 (owner 2026-11-07, DEVIATIONS R34): rank 3 with rank 4, screen on live noise. TC s3, base i, world 1001, 5 lived days, cue30 in every job
# (cue 30, 50, 70% x CA3 -> CA3i drive 1.5, 1.0, 0.75, 0.5 during the probe, on the same trained state). 16 jobs at once, 60 s stagger, guard 2,000 MB.
# Results: results/r34/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/r34"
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
arm_args() { case "$1" in
  a) echo "--cf g66 --cap 8";; b) echo "--cf g66 --cap 16";; c) echo "--cf g1 --cap 8";; d) echo "--cf g1 --cap 16";;
  e) echo "--cf g66 --cap 16 --noise-seed 1";; f) echo "--cf g66 --cap 16 --noise-seed 2";; esac; }
job_cmd() { echo "$PY -m a0.d47 job --kind r6a --seed $2 --out $OUT --trigger d36a --noise zig $(arm_args "$1") --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30"; }
"$PY" -m a0.d47 job --kind r6a --seed 115 --scale 0.01 --out "$OUT/smoke" --trigger d36a --noise zig --cf g66 --cap 16 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 > "$OUT/smoke_a.log" 2>&1 || { STATUS="FAILED: smoke"; exit 6; }
say "guard and smoke passed; 16 jobs, 60 s stagger"
{ for s in 115 116 117 118; do echo "a $s"; echo "b $s"; done; for s in 115 116; do echo "c $s"; echo "d $s"; echo "e $s"; echo "f $s"; done; } | run_wave "$OUT" 16 60 2000 > "$OUT/wave.log" 2>&1
rc=$?
if [ $rc != 0 ]; then STATUS="FAILED: $(tail -n 1 "$OUT/wave.log")"; exit 4; fi
n=$(ls "$OUT"/r6a_q10_q5_q6*_s11?.json "$OUT"/r6a_q10_q5_q6*_s11?_percell.npz 2>/dev/null | wc -l)
if [ "$n" != 32 ]; then STATUS="FAILED: $n of 32 result files"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: R34 finished"
