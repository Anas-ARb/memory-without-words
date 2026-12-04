#!/bin/bash
# Item 44b on neura-1 (audits/2026-11-11_item44b_declared.md): CA2 stage, L1 5-day wave, 9 seeds x 2 arms (reference = CA2 off through
# a0.d47; on = a0.ca2 --ca2 --ca2-g 0.5). 18 jobs, at most 9 at once (2 rounds; CA2 adds about 10% memory, 12 x 2.5 GB is too close to 32 GB).
# Pre-launch gate (same clean export), at 1% scale. A 1% run stops after 11 visits on day 1, so the CA2-on smoke probes day 1
# (NEURA_CA2_PROBE_DAYS=1, smoke only); the wave keeps days 4 and 5:
#  1. identity: a0.d47 vs a0.ca2 flag off, bit-identical (a0.bitid_cmp)
#  2. CA2 on: exit 0, no traceback, ca2_rec.npz with probe arrays of the right size; intact CA2 and CA1 must hold spikes
#     (a silenced arm may legitimately be all zero: no_ec_ca2 was 0 in the 23:27 smoke)
#  3. a0.ca2_score runs on the smoke without an error (a0.k44 was tested on the PC on Item 38 5-day outputs)
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/ca2_44b"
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
G=0.5
COM="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7 --w-ca3i-ca3 6.0"
SM="$OUT/smoke"; mkdir -p "$SM"
( "$PY" -m a0.d47 job $COM --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/ref_L1_119" > "$SM/ref.log" 2>&1 ) & P1=$!
( "$PY" -m a0.ca2 job $COM --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/off_L1_119" > "$SM/off.log" 2>&1 ) & P2=$!
( NEURA_CA2_PROBE_DAYS=1 "$PY" -m a0.ca2 --ca2 --ca2-g $G job $COM --world 1001 --cf g66d50 --seed 119 --scale 0.01 --out "$SM/on_L1_119" > "$SM/on.log" 2>&1 ) & P3=$!
wait $P1; R1=$?; wait $P2; R2=$?; wait $P3; R3=$?
[ "$R1" = 0 ] && [ "$R2" = 0 ] && [ "$R3" = 0 ] || { STATUS="FAILED: smoke rc $R1 $R2 $R3"; exit 6; }
grep -q Traceback "$SM/ref.log" "$SM/off.log" "$SM/on.log" && { STATUS="FAILED: smoke traceback"; exit 6; }
T=$(basename "$(ls "$SM"/ref_L1_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$SM/ref_L1_119" "$SM/off_L1_119" "$T" > "$SM/identity.json" 2>&1 || { STATUS="FAILED: flag-off 5-day 1% run differs from a0.d47"; exit 7; }
"$PY" -c "
import numpy as np,sys
z=np.load('$SM/on_L1_119/ca2_rec.npz')
e=[k for k in ('intact_ca2','intact_ca1','no_ec_ca2','no_ca2_ca1_ca1') if z[k].size==0]+[k for k in ('intact_ca2','intact_ca1') if z[k].sum()==0]
print('probe shapes',{k:list(z[k].shape) for k in z.files if k!='meta'}); print('empty',e); sys.exit(1 if e else 0)" > "$SM/probe_check.txt" 2>&1 || { STATUS="FAILED: CA2 probes empty in the 5-day smoke"; exit 6; }
"$PY" -m a0.ca2_score "$SM/ca2_score_smoke.json" "$SM/on_L1_119" > "$SM/ca2_score.log" 2>&1 || { STATUS="FAILED: ca2_score on smoke"; exit 6; }
# k44 needs memory cores, which a 1% run (11 visits, day 1 only) never forms: tested on the PC on Item 38 5-day files instead (declaration addendum).
say "pre-launch gate passed"
source "$REPO/a0/wave_lib.sh"
# Reviewer 23:25: when the first 5-day CA2-on job finishes, check at once that its day 4/5 probe arrays are filled; if not, stop the wave.
( while :; do
    f=$(ls "$OUT"/on_*/ca2_rec.npz 2>/dev/null | head -n 1)
    [ -n "$f" ] && break
    [ -f "$OUT/DONE" ] && exit 0
    sleep 60
  done
  sleep 30
  "$PY" -c "
import numpy as np,json,sys
z=np.load('$f'); m=json.loads(str(z['meta']))
days=sorted(set(v['day'] for v in m['probe_visits']))
e=[k for k in ('intact_ca2','intact_ca1','no_ec_ca2','no_ca2_ca1_ca1') if z[k].size==0]+[k for k in ('intact_ca2','intact_ca1') if z[k].sum()==0]
print(json.dumps({'file':'$f','probe_days':days,'n_probe_visits':len(m['probe_visits']),'shapes':{k:list(z[k].shape) for k in z.files if k!='meta'},'empty':e}))
sys.exit(1 if e or days!=[4,5] else 0)" > "$OUT/probe_round1.txt" 2>&1 && echo "probes filled" >> "$OUT/probe_round1.txt"   || { echo "PROBES EMPTY OR WRONG DAYS: stopping the wave" >> "$OUT/probe_round1.txt"; touch "$OUT/PROBE_STOP"; pkill -f "[a]0.d47 job|[a]0.ca2 --ca2"; } ) &
job_cmd() { case "$1" in
  ref_L1) echo "$PY -m a0.d47 job $COM --world 1001 --cf g66d50 --seed $2 --out $OUT/ref_L1_$2";;
  ref_L1w) echo "$PY -m a0.d47 job $COM --world 1170 --cf g66d50 --seed $2 --out $OUT/ref_L1w_$2";;
  on_L1) echo "$PY -m a0.ca2 --ca2 --ca2-g $G job $COM --world 1001 --cf g66d50 --seed $2 --out $OUT/on_L1_$2";;
  on_L1w) echo "$PY -m a0.ca2 --ca2 --ca2-g $G job $COM --world 1170 --cf g66d50 --seed $2 --out $OUT/on_L1w_$2";; esac; }
{ for s in 119 125 126 127 128; do echo "on_L1 $s"; echo "ref_L1 $s"; done
  for s in 116 117 119 120; do echo "on_L1w $s"; echo "ref_L1w $s"; done; } | run_wave "$OUT" 9 20 3000 > "$OUT/wave.log" 2>&1 || { [ -f "$OUT/PROBE_STOP" ] && STATUS="FAILED: day 4/5 probes empty in the first CA2-on job (wave stopped)" || STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
grep -l Traceback "$OUT"/job_*.log && { STATUS="FAILED: traceback in a wave job"; exit 4; }
"$PY" -m a0.ca2_score "$OUT/ca2_score.json" "$OUT"/on_L1_* "$OUT"/on_L1w_* > "$OUT/ca2_score.log" 2>&1 || say "ca2_score failed (scored again on the PC)"
"$PY" -m a0.k44 "$OUT/k44.json" "$OUT" > "$OUT/k44.log" 2>&1 || say "k44 failed (scored again on the PC)"
STATUS="DONE: Item 44b wave finished (18 jobs)"
