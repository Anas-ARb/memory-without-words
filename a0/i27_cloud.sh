#!/bin/bash
# Item 27b (owner queue 2026-11-09 17:35 / 17:15, audits/2026-11-09_item27_declared.md): on the label-free arms K6 (reference) and K5 (on record):
# IL references for seeds 119, 120 (world 1001); line 8 (update on recall: save at day 5, flag-off resume identity on seed 115, resumed recall
# P and C for bite and danger, seeds 115 to 122); line 9 (world 1170, seeds 115 to 122, g1 controls 115 to 118). The recall window uses the
# label-free gate (a0/rcu.py with --dg-gate). Results: results/i27/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i27"
mkdir -p "$OUT"
[ -f "$OUT/DONE" ] && { echo "finished attempt present: refusing"; exit 1; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
export NEURA_WORLD_DIR="$REPO/results/worlds"
say() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }
STATUS="started"
finish() { rc=$?; find "$OUT" -name "*_state_d*.pkl" -delete 2>/dev/null; [ "$STATUS" = "started" ] && STATUS="FAILED: exit $rc"; echo "$STATUS" > "$OUT/STATUS"; say "STATUS: $STATUS"; date -u > "$OUT/DONE"; }
trap finish EXIT
VENV="$REPO/build/venv-s10c"; PY="$VENV/bin/python"
UV="$(command -v uv || true)"; [ -z "$UV" ] && [ -x /root/.local/bin/uv ] && UV=/root/.local/bin/uv
if [ ! -x "$PY" ]; then if [ -n "$UV" ]; then "$UV" venv --python 3.11 "$VENV"; else python3 -m venv "$VENV"; fi; fi
if [ -n "$UV" ]; then "$UV" pip install --python "$PY" -q -r requirements.txt; else "$PY" -m pip install -q -r requirements.txt; fi
export PY OUT
"$PY" -m a0.d36 check-gen > "$OUT/check_gen.log" 2>&1 || { STATUS="FAILED: check-gen"; exit 3; }
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 guard"; exit 8; }
source "$REPO/a0/wave_lib.sh"
DG="--dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 4.5"
COM="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30"
B6="$COM --world 1001 --cf g66d50 $DG --dg-gate hard:p5:g6"
B5="$COM --world 1001 --cf g66d50 $DG --dg-gate hard:p5:g5"
TAG6="r6a_q10_q5_q6_a36_cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_dge3_dgicore1.7_dgghardp5g6_ii4.5"
TAG5="r6a_q10_q5_q6_a36_cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_dge3_dgicore1.7_dgghardp5g5_ii4.5"
mkdir -p "$OUT/k6/save" "$OUT/k5/save" "$OUT/k6/roff" "$OUT/k5/roff" "$OUT/w1170" "$OUT/il"
# 1% smokes: K6 save at day 1, resumed with the label-free recall (P and C); world 1170 K6; IL
env NEURA_SAVE_STATE=1 "$PY" -m a0.d47 job $B6 --seed 115 --scale 0.01 --out "$OUT/smoke" > "$OUT/smoke_save.log" 2>&1 || { STATUS="FAILED: smoke save"; exit 6; }
for m in P:bite C:danger; do
  env NEURA_LOAD_STATE="$OUT/smoke/${TAG6}_s115_smoke_state_d1.pkl" "$PY" -m a0.d47 job $B6 --seed 115 --scale 0.01 --rcu $m --out "$OUT/smoke_${m%%:*}" > "$OUT/smoke_${m%%:*}.log" 2>&1 || { STATUS="FAILED: smoke resume $m"; exit 6; }
done
"$PY" -m a0.d47 job ${COM} --world 1170 --cf g66d50 $DG --dg-gate hard:p5:g6 --seed 115 --scale 0.01 --out "$OUT/smoke_w" > "$OUT/smoke_w.log" 2>&1 || { STATUS="FAILED: smoke world 1170"; exit 6; }
say "guard and smokes passed; phase 1: 42 full runs, 11 at a time, saves interleaved"
job_cmd() { case "$1" in
  s6) echo "env NEURA_SAVE_STATE=5 $PY -m a0.d47 job $B6 --seed $2 --out $OUT/k6/save";;
  s5) echo "env NEURA_SAVE_STATE=5 $PY -m a0.d47 job $B5 --seed $2 --out $OUT/k5/save";;
  w6) echo "$PY -m a0.d47 job $COM --world 1170 --cf g66d50 $DG --dg-gate hard:p5:g6 --seed $2 --out $OUT/w1170";;
  w5) echo "$PY -m a0.d47 job $COM --world 1170 --cf g66d50 $DG --dg-gate hard:p5:g5 --seed $2 --out $OUT/w1170";;
  g6) echo "$PY -m a0.d47 job $COM --world 1170 --cf g1 --ref-arm g66d50 $DG --dg-gate hard:p5:g6 --seed $2 --out $OUT/w1170";;
  g5) echo "$PY -m a0.d47 job $COM --world 1170 --cf g1 --ref-arm g66d50 $DG --dg-gate hard:p5:g5 --seed $2 --out $OUT/w1170";;
  il) echo "$PY -m a0.d47 job --kind r6a --trigger d36a --cf g66 --world 1001 --days 5 --rp --iltd --pc1 --seed $2 --out $OUT/il";;
  o6) echo "env NEURA_LOAD_STATE=$OUT/k6/save/${TAG6}_s$2_state_d5.pkl $PY -m a0.d47 job $B6 --seed $2 --out $OUT/k6/roff";;
  o5) echo "env NEURA_LOAD_STATE=$OUT/k5/save/${TAG5}_s$2_state_d5.pkl $PY -m a0.d47 job $B5 --seed $2 --out $OUT/k5/roff";;
  P6b|P6d|C6b|C6d) mode=${1:0:1}; mem=$([ "${1:2:1}" = b ] && echo bite || echo danger)
     echo "env NEURA_LOAD_STATE=$OUT/k6/save/${TAG6}_s$2_state_d5.pkl $PY -m a0.d47 job $B6 --seed $2 --rcu $mode:$mem --out $OUT/k6";;
  P5b|P5d|C5b|C5d) mode=${1:0:1}; mem=$([ "${1:2:1}" = b ] && echo bite || echo danger)
     echo "env NEURA_LOAD_STATE=$OUT/k5/save/${TAG5}_s$2_state_d5.pkl $PY -m a0.d47 job $B5 --seed $2 --rcu $mode:$mem --out $OUT/k5";; esac; }
{ for s in 115 116 117 118 119 120 121 122; do echo "s6 $s"; echo "w6 $s"; echo "s5 $s"; echo "w5 $s"; done
  for s in 115 116 117 118; do echo "g6 $s"; echo "g5 $s"; done
  echo "il 119"; echo "il 120"; } | run_wave "$OUT" 11 20 4000 > "$OUT/wave1.log" 2>&1 || { STATUS="FAILED: phase 1 $(tail -n 1 "$OUT/wave1.log")"; exit 4; }
n6=$(ls "$OUT"/k6/save/${TAG6}_s1[0-9][0-9]_state_d5.pkl 2>/dev/null | wc -l); n5=$(ls "$OUT"/k5/save/${TAG5}_s1[0-9][0-9]_state_d5.pkl 2>/dev/null | wc -l)
[ "$n6" = 8 ] && [ "$n5" = 8 ] || { STATUS="FAILED: states K6 $n6 / K5 $n5 of 8"; exit 4; }
say "phase 1 done; phase 2a: flag-off resume identity on seed 115 (both arms)"
printf "o6 115\no5 115\n" | run_wave "$OUT" 2 10 4000 > "$OUT/wave2a.log" 2>&1 || { STATUS="FAILED: phase 2a $(tail -n 1 "$OUT/wave2a.log")"; exit 4; }
"$PY" -m a0.bitid_cmp "$OUT/k6/save" "$OUT/k6/roff" "${TAG6}_s115" > "$OUT/k6_resume_off_bitid.json" 2>&1 || { STATUS="FAILED: K6 flag-off resume differs from the save run"; exit 9; }
"$PY" -m a0.bitid_cmp "$OUT/k5/save" "$OUT/k5/roff" "${TAG5}_s115" > "$OUT/k5_resume_off_bitid.json" 2>&1 || { STATUS="FAILED: K5 flag-off resume differs from the save run"; exit 9; }
say "phase 2a passed; phase 2: 64 resumed recall jobs"
{ for s in 115 116 117 118 119 120 121 122; do for a in P6b P6d C6b C6d P5b P5d C5b C5d; do echo "$a $s"; done; done; } | run_wave "$OUT" 11 10 4000 > "$OUT/wave2.log" 2>&1 || { STATUS="FAILED: phase 2 $(tail -n 1 "$OUT/wave2.log")"; exit 4; }
find "$OUT" -name "*_state_d*.pkl" -delete
[ -z "$(find "$OUT" -name '*_state_d*.pkl')" ] || { STATUS="FAILED: state files left before fetch"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: Item 27b finished"
