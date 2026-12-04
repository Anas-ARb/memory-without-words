#!/bin/bash
# NZ (owner 2026-11-06, DEVIATIONS NZ): paired noise test on CX base ii and the first real 16-job wave. Arms: a g66 live zig,
# b g1 live zig, c g66 control, d g1 control (exact generator, noise seed 1); seeds 115 to 118. All 16 at once on 16 vCPU, 60 s
# stagger, memory guard 2,000 MB, per-job RSS and speed (a0/wave_lib.sh). Results: results/nz/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/nz"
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
arm_args() { case "$1" in a) echo "--cf g66 --noise zig";; b) echo "--cf g1 --noise zig";; c) echo "--cf g66 --noise-seed 1";; d) echo "--cf g1 --noise-seed 1";; esac; }
job_cmd() { echo "$PY -m a0.d47 job --kind r6a --seed $2 --out $OUT --trigger d36a --s3norm-off $(arm_args "$1") --world 1001 --days 5 --rp --iltd --cx --pc1"; }
"$PY" -m a0.d47 job --kind r6a --seed 115 --scale 0.01 --out "$OUT/smoke" --trigger d36a --s3norm-off --cf g66 --noise zig --world 1001 --days 5 --rp --iltd --cx --pc1 > "$OUT/smoke_a.log" 2>&1 || { STATUS="FAILED: smoke"; exit 6; }
say "guard and smoke passed; 16 jobs, 60 s stagger"
for a in a b c d; do for s in 115 116 117 118; do echo "$a $s"; done; done | run_wave "$OUT" 16 60 2000 > "$OUT/wave.log" 2>&1
rc=$?
if [ $rc != 0 ]; then STATUS="FAILED: $(tail -n 1 "$OUT/wave.log")"; exit 4; fi
n=$(ls "$OUT"/r6a_q10_q5_q6*_s11?.json "$OUT"/r6a_q10_q5_q6*_s11?_percell.npz 2>/dev/null | wc -l)
if [ "$n" != 32 ]; then STATUS="FAILED: $n of 32 result files"; exit 4; fi
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: NZ finished"
