#!/bin/bash
# Item 33b (audits/2026-11-10_item33_declared.md): intermediate recall dose B (30 plateau cells) on L1. Code identity first (1% save + resume
# under P and C, old commit b0b51ee vs this commit, in /srv/PP/cpm_old), then 9 saves at day 5 and 18 B recalls. States deleted only after a
# clean finish (no EXIT trap deletes them). Save and resume on this one commit (STATE_COMMIT).
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OLD=/srv/PP/cpm_old
cd "$REPO"
OUT="$REPO/results/i33b"
mkdir -p "$OUT/save" "$OUT/rcu" "$OUT/id"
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
COM="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7 --w-ca3i-ca3 6.0"
B1="$COM --world 1001 --cf g66d50"
B7="$COM --world 1170 --cf g66d50"
T1="r6a_q10_q5_q6_a36_cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_dge3_dgicore1.7_dgghardp5g6_ii6"
T7="r6a_q10_q5_q6_a36_cfg66d50_w1170_d5_pc1_rp_il_tcs3_c30_cap12_dge3_dgicore1.7_dgghardp5g6_ii6"
# code identity: old (b0b51ee) vs new, 1% save at day 1 then resume under P:bite and C:bite
for tree in old new; do
  D=$([ $tree = old ] && echo "$OLD" || echo "$REPO")
  (cd "$D" && env NEURA_WORLD_DIR="$REPO/results/worlds" NEURA_SAVE_STATE=1 "$PY" -m a0.d47 job $B1 --seed 119 --scale 0.01 --out "$OUT/id/${tree}_save" > "$OUT/id/${tree}_save.log" 2>&1) || { STATUS="FAILED: identity save ($tree)"; exit 6; }
  for m in P C; do
    (cd "$D" && env NEURA_WORLD_DIR="$REPO/results/worlds" NEURA_LOAD_STATE="$OUT/id/${tree}_save/${T1}_s119_smoke_state_d1.pkl" "$PY" -m a0.d47 job $B1 --seed 119 --scale 0.01 --rcu $m:bite --out "$OUT/id/${tree}_$m" > "$OUT/id/${tree}_$m.log" 2>&1) || { STATUS="FAILED: identity resume $m ($tree)"; exit 6; }
  done
done
for m in P C; do
  pfx="$(ls "$OUT/id/old_$m" | grep _keep.json | head -1 | sed 's/_keep.json//')"
  [ -n "$pfx" ] || { STATUS="FAILED: identity: no keep file under $m"; exit 9; }
  "$PY" -m a0.bitid_cmp "$OUT/id/old_$m" "$OUT/id/new_$m" "$pfx" > "$OUT/id/bitid_$m.json" 2>&1 || { STATUS="FAILED: code identity differs under $m"; exit 9; }
done
grep -q Traceback "$OUT"/id/*.log && { STATUS="FAILED: identity traceback"; exit 6; }
find "$OUT/id" -name "*_state_d*.pkl" -delete
source "$REPO/a0/wave_lib.sh"
job_cmd() { local t=$1 s=$2
  case "$t" in
    s1) echo "env NEURA_SAVE_STATE=5 $PY -m a0.d47 job $B1 --seed $s --out $OUT/save";;
    s7) echo "env NEURA_SAVE_STATE=5 $PY -m a0.d47 job $B7 --seed $s --out $OUT/save";;
    Bb1|Bd1) mem=$([ "${t:1:1}" = b ] && echo bite || echo danger); echo "env NEURA_LOAD_STATE=$OUT/save/${T1}_s${s}_state_d5.pkl $PY -m a0.d47 job $B1 --seed $s --rcu B:$mem --out $OUT/rcu";;
    Bb7|Bd7) mem=$([ "${t:1:1}" = b ] && echo bite || echo danger); echo "env NEURA_LOAD_STATE=$OUT/save/${T7}_s${s}_state_d5.pkl $PY -m a0.d47 job $B7 --seed $s --rcu B:$mem --out $OUT/rcu";; esac; }
say "guard and code identity passed; phase 1: 9 saves"
printf "s1 119\ns1 125\ns1 126\ns1 127\ns1 128\ns7 116\ns7 117\ns7 119\ns7 120\n" | run_wave "$OUT" 9 20 4000 > "$OUT/wave1.log" 2>&1 || { STATUS="FAILED: phase 1 $(tail -n 1 "$OUT/wave1.log") (states kept)"; exit 4; }
n=$(ls "$OUT"/save/*_state_d5.pkl 2>/dev/null | wc -l)
[ "$n" = 9 ] || { STATUS="FAILED: $n of 9 states (states kept)"; exit 4; }
say "phase 1 done; phase 2: 18 B recalls"
{ for s in 119 125 126 127 128; do echo "Bb1 $s"; echo "Bd1 $s"; done; for s in 116 117 119 120; do echo "Bb7 $s"; echo "Bd7 $s"; done; } | run_wave "$OUT" 12 10 4000 > "$OUT/wave2.log" 2>&1 || { STATUS="FAILED: phase 2 $(tail -n 1 "$OUT/wave2.log") (states kept)"; exit 4; }
n=$(ls "$OUT"/rcu/*_keep.json 2>/dev/null | wc -l)
[ "$n" = 18 ] || { STATUS="FAILED: $n of 18 recall keep files (states kept)"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback (states kept)"; exit 5; fi
find "$OUT" -name "*_state_d*.pkl" -delete
STATUS="DONE: Item 33b finished (states removed)"
