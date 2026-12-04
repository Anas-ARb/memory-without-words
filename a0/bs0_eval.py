"""BS0 evaluation (DEVIATIONS BS0), the CP2 pass rule unchanged.

Per cue arm (bursty, upper), model arm (g66, g1), seed 115 to 118, test memory (bite at 4, danger at 1), day 5:
rise = B_cue - B_silent; pass: rise >= 1.0 AND B_cue >= 2 x B_silent AND (g66) rise above the same memory's g1 rise.
g1 on the first two. Also: achieved A spikes per burst, CA3i in the read, P7 and the peak 1-s rule.
Predictions (owner sheet, Claude): g66 bursty >= 4 of 8, P 0.3; upper >= 6 of 8, P 0.6; g1 <= 1 of 8, P 0.85.

    python -m a0.bs0_eval
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import cp_eval as CE  # noqa: E402

D = ROOT / "results" / "bs0_cloud" / "full" / "bs0"
SEEDS = (115, 116, 117, 118)
TAGS = {"g66": "cfg66_w1001_d5_bs0", "g1": "cfg1_w1001_d5_bs0"}


def main():
    rows, p7 = {}, {}
    for arm, t in TAGS.items():
        for s in SEEDS:
            x = json.loads((D / f"r6a_q10_q5_q6_a36_{t}_s{s}.json").read_text(encoding="utf-8"))
            p7[(arm, s)] = CE.p7(x)
            for q in x["bs0"]["rows"]:
                rows[(arm, s, q["group"])] = q
    out = {}
    for cue in ("bursty", "upper"):
        out[cue] = {}
        for arm in TAGS:
            res = []
            for s in SEEDS:
                for grp in ("bite", "danger"):
                    q = rows.get((arm, s, grp))
                    if q is None:
                        continue
                    rise = q[f"B_{cue}"] - q["B_silent"]
                    c_ = rows.get(("g1", s, grp))
                    rise_c = (c_[f"B_{cue}"] - c_["B_silent"]) if c_ else None
                    c1, c2 = rise >= 1.0, q[f"B_{cue}"] >= 2.0 * q["B_silent"]
                    c3 = (rise > rise_c) if (arm == "g66" and rise_c is not None) else None
                    res.append({"seed": s, "group": grp, "n_core": q["n_core"], "B_cue": q[f"B_{cue}"], "B_silent": q["B_silent"], "rise": rise,
                                "rise_g1": rise_c, "spikes_per_burst": q[f"A_spikes_per_burst_{cue}"], "n_bursts": q[f"n_bursts_{cue}"],
                                "ca3i_hz": q[f"ca3i_hz_{cue}"], "ca3i_hz_silent": q["ca3i_hz_silent"],
                                "passed": bool(c1 and c2 and (c3 if arm == "g66" else True))})
            out[cue][arm] = {"passed": sum(r["passed"] for r in res), "n": len(res), "rows": res}
    pred = {"g66_bursty_ge4_P0.3": out["bursty"]["g66"]["passed"] >= 4, "g66_upper_ge6_P0.6": out["upper"]["g66"]["passed"] >= 6,
            "g1_le1_P0.85": out["bursty"]["g1"]["passed"] <= 1 and out["upper"]["g1"]["passed"] <= 1}
    res = {"arms": out, "predictions": pred, "runaway_any": {a: any(p7[(a, s)]["runaway"] for s in SEEDS) for a in TAGS}}
    (D / "evaluate.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    for cue, d in out.items():
        for arm, o in d.items():
            print(cue, arm, "passed", o["passed"], "of", o["n"])
            for r in o["rows"]:
                print("   %s %-6s core %d: B %.2f vs silent %.2f, rise %+.2f (g1 %s) | %.1f spikes/burst, %d bursts | CA3i %.1f Hz %s" % (
                    r["seed"], r["group"], r["n_core"], r["B_cue"], r["B_silent"], r["rise"], None if r["rise_g1"] is None else round(r["rise_g1"], 2),
                    r["spikes_per_burst"], r["n_bursts"], r["ca3i_hz"], "PASS" if r["passed"] else ""))
    print(json.dumps({"predictions": pred, "runaway_any": res["runaway_any"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
