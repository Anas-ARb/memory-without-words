"""CX option (c), owner 2026-11-04: why base ii full-cue RR fell from 8 of 8 (IL ii) to 5 of 8 (CX ii). Analysis only, no run.

Per seed and memory (g66; base ii CX against IL ii, the same base with the decay; CX base i for reference):
- RR at CA1r(G) from the day-5 guard probes (a0/rr_eval.py rule): rate at the memory's place P, median over the other
  places, ratio, rise;
- full cue (PC1 f = 0 rows, day 5): core rate at P and the core's median rate at other places, non-core active rate at P,
  CA1r(G) at P and its median elsewhere (the "drive" side: what the core sends and what CA1r(G) does with it);
- CA3i in the guard probe at P;
- daily CA3 / CA3i / CA1r means and the drift days (day change over 15% against day 2, P7 form).

    python -m a0.cx_rr_analysis
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import rr_eval as RR  # noqa: E402
from cpm import world as W  # noqa: E402

SEEDS = (115, 116, 117, 118)
TEST = {"bite": 4, "danger": 1}
RUNS = {"CX ii": (ROOT / "results/cx_cloud/full/cx", "cfg66_w1001_d5_s3n0_pc1_rp_il_cx", "cfg1_w1001_d5_s3n0_pc1_rp_il_cx"),
        "IL ii": (ROOT / "results/il_cloud/full/il", "cfg66_w1001_d5_s3n0_pc1_rp_il", "cfg1_w1001_d5_s3n0_pc1_rp_il"),
        "CX i": (ROOT / "results/cx_cloud/full/cx", "cfg66_w1001_d5_pc1_rp_il_cx", "cfg1_w1001_d5_pc1_rp_il_cx")}


def load(d, tag, s):
    j = json.loads((d / f"r6a_q10_q5_q6_a36_{tag}_s{s}.json").read_text(encoding="utf-8"))
    r = json.loads((d / f"r6a_q10_q5_q6_a36_{tag}_s{s}_run.json").read_text(encoding="utf-8"))
    return j, r


def main():
    gi = {n: i for i, n in enumerate(W.GROUPS)}
    out = {}
    for name, (d, tag, tag1) in RUNS.items():
        rows = []
        for s in SEEDS:
            j, r = load(d, tag, s)
            _, r1 = load(d, tag1, s)
            day = {x["day"]: x for x in j["rates"]}
            drift = {k: round(day[k]["ca3"] / day[2]["ca3"] - 1, 3) for k in (3, 4, 5) if k in day}
            gp = {q["place"]: q for q in r["probes"] if q["tag"] == "guard_place" and q["day"] == 5}
            pc = {(x["group"], x["f"]): x for x in j["pc1"]["rows"]}
            for mem, P in TEST.items():
                rates = RR.ca1r_by_place(r, gi[mem])
                ratio, rise, med = RR.score(rates, P)
                g1r = RR.score(RR.ca1r_by_place(r1, gi[mem]), P)[0]
                f0 = pc.get((mem, 0.0))
                cq = {int(k): v for k, v in f0["core_Q"].items()} if f0 else {}
                cg = {int(k): v for k, v in f0["ca1r_g"].items()} if f0 else {}
                rows.append({"seed": s, "mem": mem, "rr_pass": bool(ratio >= 2 and rise >= 1 and g1r < ratio),
                             "rr_rate_P": round(rates[P], 2), "rr_median_other": round(med, 2), "rr_ratio": round(ratio, 2),
                             "rr_rise": round(rise, 2), "g1_ratio": round(g1r, 2),
                             "core_P": round(f0["core_P"], 2) if f0 else None,
                             "core_other_median": round(float(np.median([v for k, v in cq.items() if k != P])), 2) if cq else None,
                             "noncore_P": round(f0["noncore_P"], 2) if f0 else None, "n_core": f0["n_core"] if f0 else None,
                             "pc1_ca1r_P": round(cg.get(P, np.nan), 2) if cg else None,
                             "pc1_ca1r_other_median": round(float(np.median([v for k, v in cg.items() if k != P])), 2) if cg else None,
                             "ca3i_guard_P": round(gp[P]["lay"]["ca3i"], 1), "ca3_guard_P": round(gp[P]["lay"]["ca3"], 3),
                             "ca3_guard_other_median": round(float(np.median([q["lay"]["ca3"] for k, q in gp.items() if k != P])), 3),
                             "ca1r_all_groups_guard_other_median": round(float(np.median([q["lay"]["ca1r"] for k, q in gp.items() if k != P])), 2),
                             "drift_vs_day2": drift, "drift_days": [k for k, v in drift.items() if abs(v) > 0.15],
                             "daily_ca3": [round(day[k]["ca3"], 3) for k in sorted(day)], "daily_ca3i": [round(day[k]["ca3i"], 1) for k in sorted(day)],
                             "daily_ca1r": [round(day[k]["ca1r"], 2) for k in sorted(day)]})
        out[name] = rows
    (ROOT / "results" / "cx_rr_analysis.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    keys = ("seed", "mem", "rr_pass", "rr_rate_P", "rr_median_other", "rr_ratio", "core_P", "core_other_median", "noncore_P",
            "pc1_ca1r_P", "pc1_ca1r_other_median", "ca3i_guard_P", "drift_days")
    for name, rows in out.items():
        print("=====", name)
        print(" | ".join(keys))
        for x in rows:
            print(" | ".join(str(x[k]) for k in keys))
        print("daily ca3 / ca1r:", [(x["seed"], x["daily_ca3"], x["daily_ca1r"]) for x in rows if x["mem"] == "bite"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
