#!/bin/bash
# Item 71 Stage 2 PC checks (0 EUR): (1) flags off, 1%: bit-identical to 47b's 1% reference (beyond the world_dir string);
# (2) NEURA_M2=test and (3) NEURA_M2=control at 1% with NEURA_M2_DAY0=0 (1 lived day) so the M2 trial code runs. No Traceback allowed.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i71s2_smoke"; rm -rf "$OUT"; mkdir -p "$OUT"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
export NEURA_WORLD_DIR="$REPO/results/worlds"
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
L1="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50 --dg-gate hard:p5:g6"
GATE="--rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25 --save-replay"
say() { echo "$(date '+%H:%M:%S') $*" >> "$OUT/run.log"; }
"$PY" -m a0.d47 job $L1 --world 1001 --seed 119 --scale 0.01 --out "$OUT/off_119" > "$OUT/off.log" 2>&1; say "off rc=$?"
T=$(basename "$(ls "$OUT"/off_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$REPO/results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119" "$OUT/off_119" "$T" > "$OUT/identity_off.json" 2>&1
"$PY" -c "import json,sys; d=json.load(open(sys.argv[1])); sys.exit(0 if all('world_dir' in x for x in d['different']) else 1)" "$OUT/identity_off.json"; say "identity_off rc=$? (0 = identical beyond world_dir)"
NEURA_M2=test NEURA_M2_DAY0=0 "$PY" -m a0.d47 job $L1 $GATE --world 1170 --seed 117 --scale 0.01 --out "$OUT/m2_test" > "$OUT/m2_test.log" 2>&1; say "m2_test rc=$?"
NEURA_M2=control NEURA_M2_DAY0=0 "$PY" -m a0.d47 job $L1 $GATE --world 1170 --seed 117 --scale 0.01 --out "$OUT/m2_control" > "$OUT/m2_control.log" 2>&1; say "m2_control rc=$?"
grep -l Traceback "$OUT"/*.log && say "TRACEBACK"
say "DONE"
