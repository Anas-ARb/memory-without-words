#!/bin/bash
# S10c re-tune on neura-1 (DEVIATIONS.md D23, D24, D24a-rev, D24b). Tuning, world 1, not a result.
# Runs from the repository root it lives in (expected /srv/PP/cell-place-memory). Results: results/s10c_retune/;
# STATUS says why it stopped; DONE is touched at the very end, always. Refuses to start if DONE exists.
#
#   cd /srv/PP/cell-place-memory && nohup bash a0/s10c_cloud.sh > results_s10c_cloud.log 2>&1 &
#
#   0. venv build/venv-s10c from requirements.txt; env.txt          (PY=... overrides, for the PC dry run)
#   1. D24 item 7 build check on this machine (S10cCircuit at D16 sizes == D21Circuit)
#   2. cross-machine check: A01 seed 101 rerun here; its summary must equal the PC's (results/s10c_retune/pc/)
#   3. stage A: the 23 remaining runs (A01 s101 is the PC's), JOBS in parallel; select
#   4. stage B on stage A's winner: 12 runs; select
#   5. confirmation: the stage-B winner, days 1 to 4, seeds 101 to 104; if it fails, the second-ranked once
#   Any stop rule of D24 item 8 ends the script with its STATUS; no second grid is run here.
set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
case "$REPO" in
  /srv/PP/neura-brain-v2*|*neura-runs*|*neura-brain*) echo "refusing to run inside $REPO"; exit 1 ;;
esac
[ -f "$REPO/a0/s10c.py" ] && [ -f "$REPO/cpm/circuit_s10c.py" ] || { echo "not the cell-place-memory repo with S10c"; exit 1; }
cd "$REPO"
OUT="$REPO/results/s10c_retune"
JOBS=${JOBS:-10}
DRY=${DRY:-0}
if [ -f "$OUT/DONE" ]; then echo "$OUT holds a finished attempt: refusing to start"; exit 1; fi
mkdir -p "$OUT/grid" "$OUT/confirm" "$REPO/build"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export PYTHONHASHSEED=0
say() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }
STATUS="started"
finish() {
  rc=$?
  [ "$STATUS" = "started" ] && STATUS="FAILED: script exited with code $rc before finishing (see the log)"
  echo "$STATUS" > "$OUT/STATUS"
  say "STATUS: $STATUS"
  date -u +%Y-%m-%dT%H:%M:%SZ > "$OUT/DONE"
}
trap finish EXIT

if [ -z "${PY:-}" ]; then
  VENV="$REPO/build/venv-s10c"
  PY="$VENV/bin/python"
  UV="$(command -v uv || true)"
  [ -z "$UV" ] && [ -x /root/.local/bin/uv ] && UV=/root/.local/bin/uv
  if [ ! -x "$PY" ]; then
    if [ -n "$UV" ]; then "$UV" venv --python 3.11 "$VENV"; else python3 -m venv "$VENV"; fi
  fi
  if [ -n "$UV" ]; then "$UV" pip install --python "$PY" -q -r requirements.txt; else "$PY" -m pip install -q -r requirements.txt; fi
fi
{ echo "repo commit: $(cat COMMIT 2>/dev/null || git rev-parse HEAD 2>/dev/null || echo unknown)"
  echo "python: $("$PY" --version 2>&1)"; "$PY" -m pip freeze 2>/dev/null || true
  echo "host: $(uname -a)"; echo "cpus: $(nproc)"; free -g 2>/dev/null | head -2; } > "$OUT/env.txt"

TS=""
[ "$DRY" = 1 ] && TS="--time-scale 0.01"
run_list() {   # lines "cand seed days [--confirm]" on stdin, JOBS at a time
  xargs -P "$JOBS" -L 1 bash -c 'c=$0; s=$1; d=$2; f=${3:-}; "$PY" -m a0.s10c run --cand $c --seed $s --days $d $f '"$TS"' > "'"$OUT"'/log_${c}_s${s}_d${d}.log" 2>&1 || echo "run $c $s exited $?"'
}
export PY

if [ "$DRY" != 1 ]; then
  say "1. build check on this machine"
  "$PY" -m a0.s10c check-build > "$OUT/log_check_build.log" 2>&1 || { STATUS="STOP: build check failed on the server"; exit 1; }
  say "2. cross-machine check: A01 seed 101"
  mv "$OUT/grid/A01_s101_d2_summary.json" "$OUT/pc_A01_s101_d2_summary.json" 2>/dev/null || true
  rm -f "$OUT/grid/A01_s101_d2.json"
  echo "A01 101 2" | run_list
  "$PY" - <<'EOF' || { STATUS="STOP: cross-machine check differs (A01 seed 101)"; exit 1; }
import json, sys
a = json.load(open("results/s10c_retune/pc_A01_s101_d2_summary.json"))
b = json.load(open("results/s10c_retune/grid/A01_s101_d2_summary.json"))
keys = ("status", "rates", "cue_mean", "cues_below_5pct", "stop", "filters", "params_sha256", "sim_s")
diff = [k for k in keys if a.get(k) != b.get(k)]
print("cross-machine A01 s101:", "identical" if not diff else f"DIFFERS in {diff}")
sys.exit(1 if diff else 0)
EOF
fi

say "3. stage A"
if [ "$DRY" = 1 ]; then
  printf "A12 101 2\n" | run_list
  "$PY" -m a0.s10c select --stage A --sub grid_dry > "$OUT/log_select_A.log" 2>&1
  STATUS="DRY: plumbing ran (stage A one run at 1%, selection)"; exit 0
fi
for c in A01 A02 A03 A04 A05 A06 A07 A08 A09 A10 A11 A12; do for s in 101 102; do
  [ "$c $s" = "A01 101" ] && continue; echo "$c $s 2"; done; done | run_list
"$PY" -m a0.s10c select --stage A > "$OUT/log_select_A.log" 2>&1
WA=$("$PY" -c "import json;print(json.load(open('results/s10c_retune/select_stage_A.json'))['winner'] or '')")
[ -z "$WA" ] && { STATUS="STOP: stage A has no candidate passing on both seeds (D24 item 8: second-grid rule applies, decided at home)"; exit 0; }
say "stage A winner $WA"

say "4. stage B on $WA"
"$PY" -m a0.s10c make-grid --stage B --winner-a "$WA" > "$OUT/log_make_grid_B.log" 2>&1
for k in 01 02 03 04 05 06; do for s in 101 102; do echo "B$k $s 2"; done; done | run_list
"$PY" -m a0.s10c select --stage B > "$OUT/log_select_B.log" 2>&1
WB=$("$PY" -c "import json;print(json.load(open('results/s10c_retune/select_stage_B.json'))['winner'] or '')")
B2=$("$PY" -c "import json;r=json.load(open('results/s10c_retune/select_stage_B.json'))['ranked'];print(r[1] if len(r)>1 else '')")
[ -z "$WB" ] && { STATUS="STOP: stage B has no candidate passing on both seeds (D24 item 8)"; exit 0; }
say "stage B winner $WB (second $B2)"

say "5. confirmation of $WB"
for s in 101 102 103 104; do echo "$WB $s 4 --confirm"; done | run_list
"$PY" -m a0.s10c confirm --cand "$WB" > "$OUT/log_confirm_$WB.log" 2>&1
OK=$("$PY" -c "import json;print(json.load(open('results/s10c_retune/confirm_$WB.json'))['pass'])")
if [ "$OK" != "True" ]; then
  [ -z "$B2" ] && { STATUS="STOP: confirmation of $WB failed and no second-ranked candidate"; exit 0; }
  say "confirmation of $WB failed: second-ranked $B2 once"
  for s in 101 102 103 104; do echo "$B2 $s 4 --confirm"; done | run_list
  "$PY" -m a0.s10c confirm --cand "$B2" > "$OUT/log_confirm_$B2.log" 2>&1
  OK2=$("$PY" -c "import json;print(json.load(open('results/s10c_retune/confirm_$B2.json'))['pass'])")
  [ "$OK2" != "True" ] && { STATUS="STOP: both ranked candidates failed confirmation ($WB, $B2)"; exit 0; }
  STATUS="DONE: selected $B2 (after $WB failed confirmation); freeze after the auditor's review"; exit 0
fi
STATUS="DONE: selected $WB; freeze after the auditor's review"
