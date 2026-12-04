#!/bin/bash
# Preflight smoke (owner standing rule 2026-11-04): before every server launch, run the 1% smoke(s) from a clean export of
# exactly what ships: `git archive <commit>` plus the launcher's ship extras, unpacked into an empty temp folder, never the
# working tree, so anything read from results/, data/ or another ignored path fails here first.
#
#   PRE_EXTRAS="results/worlds results/d21/<file>" bash a0/preflight_smoke.sh <commit> "<d47 job args 1>" ["<args 2>" ...]
#
# Each args string is passed to `python -m a0.d47 job` (add --scale 0.01). Runs one smoke at a time; refuses to start a
# smoke with less than 4 GB free on the PC (an S10c smoke needs about 3.5 GB). Exit 0 only if every smoke exits 0 with no
# Traceback. On failure the temp folder and logs are kept and their path printed.
set -uo pipefail
A0="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PY="${PRE_PY:-/d/PP/cell-place-memory/build/venv/Scripts/python.exe}"
COMMIT="$1"; shift
[ $# -ge 1 ] || { echo "preflight: no smoke given"; exit 2; }
TMP="$(mktemp -d)"
git -C "$A0" -c core.autocrlf=false archive --format=tar "$COMMIT" | tar -xf - -C "$TMP" || { echo "preflight: export failed"; exit 2; }
if [ -n "${PRE_EXTRAS:-}" ]; then (cd "$A0" && tar -cf - $PRE_EXTRAS) | tar -xf - -C "$TMP" || { echo "preflight: extras failed"; exit 2; }; fi
export NEURA_WORLD_DIR="$TMP/results/worlds" PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
i=0
for args in "$@"; do
  i=$((i + 1))
  free=$(powershell -NoProfile -c "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,1)" | tr -d '\r')
  awk -v f="$free" 'BEGIN { exit !(f >= 4.0) }' || { echo "preflight: only ${free} GB free on the PC (need 4): refusing (logs in $TMP)"; exit 3; }
  t0=$(date +%s)
  (cd "$TMP" && "$PY" -m a0.d47 job $args --out "$TMP/smoke_$i" > "$TMP/smoke_$i.log" 2>&1)
  rc=$?
  if [ $rc != 0 ] || grep -q Traceback "$TMP/smoke_$i.log"; then
    echo "preflight: smoke $i FAILED (rc $rc): $args"; tail -5 "$TMP/smoke_$i.log"; echo "(kept: $TMP)"; exit 1
  fi
  echo "preflight: smoke $i passed in $(( $(date +%s) - t0 )) s ($free GB free): $args"
done
# owner 2026-11-06: the resource ledger runs on the clean export; a change above 5% prints LEDGER CHANGED before any server starts
(cd "$TMP" && "$PY" -m a0.resource_ledger --check 2>/dev/null | grep '^ledger:' | sed 's/^/preflight: /') || echo "preflight: ledger check did not run"
rm -rf "$TMP"
echo "preflight: all $i smoke(s) passed from a clean export of $COMMIT"
