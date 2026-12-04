#!/bin/bash
# Item 47b on neura-1 (audits/2026-11-12_item47b_declared.md): C2 (group argmax K6) waived for same-memory engram pairs (--dg-gate hard:p5:g6:se).
# 5 jobs at once, one round: se arm on world 1001 seeds 119, 125, 126 (gate recorder on), g1 control (se, --cf g1) on 119,
# reference L1 seed 119 rerun (full-scale flag-off identity against the 47a reference, scored on the PC).
# Pre-launch gate (clean export, 1%): reference vs 47a's 1% reference (bit identity, flag off); se arm runs clean at 1%.
# A 1% run has no plastic window, so the se branch is not exercised at 1% (stated); the full-scale s119 rerun is the real flag-off check.
# Tripwires (a0.trip47b): CA3 day-3 rate se/ref < 0.60 on s119, or on the first finished se job recruited < 0.40 or strict < 0.88.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/c2se_47b"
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
OLD="$REPO/results/dgtlog_47a_cloud/results/dgtlog_47a/smoke/ref_L1_119"
SM="$OUT/smoke"; mkdir -p "$SM"
( "$PY" -m a0.d47 job $COM $REF --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/ref_L1_119" > "$SM/ref.log" 2>&1 ) & P1=$!
( "$PY" -m a0.d47 job $COM $SE --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/se_L1_119" > "$SM/se.log" 2>&1 ) & P2=$!
wait $P1; R1=$?; wait $P2; R2=$?
[ "$R1" = 0 ] && [ "$R2" = 0 ] || { STATUS="FAILED: smoke rc $R1 $R2"; exit 6; }
grep -q Traceback "$SM"/*.log && { STATUS="FAILED: smoke traceback"; exit 6; }
T=$(basename "$(ls "$SM"/ref_L1_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$OLD" "$SM/ref_L1_119" "$T" > "$SM/identity.json" 2>&1 || { STATUS="FAILED: flag-off 1% run differs from the 47a reference"; exit 7; }
ls "$SM"/se_L1_119/*dgghardp5g6se*_run.json > /dev/null 2>&1 || { STATUS="FAILED: se arm file name"; exit 7; }
say "pre-launch gate passed"
source "$REPO/a0/wave_lib.sh"
# Tripwires (declared): stop the wave on a CA3 collapse or a precision loss.
( stopw() { echo "TRIPPED: $1: stopping the wave" >> "$OUT/trip.txt"; touch "$OUT/TRIP_STOP"; pkill -f "[a]0.d47 job"; exit 0; }
  d=1; r=1
  while [ $((d+r)) -gt 0 ]; do
    [ -f "$OUT/DONE" ] && exit 0
    if [ "$d" = 1 ] && [ -f "$OUT/job_se_L1_s119.log" ] && [ -f "$OUT/job_ref_L1_s119.log" ]; then
      "$PY" -m a0.trip47b day3 "$OUT/job_se_L1_s119.log" "$OUT/job_ref_L1_s119.log" > "$OUT/trip_d3.json" 2>&1; rc=$?
      [ $rc = 0 ] && { d=0; cat "$OUT/trip_d3.json" >> "$OUT/trip.txt"; }
      [ $rc = 2 ] && { cat "$OUT/trip_d3.json" >> "$OUT/trip.txt"; stopw "day-3 CA3 rate"; }
    fi
    if [ "$r" = 1 ]; then
      for s in 119 125 126; do
        if ls "$OUT"/se_L1_$s/*_keep.json > /dev/null 2>&1; then
          sleep 20
          "$PY" -m a0.trip47b rec "$OUT/se_L1_$s" 1001 $s > "$OUT/trip_rec.json" 2>&1; rc=$?
          cat "$OUT/trip_rec.json" >> "$OUT/trip.txt"; r=0
          [ $rc = 1 ] && stopw "recruited < 0.40 or strict < 0.88, seed $s"
          [ $rc != 0 ] && [ $rc != 1 ] && echo "tripwire error (rc $rc): wave not stopped" >> "$OUT/trip.txt"
          break
        fi
      done
    fi
    sleep 30
  done
  echo "all tripwires passed" >> "$OUT/trip.txt" ) &
job_cmd() { case "$1" in
  ref_L1) echo "$PY -m a0.d47 job $COM $REF --world 1001 --cf g66d50 --seed $2 --out $OUT/ref_L1_$2";;
  se_L1) echo "env NEURA_DGT_LOG=$OUT/log_$2 $PY -m a0.d47 job $COM $SE --world 1001 --cf g66d50 --seed $2 --out $OUT/se_L1_$2";;
  g1se) echo "$PY -m a0.d47 job $COM $SE --world 1001 --cf g1 --ref-arm g66d50 --seed $2 --out $OUT/g1se_$2";; esac; }
printf 'se_L1 119\nref_L1 119\nse_L1 125\nse_L1 126\ng1se 119\n' | run_wave "$OUT" 5 20 3000 > "$OUT/wave.log" 2>&1 || { [ -f "$OUT/TRIP_STOP" ] && STATUS="FAILED: tripwire, wave stopped: $(grep TRIPPED "$OUT/trip.txt" | head -n 1)" || STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
grep -l Traceback "$OUT"/job_*.log && { STATUS="FAILED: traceback in a wave job"; exit 4; }
STATUS="DONE: Item 47b wave finished (5 jobs)"
