#!/bin/bash
# Speed 1 on the server (audits/2026-12-04_speed1_declared.md): fast noise (z), other exact stream (n), 3 seeds each,
# plus a cProfile of one lived day (prof). 7 jobs at once. Shipped by cloud/launchers/run_speed1.sh.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
N="speed1"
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
GATE="--rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25"
OLD="$REPO/results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119"
SM="$OUT/smoke"; mkdir -p "$SM"
( "$PY" -m a0.d47 job $L1 --world 1001 --seed 119 --scale 0.01 --out "$SM/off_119" > "$SM/off.log" 2>&1 ) & P1=$!
( "$PY" -m a0.d47 job $L1 $GATE --noise zig --world 1001 --seed 119 --scale 0.01 --out "$SM/zig_119" > "$SM/zig.log" 2>&1 ) & P2=$!
( "$PY" -m a0.d47 job $L1 $GATE --noise-seed 1 --world 1001 --seed 119 --scale 0.01 --out "$SM/ns_119" > "$SM/ns.log" 2>&1 ) & P3=$!
wait $P1; R1=$?; wait $P2; R2=$?; wait $P3; R3=$?
[ "$R1" = 0 ] && [ "$R2" = 0 ] && [ "$R3" = 0 ] || { STATUS="FAILED: smoke rc $R1 $R2 $R3"; exit 6; }
grep -q Traceback "$SM"/*.log && { STATUS="FAILED: smoke traceback"; exit 6; }
T=$(basename "$(ls "$SM"/off_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$OLD" "$SM/off_119" "$T" > "$SM/identity_off.json" 2>&1
"$PY" -c "import json,sys; d=json.load(open(sys.argv[1])); sys.exit(0 if all('world_dir' in x for x in d['different']) else 1)" "$SM/identity_off.json" \
  || { STATUS="FAILED: flag-off 1% differs from 47b's (beyond the world_dir path string)"; exit 7; }
say "pre-launch gate passed"
source "$REPO/a0/wave_lib.sh"
L1D1="${L1/--days 5/--days 1}"
job_cmd() { case "$1" in
  z_1170) echo "$PY -m a0.d47 job $L1 $GATE --noise zig --world 1170 --seed $2 --out $OUT/z_1170_$2";;
  z_1001) echo "$PY -m a0.d47 job $L1 $GATE --noise zig --world 1001 --seed $2 --out $OUT/z_1001_$2";;
  n_1170) echo "$PY -m a0.d47 job $L1 $GATE --noise-seed 1 --world 1170 --seed $2 --out $OUT/n_1170_$2";;
  n_1001) echo "$PY -m a0.d47 job $L1 $GATE --noise-seed 1 --world 1001 --seed $2 --out $OUT/n_1001_$2";;
  prof_1170) echo "$PY -m cProfile -o $OUT/profile_day1.prof -m a0.d47 job $L1D1 $GATE --world 1170 --seed $2 --out $OUT/prof_1170_$2";; esac; }
printf 'n_1170 117\nz_1170 117\nn_1170 119\nz_1170 119\nn_1001 128\nz_1001 128\nprof_1170 117\n' | run_wave "$OUT" 7 20 3000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
grep -l Traceback "$OUT"/job_*.log && { STATUS="FAILED: traceback in a wave job"; exit 4; }
say "wave done; profile summary and scoring"
"$PY" -c "
import pstats, sys
p = pstats.Stats(sys.argv[1])
p.sort_stats('tottime').print_stats(40)
p.sort_stats('cumulative').print_stats(40)
" "$OUT/profile_day1.prof" > "$OUT/profile_day1.txt" 2>&1 || echo "profile summary failed" >> "$OUT/profile_day1.txt"
"$PY" -m a0.score_speed1 "$OUT/score_speed1.json" "$OUT" > "$OUT/score_speed1.log" 2>&1 || { STATUS="FAILED: scorer (wave results kept)"; exit 5; }
STATUS="DONE: Speed 1 finished (7 jobs, scored)"
