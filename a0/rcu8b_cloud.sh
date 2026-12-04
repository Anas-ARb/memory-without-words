#!/bin/bash
# RCU line 8b (owner queue 2026-11-08 Item 13, audits/2026-11-08_line8b_declared.md): update on recall, arms P (D36a plateau chance) and
# I (A plus iLTD), arm g66d50 with the memory-level gate, world 1001, exact stream. Phase 1: 8 flag-off save jobs (must equal D50 arm a).
# Phase 2: 32 resumed jobs = 8 seeds x {P, I} x {bite, danger}. Results: results/rcu8b/ (phase 1 in results/rcu8b/save/).
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/rcu8b"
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
# 1% smokes: save the day-1 state, resume with arms P and I
env NEURA_SAVE_STATE=1 "$PY" -m a0.d47 job $BASE_ARGS --seed 115 --scale 0.01 --out "$OUT/smoke" > "$OUT/smoke_save.log" 2>&1 || { STATUS="FAILED: smoke save"; exit 6; }
env NEURA_LOAD_STATE="$OUT/smoke/${TAG}_s115_smoke_state_d1.pkl" "$PY" -m a0.d47 job $BASE_ARGS --seed 115 --scale 0.01 --rcu P:bite --out "$OUT/smoke_p" > "$OUT/smoke_p.log" 2>&1 || { STATUS="FAILED: smoke resume P"; exit 6; }
env NEURA_LOAD_STATE="$OUT/smoke/${TAG}_s115_smoke_state_d1.pkl" "$PY" -m a0.d47 job $BASE_ARGS --seed 115 --scale 0.01 --rcu I:bite --out "$OUT/smoke_i" > "$OUT/smoke_i.log" 2>&1 || { STATUS="FAILED: smoke resume I"; exit 6; }
[ -z "$(ls "$OUT"/smoke_p/*_state_d*.pkl "$OUT"/smoke_i/*_state_d*.pkl 2>/dev/null)" ] || { STATUS="FAILED: a resumed job saved a state"; exit 6; }
say "guard and smokes passed; phase 1: 8 save jobs"
job_cmd() { case "$1" in
  s) echo "env NEURA_SAVE_STATE=5 $PY -m a0.d47 job $BASE_ARGS --seed $2 --out $OUT/save";;
  Pb) echo "env NEURA_LOAD_STATE=$OUT/save/${TAG}_s$2_state_d5.pkl $PY -m a0.d47 job $BASE_ARGS --seed $2 --rcu P:bite --out $OUT";;
  Pd) echo "env NEURA_LOAD_STATE=$OUT/save/${TAG}_s$2_state_d5.pkl $PY -m a0.d47 job $BASE_ARGS --seed $2 --rcu P:danger --out $OUT";;
  Ib) echo "env NEURA_LOAD_STATE=$OUT/save/${TAG}_s$2_state_d5.pkl $PY -m a0.d47 job $BASE_ARGS --seed $2 --rcu I:bite --out $OUT";;
  Id) echo "env NEURA_LOAD_STATE=$OUT/save/${TAG}_s$2_state_d5.pkl $PY -m a0.d47 job $BASE_ARGS --seed $2 --rcu I:danger --out $OUT";;
  o) echo "env NEURA_LOAD_STATE=$OUT/save/${TAG}_s$2_state_d5.pkl $PY -m a0.d47 job $BASE_ARGS --seed $2 --out $OUT/roff";; esac; }
for s in 115 116 117 118 119 120 121 122; do echo "s $s"; done | run_wave "$OUT/save" 8 20 2000 > "$OUT/wave1.log" 2>&1 || { STATUS="FAILED: phase 1 $(tail -n 1 "$OUT/wave1.log")"; exit 4; }
n=$(ls "$OUT"/save/${TAG}_s1[0-9][0-9]_state_d5.pkl 2>/dev/null | wc -l)
[ "$n" = 8 ] || { STATUS="FAILED: $n of 8 states"; exit 4; }
say "phase 1 done; phase 2a: seed 115 resumed flag off, P:bite, I:bite"
mkdir -p "$OUT/roff"
printf "o 115\nPb 115\nIb 115\n" | run_wave "$OUT" 3 10 4000 > "$OUT/wave2a.log" 2>&1 || { STATUS="FAILED: phase 2a $(tail -n 1 "$OUT/wave2a.log")"; exit 4; }
"$PY" -m a0.bitid_cmp "$OUT/save" "$OUT/roff" "${TAG}_s115" > "$OUT/resume_off_bitid.json" 2>&1 || { STATUS="FAILED: flag-off resume differs from the save run"; exit 9; }
say "phase 2a passed (flag-off resume identical); phase 2: the other 30 resumed jobs"
{ for s in 115 116 117 118 119 120 121 122; do for a in Pb Pd Ib Id; do [ "$s" = 115 ] && { [ "$a" = Pb ] || [ "$a" = Ib ]; } && continue; echo "$a $s"; done; done; } | run_wave "$OUT" 16 30 4000 > "$OUT/wave2.log" 2>&1 || { STATUS="FAILED: phase 2 $(tail -n 1 "$OUT/wave2.log")"; exit 4; }
n=$(ls "$OUT"/${TAG}_rcu*_s1[0-9][0-9].json 2>/dev/null | wc -l)
[ "$n" = 32 ] || { STATUS="FAILED: $n of 32 result files"; exit 4; }
find "$OUT" -name "*_state_d*.pkl" -delete               # states are about 1.2 GB each and rebuilt on demand (bit-identical); results and logs are kept
[ -z "$(find "$OUT" -name '*_state_d*.pkl')" ] || { STATUS="FAILED: state files left before fetch"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log "$OUT"/save/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: RCU 8b finished"
