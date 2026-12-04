#!/bin/bash
# Item 47c on neura-1 (audits/2026-11-13_item47c_declared.md): the 47b se gate (--dg-gate hard:p5:g6:se) on the 6 remaining
# 45c seeds, so the se arm is scored on 9 seeds paired against the 45c/47a reference (bit-identical to the 47b rerun).
# 7 jobs at once, one round: world 1001 seeds 127, 128; world 1170 seeds 116, 117, 119, 120; g1 control (se, --cf g1) on w1001 s127
# (reviewer 13 Nov: g1 quiet). Gate recorder off (not needed).
# Pre-launch gate (clean export, 1%): reference AND se arm both bit-identical to 47b's 1% smoke runs (the code did not change).
# Tripwires (a0.trip47b): CA3 day-3 rate se/ref < 0.60 on w1001 s127 (ref = 45c's job log), or on the first finished se job
# recruited < 0.40 or strict < 0.88.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/c2se_47c"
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
COM="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0"
REF="--dg-gate hard:p5:g6"
SE="--dg-gate hard:p5:g6:se"
OLD="$REPO/results/c2se_47b_cloud/results/c2se_47b/smoke"
REFLOG="$REPO/results/ca3sel_45c_cloud/results/ca3sel_45c/job_ref_L1_s127.log"
SM="$OUT/smoke"; mkdir -p "$SM"
( "$PY" -m a0.d47 job $COM $REF --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/ref_L1_119" > "$SM/ref.log" 2>&1 ) & P1=$!
( "$PY" -m a0.d47 job $COM $SE --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/se_L1_119" > "$SM/se.log" 2>&1 ) & P2=$!
wait $P1; R1=$?; wait $P2; R2=$?
[ "$R1" = 0 ] && [ "$R2" = 0 ] || { STATUS="FAILED: smoke rc $R1 $R2"; exit 6; }
grep -q Traceback "$SM"/*.log && { STATUS="FAILED: smoke traceback"; exit 6; }
T=$(basename "$(ls "$SM"/ref_L1_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$OLD/ref_L1_119" "$SM/ref_L1_119" "$T" > "$SM/identity_ref.json" 2>&1 || { STATUS="FAILED: flag-off 1% run differs from 47b's"; exit 7; }
T=$(basename "$(ls "$SM"/se_L1_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$OLD/se_L1_119" "$SM/se_L1_119" "$T" > "$SM/identity_se.json" 2>&1 || { STATUS="FAILED: se 1% run differs from 47b's"; exit 7; }
say "pre-launch gate passed"
source "$REPO/a0/wave_lib.sh"
# Tripwires (declared): stop the wave on a CA3 collapse or a precision loss.
( stopw() { echo "TRIPPED: $1: stopping the wave" >> "$OUT/trip.txt"; touch "$OUT/TRIP_STOP"; pkill -f "[a]0.d47 job"; exit 0; }
  d=1; r=1
  while [ $((d+r)) -gt 0 ]; do
    [ -f "$OUT/DONE" ] && exit 0
    if [ "$d" = 1 ] && [ -f "$OUT/job_se_L1_s127.log" ]; then
      "$PY" -m a0.trip47b day3 "$OUT/job_se_L1_s127.log" "$REFLOG" > "$OUT/trip_d3.json" 2>&1; rc=$?
      [ $rc = 0 ] && { d=0; cat "$OUT/trip_d3.json" >> "$OUT/trip.txt"; }
      [ $rc = 2 ] && { cat "$OUT/trip_d3.json" >> "$OUT/trip.txt"; stopw "day-3 CA3 rate"; }
    fi
    if [ "$r" = 1 ]; then
      for j in "L1 1001 127" "L1 1001 128" "L1w 1170 116" "L1w 1170 117" "L1w 1170 119" "L1w 1170 120"; do
        set -- $j
        if ls "$OUT"/se_$1_$3/*_keep.json > /dev/null 2>&1; then
          sleep 20
          "$PY" -m a0.trip47b rec "$OUT/se_$1_$3" $2 $3 > "$OUT/trip_rec.json" 2>&1; rc=$?
          cat "$OUT/trip_rec.json" >> "$OUT/trip.txt"; r=0
          [ $rc = 1 ] && stopw "recruited < 0.40 or strict < 0.88, se_$1_$3"
          [ $rc != 0 ] && [ $rc != 1 ] && echo "tripwire error (rc $rc): wave not stopped" >> "$OUT/trip.txt"
          break
        fi
      done
    fi
    sleep 30
  done
  echo "all tripwires passed" >> "$OUT/trip.txt" ) &
job_cmd() { case "$1" in
  se_L1) echo "$PY -m a0.d47 job $COM $SE --world 1001 --cf g66d50 --seed $2 --out $OUT/se_L1_$2";;
  se_L1w) echo "$PY -m a0.d47 job $COM $SE --world 1170 --cf g66d50 --seed $2 --out $OUT/se_L1w_$2";;
  g1se) echo "$PY -m a0.d47 job $COM $SE --world 1001 --cf g1 --ref-arm g66d50 --seed $2 --out $OUT/g1se_$2";; esac; }
printf 'se_L1 127\nse_L1 128\nse_L1w 116\nse_L1w 117\nse_L1w 119\nse_L1w 120\ng1se 127\n' | run_wave "$OUT" 7 20 3000 > "$OUT/wave.log" 2>&1 || { [ -f "$OUT/TRIP_STOP" ] && STATUS="FAILED: tripwire, wave stopped: $(grep TRIPPED "$OUT/trip.txt" | head -n 1)" || STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
grep -l Traceback "$OUT"/job_*.log && { STATUS="FAILED: traceback in a wave job"; exit 4; }
STATUS="DONE: Item 47c wave finished (7 jobs)"
