"""RP evaluation (DEVIATIONS RP). Day 5, world 1001, g66 and g1 with repeated plateaus and the binary Q6b rule.
- Completion (CP2 rule unchanged), CA3i intact ("asis"), for the upper-bound burst cue and the CP2 steady cue.
- Full-cue recall and false recall at CA1r(G) by the RR rule (a0/rr_eval.py functions).
- Core overlap between memories (union of hits per (group, place), all pairs with at least 4 cells); plateaus per core cell.
- P7 and the peak 1-s rule.
Predictions (owner sheet, Claude): upper >= 4 of 8, P 0.4; steady >= 4 of 8, P 0.2; no runaway, P 0.7; RR full-cue recall
>= 5 of 8 with false recall < 10%, P 0.6.

    python -m a0.rp_eval
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import cp_eval as CE, rr_eval as RR  # noqa: E402
from cpm import world as W  # noqa: E402

D = ROOT / "results" / "rp_cloud" / "full" / "rp"
SEEDS = (115, 116, 117, 118)
TAGS = {"g66": "cfg66_w1001_d5_rp", "g1": "cfg1_w1001_d5_rp"}
TEST = {"bite": 4, "danger": 1}


def main():
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    gi = {n: i for i, n in enumerate(W.GROUPS)}
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    mem_places = {n: {m.place for m in vis if n in m.events} for n in TEST}
    rows, p7, runs, extra = {}, {}, {}, {}
    for arm, t in TAGS.items():
        for s in SEEDS:
            x = json.loads((D / f"r6a_q10_q5_q6_a36_{t}_s{s}.json").read_text(encoding="utf-8"))
            r = json.loads((D / f"r6a_q10_q5_q6_a36_{t}_s{s}_run.json").read_text(encoding="utf-8"))
            p7[(arm, s)] = CE.p7(x)
            runs[(arm, s)] = r
            for q in x["xd"]["rows"]:
                rows[(arm, s, q["group"])] = q
            ens = [np.asarray(e) for e in r["ev_ensembles"]]
            cores, counts = {}, {}
            for rec in r["d36a"]["log"]:
                for g in rec["groups"]:
                    hit = np.asarray(g["hit"], bool)
                    cells = ens[g["g"]][hit].tolist()
                    key = (g["g"], rec["place"])
                    cores.setdefault(key, set()).update(cells)
                    cc = counts.setdefault(key, {})
                    for c_ in cells:
                        cc[c_] = cc.get(c_, 0) + 1
            big = [v for v in cores.values() if len(v) >= 4]
            ov = [len(a & b) / max(min(len(a), len(b)), 1) for i, a in enumerate(big) for b in big[i + 1:]]
            bite, dang = cores.get((gi["bite"], 4), set()), cores.get((gi["danger"], 1), set())
            extra[(arm, s)] = {"overlap_all_pairs_mean": float(np.mean(ov)) if ov else None,
                               "overlap_bite_danger": len(bite & dang),
                               "plateaus_per_core_cell": {n: float(np.mean(list(counts.get((gi[n], P), {0: 0}).values()))) for n, P in TEST.items()},
                               "rp_calls": x.get("rp_calls"), "q6b_W": (x.get("q6b") or {}).get("W_p5_p50_p95_p99_max")}
    comp = {}
    for cue in ("upper", "steady"):
        for arm in TAGS:
            res = []
            for s in SEEDS:
                for grp in TEST:
                    q = rows.get((arm, s, grp))
                    if q is None:
                        continue
                    v = q["conds"]["asis"]
                    rise = v[f"B_{cue}"] - v["B_silent"]
                    g1 = rows.get(("g1", s, grp))
                    rc = (g1["conds"]["asis"][f"B_{cue}"] - g1["conds"]["asis"]["B_silent"]) if g1 else None
                    ok = rise >= 1.0 and v[f"B_{cue}"] >= 2.0 * v["B_silent"] and (rise > rc if (arm == "g66" and rc is not None) else True)
                    res.append({"seed": s, "group": grp, "rise": rise, "rise_g1": rc, "ca3i_hz": v[f"ca3i_hz_{cue}"],
                                "A": v["A_spikes_per_burst_upper"] if cue == "upper" else v["A_steady_hz"], "passed": bool(ok)})
            comp[f"{cue}|{arm}"] = {"passed": sum(r_["passed"] for r_ in res), "n": len(res), "rows": res}
    rr = {}
    for arm in TAGS:
        hits, rows_fa = [], []
        for s in SEEDS:
            r = runs[(arm, s)]
            for name, P in TEST.items():
                rates = RR.ca1r_by_place(r, gi[name])
                ratio, rise, _ = RR.score(rates, P)
                g1r = RR.score(RR.ca1r_by_place(runs[("g1", s)], gi[name]), P)[0]
                ok = ratio >= 2.0 and rise >= 1.0 and (g1r < ratio if arm == "g66" else True)
                hits.append({"seed": s, "memory": name, "ratio": ratio, "rise_hz": rise, "g1_ratio": g1r, "passed": bool(ok)})
                for Q in rates:
                    if Q not in mem_places[name]:
                        rq, dq, _ = RR.score(rates, Q)
                        rows_fa.append(bool(rq >= 2.0 and dq >= 1.0))
        rr[arm] = {"recall_passed": sum(h["passed"] for h in hits), "n": len(hits), "false_recall_share": float(np.mean(rows_fa)), "rows": hits}
    pred = {"upper_ge4_P0.4": comp["upper|g66"]["passed"] >= 4, "steady_ge4_P0.2": comp["steady|g66"]["passed"] >= 4,
            "no_runaway_P0.7": not any(p7[k]["runaway"] for k in p7),
            "rr_ge5_and_false_lt10_P0.6": rr["g66"]["recall_passed"] >= 5 and rr["g66"]["false_recall_share"] < 0.10}
    res = {"completion": comp, "rr": rr, "extra": {f"{a}_{s}": v for (a, s), v in extra.items()}, "predictions": pred,
           "p7": {f"{a}_{s}": {k: v for k, v in p7[(a, s)].items()} for (a, s) in p7}}
    (D / "evaluate.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    for k, o in comp.items():
        print(k, "passed", o["passed"], "of", o["n"], "| rise", [round(r_["rise"], 2) for r_ in o["rows"]], "| CA3i", [round(r_["ca3i_hz"], 1) for r_ in o["rows"]])
    for arm, o in rr.items():
        print("RR", arm, "recall", o["recall_passed"], "of", o["n"], "| false recall %.1f%%" % (100 * o["false_recall_share"]),
              [(h["memory"], round(h["ratio"], 2), round(h["rise_hz"], 2)) for h in o["rows"]])
    for k, v in extra.items():
        print("extra", k, v)
    print("runaway:", {f"{a}_{s}": (p7[(a, s)]["runaway"], p7[(a, s)]["over_15pct"]) for (a, s) in p7})
    print(json.dumps(pred))
    return 0


if __name__ == "__main__":
    sys.exit(main())
