#!/bin/bash
# Item 44a on neura-1 (owner queue "ITEM 44 APPROVED", audits/2026-11-11_item44a_build.md): the CA2 flag's server checks, run after
# Item 43a's server is down (one server at a time; the PC is not used while DD2 runs).
#  1. identity: the L1 1-day job at 1% (--scale 0.01) through a0.d47 and through a0.ca2 with the flag off: bit-identical (a0.bitid_cmp).
#  2. calibration (declared before 44b): CA2 on, untrained, plasticity off, first 10 lived visits of w1001 seed 119, g = 0.25, 0.5, 1, 2;
#     the g whose CA2 mean rate is closest to 3.7 Hz is chosen (Oliva 2016 wake rates; an absolute target, not the C1 order).
#  3. smoke: the same 1% job with --ca2 at the chosen g: exit 0, no traceback, the CA2 recorder file written and readable.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/ca2_44a"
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
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 guard"; exit 8; }
COM="--kind r6a --trigger d36a --cap 12 --days 1 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --world 1001 --cf g66d50 --seed 119 --scale 0.01"
( "$PY" -m a0.d47 job $COM --out "$OUT/ref" > "$OUT/ref.log" 2>&1 ) & P1=$!
( "$PY" -m a0.ca2 job $COM --out "$OUT/off" > "$OUT/off.log" 2>&1 ) & P2=$!
( "$PY" -m a0.ca2 calib 1001 119 10 0.25 0.5 1 2 > "$OUT/calib.log" 2>&1 ) & P3=$!
wait $P1; R1=$?; wait $P2; R2=$?
[ "$R1" = 0 ] && [ "$R2" = 0 ] || { STATUS="FAILED: 1% jobs rc $R1 $R2"; exit 6; }
grep -q Traceback "$OUT/ref.log" "$OUT/off.log" && { STATUS="FAILED: 1% traceback"; exit 6; }
T=$(basename "$(ls "$OUT"/ref/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$OUT/ref" "$OUT/off" "$T" > "$OUT/identity.json" 2>&1 || { STATUS="FAILED: flag-off run differs from a0.d47"; exit 7; }
say "identity passed"
wait $P3 || { STATUS="FAILED: calibration"; exit 6; }
grep -q Traceback "$OUT/calib.log" && { STATUS="FAILED: calibration traceback"; exit 6; }
G=$(grep '^chosen_g' "$OUT/calib.log" | awk '{print $2}')
[ -n "$G" ] || { STATUS="FAILED: no g chosen"; exit 6; }
"$PY" -m a0.ca2 --ca2 --ca2-g "$G" job $COM --out "$OUT/on" > "$OUT/on.log" 2>&1 || { STATUS="FAILED: CA2-on 1% job"; exit 6; }
grep -q Traceback "$OUT/on.log" && { STATUS="FAILED: CA2-on traceback"; exit 6; }
[ -f "$OUT/on/ca2_rec.npz" ] || { STATUS="FAILED: CA2 recorder wrote no ca2_rec.npz"; exit 6; }
"$PY" -c "import numpy as np,json;z=np.load('$OUT/on/ca2_rec.npz');print(json.dumps({k:list(z[k].shape) for k in z.files if k!='meta'}));print('lived CA2 spikes',int(z['lived_ca2'].sum()),'CA1',int(z['lived_ca1'].sum()))" > "$OUT/rec_check.txt" 2>&1 || { STATUS="FAILED: recorder file unreadable"; exit 6; }
cp results/ca2_calib/calib_1001_119.json "$OUT/" 2>/dev/null
STATUS="DONE: Item 44a checks passed (identity, calibration g=$G, CA2-on smoke)"
