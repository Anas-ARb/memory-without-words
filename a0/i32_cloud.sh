#!/bin/bash
# Item 32 (audits/2026-11-10_item32_declared.md): line 8 on L1 (CA3i x 2.0). Phase 1 save at day 5 on 9 seeds of both worlds (+ g1 w1001 119),
# phase 2a flag-off resume identity (w1001 119), phase 2 resumed recalls P/C/A x bite/danger (54) + g1 under A (1).
# States are deleted only after a clean finish (no EXIT trap deletes them). Save and resume run on this one commit (STATE_COMMIT).
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i32"
mkdir -p "$OUT/save" "$OUT/roff" "$OUT/rcu"
[ -f "$OUT/DONE" ] && { echo "finished attempt present: refusing"; exit 1; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
export NEURA_WORLD_DIR="$REPO/results/worlds"
say() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }
STATUS="started"
finish() { rc=$?; [ "$STATUS" = "started" ] && STATUS="FAILED: exit $rc (states kept)"; echo "$STATUS" > "$OUT/STATUS"; say "STATUS: $STATUS"; date -u > "$OUT/DONE"; }
trap finish EXIT
VENV="$REPO/build/venv-s10c"; PY="$VENV/bin/python"
UV="$(command -v uv || true)"; [ -z "$UV" ] && [ -x /root/.local/bin/uv ] && UV=/root/.local/bin/uv
if [ ! -x "$PY" ]; then if [ -n "$UV" ]; then "$UV" venv --python 3.11 "$VENV"; else python3 -m venv "$VENV"; fi; fi
if [ -n "$UV" ]; then "$UV" pip install --python "$PY" -q -r requirements.txt; else "$PY" -m pip install -q -r requirements.txt; fi
export PY OUT
"$PY" -m a0.d36 check-gen > "$OUT/check_gen.log" 2>&1 || { STATUS="FAILED: check-gen"; exit 3; }
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 guard"; exit 8; }
cat "$REPO/COMMIT" > "$OUT/STATE_COMMIT" 2>/dev/null || echo unknown > "$OUT/STATE_COMMIT"
source "$REPO/a0/wave_lib.sh"
COM="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7 --w-ca3i-ca3 6.0"
B1="$COM --world 1001 --cf g66d50"
B7="$COM --world 1170 --cf g66d50"
BG="$COM --world 1001 --cf g1 --ref-arm g66d50"
T1="r6a_q10_q5_q6_a36_cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_dge3_dgicore1.7_dgghardp5g6_ii6"
T7="r6a_q10_q5_q6_a36_cfg66d50_w1170_d5_pc1_rp_il_tcs3_c30_cap12_dge3_dgicore1.7_dgghardp5g6_ii6"
TG="r6a_q10_q5_q6_a36_cfg1_w1001_d5_pc1_rp_il_tcs3_c30_cap12_refg66d50_dge3_dgicore1.7_dgghardp5g6_ii6"
job_cmd() {   # tokens: s1/s7/sg (save: w1001, w1170, g1 w1001), o1 (flag-off resume w1001), [PCA][bd]1 / [PCA][bd]7 (recall w1001/w1170), Ag (g1 under A, bite)
  local t=$1 s=$2
  case "$t" in
    s1) echo "env NEURA_SAVE_STATE=5 $PY -m a0.d47 job $B1 --seed $s --out $OUT/save";;
    s7) echo "env NEURA_SAVE_STATE=5 $PY -m a0.d47 job $B7 --seed $s --out $OUT/save";;
    sg) echo "env NEURA_SAVE_STATE=5 $PY -m a0.d47 job $BG --seed $s --out $OUT/save";;
    o1) echo "env NEURA_LOAD_STATE=$OUT/save/${T1}_s${s}_state_d5.pkl $PY -m a0.d47 job $B1 --seed $s --out $OUT/roff";;
    Ag) echo "env NEURA_LOAD_STATE=$OUT/save/${TG}_s${s}_state_d5.pkl $PY -m a0.d47 job $BG --seed $s --rcu A:bite --out $OUT/rcu";;
    [PCA][bd][17]) mode=${t:0:1}; mem=$([ "${t:1:1}" = b ] && echo bite || echo danger)
       if [ "${t:2:1}" = 1 ]; then echo "env NEURA_LOAD_STATE=$OUT/save/${T1}_s${s}_state_d5.pkl $PY -m a0.d47 job $B1 --seed $s --rcu $mode:$mem --out $OUT/rcu"
       else echo "env NEURA_LOAD_STATE=$OUT/save/${T7}_s${s}_state_d5.pkl $PY -m a0.d47 job $B7 --seed $s --rcu $mode:$mem --out $OUT/rcu"; fi;; esac; }
# 1% smoke on the server from this clean export (the PC was below 4 GB free; owner rule 2026-11-09 08:31): save at day 1, resume with A:bite
env NEURA_SAVE_STATE=1 "$PY" -m a0.d47 job $B1 --seed 119 --scale 0.01 --out "$OUT/smoke" > "$OUT/smoke_save.log" 2>&1 || { STATUS="FAILED: smoke save"; exit 6; }
env NEURA_LOAD_STATE="$OUT/smoke/${T1}_s119_smoke_state_d1.pkl" "$PY" -m a0.d47 job $B1 --seed 119 --scale 0.01 --rcu A:bite --out "$OUT/smoke_A" > "$OUT/smoke_A.log" 2>&1 || { STATUS="FAILED: smoke resume"; exit 6; }
"$PY" -m a0.d47 job $B7 --seed 116 --scale 0.01 --out "$OUT/smoke_w" > "$OUT/smoke_w.log" 2>&1 || { STATUS="FAILED: smoke world 1170"; exit 6; }
grep -q Traceback "$OUT"/smoke_*.log && { STATUS="FAILED: smoke traceback"; exit 6; }
rm -f "$OUT"/smoke/*_state_d*.pkl
say "guard and server smokes passed; phase 1: 10 saves"
printf "s1 119\ns1 125\ns1 126\ns1 127\ns1 128\ns7 116\ns7 117\ns7 119\ns7 120\nsg 119\n" | run_wave "$OUT" 10 20 4000 > "$OUT/wave1.log" 2>&1 || { STATUS="FAILED: phase 1 $(tail -n 1 "$OUT/wave1.log") (states kept)"; exit 4; }
n=$(ls "$OUT"/save/*_state_d5.pkl 2>/dev/null | wc -l)
[ "$n" = 10 ] || { STATUS="FAILED: $n of 10 states (states kept)"; exit 4; }
say "phase 1 done; phase 2a: flag-off resume identity on w1001 119"
printf "o1 119\n" | run_wave "$OUT" 1 10 4000 > "$OUT/wave2a.log" 2>&1 || { STATUS="FAILED: phase 2a (states kept)"; exit 4; }
"$PY" -m a0.bitid_cmp "$OUT/save" "$OUT/roff" "${T1}_s119" > "$OUT/resume_off_bitid.json" 2>&1 || { STATUS="FAILED: flag-off resume differs (states kept)"; exit 9; }
say "phase 2a passed; phase 2: 55 resumed recalls, 12 at once"
{ for s in 119 125 126 127 128; do for a in Pb Pd Cb Cd Ab Ad; do echo "${a}1 $s"; done; done
  for s in 116 117 119 120; do for a in Pb Pd Cb Cd Ab Ad; do echo "${a}7 $s"; done; done
  echo "Ag 119"; } | run_wave "$OUT" 12 10 4000 > "$OUT/wave2.log" 2>&1 || { STATUS="FAILED: phase 2 $(tail -n 1 "$OUT/wave2.log") (states kept)"; exit 4; }
n=$(ls "$OUT"/rcu/*_keep.json 2>/dev/null | wc -l)
[ "$n" = 55 ] || { STATUS="FAILED: $n of 55 recall keep files (states kept)"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback (states kept)"; exit 5; fi
find "$OUT" -name "*_state_d*.pkl" -delete
STATUS="DONE: Item 32 finished (states removed)"
