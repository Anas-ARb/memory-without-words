"""XD evaluation (DEVIATIONS XD), the CP2 pass rule unchanged, per probe type (upper, steady) and condition (asis,
ca3i_off, w1, w1_ca3i_off): rise = B_cue - B_silent (same condition); pass: rise >= 1.0 AND B_cue >= 2 x B_silent AND
(g66) rise above the same memory's g1 rise in the same condition. Also A spikes per burst / steady rate, CA3i, P7.
Predictions (owner sheet, Claude): W 1.0 + CA3i silenced >= 4 of 8, P 0.55; W learned + CA3i silenced, P 0.2;
W 1.0 + CA3i as is, P 0.2.

    python -m a0.xd_eval
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import cp_eval as CE  # noqa: E402

D = ROOT / "results" / "xd_cloud" / "full" / "xd"
SEEDS = (115, 116, 117, 118)
TAGS = {"g66": "cfg66_w1001_d5_xd", "g1": "cfg1_w1001_d5_xd"}
CONDS = ("asis", "ca3i_off", "w1", "w1_ca3i_off")


def main():
    rows, p7 = {}, {}
    for arm, t in TAGS.items():
        for s in SEEDS:
            x = json.loads((D / f"r6a_q10_q5_q6_a36_{t}_s{s}.json").read_text(encoding="utf-8"))
            p7[(arm, s)] = CE.p7(x)
            for q in x["xd"]["rows"]:
                rows[(arm, s, q["group"])] = q
    out = {}
    for cue in ("upper", "steady"):
        for cond in CONDS:
            for arm in TAGS:
                res = []
                for s in SEEDS:
                    for grp in ("bite", "danger"):
                        q = rows.get((arm, s, grp))
                        if q is None:
                            continue
                        v = q["conds"][cond]
                        rise = v[f"B_{cue}"] - v["B_silent"]
                        g1 = rows.get(("g1", s, grp))
                        rise_c = (g1["conds"][cond][f"B_{cue}"] - g1["conds"][cond]["B_silent"]) if g1 else None
                        ok = rise >= 1.0 and v[f"B_{cue}"] >= 2.0 * v["B_silent"] and (rise > rise_c if (arm == "g66" and rise_c is not None) else True)
                        res.append({"seed": s, "group": grp, "n_core": q["n_core"], "n_own_syn": q["n_own_syn"], "rise": rise, "rise_g1": rise_c,
                                    "B_cue": v[f"B_{cue}"], "B_silent": v["B_silent"],
                                    "A": v["A_spikes_per_burst_upper"] if cue == "upper" else v["A_steady_hz"],
                                    "ca3i_hz": v[f"ca3i_hz_{cue}"], "passed": bool(ok)})
                out[f"{cue}|{cond}|{arm}"] = {"passed": sum(r["passed"] for r in res), "n": len(res), "rows": res}
    k = lambda cue, cond: max(out[f"{cue}|{cond}|g66"]["passed"] for _ in [0])  # noqa: E731
    best = {cond: max(out[f"upper|{cond}|g66"]["passed"], out[f"steady|{cond}|g66"]["passed"]) for cond in CONDS}
    pred = {"w1_ca3i_off_ge4_P0.55": best["w1_ca3i_off"] >= 4, "learned_ca3i_off_ge4_P0.2": best["ca3i_off"] >= 4,
            "w1_ca3i_asis_ge4_P0.2": best["w1"] >= 4,
            "scoring": "a condition counts as passing if either probe type (upper or steady) passes at least 4 of 8 in g66"}
    _ = k
    res = {"cells": out, "predictions": pred, "best_g66_by_condition": best,
           "runaway_any": {a: any(p7[(a, s)]["runaway"] for s in SEEDS) for a in TAGS}}
    (D / "evaluate.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    for key, o in out.items():
        cue, cond, arm = key.split("|")
        rs = o["rows"]
        print("%-6s %-12s %-4s passed %d/8 | rise %s | A %s | CA3i %s" % (cue, cond, arm, o["passed"],
              [round(r["rise"], 2) for r in rs], [round(r["A"], 1) for r in rs], [round(r["ca3i_hz"], 1) for r in rs]))
    print(json.dumps({"predictions": pred, "best": best, "runaway_any": res["runaway_any"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
