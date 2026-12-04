#!/bin/bash
# D27r on neura-1 (DEVIATIONS.md D27r and its builder's amendment; report-only). Runs from the repository root it
# lives in (expected /srv/PP/cell-place-memory). Results: results/d27r/<V>/ and results/d27r_logs/; STATUS says why
# it stopped; DONE is touched at the very end, always.
#   1. venv; D21's single-cell check (C0 runs inside every d27r command)
#   2. item 3.1.5: arm T against the BTSP-off path at S10c, seed 101 day 1 (two jobs); any difference stops
#   3. the ten counted jobs (seeds 101 to 105, arms B and T), JOBS at a time
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
case "$REPO" in
  /srv/PP/neura-brain-v2*|*neura-runs*|*neura-brain*) echo "refusing to run inside $REPO"; exit 1 ;;
esac
[ -f "$REPO/a0/d27r.py" ] || { echo "not the cell-place-memory repo with D27r"; exit 1; }
cd "$REPO"
OUT="$REPO/results/d27r_logs"
JOBS=${JOBS:-10}
if [ -f "$OUT/DONE" ]; then echo "$OUT holds a finished attempt: refusing to start"; exit 1; fi
mkdir -p "$OUT" "$REPO/build"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export PYTHONHASHSEED=0
say() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }
STATUS="started"
finish() {
  rc=$?
  [ "$STATUS" = "started" ] && STATUS="FAILED: script exited with code $rc before finishing (see the log)"
  echo "$STATUS" > "$OUT/STATUS"; say "STATUS: $STATUS"; date -u +%Y-%m-%dT%H:%M:%SZ > "$OUT/DONE"
}
trap finish EXIT
if [ -z "${PY:-}" ]; then
  VENV="$REPO/build/venv-s10c"; PY="$VENV/bin/python"
  UV="$(command -v uv || true)"; [ -z "$UV" ] && [ -x /root/.local/bin/uv ] && UV=/root/.local/bin/uv
  if [ ! -x "$PY" ]; then if [ -n "$UV" ]; then "$UV" venv --python 3.11 "$VENV"; else python3 -m venv "$VENV"; fi; fi
  if [ -n "$UV" ]; then "$UV" pip install --python "$PY" -q -r requirements.txt; else "$PY" -m pip install -q -r requirements.txt; fi
fi
export PY
{ echo "repo commit: $(cat COMMIT 2>/dev/null || echo unknown)"; echo "python: $("$PY" --version 2>&1)"; "$PY" -m pip freeze 2>/dev/null
  echo "host: $(uname -a)"; echo "cpus: $(nproc)"; free -g | head -2; } > "$OUT/env.txt"
say "1. D21 single-cell check"
"$PY" -m a0.d21 check-cell > "$OUT/check_cell.log" 2>&1 || { STATUS="STOP: D21 single-cell check failed"; exit 1; }
say "2. T against BTSP-off at S10c"
"$PY" -m a0.d27r t-vs-off --mode t > "$OUT/t_vs_off_t.log" 2>&1 &
"$PY" -m a0.d27r t-vs-off --mode off > "$OUT/t_vs_off_off.log" 2>&1 &
wait
"$PY" - <<'EOF' || { STATUS="STOP: arm T differs from the BTSP-off path at S10c (item 3.1.5)"; exit 1; }
import json, sys
a = json.load(open("results/d27r/t_vs_off_t.json")); b = json.load(open("results/d27r/t_vs_off_off.json"))
same = all(a[k] == b[k] for k in ("state_hash", "V_hash", "n_spikes"))
print("T vs BTSP-off at S10c:", "identical" if same else f"DIFFERS {a} {b}")
sys.exit(0 if same else 1)
EOF
say "3. the ten counted jobs"
for s in 101 102 103 104 105; do for a in B T; do echo "$s $a"; done; done | \
  xargs -P "$JOBS" -L 1 bash -c '"$PY" -m a0.d27r run --seed $0 --arm $1 > "'"$OUT"'/run_s$0_$1.log" 2>&1 || echo "run $0 $1 exited $?"'
STATUS="DONE: ten D27r jobs finished (evaluate at home)"
