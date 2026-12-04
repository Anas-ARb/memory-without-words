#!/bin/bash
# Containment check (owner 4 Dec: "fix these problems and make sure everything is working correctly"). Runs on the
# server from a clean export of one commit, shipped by cloud/launchers/run_verify.sh (the project's own cloud tools).
# Pass = the working-design L1 command at 1% scale finishes with no traceback AND is bit-identical to the 47b 1%
# reference (only the world_dir path string may differ), i.e. the moved setup reproduces earlier results exactly.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
N="verify"
OUT="$REPO/results/$N"
mkdir -p "$OUT"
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
"$PY" -c "import numpy, numba; print('numpy', numpy.__version__, 'numba', numba.__version__)" > "$OUT/versions.txt"
"$PY" -m compileall -q a0 cpm tune cloud > "$OUT/compileall.log" 2>&1 || { STATUS="FAILED: a Python file in a0, cpm, tune or cloud does not compile"; exit 9; }
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 world guard"; exit 8; }
L1="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50 --dg-gate hard:p5:g6"
OLD="$REPO/results/c2se_47b_cloud/results/c2se_47b/smoke/ref_L1_119"
"$PY" -m a0.d47 job $L1 --world 1001 --seed 119 --scale 0.01 --out "$OUT/off_119" > "$OUT/off.log" 2>&1 || { STATUS="FAILED: smoke rc $?"; exit 6; }
grep -q Traceback "$OUT/off.log" && { STATUS="FAILED: smoke traceback"; exit 6; }
T=$(basename "$(ls "$OUT"/off_119/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$OLD" "$OUT/off_119" "$T" > "$OUT/identity.json" 2>&1
"$PY" -c "import json,sys; d=json.load(open(sys.argv[1])); sys.exit(0 if all('world_dir' in x for x in d['different']) else 1)" "$OUT/identity.json" \
  || { STATUS="FAILED: 1% output differs from the 47b reference (beyond the world_dir path string)"; exit 7; }
# Proof-pack checker (publication/check/check_headline.py, numpy only) on the pack's shipped data: every number MATCH.
PACK=$(ls -d "$REPO"/results/publication/proof_pack_* 2>/dev/null | tail -n 1)
[ -n "$PACK" ] || { STATUS="FAILED: proof pack data not shipped"; exit 10; }
"$PY" -I "$REPO/publication/check/check_headline.py" "$PACK" > "$OUT/check_headline.txt" 2>&1 \
  || { STATUS="FAILED: proof-pack checker did not print ALL MATCH (see check_headline.txt)"; exit 10; }
# Report figures from the same pack data (publication/check/make_figures.py, numpy only, SVG). A figure error is
# reported in STATUS but does not undo the checks above.
FIG="figures: ok"
"$PY" -I "$REPO/publication/check/make_figures.py" "$PACK" "$OUT/figures" > "$OUT/figures.log" 2>&1 || FIG="figures: ERRORS (see figures.log)"
STATUS="DONE: verify passed (clean export, project cloud tools, bit-identical to the 47b 1% reference, proof-pack checker ALL MATCH); $FIG"
