#!/bin/bash
# LEAK wave 2 (owner queue 2026-11-08 Item 10, audits/2026-11-08_gate_leak_declared.md): eps 0.1 passed adjusted on seeds 115 to 118, so eps 0.1
# on seeds 119 to 122. eps 0 needs no run: it is bit-identical to D50 arm a (4 of 4 seeds), so D50's 119 to 122 stand in.
# PC run (4 jobs, 3 at a time, about 62 min; the server would save about 12 min, under the 15 min rule). Output into results/leak_cloud/full/leak.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/leak_cloud/full/leak"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
export NEURA_WORLD_DIR="$REPO/results/worlds"
git rev-parse HEAD > "$OUT/wave2_COMMIT"
PY=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
run() { "$PY" -m a0.d47 job --kind r6a --seed $1 --out "$OUT" --trigger d36a --cf g66d50 --cap 12 --gate-leak 0.1 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --memory-gate > "$OUT/job_e1_s$1.log" 2>&1; echo "s$1 exit $?"; }
date
run 119 & sleep 20; run 120 & sleep 20; run 121 & wait
run 122
date
n=$(ls "$OUT"/r6a_q10_q5_q6*_lk0.1_s1{19,20,21,22}.json 2>/dev/null | wc -l); echo "result files $n of 4"
grep -l Traceback "$OUT"/job_e1_s1{19,20,21,22}.log && echo TRACEBACK
