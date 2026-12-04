#!/bin/bash
# Item 45d on neura-1 (audits/ca3_lateral_inhibition_design_note.md, declared there): CA3 LATERAL learned inhibition, L1 5-day wave.
# 9 seeds x 3 arms: ref (a0.d47, rerun), A = ca3sel E->I (x6, guard) + ca3lat I->E lateral (floor), B = A with the E->I bound x2.
# 27 jobs, 9 at once (3 rounds; seed triples ref/A/B together).
# Pre-launch gate (same clean export, 1%): identity a0.d47 vs a0.ca3lat flag off; A and B on: exit 0, updates > 0, floor kept
# (min per-CA3 sum ratio >= 0.999), w in bounds; CA3 1% rate on/ref in [0.5, 2] (weak: 45c read 0.99 at 1%).
# Tripwires during the wave (a0.trip45d): CA3 day-3 rate on/ref < 0.60 on the first job of each arm, or recruited < 0.40 on the
# first finished job of each arm (L1 seed 119): stop the wave.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/ca3lat_45d"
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
COM="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7 --w-ca3i-ca3 6.0"
SA="--lat --lat-eta 0.005 --sel --sel-eta 0.005 --sel-norm"
SB="--lat --lat-eta 0.005 --sel --sel-eta 0.005 --sel-norm --sel-wmax 2"
SM="$OUT/smoke"; mkdir -p "$SM"
( "$PY" -m a0.d47 job $COM --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/ref_L1_119" > "$SM/ref.log" 2>&1 ) & P1=$!
( "$PY" -m a0.ca3lat job $COM --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/off_L1_119" > "$SM/off.log" 2>&1 ) & P2=$!
( "$PY" -m a0.ca3lat $SA job $COM --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/A_L1_119" > "$SM/A.log" 2>&1 ) & P3=$!
( "$PY" -m a0.ca3lat $SB job $COM --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/B_L1_119" > "$SM/B.log" 2>&1 ) & P4=$!
wait $P1; R1=$?; wait $P2; R2=$?; wait $P3; R3=$?; wait $P4; R4=$?
[ "$R1" = 0 ] && [ "$R2" = 0 ] && [ "$R3" = 0 ] && [ "$R4" = 0 ] || { STATUS="FAILED: smoke rc $R1 $R2 $R3 $R4"; exit 6; }
grep -q Traceback "$SM"/*.log && { STATUS="FAILED: smoke traceback"; exit 6; }
T=$(basename "$(ls "$SM"/ref_L1_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$SM/ref_L1_119" "$SM/off_L1_119" "$T" > "$SM/identity.json" 2>&1 || { STATUS="FAILED: flag-off 1% run differs from a0.d47"; exit 7; }
for X in A B; do
"$PY" -c "
import numpy as np,json,sys,glob
d='$SM/'+'$X'+'_L1_119'
L=json.load(open(d+'/ca3lat.json')); S=json.load(open(d+'/ca3sel.json')); z=np.load(d+'/ca3lat_w.npz'); w=z['w_over_w0'].astype(float)
rate=lambda p:[json.load(open(f)) for f in glob.glob(p+'/*.json') if not f.endswith(('_keep.json','_run.json')) and not f.split('/')[-1].startswith('ca3')][0]['rates'][0]['ca3']
ratio=rate(d)/rate('$SM/ref_L1_119')
e=[]
if L['n_updates']<=0 or S['n_updates']<=0: e.append('no updates')
if L['min_sum_ratio']<0.999: e.append('floor broken %.4f'%L['min_sum_ratio'])
if w.min()<-1e-6 or w.max()>6+1e-4: e.append('I->E w out of [0,6]')
if not 0.5<=ratio<=2: e.append('CA3 1%% rate ratio %.3f'%ratio)
print(json.dumps({'arm':'$X','lat_updates':L['n_updates'],'sel_updates':S['n_updates'],'min_sum_ratio':L['min_sum_ratio'],'w_min':float(w.min()),'w_max':float(w.max()),'ca3_ratio_1pct':ratio,'errors':e})); sys.exit(1 if e else 0)" > "$SM/check_$X.txt" 2>&1 || { STATUS="FAILED: arm $X 1% check"; exit 6; }
done
say "pre-launch gate passed"
source "$REPO/a0/wave_lib.sh"
# Tripwires (declared): stop the wave on a CA3 collapse in either arm.
( stopw() { echo "TRIPPED: $1: stopping the wave" >> "$OUT/trip.txt"; touch "$OUT/TRIP_STOP"; pkill -f "[a]0.d47 job|[a]0.ca3lat --lat"; exit 0; }
  dA=1; dB=1; rA=1; rB=1
  while [ $((dA+dB+rA+rB)) -gt 0 ]; do
    [ -f "$OUT/DONE" ] && exit 0
    for X in A B; do
      eval "dd=\$d$X; rr=\$r$X"
      if [ "$dd" = 1 ] && [ -f "$OUT/job_${X}_L1_s119.log" ] && [ -f "$OUT/job_ref_L1_s119.log" ]; then
        "$PY" -m a0.trip45d day3 "$OUT/job_${X}_L1_s119.log" "$OUT/job_ref_L1_s119.log" > "$OUT/trip_d3_$X.json" 2>&1; rc=$?
        [ $rc = 0 ] && { eval "d$X=0"; cat "$OUT/trip_d3_$X.json" >> "$OUT/trip.txt"; }
        [ $rc = 2 ] && { cat "$OUT/trip_d3_$X.json" >> "$OUT/trip.txt"; stopw "day-3 CA3 rate, arm $X"; }
      fi
      if [ "$rr" = 1 ] && grep -q '"ca3lat":' "$OUT/job_${X}_L1_s119.log" 2>/dev/null; then
        sleep 20
        "$PY" -m a0.trip45d rec "$OUT/${X}_L1_119" 1001 119 > "$OUT/trip_rec_$X.json" 2>&1; rc=$?
        cat "$OUT/trip_rec_$X.json" >> "$OUT/trip.txt"; eval "r$X=0"
        [ $rc = 1 ] && stopw "recruited < 0.40, arm $X"
        [ $rc != 0 ] && [ $rc != 1 ] && echo "tripwire error (rc $rc), arm $X: wave not stopped" >> "$OUT/trip.txt"
      fi
    done
    sleep 60
  done
  echo "all tripwires passed" >> "$OUT/trip.txt" ) &
job_cmd() { case "$1" in
  ref_L1) echo "$PY -m a0.d47 job $COM --world 1001 --cf g66d50 --seed $2 --out $OUT/ref_L1_$2";;
  ref_L1w) echo "$PY -m a0.d47 job $COM --world 1170 --cf g66d50 --seed $2 --out $OUT/ref_L1w_$2";;
  A_L1) echo "$PY -m a0.ca3lat $SA job $COM --world 1001 --cf g66d50 --seed $2 --out $OUT/A_L1_$2";;
  A_L1w) echo "$PY -m a0.ca3lat $SA job $COM --world 1170 --cf g66d50 --seed $2 --out $OUT/A_L1w_$2";;
  B_L1) echo "$PY -m a0.ca3lat $SB job $COM --world 1001 --cf g66d50 --seed $2 --out $OUT/B_L1_$2";;
  B_L1w) echo "$PY -m a0.ca3lat $SB job $COM --world 1170 --cf g66d50 --seed $2 --out $OUT/B_L1w_$2";; esac; }
{ for s in 119 125 126 127 128; do echo "ref_L1 $s"; echo "A_L1 $s"; echo "B_L1 $s"; done
  for s in 116 117 119 120; do echo "ref_L1w $s"; echo "A_L1w $s"; echo "B_L1w $s"; done; } | run_wave "$OUT" 9 20 3000 > "$OUT/wave.log" 2>&1 || { [ -f "$OUT/TRIP_STOP" ] && STATUS="FAILED: tripwire (CA3 collapse), wave stopped: $(grep TRIPPED "$OUT/trip.txt" | head -n 1)" || STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
grep -l Traceback "$OUT"/job_*.log && { STATUS="FAILED: traceback in a wave job"; exit 4; }
for X in A B; do
  K44_ON=$X "$PY" -m a0.k44 "$OUT/k44_$X.json" "$OUT" > "$OUT/k44_$X.log" 2>&1 || say "k44 $X failed (scored again on the PC)"
  K44_ON=$X "$PY" -m a0.ca3sel_score "$OUT/sel_$X.json" "$OUT" > "$OUT/sel_$X.log" 2>&1 || say "ca3sel_score $X failed (scored again on the PC)"
  "$PY" -m a0.ca3lat_score "$OUT/lat_$X.json" "$OUT" $X > "$OUT/lat_$X.log" 2>&1 || say "ca3lat_score $X failed (scored again on the PC)"
done
STATUS="DONE: Item 45d wave finished (27 jobs)"
