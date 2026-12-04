#!/bin/bash
# Item 48 Stage 1 on neura-1 (audits/2026-11-13_item48_declared.md): gain limit on the se arm via the existing --w-ca3i-ca3,
# ONE value 6.25 (declared rule, a0/pick48.py). 7 jobs at once, one round: world 1001 seeds 119, 127, 128; world 1170 seeds
# 116, 117, 119, 120 (the seeds whose G2 failed under se or sd50). Paired on the PC against the 45c/47a L1 references.
# Pre-launch gate (clean export, 1%): reference bit-identical to 47b's 1% reference; the Item 48 1% run is clean, carries the
# _ii6.25 tag, and differs from 47b's se 1% run (a0.arm_cmp --expect-diff).
# Tripwires (a0.trip47b): CA3 day-3 rate arm/ref < 0.60 on w1001 s127 (ref = 45c's job log), or on the first finished job
# recruited < 0.40 or strict < 0.88. Early look (reviewer Item 48 (2), a0.trip48): stop when ANY of w1170 s117, w1170 s119,
# w1001 s128 finishes with danger G2 > 1.4.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/ii48_s1"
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
BASE="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7"
REF="$BASE --w-ca3i-ca3 6.0 --dg-gate hard:p5:g6"
ARM="$BASE --w-ca3i-ca3 6.25 --dg-gate hard:p5:g6:se"
OLD="$REPO/results/c2se_47b_cloud/results/c2se_47b/smoke"
REFLOG="$REPO/results/ca3sel_45c_cloud/results/ca3sel_45c/job_ref_L1_s127.log"
IL128="$REPO/results/i31_cloud/results/i31/il_128"
ILW117="$REPO/results/w2_cloud/results/w2"
ILW119="$REPO/results/i31_cloud/results/i31/ilw_119"
T1="cfg66_w1001_d5_pc1_rp_il"; T7="cfg66_w1170_d5_pc1_rp_il"
SM="$OUT/smoke"; mkdir -p "$SM"
( "$PY" -m a0.d47 job $REF --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/ref_L1_119" > "$SM/ref.log" 2>&1 ) & P1=$!
( "$PY" -m a0.d47 job $ARM --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/ii_L1_119" > "$SM/ii.log" 2>&1 ) & P2=$!
wait $P1; R1=$?; wait $P2; R2=$?
[ "$R1" = 0 ] && [ "$R2" = 0 ] || { STATUS="FAILED: smoke rc $R1 $R2"; exit 6; }
grep -q Traceback "$SM"/*.log && { STATUS="FAILED: smoke traceback"; exit 6; }
T=$(basename "$(ls "$SM"/ref_L1_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$OLD/ref_L1_119" "$SM/ref_L1_119" "$T" > "$SM/identity_ref.json" 2>&1 || { STATUS="FAILED: flag-off 1% run differs from 47b's"; exit 7; }
ls "$SM"/ii_L1_119/*_dgghardp5g6se_ii6.25_s119*_run.json > /dev/null 2>&1 || { STATUS="FAILED: ii6.25 file name"; exit 7; }
"$PY" -m a0.arm_cmp "$OLD/se_L1_119" "$SM/ii_L1_119" --expect-diff > "$SM/diff_ii.json" 2>&1 || { STATUS="FAILED: ii6.25 1% run identical to se (flag not applied)"; exit 7; }
"$PY" -c "import a0.trip48" > "$SM/trip48_import.log" 2>&1 && ls "$IL128"/*_${T1}_s128_run.json "$ILW117"/*_${T7}_s117_run.json "$ILW119"/*_${T7}_s119_run.json > /dev/null 2>&1 || { STATUS="FAILED: trip48 import or IL files missing"; exit 7; }
say "pre-launch gate passed"
source "$REPO/a0/wave_lib.sh"
# Tripwires (declared): stop the wave on a CA3 collapse, a precision loss, or (reviewer Item 48 (2)) danger G2 > 1.4 on any of
# w1170 s117, w1170 s119, w1001 s128.
( stopw() { echo "TRIPPED: $1: stopping the wave" >> "$OUT/trip.txt"; touch "$OUT/TRIP_STOP"; pkill -f "[a]0.d47 job"; exit 0; }
  d=1; r=1; g=1; ga=""; gb=""; gc=""
  while [ $((d+r+g)) -gt 0 ]; do
    [ -f "$OUT/DONE" ] && exit 0
    if [ "$d" = 1 ] && [ -f "$OUT/job_ii_L1_s127.log" ]; then
      "$PY" -m a0.trip47b day3 "$OUT/job_ii_L1_s127.log" "$REFLOG" > "$OUT/trip_d3.json" 2>&1; rc=$?
      [ $rc = 0 ] && { d=0; cat "$OUT/trip_d3.json" >> "$OUT/trip.txt"; }
      [ $rc = 2 ] && { cat "$OUT/trip_d3.json" >> "$OUT/trip.txt"; stopw "day-3 CA3 rate"; }
    fi
    if [ "$r" = 1 ]; then
      for j in "L1 1001 119" "L1 1001 127" "L1 1001 128" "L1w 1170 116" "L1w 1170 117" "L1w 1170 119" "L1w 1170 120"; do
        set -- $j
        if ls "$OUT"/ii_$1_$3/*_keep.json > /dev/null 2>&1; then
          sleep 20
          "$PY" -m a0.trip47b rec "$OUT/ii_$1_$3" $2 $3 > "$OUT/trip_rec.json" 2>&1; rc=$?
          cat "$OUT/trip_rec.json" >> "$OUT/trip.txt"; r=0
          [ $rc = 1 ] && stopw "recruited < 0.40 or strict < 0.88, ii_$1_$3"
          [ $rc != 0 ] && [ $rc != 1 ] && echo "tripwire error (rc $rc): wave not stopped" >> "$OUT/trip.txt"
          break
        fi
      done
    fi
    if [ "$g" = 1 ]; then
      if [ -z "$ga" ] && ls "$OUT"/ii_L1w_117/*_run.json > /dev/null 2>&1; then
        sleep 20; "$PY" -m a0.trip48 g2 "$OUT/ii_L1w_117" 117 1170 "$ILW117" "$T7" >> "$OUT/trip.txt" 2>&1; ga=$?
        [ "$ga" = 2 ] && stopw "danger G2 > 1.4 on w1170 s117 (reviewer Item 48 (2))"
      fi
      if [ -z "$gb" ] && ls "$OUT"/ii_L1w_119/*_run.json > /dev/null 2>&1; then
        sleep 20; "$PY" -m a0.trip48 g2 "$OUT/ii_L1w_119" 119 1170 "$ILW119" "$T7" >> "$OUT/trip.txt" 2>&1; gb=$?
        [ "$gb" = 2 ] && stopw "danger G2 > 1.4 on w1170 s119 (reviewer Item 48 (2))"
      fi
      if [ -z "$gc" ] && ls "$OUT"/ii_L1_128/*_run.json > /dev/null 2>&1; then
        sleep 20; "$PY" -m a0.trip48 g2 "$OUT/ii_L1_128" 128 1001 "$IL128" "$T1" >> "$OUT/trip.txt" 2>&1; gc=$?
        [ "$gc" = 2 ] && stopw "danger G2 > 1.4 on w1001 s128 (reviewer Item 48 (2))"
      fi
      [ -n "$ga" ] && [ -n "$gb" ] && [ -n "$gc" ] && g=0
    fi
    sleep 30
  done
  echo "all tripwires passed" >> "$OUT/trip.txt" ) &
job_cmd() { case "$1" in
  ii_L1) echo "$PY -m a0.d47 job $ARM --world 1001 --cf g66d50 --seed $2 --out $OUT/ii_L1_$2";;
  ii_L1w) echo "$PY -m a0.d47 job $ARM --world 1170 --cf g66d50 --seed $2 --out $OUT/ii_L1w_$2";; esac; }
printf 'ii_L1 127\nii_L1 119\nii_L1 128\nii_L1w 116\nii_L1w 117\nii_L1w 119\nii_L1w 120\n' | run_wave "$OUT" 7 20 3000 > "$OUT/wave.log" 2>&1 || { [ -f "$OUT/TRIP_STOP" ] && STATUS="FAILED: tripwire, wave stopped: $(grep TRIPPED "$OUT/trip.txt" | head -n 1)" || STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
grep -l Traceback "$OUT"/job_*.log && { STATUS="FAILED: traceback in a wave job"; exit 4; }
STATUS="DONE: Item 48 Stage 1 finished (7 jobs)"
