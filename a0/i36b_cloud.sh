#!/bin/bash
# Item 36b (audits/2026-11-10_item36b_declared.md): first CA1 learning test (BTSP on CA3 -> CA1, a0/ca1learn.py) with the CA1 recorder. L1 and g1 for L1 on w1001 119/125/126/127/128 and
# w1170 116/117/119/120, all with the read-only CA1 recorder (NEURA_CA1REC=lesion). 18 jobs, 2 rounds of at most 12. Results: results/i36b/<arm>_<seed>.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i36b"
mkdir -p "$OUT"
[ -f "$OUT/DONE" ] && { echo "finished attempt present: refusing"; exit 1; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
export NEURA_WORLD_DIR="$REPO/results/worlds"
export NEURA_CA1REC=lesion
export NEURA_CA1LEARN=1
say() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*"; }
STATUS="started"
finish() { rc=$?; [ "$STATUS" = "started" ] && STATUS="FAILED: exit $rc"; echo "$STATUS" > "$OUT/STATUS"; say "STATUS: $STATUS"; date -u > "$OUT/DONE"; }
trap finish EXIT
VENV="$REPO/build/venv-s10c"; PY="$VENV/bin/python"
UV="$(command -v uv || true)"; [ -z "$UV" ] && [ -x /root/.local/bin/uv ] && UV=/root/.local/bin/uv
if [ ! -x "$PY" ]; then if [ -n "$UV" ]; then "$UV" venv --python 3.11 "$VENV"; else python3 -m venv "$VENV"; fi; fi
if [ -n "$UV" ]; then "$UV" pip install --python "$PY" -q -r requirements.txt; else "$PY" -m pip install -q -r requirements.txt; fi
export PY OUT
"$PY" -m a0.d36 check-gen > "$OUT/check_gen.log" 2>&1 || { STATUS="FAILED: check-gen"; exit 3; }
"$PY" -m a0.world_ship guard --out "$OUT/d38_guard.json" > "$OUT/guard.log" 2>&1 || { STATUS="FAILED: D38 guard"; exit 8; }
source "$REPO/a0/wave_lib.sh"
COM="--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7 --w-ca3i-ca3 6.0"
job_cmd() { case "$1" in
  L1) echo "$PY -m a0.d47 job $COM --world 1001 --cf g66d50 --seed $2 --out $OUT/L1_$2";;
  L1w) echo "$PY -m a0.d47 job $COM --world 1170 --cf g66d50 --seed $2 --out $OUT/L1w_$2";;
  g1) echo "$PY -m a0.d47 job $COM --world 1001 --cf g1 --ref-arm g66d50 --seed $2 --out $OUT/g1_$2";;
  g1w) echo "$PY -m a0.d47 job $COM --world 1170 --cf g1 --ref-arm g66d50 --seed $2 --out $OUT/g1w_$2";; esac; }
# gate (the PC content check was stopped for memory; owner rule 08:31): a 1-day L1 job with learning on, then the dW check
"$PY" -m a0.d47 job ${COM/--days 5/--days 1} --world 1001 --cf g66d50 --seed 119 --out "$OUT/gate" > "$OUT/gate.log" 2>&1 || { STATUS="FAILED: gate job"; exit 6; }
grep -q Traceback "$OUT/gate.log" && { STATUS="FAILED: gate traceback"; exit 6; }
"$PY" - "$OUT/gate" > "$OUT/gate_check.txt" 2>&1 <<'PYEOF' || { STATUS="FAILED: gate check $(tail -n 1 "$OUT/gate_check.txt")"; exit 6; }
import glob, json, sys
d = sys.argv[1]
L = json.load(open(glob.glob(d + "/*_ca1learn.json")[0]))
R = json.load(open(glob.glob(d + "/*_ca1rec.json")[0]))
pm = L.get("potentiated_W_median")
ca1 = [m[k]["ca1_sum"] for m in R["mem"].values() for k in ("a0", "a1", "aB")]
print(json.dumps({"plateaus": L["plateaus"], "n_potentiated": L["n_potentiated"], "potentiated_W_median": pm, "W_pct": L["W_p5_p50_p95_p99_max"], "ca1_probe_spikes": ca1}))
ok = L["plateaus"] > 0 and pm is not None and 1.2 <= pm <= 2.5 and min(ca1) > 0
print("GATE", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
PYEOF
say "guard and gate passed (dW check); 18 jobs, at most 12 at once (CA1 learning and recorder on)"
printf "L1 119\nL1 125\nL1 126\nL1 127\nL1 128\nL1w 116\nL1w 117\nL1w 119\nL1w 120\ng1 119\ng1 125\ng1 126\ng1 127\ng1 128\ng1w 116\ng1w 117\ng1w 119\ng1w 120\n" | run_wave "$OUT" 12 20 4000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
n=$(ls "$OUT"/*_1[12][0-9]/*_ca1rec.json 2>/dev/null | wc -l)
[ "$n" = 18 ] || { STATUS="FAILED: $n of 18 ca1rec files"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: Item 36b finished"
