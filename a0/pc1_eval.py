"""PC1 evaluation (DEVIATIONS PC1), pass rule fixed before the run.

Per f in (0.5, 0.75), arm (g66, g1), seed, test memory (bite at 4, danger at 1), day 5:
(1) core_P(partial) >= 2.0 x median over non-memory places of core(partial);
(2) retention = core_P(partial) / core_P(full) >= 0.60;
(3) (g66 only) retention - retention of P's active non-core cells >= 0.15.
g66 passes on (1)(2)(3), g1 on (1)(2). CA1r(G) under the partial cue with the RR rule (ratio >= 2.0 vs the median of the
other places, rise >= 1 Hz; g66 also above the paired g1 ratio). Theta: CP2-type B response (place off) with theta EC.
Predictions (owner sheet, Claude): g66 >= 4 of 8 at 50%, P 0.25; at 75%, P 0.1; g1 <= 1 of 8, P 0.85; theta lifts B to
>= 1 spike per cell per read in any memory, P 0.15.

    python -m a0.pc1_eval
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import cp_eval as CE  # noqa: E402

D = ROOT / "results" / "pc1_cloud" / "full" / "pc1"
SEEDS = (115, 116, 117, 118)
TAGS = {"g66": "cfg66_w1001_d5_pc1", "g1": "cfg1_w1001_d5_pc1"}


def main():
    data, theta, p7 = {}, {}, {}
    for arm, t in TAGS.items():
        for s in SEEDS:
            x = json.loads((D / f"r6a_q10_q5_q6_a36_{t}_s{s}.json").read_text(encoding="utf-8"))
            p7[(arm, s)] = CE.p7(x)
            for q in x["pc1"]["rows"]:
                data[(arm, s, q["group"], q["f"])] = q
            for q in x["pc1"]["theta"]:
                theta[(arm, s, q["group"])] = q
    out = {}
    for f in (0.5, 0.75):
        out[str(f)] = {}
        for arm in TAGS:
            rows = []
            for s in SEEDS:
                for grp in ("bite", "danger"):
                    q, full = data.get((arm, s, grp, f)), data.get((arm, s, grp, 0.0))
                    if q is None or full is None:
                        continue
                    medQ = float(np.median(list(q["core_Q"].values())))
                    c1 = q["core_P"] >= 2.0 * medQ and q["core_P"] > 0
                    ret = q["core_P"] / full["core_P"] if full["core_P"] > 0 else 0.0
                    c2 = ret >= 0.60
                    ret_nc = (q["noncore_P"] / full["noncore_P"]) if (q["noncore_P"] is not None and full["noncore_P"]) else None
                    c3 = (ret_nc is not None and ret - ret_nc >= 0.15) if arm == "g66" else None
                    P = str(q["place"]) if str(q["place"]) in q["ca1r_g"] else q["place"]
                    cr = q["ca1r_g"]
                    others = [v for k, v in cr.items() if str(k) != str(q["place"])]
                    med = float(np.median(others))
                    ratio = cr[P] / med if med > 0 else (float("inf") if cr[P] > 0 else 0.0)   # as a0/rr_eval.py
                    rows.append({"seed": s, "group": grp, "n_core": q["n_core"], "core_P_partial": q["core_P"], "core_P_full": full["core_P"],
                                 "median_nonmemory_partial": medQ, "cond1": bool(c1), "retention": ret, "cond2": bool(c2),
                                 "noncore_retention": ret_nc, "cond3": c3, "n_noncore": q["n_noncore_active"],
                                 "passed": bool(c1 and c2 and (c3 if arm == "g66" else True)),
                                 "ca1r_ratio": ratio, "ca1r_rise": cr[P] - med})
            out[str(f)][arm] = rows
        for r_ in out[str(f)]["g66"]:
            g1 = next((x for x in out[str(f)]["g1"] if x["seed"] == r_["seed"] and x["group"] == r_["group"]), None)
            r_["ca1r_pass"] = bool(r_["ca1r_ratio"] >= 2.0 and r_["ca1r_rise"] >= 1.0 and g1 is not None and g1["ca1r_ratio"] < r_["ca1r_ratio"])
        for r_ in out[str(f)]["g1"]:
            r_["ca1r_pass"] = bool(r_["ca1r_ratio"] >= 2.0 and r_["ca1r_rise"] >= 1.0)
    th = {arm: [dict(v, rise=v["B_driven"] - v["B_silent"]) for k, v in theta.items() if k[0] == arm] for arm in TAGS}
    summ = {f: {arm: {"passed": sum(r_["passed"] for r_ in rows), "n": len(rows), "ca1r_passed": sum(r_["ca1r_pass"] for r_ in rows)}
                for arm, rows in d.items()} for f, d in out.items()}
    pred = {"g66_ge4_at_50_P0.25": summ["0.5"]["g66"]["passed"] >= 4, "g66_ge4_at_75_P0.1": summ["0.75"]["g66"]["passed"] >= 4,
            "g1_le1_P0.85": summ["0.5"]["g1"]["passed"] <= 1 and summ["0.75"]["g1"]["passed"] <= 1,
            "theta_B_ge1_any_P0.15": any(v["rise"] >= 1.0 for v in th["g66"] + th["g1"])}
    res = {"summary": summ, "predictions": pred, "rows": out, "theta": th,
           "runaway_any": {arm: any(p7[(arm, s)]["runaway"] for s in SEEDS) for arm in TAGS}}
    (D / "evaluate.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({"summary": summ, "predictions": pred, "runaway_any": res["runaway_any"]}, indent=1))
    for f, d in out.items():
        for arm, rows in d.items():
            for r_ in rows:
                print(f, arm, r_["seed"], r_["group"], "core P %.2f (full %.2f) vs nonmem %.2f | ret %.2f (noncore %s) | %s %s %s | CA1r ratio %.2f rise %+.2f %s" % (
                    r_["core_P_partial"], r_["core_P_full"], r_["median_nonmemory_partial"], r_["retention"],
                    None if r_["noncore_retention"] is None else round(r_["noncore_retention"], 2), r_["cond1"], r_["cond2"], r_["cond3"],
                    r_["ca1r_ratio"], r_["ca1r_rise"], "PASS" if r_["passed"] else ""))
    for arm, v in th.items():
        print("theta", arm, [(x["seed"], x["group"], round(x["B_driven"], 2), round(x["B_silent"], 2), round(x["A_driven_hz"], 1),
                              round(x["core_P_full_theta"], 2), round(x["core_P_full"], 2)) for x in v])
    return 0


if __name__ == "__main__":
    sys.exit(main())
