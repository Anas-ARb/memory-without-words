#!/bin/bash
# Item 38 (audits/2026-11-11_item38_declared.md): CA1 line-4 test again with candidate 1 (6.7 mV ramp cap + heterosynaptic sum conservation,
# a0/ca1learn.py sub-flags) and the core-drive measurement (a0/ca1rec.py), with the CA1 recorder. Stops after the gate if the core is not
# suprathreshold at the wrong place (review rule). L1 and g1 for L1 on w1001 119/125/126/127/128 and
# w1170 116/117/119/120, all with the read-only CA1 recorder (NEURA_CA1REC=lesion). 18 jobs, 2 rounds of at most 12. Results: results/i38/<arm>_<seed>. A 1-day identity gate (sub-flags off, against the 36b gate) and a content gate run first.
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO"
OUT="$REPO/results/i38"
mkdir -p "$OUT"
[ -f "$OUT/DONE" ] && { echo "finished attempt present: refusing"; exit 1; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONHASHSEED=0
export NEURA_WORLD_DIR="$REPO/results/worlds"
export NEURA_CA1REC=lesion
export NEURA_CA1LEARN=1
SUB="NEURA_CA1L_CAP=6.7 NEURA_CA1L_CONS=1 NEURA_CA1L_DRIVE=1"
export NEURA_CA1L_CAP=6.7 NEURA_CA1L_CONS=1 NEURA_CA1L_DRIVE=1
unset NEURA_CA1L_GATE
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
# gate 1 (identity): the Item 36b gate job on this commit with the new sub-flags unset must be bit-identical to the shipped 36b gate output
# gate 2 (content): the same 1-day job with the sub-flags on; both run at once
REF="$REPO/results/i36b_cloud/results/i36b/gate"
[ -d "$REF" ] || { STATUS="FAILED: 36b reference gate not shipped"; exit 6; }
( env -u NEURA_CA1L_GATE -u NEURA_CA1L_CAP -u NEURA_CA1L_CONS -u NEURA_CA1L_DRIVE "$PY" -m a0.d47 job ${COM/--days 5/--days 1} --world 1001 --cf g66d50 --seed 119 --out "$OUT/gate_off" > "$OUT/gate_off.log" 2>&1 ) &
P1=$!
"$PY" -m a0.d47 job ${COM/--days 5/--days 1} --world 1001 --cf g66d50 --seed 119 --out "$OUT/gate" > "$OUT/gate.log" 2>&1
R2=$?
wait $P1; R1=$?
[ "$R1" = 0 ] || { STATUS="FAILED: gate_off job"; exit 6; }
[ "$R2" = 0 ] || { STATUS="FAILED: gate job"; exit 6; }
grep -q Traceback "$OUT/gate.log" "$OUT/gate_off.log" && { STATUS="FAILED: gate traceback"; exit 6; }
T=$(basename "$(ls "$REF"/*_run.json)" _run.json)
"$PY" -m a0.bitid_cmp "$REF" "$OUT/gate_off" "$T" > "$OUT/gate_off_identity.json" 2>&1 || { STATUS="FAILED: sub-flags-off run differs from 36b"; exit 6; }
for f in _ca1learn.json _ca1rec.json; do cmp -s "$REF/$T$f" "$OUT/gate_off/$T$f" || { STATUS="FAILED: $f differs from 36b"; exit 6; }; done
"$PY" - "$OUT/gate" > "$OUT/gate_check.txt" 2>&1 <<'PYEOF'
import glob, json, sys
d = sys.argv[1]
L = json.load(open(glob.glob(d + "/*_ca1learn.json")[0]))
R = json.load(open(glob.glob(d + "/*_ca1rec.json")[0]))
pm = L.get("potentiated_W_median")
ca1 = [m[k]["ca1_sum"] for m in R["mem"].values() for k in ("a0", "a1", "aB")]
print(json.dumps({k: L.get(k) for k in ("plateaus", "n_potentiated", "potentiated_W_median", "W_p5_p50_p95_p99_max", "gate_rho", "gate_mem_keys", "gate_overlap_with_place_gate", "cap_cells_scaled", "cap_dv_p50_p95_max", "cons_cells_scaled", "cons_factor_p5_p50")} | {"ca1_probe_spikes": ca1}))
ok = L["plateaus"] > 0 and L["n_potentiated"] > 0 and min(ca1) > 0 and L.get("cons_cells_scaled") is not None and "cap_cells_scaled" in L
dr = [m.get("drive") for m in R["mem"].values()]
ok = ok and len(dr) > 0 and all(d is not None for d in dr)
def part(d):
    return d["plateau_cells"] or d["all_cells"]
def mean(x):
    return sum(x) / len(x) if x else None
fq = [part(d)["frac_core_plus_ecQ_supra"] for d in dr] if ok else []
fm = [part(d)["frac_coremax_plus_ecQ_supra"] for d in dr] if ok else []
fa = [part(d)["frac_core_alone_supra"] for d in dr] if ok else []
summ = {"mean_frac_core_plus_ecQ_supra": mean(fq), "mean_frac_coremax_plus_ecQ_supra": mean(fm), "mean_frac_core_alone_supra": mean(fa)}
if ok:
    summ.update({"core_mv_p50": [part(d)["core_mv_p50_p95"][0] for d in dr], "core_learned_gain_mv_p50": [part(d)["core_learned_gain_mv_p50_p95"][0] for d in dr],
                 "coremax_mv_p50": [part(d)["coremax_mv_p50"] for d in dr], "ec_P_mv_p50": [part(d)["ec_P_mv_p50"] for d in dr],
                 "ec_Q_mv_p50": [part(d)["ec_Q_mv_p50"] for d in dr], "theta_mv": [part(d)["theta_mv"] for d in dr],
                 "G_cap_frac_p50": [d["G_cap_frac_p50"] for d in dr], "core_rate_hz_mean": [d["core_rate_hz_mean"] for d in dr],
                 "plateau_cells_n": [(d["plateau_cells"] or {}).get("n") for d in dr]})
print(json.dumps(summ))
if not ok:
    print("GATE FAIL")
    sys.exit(1)
supra = summ["mean_frac_core_plus_ecQ_supra"] >= 0.10 or summ["mean_frac_coremax_plus_ecQ_supra"] >= 0.10
print("GATE", "PASS" if supra else "STOP: core not suprathreshold at the wrong place")
sys.exit(0 if supra else 2)
PYEOF
GRC=$?
[ "$GRC" = 2 ] && { STATUS="STOP: $(tail -n 1 "$OUT/gate_check.txt") (review rule: report, no wave)"; exit 0; }
[ "$GRC" = 0 ] || { STATUS="FAILED: gate check $(tail -n 1 "$OUT/gate_check.txt")"; exit 6; }
say "guard, identity gate and content gate passed; 18 jobs, at most 12 at once (CA1 learning with $SUB, recorder on)"
printf "L1 119\nL1 125\nL1 126\nL1 127\nL1 128\nL1w 116\nL1w 117\nL1w 119\nL1w 120\ng1 119\ng1 125\ng1 126\ng1 127\ng1 128\ng1w 116\ng1w 117\ng1w 119\ng1w 120\n" | run_wave "$OUT" 12 20 4000 > "$OUT/wave.log" 2>&1 || { STATUS="FAILED: wave $(tail -n 1 "$OUT/wave.log")"; exit 4; }
n=$(ls "$OUT"/*_1[12][0-9]/*_ca1rec.json 2>/dev/null | wc -l)
[ "$n" = 18 ] || { STATUS="FAILED: $n of 18 ca1rec files"; exit 4; }
if grep -l Traceback "$OUT"/job_*.log >/dev/null 2>&1; then STATUS="FAILED: traceback"; exit 5; fi
STATUS="DONE: Item 38 finished"
