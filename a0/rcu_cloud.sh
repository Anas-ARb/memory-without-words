#!/bin/bash
# RCU (owner queue 2026-11-08 Item 13 line 8, audits/2026-11-08_line8_update_declared.md): update on recall, options A and C, arm g66d50 with
# the memory-level gate, world 1001, exact stream. Phase 1: 8 flag-off jobs (seeds 115 to 122) saving the day-5 state (must equal D50 arm a).
# Phase 2: 32 resumed jobs = 8 seeds x {A, C} x {bite, danger}. Results: results/rcu/ (phase 1 in results/rcu/save/).
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/rcu"
mkdir -p "$OUT/save"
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
TAG="r6a_q10_q5_q6_a36_cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_mm"
BASE_ARGS="--kind r6a --trigger d36a --cf g66d50 --cap 12 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --memory-gate"
# 1% smoke: save the day-1 state, resume with option A
env NEURA_SAVE_STATE=1 "$PY" -m a0.d47 job $BASE_ARGS --seed 115 --scale 0.01 --out "$OUT/smoke" > "$OUT/smoke_save.log" 2>&1 || { STATUS="FAILED: smoke save"; exit 6; }
env NEURA_LOAD_STATE="$OUT/smoke/${TAG}_s115_smoke_state_d1.pkl" "$PY" -m a0.d47 job $BASE_ARGS --seed 115 --scale 0.01 --rcu A:bite --out "$OUT/smoke_a" > "$OUT/smoke_a.log" 2>&1 || { STATUS="FAILED: smoke resume"; exit 6; }
[ -z "$(ls "$OUT"/smoke_a/*_state_d*.pkl 2>/dev/null)" ] || { STATUS="FAILED: a resumed job saved a state"; exit 6; }
say "guard and smokes passed; phase 1: 8 save jobs"
job_cmd() { case "$1" in
  s) echo "env NEURA_SAVE_STATE=5 $PY -m a0.d47 job $BASE_ARGS --seed $2 --out $OUT/save";;
  Ab) echo "env NEURA_LOAD_STATE=$OUT/save/${TAG}_s$2_state_d5.pkl $PY -m a0.d47 job $BASE_ARGS --seed $2 --rcu A:bite --out $OUT";;
  Ad) echo "env NEURA_LOAD_STATE=$OUT/save/${TAG}_s$2_state_d5.pkl $PY -m a0.d47 job $BASE_ARGS --seed $2 --rcu A:danger --out $OUT";;
  Cb) echo "env NEURA_LOAD_STATE=$OUT/save/${TAG}_s$2_state_d5.pkl $PY -m a0.d47 job $BASE_ARGS --seed $2 --rcu C:bite --out $OUT";;
  Cd) echo "env NEURA_LOAD_STATE=$OUT/save/${TAG}_s$2_state_d5.pkl $PY -m a0.d47 job $BASE_ARGS --seed $2 --rcu C:danger --out $OUT";;
  o) echo "env NEURA_LOAD_STATE=$OUT/save/${TAG}_s$2_state_d5.pkl $PY -m a0.d47 job $BASE_ARGS --seed $2 --out $OUT/roff";; esac; }
for s in 115 116 117 118 119 120 121 122; do echo "s $s"; done | run_wave "$OUT/save" 8 20 2000 > "$OUT/wave1.log" 2>&1 || { STATUS="FAILED: phase 1 $(tail -n 1 "$OUT/wave1.log")"; exit 4; }
n=$(ls "$OUT"/save/${TAG}_s1[0-9][0-9]_state_d5.pkl 2>/dev/null | wc -l)
[ "$n" = 8 ] || { STATUS="FAILED: $n of 8 states"; exit 4; }
say "phase 1 done; phase 2a: seed 115 resumed flag off, A:bite, C:bite"
mkdir -p "$OUT/roff"
printf "o 115\nAb 115\nCb 115\n" | run_wave "$OUT" 3 10 4000 > "$OUT/wave2a.log" 2>&1 || { STATUS="FAILED: phase 2a $(tail -n 1 "$OUT/wave2a.log")"; exit 4; }
"$PY" -m a0.bitid_cmp "$OUT/save" "$OUT/roff" "${TAG}_s115" > "$OUT/resume_off_bitid.json" 2>&1 || { STATUS="FAILED: flag-off resume differs from the save run"; exit 9; }
say "phase 2a passed (flag-off resume identical); phase 2: the other 30 resumed jobs"
{ for s in 115 116 117 118 119 120 121 122; do for a in Ab Ad Cb Cd; do [ "$s" = 115 ] && { [ "$a" = Ab ] || [ "$a" = Cb ]; } && continue; echo "$a $s"; done; done; } | run_wave "$OUT" 16 30 4000 > "$OUT/wave2.log" 2>&1 || { STATUS="FAILED: phase 2 $(tail -n 1 "$OUT/wave2.log")"; exit 4; }
n=$(ls "$OUT"/${TAG}_rcu*_s1[0-9][0-9].json 2>/dev/null | wc -l)
[ "$n" = 32 ] || { STATUS="FAILED: $n of 32 result files"; exit 4; }
find "$OUT" -name "*_state_d*.pkl" -delete               # states are about 1.2 GB each and rebuilt on demand (bit-identical); results and logs are kept
[ -z "$(find "$OUT" -name '*_state_d*.pkl')" ] || { STATUS="FAILED: state files left before fetch"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log "$OUT"/save/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: RCU finished"
