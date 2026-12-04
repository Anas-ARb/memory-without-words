"""RR (DEVIATIONS RR, owner 2026-11-04): recall scored at CA1r(G) from existing day-5 guard probes, rule fixed before
computing. No run.

ratio = CA1r(G) rate at the memory's place / median of CA1r(G) over all other places that day (day 5).
g66-type arms pass a memory if ratio >= 2.0 AND rate(P) - median >= 1 Hz AND the paired g1 arm's ratio (same seed,
memory) is below it; g1 arms on the first two conditions. False recall: G in (bite, danger) at every place where G never
happened in days 1 to 5 of world 1001, first two conditions.

    python -m a0.rr_eval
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
from cpm import world as W  # noqa: E402

SEEDS = (115, 116, 117, 118)
TEST = {"bite": 4, "danger": 1}
ARMS = {"CP g66": ("cp", "cfg66_w1001_d5_cp", "CP g1"), "CP g1": ("cp", "cfg1_w1001_d5_cp", None),
        "CP2 a": ("cp2", "cfg66_w1001_d5_cp2", "CP2 c"), "CP2 b": ("cp2", "cfg66_w1001_d5_cp2_s3n0", "CP2 c"),
        "CP2 c": ("cp2", "cfg1_w1001_d5_cp2", None)}


def ca1r_by_place(run, g):
    G9 = len(W.GROUPS)
    out = {}
    for p in run["probes"]:
        if p["tag"] == "guard_place" and p["day"] == 5:
            a = np.asarray(p["lay"]["ca1r_counts"], float)
            n = len(a) // G9
            out[p["place"]] = float(a[g * n:(g + 1) * n].mean() / 0.3)
    return out


def score(rates, P):
    others = [v for k, v in rates.items() if k != P]
    med = float(np.median(others))
    ratio = rates[P] / med if med > 0 else (np.inf if rates[P] > 0 else 0.0)
    return ratio, rates[P] - med, med


def main():
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    gi = {n: i for i, n in enumerate(W.GROUPS)}
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    mem_places = {n: {m.place for m in vis if n in m.events} for n in TEST}
    rows, false = {}, {}
    for arm, (sub, tag, _) in ARMS.items():
        d = ROOT / "results" / f"{sub}_cloud" / "full" / sub
        rows[arm], false[arm] = {}, []
        for s in SEEDS:
            run = json.loads((d / f"r6a_q10_q5_q6_a36_{tag}_s{s}_run.json").read_text(encoding="utf-8"))
            for name, P in TEST.items():
                rates = ca1r_by_place(run, gi[name])
                ratio, rise, med = score(rates, P)
                rows[arm][(s, name)] = {"seed": s, "memory": name, "place": P, "rate_P": rates[P], "median_other": med, "ratio": ratio, "rise_hz": rise}
                for Q in rates:
                    if Q not in mem_places[name]:
                        rq, dq, _ = score(rates, Q)
                        false[arm].append({"seed": s, "group": name, "place": Q, "ratio": rq, "rise_hz": dq, "hit": bool(rq >= 2.0 and dq >= 1.0)})
    out = {}
    for arm, (_, _, pair) in ARMS.items():
        res = []
        for k, q in rows[arm].items():
            c12 = q["ratio"] >= 2.0 and q["rise_hz"] >= 1.0
            c3 = (q["ratio"] > rows[pair][k]["ratio"]) if pair else None
            res.append(dict(q, cond_ratio_rise=bool(c12), cond_above_g1=c3, pair_ratio=(rows[pair][k]["ratio"] if pair else None),
                            passed=bool(c12 and (c3 if pair else True))))
        fa = false[arm]
        out[arm] = {"passed": sum(r["passed"] for r in res), "n": len(res), "rows": res,
                    "false_recall_share": float(np.mean([x["hit"] for x in fa])), "false_rows": len(fa), "false_hits": int(sum(x["hit"] for x in fa))}
    pred = {"g66_ge6_of_8_P0.6": out["CP g66"]["passed"] >= 6, "g1_le1_of_8_P0.75": out["CP g1"]["passed"] <= 1,
            "false_lt_10pct_P0.6": out["CP g66"]["false_recall_share"] < 0.10,
            "note": "predictions scored on CP g66 / CP g1 (the arms the owner's B1R question was about); CP2 arms reported alongside"}
    res = {"label": "RR, report from existing files, rule declared before computing (DEVIATIONS RR)", "arms": out, "predictions": pred}
    (ROOT / "results" / "rr_eval.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    for arm, o in out.items():
        print(arm, "passed", o["passed"], "of", o["n"], "| false recall", o["false_hits"], "of", o["false_rows"], "(%.1f%%)" % (100 * o["false_recall_share"]))
        for r in o["rows"]:
            print("    %s %-6s P %d: %.2f Hz vs %.2f -> ratio %.2f rise %+.2f Hz | g1 pair ratio %s | %s" % (
                r["seed"], r["memory"], r["place"], r["rate_P"], r["median_other"], r["ratio"], r["rise_hz"],
                None if r["pair_ratio"] is None else round(r["pair_ratio"], 2), "PASS" if r["passed"] else ""))
    print(json.dumps(pred))
    return 0


if __name__ == "__main__":
    sys.exit(main())
