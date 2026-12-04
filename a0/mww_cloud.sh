#!/bin/bash
# New-user test of mww.py on a fresh server (owner 5 Dec: the public repo must be easy to use). Runs the commands of
# docs/GETTING_STARTED.md in order, as a newcomer would: fresh venv, pip install, info, pack (downloads from Zenodo),
# check, figures, demo. Each step's exit code and output go to results/mww/.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/mww"
mkdir -p "$OUT"
say() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }
STATUS="started"
finish() { rc=$?; [ "$STATUS" = "started" ] && STATUS="FAILED: exit $rc"; echo "$STATUS" > "$OUT/STATUS"; say "STATUS: $STATUS"; date -u > "$OUT/DONE"; }
trap finish EXIT
UV="$(command -v uv || true)"; [ -z "$UV" ] && [ -x /root/.local/bin/uv ] && UV=/root/.local/bin/uv
"$UV" venv --python 3.11 "$REPO/.venv" > "$OUT/venv.log" 2>&1
PY="$REPO/.venv/bin/python"
"$UV" pip install --python "$PY" -q -r requirements.txt > "$OUT/install.log" 2>&1 || { STATUS="FAILED: pip install"; exit 2; }
RESULT=""
for step in info pack check figures demo; do
  t0=$(date +%s)
  "$PY" mww.py $step > "$OUT/$step.log" 2>&1; rc=$?
  RESULT="$RESULT $step=rc$rc($(( $(date +%s) - t0 ))s)"
  say "$step rc $rc"
done
grep -q "ALL MATCH" "$OUT/check.log" && RESULT="$RESULT check_ALL_MATCH" || RESULT="$RESULT check_NOT_ALL_MATCH"
ls results/figures > "$OUT/figures_list.txt" 2>&1
STATUS="DONE:$RESULT"
