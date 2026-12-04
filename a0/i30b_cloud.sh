#!/bin/bash
# Item 30b (audits/2026-11-10_item30b_declared.md): level levers for G2 on K6. L1 CA3i x 2.0 (--w-ca3i-ca3 6.0), L2 DG core dose 1.4,
# L3 both, on w1001 119, w1170 116/117 (failed G2) and unseen w1001 125/126 (with IL and K6 references), g1 per lever on w1001 119.
# A 1-day check of L3 first. At most 12 jobs at once. Results: results/i30b/<arm>_<seed>.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i30b"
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
COM="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-gate hard:p5:g6"
K6="--dg-instruct core:1.7 --w-ca3i-ca3 4.5"
L1="--dg-instruct core:1.7 --w-ca3i-ca3 6.0"
L2="--dg-instruct core:1.4 --w-ca3i-ca3 4.5"
L3="--dg-instruct core:1.4 --w-ca3i-ca3 6.0"
"$PY" -m a0.d47 job $COM --days 1 $L3 --world 1001 --cf g66d50 --seed 119 --out "$OUT/chk" > "$OUT/chk.log" 2>&1 || { STATUS="FAILED: 1-day check"; exit 6; }
grep -q Traceback "$OUT/chk.log" && { STATUS="FAILED: 1-day check traceback"; exit 6; }
job_cmd() {   # arm tokens: L1/L2/L3 (w1001), L1w/L2w/L3w (w1170), k6 (w1001), il (w1001 IL reference), g1/g2/g3 (g1 control per lever, w1001)
  case "$1" in
    L1) echo "$PY -m a0.d47 job $COM $L1 --world 1001 --cf g66d50 --seed $2 --out $OUT/L1_$2";;
    L2) echo "$PY -m a0.d47 job $COM $L2 --world 1001 --cf g66d50 --seed $2 --out $OUT/L2_$2";;
    L3) echo "$PY -m a0.d47 job $COM $L3 --world 1001 --cf g66d50 --seed $2 --out $OUT/L3_$2";;
    L1w) echo "$PY -m a0.d47 job $COM $L1 --world 1170 --cf g66d50 --seed $2 --out $OUT/L1w_$2";;
    L2w) echo "$PY -m a0.d47 job $COM $L2 --world 1170 --cf g66d50 --seed $2 --out $OUT/L2w_$2";;
    L3w) echo "$PY -m a0.d47 job $COM $L3 --world 1170 --cf g66d50 --seed $2 --out $OUT/L3w_$2";;
    k6) echo "$PY -m a0.d47 job $COM $K6 --world 1001 --cf g66d50 --seed $2 --out $OUT/k6_$2";;
    il) echo "$PY -m a0.d47 job --kind r6a --trigger d36a --cf g66 --world 1001 --days 5 --rp --iltd --pc1 --seed $2 --out $OUT/il_$2";;
    g1) echo "$PY -m a0.d47 job $COM $L1 --world 1001 --cf g1 --ref-arm g66d50 --seed $2 --out $OUT/g1_$2";;
    g2) echo "$PY -m a0.d47 job $COM $L2 --world 1001 --cf g1 --ref-arm g66d50 --seed $2 --out $OUT/g2_$2";;
    g3) echo "$PY -m a0.d47 job $COM $L3 --world 1001 --cf g1 --ref-arm g66d50 --seed $2 --out $OUT/g3_$2";; esac; }
say "guard and 1-day check passed; 22 jobs, at most 12 at once"
{ for a in L1 L2 L3; do echo "$a 119"; echo "${a}w 116"; echo "${a}w 117"; echo "$a 125"; echo "$a 126"; done
  echo "il 125"; echo "il 126"; echo "k6 125"; echo "k6 126"; echo "g1 119"; echo "g2 119"; echo "g3 119"; } | run_wave "$OUT" 12 20 4000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
n=$(ls "$OUT"/*_1[12][0-9]/*_keep.json 2>/dev/null | wc -l)
[ "$n" = 22 ] || { STATUS="FAILED: $n of 22 keep files"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: Item 30b finished"
