#!/bin/bash
# Item 57 on neura-x (CCX43) (audits/2026-11-18_item57_declared.md): (a) 1% identity check, (b) 7-seed Item 55 check
# (IL + ddc and L1 + ddc), (c) se + ddc on w1170 s117. 15 jobs, one round.
# Identity (stop on any difference, no wave): I1 flag-off L1 1% bit-identical to the cpx62 47b smoke reference; I2 the
# --dend-cap 1% run identical to the PC Item 55 S0 run.
# Tripwires (reviewer Item 57): day-3 CA3 L1 + ddc / old L1 < 0.60 on w1001 s127; recruited < 0.40 or strict < 0.88 on the
# first finished L1 + ddc job (Item 48 order); danger G2 > 1.4 on w1170 s117, w1170 s119, w1001 s128 (vs IL + ddc, same seed).
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i57"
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
BASE="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50"
L1="$BASE --dg-gate hard:p5:g6"
SE="$BASE --dg-gate hard:p5:g6:se"
IL="--kind r6a --trigger d36a --cf g66 --days 5 --rp --iltd --pc1"
OLD="$REPO/results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119"
PCDDC="$REPO/results/dendcap_55_pc/smoke_ddc_119"
REFLOG="$REPO/results/ca3sel_45c_cloud/results/ca3sel_45c/job_ref_L1_s127.log"
SM="$OUT/smoke"; mkdir -p "$SM"
( "$PY" -m a0.d47 job $L1 --world 1001 --seed 119 --scale 0.01 --out "$SM/off_119" > "$SM/off.log" 2>&1 ) & P1=$!
( "$PY" -m a0.d47 job $L1 --world 1001 --seed 119 --scale 0.01 --dend-cap --out "$SM/ddc_119" > "$SM/ddc.log" 2>&1 ) & P2=$!
# the PC preflight could not run (PC under 4 GB free, owner's apps): the IL + ddc and se + ddc 1% smokes run here, from the
# same clean export, before any wave job
( "$PY" -m a0.d47 job $IL --dend-cap --world 1170 --seed 117 --scale 0.01 --out "$SM/il_ddc_117" > "$SM/il_ddc.log" 2>&1 ) & P3=$!
( "$PY" -m a0.d47 job $SE --dend-cap --world 1170 --seed 117 --scale 0.01 --out "$SM/se_ddc_117" > "$SM/se_ddc.log" 2>&1 ) & P4=$!
wait $P1; R1=$?; wait $P2; R2=$?; wait $P3; R3=$?; wait $P4; R4=$?
[ "$R1" = 0 ] && [ "$R2" = 0 ] && [ "$R3" = 0 ] && [ "$R4" = 0 ] || { STATUS="FAILED: smoke rc $R1 $R2 $R3 $R4"; exit 6; }
grep -q Traceback "$SM"/*.log && { STATUS="FAILED: smoke traceback"; exit 6; }
T=$(basename "$(ls "$SM"/off_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$OLD" "$SM/off_119" "$T" > "$SM/identity_I1.json" 2>&1 || { STATUS="FAILED: IDENTITY I1: CCX flag-off 1% differs from the cpx62 47b reference (no wave run)"; exit 7; }
"$PY" -m a0.arm_cmp "$PCDDC" "$SM/ddc_119" > "$SM/identity_I2.json" 2>&1 || { STATUS="FAILED: IDENTITY I2: CCX --dend-cap 1% differs from the PC run (no wave run)"; exit 7; }
grep -q '"identical": true' "$SM/identity_I2.json" || { STATUS="FAILED: IDENTITY I2: not identical (no wave run)"; exit 7; }
"$PY" -c "import a0.trip48, a0.trip47b" > "$SM/trip_import.log" 2>&1 || { STATUS="FAILED: tripwire import"; exit 7; }
say "identity I1 and I2 passed; pre-launch gate passed"
source "$REPO/a0/wave_lib.sh"
( stopw() { echo "TRIPPED: $1: stopping the wave" >> "$OUT/trip.txt"; touch "$OUT/TRIP_STOP"; pkill -f "[a]0.d47 job"; exit 0; }
  d=1; r=1; g=1; ga=""; gb=""; gc=""
  g2chk() {  # $1 world $2 seed: L1 + ddc vs IL + ddc of the same seed, once both have finished
    ls "$OUT"/l_$1_$2/*_run.json "$OUT"/il_$1_$2/*_run.json > /dev/null 2>&1 || return 9
    sleep 20; "$PY" -m a0.trip48 g2 "$OUT/l_$1_$2" $2 $1 "$OUT/il_$1_$2" "cfg66_w$1_d5_pc1_rp_il_ddc" >> "$OUT/trip.txt" 2>&1; return $?; }
  while [ $((d+r+g)) -gt 0 ]; do
    [ -f "$OUT/DONE" ] && exit 0
    if [ "$d" = 1 ] && [ -f "$OUT/job_l_1001_s127.log" ]; then
      "$PY" -m a0.trip47b day3 "$OUT/job_l_1001_s127.log" "$REFLOG" > "$OUT/trip_d3.json" 2>&1; rc=$?
      [ $rc = 0 ] && { d=0; cat "$OUT/trip_d3.json" >> "$OUT/trip.txt"; }
      [ $rc = 2 ] && { cat "$OUT/trip_d3.json" >> "$OUT/trip.txt"; stopw "day-3 CA3 rate"; }
    fi
    if [ "$r" = 1 ]; then
      for j in "1001 119" "1001 127" "1001 128" "1170 116" "1170 117" "1170 119" "1170 120"; do
        set -- $j
        if ls "$OUT"/l_$1_$2/*_keep.json > /dev/null 2>&1; then
          sleep 20
          "$PY" -m a0.trip47b rec "$OUT/l_$1_$2" $1 $2 > "$OUT/trip_rec.json" 2>&1; rc=$?
          cat "$OUT/trip_rec.json" >> "$OUT/trip.txt"; r=0
          [ $rc = 1 ] && stopw "recruited < 0.40 or strict < 0.88, l_$1_$2"
          [ $rc != 0 ] && [ $rc != 1 ] && echo "tripwire error (rc $rc): wave not stopped" >> "$OUT/trip.txt"
          break
        fi
      done
    fi
    if [ "$g" = 1 ]; then
      if [ -z "$ga" ]; then g2chk 1170 117; x=$?; [ $x != 9 ] && ga=$x; [ "$ga" = 2 ] && stopw "danger G2 > 1.4 on w1170 s117"; fi
      if [ -z "$gb" ]; then g2chk 1170 119; x=$?; [ $x != 9 ] && gb=$x; [ "$gb" = 2 ] && stopw "danger G2 > 1.4 on w1170 s119"; fi
      if [ -z "$gc" ]; then g2chk 1001 128; x=$?; [ $x != 9 ] && gc=$x; [ "$gc" = 2 ] && stopw "danger G2 > 1.4 on w1001 s128"; fi
      [ -n "$ga" ] && [ -n "$gb" ] && [ -n "$gc" ] && g=0
    fi
    sleep 30
  done
  echo "all tripwires passed" >> "$OUT/trip.txt" ) &
job_cmd() { case "$1" in
  l_1001)  echo "$PY -m a0.d47 job $L1 --dend-cap --world 1001 --seed $2 --out $OUT/l_1001_$2";;
  l_1170)  echo "$PY -m a0.d47 job $L1 --dend-cap --world 1170 --seed $2 --out $OUT/l_1170_$2";;
  il_1001) echo "$PY -m a0.d47 job $IL --dend-cap --world 1001 --seed $2 --out $OUT/il_1001_$2";;
  il_1170) echo "$PY -m a0.d47 job $IL --dend-cap --world 1170 --seed $2 --out $OUT/il_1170_$2";;
  se_1170) echo "$PY -m a0.d47 job $SE --dend-cap --world 1170 --seed $2 --out $OUT/se_1170_$2";; esac; }
printf 'l_1001 127\nl_1001 119\nl_1001 128\nl_1170 116\nl_1170 117\nl_1170 119\nl_1170 120\nil_1001 119\nil_1001 127\nil_1001 128\nil_1170 116\nil_1170 117\nil_1170 119\nil_1170 120\nse_1170 117\n' \
  | run_wave "$OUT" 15 20 3000 > "$OUT/wave.log" 2>&1 || { [ -f "$OUT/TRIP_STOP" ] && STATUS="FAILED: tripwire, wave stopped: $(grep TRIPPED "$OUT/trip.txt" | head -n 1)" || STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
grep -l Traceback "$OUT"/job_*.log && { STATUS="FAILED: traceback in a wave job"; exit 4; }
STATUS="DONE: Item 57 finished (identity passed, 15 jobs)"
