#!/bin/bash
# Item 74 Step 1 + (b) on neura-1 (audits/2026-12-04_item74b_declared.md): 6 jobs, 10 lived days, one round.
# ilref_<w>_<s>: the 5-day IL reference command with --days 10 (Step 1).
# il5_<w>_<s>: the Item 71 control arm (NEURA_M2=control, L1 + gate) with NEURA_IL_STOP_DAY=5 (switch test (b)).
# Pre-launch gate (clean export, 1%): flag-off L1 bit-identical to 47b's 1% reference; switch-on 1% smoke clean.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
N="i74b"
OUT="$REPO/results/$N"
mkdir -p "$OUT"
[ -f "$OUT/DONE" ] && { echo "finished attempt present: refusing"; exit 1; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
export NEURA_WORLD_DIR="$REPO/results/worlds"
unset NEURA_IL_STOP_DAY NEURA_M2
say() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }
STATUS="started"
finish() { rc=$?; [ "$STATUS" = "started" ] && STATUS="FAILED: exit $rc"; echo "$STATUS" > "$OUT/STATUS"; say "STATUS: $STATUS"; date -u > "$OUT/DONE"; }
trap finish EXIT
VENV="$REPO/build/venv-s10c"; PY="$VENV/bin/python"
UV="$(command -v uv || true)"; [ -z "$UV" ] && [ -x /root/.local/bin/uv ] && UV=/root/.local/bin/uv
if [ ! -x "$PY" ]; then if [ -n "$UV" ]; then "$UV" venv --python 3.11 "$VENV"; else python3 -m venv "$VENV"; fi; fi
if [ -n "$UV" ]; then "$UV" pip install --python "$PY" -q -r requirements.txt; else "$PY" -m pip install -q -r requirements.txt; fi
export PY OUT
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 guard"; exit 8; }
L1="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50 --dg-gate hard:p5:g6"
OLD="$REPO/results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119"
SM="$OUT/smoke"; mkdir -p "$SM"
( "$PY" -m a0.d47 job $L1 --world 1001 --seed 119 --scale 0.01 --out "$SM/off_119" > "$SM/off.log" 2>&1 ) & P1=$!
( env NEURA_IL_STOP_DAY=0 "$PY" -m a0.d47 job $L1 --world 1001 --seed 119 --scale 0.01 --out "$SM/on_119" > "$SM/on.log" 2>&1 ) & P2=$!
wait $P1; R1=$?; wait $P2; R2=$?
[ "$R1" = 0 ] && [ "$R2" = 0 ] || { STATUS="FAILED: smoke rc $R1 $R2"; exit 6; }
grep -q Traceback "$SM"/*.log && { STATUS="FAILED: smoke traceback"; exit 6; }
T=$(basename "$(ls "$SM"/off_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$OLD" "$SM/off_119" "$T" > "$SM/identity_off.json" 2>&1
"$PY" -c "import json,sys; d=json.load(open(sys.argv[1])); sys.exit(0 if all('world_dir' in x for x in d['different']) else 1)" "$SM/identity_off.json" \
  || { STATUS="FAILED: flag-off 1% differs from 47b's (beyond the world_dir path string)"; exit 7; }
grep -l '"stop_day": 0' "$SM"/on_119/*.json > "$SM/on_stopday.txt" 2>&1 || { STATUS="FAILED: switch-on smoke did not record stop_day"; exit 7; }
grep -h -o '"skipped_windows": [0-9]*' "$SM"/on_119/*.json | head -n 1 >> "$SM/on_stopday.txt"
say "pre-launch gate passed"
source "$REPO/a0/wave_lib.sh"
L10="${L1/--days 5/--days 10}"
GATE="--rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25 --save-replay"
ILREF="--kind r6a --trigger d36a --cf g66 --days 10 --rp --iltd --pc1"
job_cmd() { case "$1" in
  ilref_1170) echo "$PY -m a0.d47 job $ILREF --world 1170 --seed $2 --out $OUT/ilref_1170_$2";;
  ilref_1001) echo "$PY -m a0.d47 job $ILREF --world 1001 --seed $2 --out $OUT/ilref_1001_$2";;
  il5_1170) echo "env NEURA_M2=control NEURA_IL_STOP_DAY=5 $PY -m a0.d47 job $L10 $GATE --world 1170 --seed $2 --out $OUT/il5_1170_$2";;
  il5_1001) echo "env NEURA_M2=control NEURA_IL_STOP_DAY=5 $PY -m a0.d47 job $L10 $GATE --world 1001 --seed $2 --out $OUT/il5_1001_$2";; esac; }
printf 'il5_1170 117\nil5_1170 119\nil5_1001 128\nilref_1170 117\nilref_1170 119\nilref_1001 128\n' | run_wave "$OUT" 6 20 3000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
grep -l Traceback "$OUT"/job_*.log && { STATUS="FAILED: traceback in a wave job"; exit 4; }
say "wave done; scoring"
"$PY" -m a0.score74b "$OUT/score74b.json" "$REPO" > "$OUT/score74b.log" 2>&1 || { STATUS="FAILED: scorer (wave results kept)"; exit 5; }
STATUS="DONE: Item 74 Step 1 + (b) finished (6 jobs, scored)"
