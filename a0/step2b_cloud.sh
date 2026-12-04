#!/bin/bash
# Step 2B on the server (audits/2026-12-04_step2b_declared.md): fast-noise day-5 states for w1170 s117 and s119, then
# the rest rungs (a0/rest69_rung1.py) at 4 adaptation strengths per seed, started when a state is complete and the
# server has >= 6 GB free. Shipped by cloud/launchers/run_step2b.sh.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
N="step2b"
OUT="$REPO/results/$N"
mkdir -p "$OUT"
[ -f "$OUT/DONE" ] && { echo "finished attempt present: refusing"; exit 1; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
export NEURA_WORLD_DIR="$REPO/results/worlds"
unset NEURA_IL_STOP_DAY NEURA_M2 NEURA_SAVE_STATE NEURA_LOAD_STATE NEURA_REST_STD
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
"$PY" -m compileall -q a0/rest69.py a0/rest69_rung1.py a0/score_step2b.py > "$OUT/compile.log" 2>&1 || { STATUS="FAILED: compile"; exit 8; }
L1="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50 --dg-gate hard:p5:g6"
GATE="--rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25"
OLD="$REPO/results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119"
SM="$OUT/smoke"; mkdir -p "$SM"
( "$PY" -m a0.d47 job $L1 --world 1001 --seed 119 --scale 0.01 --out "$SM/off_119" > "$SM/off.log" 2>&1 ) & P1=$!
( "$PY" -m a0.d47 job $L1 $GATE --save-replay --noise zig --world 1001 --seed 119 --scale 0.01 --out "$SM/zig_119" > "$SM/zig.log" 2>&1 ) & P2=$!
wait $P1; R1=$?; wait $P2; R2=$?
[ "$R1" = 0 ] && [ "$R2" = 0 ] || { STATUS="FAILED: smoke rc $R1 $R2"; exit 6; }
grep -q Traceback "$SM"/*.log && { STATUS="FAILED: smoke traceback"; exit 6; }
T=$(basename "$(ls "$SM"/off_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$OLD" "$SM/off_119" "$T" > "$SM/identity_off.json" 2>&1
"$PY" -c "import json,sys; d=json.load(open(sys.argv[1])); sys.exit(0 if all('world_dir' in x for x in d['different']) else 1)" "$SM/identity_off.json" \
  || { STATUS="FAILED: flag-off 1% differs from 47b's (beyond the world_dir path string)"; exit 7; }
say "pre-launch gate passed"
# 1. fast-noise day-5 states (Item 69r method)
for s in 117 119; do
  ( NEURA_SAVE_STATE=5 "$PY" -m a0.d47 job $L1 $GATE --save-replay --noise zig --world 1170 --seed $s --out "$OUT/rm_1170_$s" > "$OUT/job_rm_1170_s$s.log" 2>&1 ) &
done
# 2. rest rungs per seed and strength, each when its state is complete and >= 6 GB are free
export NEURA_BAND_LO=0.10 NEURA_ABORT_FULL=1 NEURA_STEP=0.9,1.11,0.25 NEURA_MAX_STEPS=60
free_mb() { free -m | awk '/^Mem:/ {print $7}'; }
PIDS=""
for s in 117 119; do
  d="$OUT/rm_1170_$s"
  while :; do
    f=$(ls "$d"/*_state_d5.pkl 2>/dev/null | head -n 1)
    if [ -n "$f" ]; then a=$(stat -c %s "$f"); sleep 60; b=$(stat -c %s "$f"); [ "$a" = "$b" ] && [ "$a" -gt 100000000 ] && break; else sleep 30; fi
    if ! pgrep -f "seed $s --out $OUT/rm_1170_$s" > /dev/null && [ -z "$(ls "$d"/*_state_d5.pkl 2>/dev/null)" ]; then
      STATUS="FAILED: state build for s$s ended without a day-5 state"; exit 4
    fi
  done
  say "state s$s ready: $f"
  for bt in "b0 0" "b3525 3.525" "b705 7.05" "b141 14.1"; do
    set -- $bt
    while [ "$(free_mb)" -lt 6000 ]; do sleep 20; done
    ( NEURA_ADAPT_B=$2 NEURA_LOAD_STATE="$f" "$PY" -m a0.rest69_rung1 "$OUT/rung_s${s}_$1.json" -- job $L1 $GATE --save-replay --noise zig \
        --world 1170 --seed $s --out "$OUT/scratch_${s}_$1" > "$OUT/rung_s${s}_$1.log" 2>&1 ) &
    PIDS="$PIDS $!"
    say "rung s$s $1 started (free $(free_mb) MB)"
    sleep 40
  done
done
FAILS=0
for p in $PIDS; do wait $p || FAILS=$((FAILS + 1)); done
wait
grep -l Traceback "$OUT"/*.log > "$OUT/tracebacks.txt" 2>/dev/null && { STATUS="FAILED: traceback (see tracebacks.txt); rung failures $FAILS"; exit 4; }
say "rungs done (failures $FAILS); scoring"
"$PY" -m a0.score_step2b "$OUT/score_step2b.json" "$OUT" > "$OUT/score_step2b.log" 2>&1 || { STATUS="FAILED: scorer or missing rung output (results kept)"; exit 5; }
STATUS="DONE: Step 2B finished (2 states, 8 rungs, scored)"
