#!/usr/bin/env bash
# Item 22 runner (audits/2026-11-09_item22_declared.md): start the next job when fewer than 4 study jobs run (Item 21 counted from its
# runner log: starts minus ends) and at least 2 GB is free.
cd /d/PP/cell-place-memory-a0
export OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0 NEURA_WORLD_DIR=$PWD/results/worlds
P=/d/PP/cell-place-memory/build/venv/Scripts/python.exe
O=results/i22
L21="$1"
B="--kind r6a --trigger d36a --cap 12 --world 1001 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --memory-gate --cf g66d50"
JOBS=("a14_116|--dg-instruct core:1.4 --seed 116" "a14_117|--dg-instruct core:1.4 --seed 117"
      "a12_116|--dg-instruct core:1.2 --seed 116" "a12_117|--dg-instruct core:1.2 --seed 117"
      "b_116|--dg-instruct core:1.7 --w-ca3i-ca3 4.5 --seed 116" "b_117|--dg-instruct core:1.7 --w-ca3i-ca3 4.5 --seed 117")
mine() { local n=0; for j in "${JOBS[@]}"; do k=${j%%|*}; [ -f $O/$k.start ] && [ ! -f $O/$k.end ] && n=$((n+1)); done; echo $n; }
r21() { local s e; s=$(grep -c " start " "$L21" 2>/dev/null); e=$(grep -c " end " "$L21" 2>/dev/null); echo $((s-e)); }
freegb() { powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB)" | tr -d '\r'; }
for j in "${JOBS[@]}"; do
  k=${j%%|*}; a=${j#*|}
  while :; do
    n=$(( $(mine) + $(r21) ))
    if [ $n -lt 4 ] && [ "$(freegb)" -ge 2 ]; then break; fi
    sleep 60
  done
  touch $O/$k.start; echo "$(date) start $k (running before: $n)"
  ( $P -m a0.d47 job $B $a --out $O/$k > $O/$k.log 2>&1; echo "$(date) end $k rc $?"; touch $O/$k.end ) &
  sleep 5
done
wait
echo "$(date) all done"; grep -c Traceback $O/*.log
