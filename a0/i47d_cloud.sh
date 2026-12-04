#!/bin/bash
# Item 47d on neura-1 (audits/2026-11-13_item47d_declared.md): the ONE fix for 47c's G2 (reviewer rule 5, candidate (c)): se plus overlap
# depression (--dg-gate hard:p5:g6:sd50). 8 jobs at once, one round: world 1001 seeds 119, 125, 126, 127, 128; world 1170 seeds 116, 117, 119.
# (w1170 s120 runs on the PC.) Paired on the PC against the 45c/47a L1 references.
# Pre-launch gate (clean export, 1%): reference bit-identical to 47b's 1% reference; sd50 1% run identical to 47b's se 1% run except
# the gate name (a0.arm_cmp; a 1% run has no plastic window).
# Tripwires (a0.trip47b): CA3 day-3 rate sd50/ref < 0.60 on w1001 s127 (ref = 45c's job log), or on the first finished job
# recruited < 0.40 or strict < 0.88. Early stop (reviewer 47d (3), a0.trip47d): when BOTH w1001 s119 and s128 have finished with danger
# G2 > 1.4, the wave stops (15 of 18 is then out of reach).
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/c2sd_47d"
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
SD="--dg-gate hard:p5:g6:sd50"
OLD="$REPO/results/c2se_47b_cloud/results/c2se_47b/smoke"
REFLOG="$REPO/results/ca3sel_45c_cloud/results/ca3sel_45c/job_ref_L1_s127.log"
IL119="$REPO/results/i27_cloud/results/i27/il"
IL128="$REPO/results/i31_cloud/results/i31/il_128"
ILTAG="cfg66_w1001_d5_pc1_rp_il"
SM="$OUT/smoke"; mkdir -p "$SM"
( "$PY" -m a0.d47 job $COM $REF --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/ref_L1_119" > "$SM/ref.log" 2>&1 ) & P1=$!
( "$PY" -m a0.d47 job $COM $SD --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/sd_L1_119" > "$SM/sd.log" 2>&1 ) & P2=$!
wait $P1; R1=$?; wait $P2; R2=$?
[ "$R1" = 0 ] && [ "$R2" = 0 ] || { STATUS="FAILED: smoke rc $R1 $R2"; exit 6; }
grep -q Traceback "$SM"/*.log && { STATUS="FAILED: smoke traceback"; exit 6; }
T=$(basename "$(ls "$SM"/ref_L1_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$OLD/ref_L1_119" "$SM/ref_L1_119" "$T" > "$SM/identity_ref.json" 2>&1 || { STATUS="FAILED: flag-off 1% run differs from 47b's"; exit 7; }
"$PY" -m a0.arm_cmp "$OLD/se_L1_119" "$SM/sd_L1_119" > "$SM/identity_sd.json" 2>&1 || { STATUS="FAILED: sd50 1% run differs from 47b's se 1% run"; exit 7; }
ls "$SM"/sd_L1_119/*dgghardp5g6sd50*_run.json > /dev/null 2>&1 || { STATUS="FAILED: sd50 file name"; exit 7; }
"$PY" -c "import a0.trip47d" > "$SM/trip47d_import.log" 2>&1 && ls "$IL119"/*_${ILTAG}_s119_run.json "$IL128"/*_${ILTAG}_s128_run.json > /dev/null 2>&1 || { STATUS="FAILED: trip47d import or IL files missing"; exit 7; }
say "pre-launch gate passed"
source "$REPO/a0/wave_lib.sh"
# Tripwires (declared): stop the wave on a CA3 collapse, a precision loss, or (reviewer (3)) danger G2 > 1.4 on both s119 and s128.
( stopw() { echo "TRIPPED: $1: stopping the wave" >> "$OUT/trip.txt"; touch "$OUT/TRIP_STOP"; pkill -f "[a]0.d47 job"; exit 0; }
  d=1; r=1; g=1; g119=""; g128=""
  while [ $((d+r+g)) -gt 0 ]; do
    [ -f "$OUT/DONE" ] && exit 0
    if [ "$d" = 1 ] && [ -f "$OUT/job_sd_L1_s127.log" ]; then
      "$PY" -m a0.trip47b day3 "$OUT/job_sd_L1_s127.log" "$REFLOG" > "$OUT/trip_d3.json" 2>&1; rc=$?
      [ $rc = 0 ] && { d=0; cat "$OUT/trip_d3.json" >> "$OUT/trip.txt"; }
      [ $rc = 2 ] && { cat "$OUT/trip_d3.json" >> "$OUT/trip.txt"; stopw "day-3 CA3 rate"; }
    fi
    if [ "$r" = 1 ]; then
      for j in "L1 1001 119" "L1 1001 125" "L1 1001 126" "L1 1001 127" "L1 1001 128" "L1w 1170 116" "L1w 1170 117" "L1w 1170 119"; do
        set -- $j
        if ls "$OUT"/sd_$1_$3/*_keep.json > /dev/null 2>&1; then
          sleep 20
          "$PY" -m a0.trip47b rec "$OUT/sd_$1_$3" $2 $3 > "$OUT/trip_rec.json" 2>&1; rc=$?
          cat "$OUT/trip_rec.json" >> "$OUT/trip.txt"; r=0
          [ $rc = 1 ] && stopw "recruited < 0.40 or strict < 0.88, sd_$1_$3"
          [ $rc != 0 ] && [ $rc != 1 ] && echo "tripwire error (rc $rc): wave not stopped" >> "$OUT/trip.txt"
          break
        fi
      done
    fi
    if [ "$g" = 1 ]; then
      if [ -z "$g119" ] && ls "$OUT"/sd_L1_119/*_run.json > /dev/null 2>&1; then
        sleep 20; "$PY" -m a0.trip47d g2 "$OUT/sd_L1_119" 119 "$IL119" "$ILTAG" >> "$OUT/trip.txt" 2>&1; g119=$?
      fi
      if [ -z "$g128" ] && ls "$OUT"/sd_L1_128/*_run.json > /dev/null 2>&1; then
        sleep 20; "$PY" -m a0.trip47d g2 "$OUT/sd_L1_128" 128 "$IL128" "$ILTAG" >> "$OUT/trip.txt" 2>&1; g128=$?
      fi
      if [ -n "$g119" ] && [ -n "$g128" ]; then
        g=0
        [ "$g119" = 2 ] && [ "$g128" = 2 ] && stopw "danger G2 > 1.4 on both s119 and s128 (reviewer 47d (3))"
      fi
    fi
    sleep 30
  done
  echo "all tripwires passed" >> "$OUT/trip.txt" ) &
job_cmd() { case "$1" in
  sd_L1) echo "$PY -m a0.d47 job $COM $SD --world 1001 --cf g66d50 --seed $2 --out $OUT/sd_L1_$2";;
  sd_L1w) echo "$PY -m a0.d47 job $COM $SD --world 1170 --cf g66d50 --seed $2 --out $OUT/sd_L1w_$2";; esac; }
printf 'sd_L1 127\nsd_L1 119\nsd_L1 128\nsd_L1 125\nsd_L1 126\nsd_L1w 116\nsd_L1w 117\nsd_L1w 119\n' | run_wave "$OUT" 8 20 3000 > "$OUT/wave.log" 2>&1 || { [ -f "$OUT/TRIP_STOP" ] && STATUS="FAILED: tripwire, wave stopped: $(grep TRIPPED "$OUT/trip.txt" | head -n 1)" || STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
grep -l Traceback "$OUT"/job_*.log && { STATUS="FAILED: traceback in a wave job"; exit 4; }
STATUS="DONE: Item 47d wave finished (8 jobs)"
