"""TC evaluation (DEVIATIONS TC): two-population consolidation, bases i and ii x arms s3 and s34 (g66, g1 x 115 to 118).
Per (base, arm): completion (upper, steady; CP2 rule), PC1 partial 50% and 75%, RR ratio rule and false recall, P7
(a0/rp_eval.py, a0/nr_eval.py scoring), and the declared gates against IL on the same base (same seed and memory):
- G1: CA1r(G) median over non-memory places (Hz, day-5 guard probes) <= 1.25 x IL;
- G2: the core's median rate at non-memory places under the full cue (PC1 f = 0 core_Q) <= 1.25 x IL;
- G3 (per seed, network-wide): daily CA3 mean day 5 / day 2 <= 1.15 and daily CA1r mean day 5 / day 2 <= 1.25.
A completion is clean when the memory also passes G1 and G2.
Predictions (owner sheet, Claude): base ii upper >= 4 of 8 (either arm) P 0.2; base i upper >= 4 of 8 (either arm) P 0.05;
base ii off-place core rate lower than CX ii P 0.75; partial 50% >= 4 of 8 anywhere P 0.05; no runaway both bases P 0.75.

    python -m a0.tc_eval
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import nr_eval as NE, rp_eval as RE, rr_eval as RR  # noqa: E402
from cpm import world as W  # noqa: E402

D = ROOT / "results" / "tc_merged" / "tc"   # three launches merged by a0/tc_merge.py after its checks
IL = ROOT / "results" / "il_cloud" / "full" / "il"
CX = ROOT / "results" / "cx_cloud" / "full" / "cx"
SEEDS = (115, 116, 117, 118)
TEST = {"bite": 4, "danger": 1}
BASE_TAG = {"i": "w1001_d5_pc1_rp_il", "ii": "w1001_d5_s3n0_pc1_rp_il"}


def tags(base, arm):
    t = BASE_TAG[base] + f"_tc{arm}"
    return {"g66": f"cfg66_{t}", "g1": f"cfg1_{t}"}


def load(d, tag, s):
    j = json.loads((d / f"r6a_q10_q5_q6_a36_{tag}_s{s}.json").read_text(encoding="utf-8"))
    r = json.loads((d / f"r6a_q10_q5_q6_a36_{tag}_s{s}_run.json").read_text(encoding="utf-8"))
    return j, r


def offplace(j, r, mem_places):
    gi = {n: i for i, n in enumerate(W.GROUPS)}
    out = {}
    pc = {(x["group"], x["f"]): x for x in j["pc1"]["rows"]}
    for mem, P in TEST.items():
        rates = RR.ca1r_by_place(r, gi[mem])
        g1v = float(np.median([v for k, v in rates.items() if k not in mem_places[mem]]))
        f0 = pc.get((mem, 0.0))
        g2v = float(np.median(list(f0["core_Q"].values()))) if f0 else None
        out[mem] = {"ca1r_offplace_hz": g1v, "core_offplace_hz": g2v}
    day = {x["day"]: x for x in j["rates"]}
    out["_drift"] = {"ca3_d5_d2": day[5]["ca3"] / day[2]["ca3"], "ca1r_d5_d2": day[5]["ca1r"] / day[2]["ca1r"]}
    return out


def mem_places_1001():
    import pickle
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    return {n: sorted({m.place for m in vis if n in m.events}) for n in TEST}


def main():
    mem_places = mem_places_1001()
    out = {}
    for base in ("i", "ii"):
        ilt = {"i": "cfg66_w1001_d5_pc1_rp_il", "ii": "cfg66_w1001_d5_s3n0_pc1_rp_il"}[base]
        ref = {s: offplace(*load(IL, ilt, s), mem_places) for s in SEEDS}
        for arm in ("s3", "s34"):
            tg = tags(base, arm)
            RE.D, RE.TAGS = D, tg
            NE.D, NE.TAGS = D, tg
            print(f"===== base {base} arm {arm}")
            RE.main()
            rp = json.loads((D / "evaluate.json").read_text(encoding="utf-8"))
            pc = NE.pc1_score()
            gates, clean = [], 0
            up = {(x["seed"], x["group"]): x["passed"] for x in rp["completion"]["upper|g66"]["rows"]}
            for s in SEEDS:
                j, r = load(D, tg["g66"], s)
                m = offplace(j, r, mem_places)
                dr = m["_drift"]
                g3 = dr["ca3_d5_d2"] <= 1.15 and dr["ca1r_d5_d2"] <= 1.25
                for mem in TEST:
                    a, b = m[mem], ref[s][mem]
                    g1 = a["ca1r_offplace_hz"] <= 1.25 * b["ca1r_offplace_hz"]
                    g2 = a["core_offplace_hz"] is not None and b["core_offplace_hz"] is not None and a["core_offplace_hz"] <= 1.25 * b["core_offplace_hz"]
                    clean += bool(up.get((s, mem)) and g1 and g2)
                    gates.append({"seed": s, "mem": mem, "G1": bool(g1), "G2": bool(g2), "G3_seed": bool(g3),
                                  "ca1r_off": round(a["ca1r_offplace_hz"], 2), "ca1r_off_IL": round(b["ca1r_offplace_hz"], 2),
                                  "core_off": None if a["core_offplace_hz"] is None else round(a["core_offplace_hz"], 2),
                                  "core_off_IL": None if b["core_offplace_hz"] is None else round(b["core_offplace_hz"], 2),
                                  "ca3_d5_d2": round(dr["ca3_d5_d2"], 3), "ca1r_d5_d2": round(dr["ca1r_d5_d2"], 3),
                                  "upper_pass": bool(up.get((s, mem)))})
            tcs = [load(D, tg["g66"], s)[0].get("tc") for s in SEEDS]
            out[f"{base}|{arm}"] = {
                "completion": {k: {mm: v[mm] for mm in ("passed", "n")} | {"rises": [round(x["rise"], 2) for x in v["rows"]]} for k, v in rp["completion"].items()},
                "partial": {k: {mm: v[mm] for mm in ("passed", "n")} for k, v in pc.items()},
                "rr": {a_: {mm: v[mm] for mm in ("recall_passed", "n", "false_recall_share")} for a_, v in rp["rr"].items()},
                "runaway_any": not rp["predictions"]["no_runaway_P0.7"], "gates": gates,
                "G1_pass": sum(g["G1"] for g in gates), "G2_pass": sum(g["G2"] for g in gates), "G3_seeds_pass": sum(g["G3_seed"] for g in gates) // 2,
                "clean_completions": clean,
                "own_core_W_mean": [{k: round(y["W_mean"], 3) for k, y in (t or {}).get("own_core", {}).items()} for t in tcs],
                "own_core_share_captured": [{k: round(y["share_captured"], 3) for k, y in (t or {}).get("own_core", {}).items()} for t in tcs],
                "set4_core_p5_p50": [((json.loads((D / f"r6a_q10_q5_q6_a36_{tg['g66']}_s{s}.json").read_text(encoding="utf-8")).get("iltd") or {}).get("set4_ratio_core_p5_p50_p95") or [None, None])[:2] for s in SEEDS]}
            print("gates G1/G2/G3:", out[f"{base}|{arm}"]["G1_pass"], out[f"{base}|{arm}"]["G2_pass"], out[f"{base}|{arm}"]["G3_seeds_pass"], "clean", clean)
    cxii = []
    for s in SEEDS:
        m = offplace(*load(CX, "cfg66_w1001_d5_s3n0_pc1_rp_il_cx", s), mem_places)
        cxii += [m[k]["core_offplace_hz"] for k in TEST]
    tcii = {arm: [g["core_off"] for g in out[f"ii|{arm}"]["gates"]] for arm in ("s3", "s34")}
    pred = {"ii_upper_ge4_either_P0.2": max(out[f"ii|{a}"]["completion"]["upper|g66"]["passed"] for a in ("s3", "s34")) >= 4,
            "i_upper_ge4_either_P0.05": max(out[f"i|{a}"]["completion"]["upper|g66"]["passed"] for a in ("s3", "s34")) >= 4,
            "ii_offplace_core_below_CXii_P0.75": all(np.median(v) < np.median(cxii) for v in tcii.values()),
            "partial50_ge4_anywhere_P0.05": max(o["partial"]["0.5|g66"]["passed"] for o in out.values()) >= 4,
            "no_runaway_both_P0.75": not any(o["runaway_any"] for o in out.values())}
    res = {"arms": out, "cx_ii_core_off_hz": cxii, "predictions": pred}
    (D / "evaluate_tc.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps(pred, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
