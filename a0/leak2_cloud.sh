#!/bin/bash
# LEAK2: Item 10 wave 2, seed 122 only (the PC runner was stopped by low memory; seeds 119 to 121 finish on the PC). Copy of leak_cloud.sh.
# LEAK (owner queue 2026-11-08 Item 10, audits/2026-11-08_gate_leak_declared.md): memory-level gate with leak eps 0, 0.1, 0.25, 0.5; arm g66d50, cap 12, exact stream (noise seed 0), seeds 115 to 118. No live noise. TC s3, base i, world 1001, 5 lived days, cue30 in every job.
# 16 jobs at once, 20 s stagger (owner test), guard 2,000 MB. Results: results/leak/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/leak2"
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
  e0) echo "--cf g66d50 --cap 12 --gate-leak 0";; e1) echo "--cf g66d50 --cap 12 --gate-leak 0.1";; e2) echo "--cf g66d50 --cap 12 --gate-leak 0.25";; e5) echo "--cf g66d50 --cap 12 --gate-leak 0.5";; esac; }
job_cmd() { echo "$PY -m a0.d47 job --kind r6a --seed $2 --out $OUT --trigger d36a $(arm_args "$1") --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --memory-gate"; }
"$PY" -m a0.d47 job --kind r6a --seed 115 --scale 0.01 --out "$OUT/smoke" --trigger d36a --cf g66d50 --cap 12 --gate-leak 0.1 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --memory-gate > "$OUT/smoke_a.log" 2>&1 || { STATUS="FAILED: smoke"; exit 6; }
say "guard and smoke passed; 1 exact job (eps 0.1, seed 122)"
echo "e1 122" | run_wave "$OUT" 1 20 2000 > "$OUT/wave.log" 2>&1
rc=$?
if [ $rc != 0 ]; then STATUS="FAILED: $(tail -n 1 "$OUT/wave.log")"; exit 4; fi
n=$(ls "$OUT"/r6a_q10_q5_q6*_s1[0-9][0-9].json "$OUT"/r6a_q10_q5_q6*_s1[0-9][0-9]_keep.npz 2>/dev/null | wc -l)
if [ "$n" != 2 ]; then STATUS="FAILED: $n of 2 result files"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: LEAK2 finished"
