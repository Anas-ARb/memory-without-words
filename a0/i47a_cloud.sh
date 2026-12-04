#!/bin/bash
# Item 47a (audits/2026-11-12_item47a_declared.md): log-only gate-condition recorder (env NEURA_DGT_LOG), reference L1 args, world 1001, seeds 119 125 126.
# Pre-launch gate (clean export, 1%): reference vs reference + NEURA_DGT_LOG bit-identical (a0.bitid_cmp), and the 1% log file exists.
# Model unchanged, so no collapse tripwires; the wave queue stops on a STOP file (wave_lib.sh).
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/dgtlog_47a"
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
SM="$OUT/smoke"; mkdir -p "$SM"
( "$PY" -m a0.d47 job $COM --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/ref_L1_119" > "$SM/ref.log" 2>&1 ) & P1=$!
( NEURA_DGT_LOG="$SM/log_119" "$PY" -m a0.d47 job $COM --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/log_L1_119" > "$SM/log.log" 2>&1 ) & P2=$!
wait $P1; R1=$?; wait $P2; R2=$?
[ "$R1" = 0 ] && [ "$R2" = 0 ] || { STATUS="FAILED: smoke rc $R1 $R2"; exit 6; }
grep -q Traceback "$SM"/*.log && { STATUS="FAILED: smoke traceback"; exit 6; }
T=$(basename "$(ls "$SM"/ref_L1_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$SM/ref_L1_119" "$SM/log_L1_119" "$T" > "$SM/identity.json" 2>&1 || { STATUS="FAILED: log-on 1% run differs from the reference"; exit 7; }
# A 1% run has no plastic window (dgt checked 0, seen 12 Nov), so it cannot write the log: a log is required only if the run made checks.
NCHK=$("$PY" -c "import json,glob;print(json.load(open(glob.glob('$SM/log_L1_119/*_run.json')[0]))['dgt']['checked'])")
if [ "$NCHK" != "0" ]; then ls "$SM"/log_119/dgtlog_s119.npz > /dev/null 2>&1 || { STATUS="FAILED: 1% run made $NCHK checks but wrote no gate log"; exit 7; }; fi
say "1% gate checks: $NCHK (recorder verified in the wave instead when 0)"
say "pre-launch gate passed"
source "$REPO/a0/wave_lib.sh"
job_cmd() { echo "env NEURA_DGT_LOG=$OUT/log_$2 $PY -m a0.d47 job $COM --world 1001 --cf g66d50 --seed $2 --out $OUT/ref_L1_$2"; }
# In-wave recorder check: the recorder flushes every 5 windows (day 1 has about 7, ends at about 8 min). At 20 min each job's log must exist,
# hold checks, consistent array lengths, and ok only where c3 holds; otherwise STOP (wave_lib kills the jobs; worst loss about 20 min).
( sleep 1200; for s in 119 125 126; do
    "$PY" -c "
import numpy as np
z=np.load('$OUT/log_$s/dgtlog_s$s.npz'); n=len(z['ok'])
assert n>0 and all(len(z[k])==n for k in ('pre','post','wi','P','g','c1','c2','c3')), 'bad lengths'
assert not (z['ok'] & ~z['c3']).any(), 'ok without c3'
print('$s', int(z['windows']), n, int(z['ok'].sum()))" >> "$OUT/recorder_check.txt" 2>&1 || { echo "recorder check failed seed $s" >> "$OUT/recorder_check.txt"; touch "$OUT/STOP"; }
  done ) &
printf 'ref_L1 119\nref_L1 125\nref_L1 126\n' | run_wave "$OUT" 3 20 3000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
grep -l Traceback "$OUT"/job_*.log && { STATUS="FAILED: traceback in a wave job"; exit 4; }
grep -q failed "$OUT/recorder_check.txt" 2>/dev/null && { STATUS="FAILED: in-wave recorder check"; exit 4; }
STATUS="DONE: Item 47a log wave finished (3 jobs)"
