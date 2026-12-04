#!/bin/bash
# Item 45c on neura-1 (audits/2026-11-12_item45c_declared.md): CA3 selective inhibition (a0.ca3sel Option B, guard ON), L1 5-day wave,
# 9 seeds x 2 arms (reference = a0.d47, rerun: the 44b reference is not reused because the commit differs; on = a0.ca3sel --sel
# --sel-eta 0.005 --sel-norm). 18 jobs, at most 9 at once (2 rounds, as 44b).
# Pre-launch gate (same clean export, 1% scale, 11 visits on day 1):
#  1. identity: a0.d47 vs a0.ca3sel flag off, bit-identical (a0.bitid_cmp)
#  2. flag on: exit 0, no traceback, ca3sel.json n_updates > 0, ca3sel_w.npz present, w/w0 in [0, 6], per-CA3i sums conserved
#  3. a0.ca3sel_score and a0.k44 were tested on the PC (on 44b 5-day outputs); post-wave scoring is non-fatal and rerun on the PC
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/ca3sel_45c"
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
SEL="--sel --sel-eta 0.005 --sel-norm"
SM="$OUT/smoke"; mkdir -p "$SM"
( "$PY" -m a0.d47 job $COM --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/ref_L1_119" > "$SM/ref.log" 2>&1 ) & P1=$!
( "$PY" -m a0.ca3sel job $COM --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/off_L1_119" > "$SM/off.log" 2>&1 ) & P2=$!
( "$PY" -m a0.ca3sel $SEL job $COM --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/on_L1_119" > "$SM/on.log" 2>&1 ) & P3=$!
wait $P1; R1=$?; wait $P2; R2=$?; wait $P3; R3=$?
[ "$R1" = 0 ] && [ "$R2" = 0 ] && [ "$R3" = 0 ] || { STATUS="FAILED: smoke rc $R1 $R2 $R3"; exit 6; }
grep -q Traceback "$SM/ref.log" "$SM/off.log" "$SM/on.log" && { STATUS="FAILED: smoke traceback"; exit 6; }
T=$(basename "$(ls "$SM"/ref_L1_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$SM/ref_L1_119" "$SM/off_L1_119" "$T" > "$SM/identity.json" 2>&1 || { STATUS="FAILED: flag-off 1% run differs from a0.d47"; exit 7; }
"$PY" -c "
import numpy as np,json,sys
r=json.load(open('$SM/on_L1_119/ca3sel.json')); z=np.load('$SM/on_L1_119/ca3sel_w.npz'); w=z['w_over_w0'].astype(float)
pl=z['post']-int(z['ca3i_start']); s=np.bincount(pl,weights=w); n=np.bincount(pl)
dev=float(np.max(np.abs(s[n>0]/n[n>0]-1)))
e=[]
if r['n_updates']<=0: e.append('no updates')
if w.min()<-1e-6 or w.max()>6+1e-4: e.append('w out of [0,6]')
if dev>1e-3: e.append('sums not conserved %.2e'%dev)
print(json.dumps({'n_syn':r['n_syn'],'n_updates':r['n_updates'],'w_min':float(w.min()),'w_max':float(w.max()),'sum_dev':dev,'errors':e})); sys.exit(1 if e else 0)" > "$SM/sel_check.txt" 2>&1 || { STATUS="FAILED: ca3sel flag-on smoke check"; exit 6; }
say "pre-launch gate passed"
source "$REPO/a0/wave_lib.sh"
job_cmd() { case "$1" in
  ref_L1) echo "$PY -m a0.d47 job $COM --world 1001 --cf g66d50 --seed $2 --out $OUT/ref_L1_$2";;
  ref_L1w) echo "$PY -m a0.d47 job $COM --world 1170 --cf g66d50 --seed $2 --out $OUT/ref_L1w_$2";;
  on_L1) echo "$PY -m a0.ca3sel $SEL job $COM --world 1001 --cf g66d50 --seed $2 --out $OUT/on_L1_$2";;
  on_L1w) echo "$PY -m a0.ca3sel $SEL job $COM --world 1170 --cf g66d50 --seed $2 --out $OUT/on_L1w_$2";; esac; }
{ for s in 119 125 126 127 128; do echo "on_L1 $s"; echo "ref_L1 $s"; done
  for s in 116 117 119 120; do echo "on_L1w $s"; echo "ref_L1w $s"; done; } | run_wave "$OUT" 9 20 3000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
grep -l Traceback "$OUT"/job_*.log && { STATUS="FAILED: traceback in a wave job"; exit 4; }
"$PY" -m a0.ca3sel_score "$OUT/ca3sel_score.json" "$OUT" > "$OUT/ca3sel_score.log" 2>&1 || say "ca3sel_score failed (scored again on the PC)"
"$PY" -m a0.k44 "$OUT/k44.json" "$OUT" > "$OUT/k44.log" 2>&1 || say "k44 failed (scored again on the PC)"
STATUS="DONE: Item 45c wave finished (18 jobs)"
