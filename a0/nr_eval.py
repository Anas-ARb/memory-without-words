"""NR evaluation (DEVIATIONS NR): RP with set-3 normalisation off. Reuses a0/rp_eval.py (completion upper/steady with the
CP2 rule, RR full-cue and false recall, overlap, P7) on results/nr_cloud, and adds the PC1 partial-cue rule at 50% (and 75%
reported): (1) core under the partial cue >= 2.0 x its median over non-memory places, (2) retention >= 0.60, (3) g66:
retention above P's active non-core cells' retention by >= 0.15; g1 on (1) and (2). Also the own-core W reached and the
core cells' total set-3 weight are read from the run (Q6b summary).
Predictions (owner sheet, Claude): upper >= 4 of 8, P 0.35; partial cue >= 4 of 8, P 0.15; RR >= 7 of 8 with false recall
< 10%, P 0.6; no runaway, P 0.6.

    python -m a0.nr_eval
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import rp_eval as RE  # noqa: E402

D = ROOT / "results" / "nr_cloud" / "full" / "nr"
SEEDS = (115, 116, 117, 118)
TAGS = {"g66": "cfg66_w1001_d5_s3n0_pc1_rp", "g1": "cfg1_w1001_d5_s3n0_pc1_rp"}


def pc1_score():
    data = {}
    for arm, t in TAGS.items():
        for s in SEEDS:
            x = json.loads((D / f"r6a_q10_q5_q6_a36_{t}_s{s}.json").read_text(encoding="utf-8"))
            for q in x["pc1"]["rows"]:
                data[(arm, s, q["group"], q["f"])] = q
    out = {}
    for f in (0.5, 0.75):
        for arm in TAGS:
            rows = []
            for s in SEEDS:
                for grp in ("bite", "danger"):
                    q, full = data.get((arm, s, grp, f)), data.get((arm, s, grp, 0.0))
                    if q is None or full is None:
                        continue
                    medQ = float(np.median(list(q["core_Q"].values())))
                    c1 = q["core_P"] > 0 and q["core_P"] >= 2.0 * medQ
                    ret = q["core_P"] / full["core_P"] if full["core_P"] > 0 else 0.0
                    ret_nc = (q["noncore_P"] / full["noncore_P"]) if (q["noncore_P"] is not None and full["noncore_P"]) else None
                    c3 = (ret_nc is not None and ret - ret_nc >= 0.15) if arm == "g66" else None
                    rows.append({"seed": s, "group": grp, "retention": ret, "noncore_retention": ret_nc, "cond1": bool(c1), "cond2": bool(ret >= 0.60),
                                 "cond3": c3, "core_full": full["core_P"], "core_partial": q["core_P"],
                                 "passed": bool(c1 and ret >= 0.60 and (c3 if arm == "g66" else True))})
            out[f"{f}|{arm}"] = {"passed": sum(r["passed"] for r in rows), "n": len(rows), "rows": rows}
    return out


def main():
    RE.D = D
    RE.TAGS = TAGS
    RE.main()
    rp = json.loads((D / "evaluate.json").read_text(encoding="utf-8"))
    pc = pc1_score()
    W = {}
    for arm, t in TAGS.items():
        W[arm] = [json.loads((D / f"r6a_q10_q5_q6_a36_{t}_s{s}.json").read_text(encoding="utf-8")).get("q6b", {}).get("W_p5_p50_p95_p99_max") for s in SEEDS]
    pred = {"upper_ge4_P0.35": rp["completion"]["upper|g66"]["passed"] >= 4, "partial50_ge4_P0.15": pc["0.5|g66"]["passed"] >= 4,
            "rr_ge7_false_lt10_P0.6": rp["rr"]["g66"]["recall_passed"] >= 7 and rp["rr"]["g66"]["false_recall_share"] < 0.10,
            "no_runaway_P0.6": rp["predictions"]["no_runaway_P0.7"]}
    res = dict(rp, partial_cue=pc, set3_W=W, predictions=pred)
    (D / "evaluate.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    for k, o in pc.items():
        print("PC1", k, "passed", o["passed"], "of", o["n"], "| retention", [round(r["retention"], 2) for r in o["rows"]],
              "| non-core", [None if r["noncore_retention"] is None else round(r["noncore_retention"], 2) for r in o["rows"]])
    print("set-3 W p5/p50/p95/p99/max:", W)
    print(json.dumps(pred))
    return 0


if __name__ == "__main__":
    sys.exit(main())
