#!/bin/bash
# Item 31 (audits/2026-11-10_item31_declared.md): replicate L1 (CA3i x 2.0) against K6 on unseen seeds w1001 127/128 and w1170 119/120,
# with IL references for all four. 12 jobs, one round. Results: results/i31/<arm>_<seed>.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i31"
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
COM="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7 --cf g66d50"
job_cmd() {   # arm tokens: L1/k6 (w1001), L1w/k6w (w1170), il (w1001 IL), ilw (w1170 IL)
  case "$1" in
    L1) echo "$PY -m a0.d47 job $COM --w-ca3i-ca3 6.0 --world 1001 --seed $2 --out $OUT/L1_$2";;
    k6) echo "$PY -m a0.d47 job $COM --w-ca3i-ca3 4.5 --world 1001 --seed $2 --out $OUT/k6_$2";;
    L1w) echo "$PY -m a0.d47 job $COM --w-ca3i-ca3 6.0 --world 1170 --seed $2 --out $OUT/L1w_$2";;
    k6w) echo "$PY -m a0.d47 job $COM --w-ca3i-ca3 4.5 --world 1170 --seed $2 --out $OUT/k6w_$2";;
    il) echo "$PY -m a0.d47 job --kind r6a --trigger d36a --cf g66 --world 1001 --days 5 --rp --iltd --pc1 --seed $2 --out $OUT/il_$2";;
    ilw) echo "$PY -m a0.d47 job --kind r6a --trigger d36a --cf g66 --world 1170 --days 5 --rp --iltd --pc1 --seed $2 --out $OUT/ilw_$2";; esac; }
say "guard passed; 12 jobs in one round"
printf "L1 127\nL1 128\nL1w 119\nL1w 120\nk6 127\nk6 128\nk6w 119\nk6w 120\nil 127\nil 128\nilw 119\nilw 120\n" | run_wave "$OUT" 12 20 4000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
n=$(ls "$OUT"/*_1[12][0-9]/*_keep.json 2>/dev/null | wc -l)
[ "$n" = 12 ] || { STATUS="FAILED: $n of 12 keep files"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: Item 31 finished"
