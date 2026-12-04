#!/bin/bash
# Item 27b follow-up (audits/2026-11-10_item27f_declared.md): the 64 resumed recall jobs that the i27 money cap cut (01:21 2026-11-10).
# Phase 1 and the flag-off resume identity (phase 2a) of i27 passed; the 16 day-5 states were kept as hard links in /srv/PP/i27_states
# (k6, k5) and travel in the neura-1 snapshot. Same commands as a0/i27_cloud.sh phase 2, output in results/i27f/k6 and k5.
# Unlike i27, no EXIT trap deletes states: they are removed only after a clean finish (all 64 keep files, no traceback).
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i27f"
ST=/srv/PP/i27_states
mkdir -p "$OUT/k6" "$OUT/k5"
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
DG="--dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 4.5"
COM="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30"
B6="$COM --world 1001 --cf g66d50 $DG --dg-gate hard:p5:g6"
B5="$COM --world 1001 --cf g66d50 $DG --dg-gate hard:p5:g5"
TAG6="r6a_q10_q5_q6_a36_cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_dge3_dgicore1.7_dgghardp5g6_ii4.5"
TAG5="r6a_q10_q5_q6_a36_cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_dge3_dgicore1.7_dgghardp5g5_ii4.5"
n6=$(ls "$ST"/k6/${TAG6}_s1[0-9][0-9]_state_d5.pkl 2>/dev/null | wc -l); n5=$(ls "$ST"/k5/${TAG5}_s1[0-9][0-9]_state_d5.pkl 2>/dev/null | wc -l)
[ "$n6" = 8 ] && [ "$n5" = 8 ] || { STATUS="FAILED: kept states K6 $n6 / K5 $n5 of 8"; exit 4; }
# 1% smoke of the resumed recall path on this server: save at day 1, resume with the label-free recall (P bite)
env NEURA_SAVE_STATE=1 "$PY" -m a0.d47 job $B6 --seed 115 --scale 0.01 --out "$OUT/smoke" > "$OUT/smoke_save.log" 2>&1 || { STATUS="FAILED: smoke save"; exit 6; }
env NEURA_LOAD_STATE="$OUT/smoke/${TAG6}_s115_smoke_state_d1.pkl" "$PY" -m a0.d47 job $B6 --seed 115 --scale 0.01 --rcu P:bite --out "$OUT/smoke_P" > "$OUT/smoke_P.log" 2>&1 || { STATUS="FAILED: smoke resume"; exit 6; }
grep -q Traceback "$OUT"/smoke_*.log && { STATUS="FAILED: smoke traceback"; exit 6; }
rm -f "$OUT"/smoke/*_state_d*.pkl
job_cmd() { mode=${1:0:1}; mem=$([ "${1:2:1}" = b ] && echo bite || echo danger); case "${1:1:1}" in
  6) echo "env NEURA_LOAD_STATE=$ST/k6/${TAG6}_s$2_state_d5.pkl $PY -m a0.d47 job $B6 --seed $2 --rcu $mode:$mem --out $OUT/k6";;
  5) echo "env NEURA_LOAD_STATE=$ST/k5/${TAG5}_s$2_state_d5.pkl $PY -m a0.d47 job $B5 --seed $2 --rcu $mode:$mem --out $OUT/k5";; esac; }
say "states and smoke passed; 64 resumed recall jobs, at most 12 at once"
{ for s in 115 116 117 118 119 120 121 122; do for a in P6b P6d C6b C6d P5b P5d C5b C5d; do echo "$a $s"; done; done; } | run_wave "$OUT" 12 10 4000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
n=$(ls "$OUT"/k6/*_keep.json "$OUT"/k5/*_keep.json 2>/dev/null | wc -l)
[ "$n" = 64 ] || { STATUS="FAILED: $n of 64 keep files (states kept)"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback (states kept)"; exit 5; fi
rm -rf "$ST"
STATUS="DONE: Item 27b follow-up finished (states removed)"
