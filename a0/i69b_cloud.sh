#!/bin/bash
# Item 69b on neura-1 (audits/2026-11-20_item69b_declared.md): Item 68 A command + NEURA_SAVE_STATE=5, dev seeds s117 s119
# and a state-on place probe) on 5 seeds: w1170 s117, s119, s120; w1001 s127, s128. 5 jobs at once, one round.
# Pre-launch gate (clean export, 1%): flag-off L1 bit-identical to 47b's 1% reference; flag-on 1% clean.
# Tripwire (declared, ONLY this): recruited < 0.40 on the first finished job; strict is NOT a stop rule (it is scored in line R).
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
G="1.25"
N="i69b"
OUT="$REPO/results/$N"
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
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 guard"; exit 8; }
L1="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50 --dg-gate hard:p5:g6"
OLD="$REPO/results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119"
SM="$OUT/smoke"; mkdir -p "$SM"
( "$PY" -m a0.d47 job $L1 --world 1001 --seed 119 --scale 0.01 --out "$SM/off_119" > "$SM/off.log" 2>&1 ) & P1=$!
( "$PY" -m a0.d47 job $L1 --world 1001 --seed 119 --scale 0.01 --rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25 --save-replay --out "$SM/on_119" > "$SM/on.log" 2>&1 ) & P2=$!
wait $P1; R1=$?; wait $P2; R2=$?
[ "$R1" = 0 ] && [ "$R2" = 0 ] || { STATUS="FAILED: smoke rc $R1 $R2"; exit 6; }
grep -q Traceback "$SM"/*.log && { STATUS="FAILED: smoke traceback"; exit 6; }
T=$(basename "$(ls "$SM"/off_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$OLD" "$SM/off_119" "$T" > "$SM/identity_off.json" 2>&1
"$PY" -c "import json,sys; d=json.load(open(sys.argv[1])); sys.exit(0 if all('world_dir' in x for x in d['different']) else 1)" "$SM/identity_off.json" \
  || { STATUS="FAILED: flag-off 1% differs from 47b's (beyond the world_dir path string)"; exit 7; }
"$PY" -c "import a0.trip47b" > "$SM/trip_import.log" 2>&1 || { STATUS="FAILED: tripwire import"; exit 7; }
say "pre-launch gate passed"
source "$REPO/a0/wave_lib.sh"
( stopw() { echo "TRIPPED: $1: stopping the wave" >> "$OUT/trip.txt"; touch "$OUT/TRIP_STOP"; pkill -f "[a]0.d47 job"; exit 0; }
  r=1
  while [ "$r" = 1 ]; do
    [ -f "$OUT/DONE" ] && exit 0
    for j in "1170 117" "1170 119" "1001 128" "1001 127" "1170 120"; do
      set -- $j
      if ls "$OUT"/rm_$1_$2/*_keep.json > /dev/null 2>&1; then
        sleep 20
        "$PY" -m a0.trip47b rec "$OUT/rm_$1_$2" $1 $2 > "$OUT/trip_rec.json" 2>&1; rc=$?
        cat "$OUT/trip_rec.json" >> "$OUT/trip.txt"; r=0
        if [ $rc = 0 ] || [ $rc = 1 ]; then
          "$PY" -c "import json,sys; d=json.load(open(sys.argv[1])); sys.exit(2 if d['recruited'] < 0.40 else 0)" "$OUT/trip_rec.json"; rr=$?
          [ $rr = 2 ] && stopw "recruited < 0.40, rm_$1_$2"
        else
          echo "tripwire error (rc $rc): wave not stopped" >> "$OUT/trip.txt"
        fi
        break
      fi
    done
    sleep 30
  done
  echo "tripwire passed" >> "$OUT/trip.txt" ) &
job_cmd() { case "$1" in
  rm_1170) echo "$PY -m a0.d47 job $L1 --rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25 --save-replay --world 1170 --seed $2 --out $OUT/rm_1170_$2";;
  rm_1001) echo "$PY -m a0.d47 job $L1 --rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25 --save-replay --world 1001 --seed $2 --out $OUT/rm_1001_$2";; esac; }
export NEURA_SAVE_STATE=5                              # Item 69b: save the day-5 state (a0/ckpt), dev seeds only
printf 'rm_1170 117\nrm_1170 119\n' | run_wave "$OUT" 2 20 3000 > "$OUT/wave.log" 2>&1 || { [ -f "$OUT/TRIP_STOP" ] && STATUS="FAILED: tripwire, wave stopped: $(grep TRIPPED "$OUT/trip.txt" | head -n 1)" || STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
grep -l Traceback "$OUT"/job_*.log && { STATUS="FAILED: traceback in a wave job"; exit 4; }
STATUS="DONE: Item 69b finished (2 jobs)"
