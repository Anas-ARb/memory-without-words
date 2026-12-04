"""Q6b test evaluation (DEVIATIONS Q6b), report plus the gated check. Paired with A36 (same seeds, same D36a schedule:
checked here by comparing the plateau cells per window).
Q1: no runaway on all 4 seeds (D47 P7 rule with the peak 1-s rule, as d47.evaluate_a).
Q2: plateau cells' rate at their own place (last-visit templates, Hz) at least 18 Hz (mean over (cell, place) pairs).
Q3: plateau cells' rate at other places below 2 x the same cells' A36 rate there (pre-plateau stand-in; mean ratio).
Q4: share of CA3 cells at or above 7 Hz at a place (templates, mean over places) at least 1.2%.
Q5: reader recall absent: next-day guard probes, readers above 3 x max(median over other places, 0.167 Hz) (B1R rule) in
under 20% of memory rows.
Gated: P7 with peak 1-s rule; Q3's 2 x rule; set-3 W at most 1.

    python -m a0.q6b_eval [--arm thr]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import a36_recall as AR  # noqa: E402

A36 = ROOT / "results" / "a36_cloud" / "full" / "a36"
SEEDS = (115, 116, 117, 118)


def tpl(r):
    return {int(k): np.asarray(v["v"], float) / 5.8 for k, v in r["templates_ca3"].items()}


def p7(x):
    ca3 = {q["day"]: q.get("ca3") for q in x["rates"]}
    mx = {q["day"]: q.get("max1s_ca3") for q in x["rates"]}
    ok = all(ca3.get(k) is not None for k in (2, 3, 4)) and all(abs(ca3[k] / ca3[2] - 1.0) <= 0.15 for k in (3, 4))
    pk = max((mx[k] for k in (3, 4) if mx.get(k) is not None), default=None)
    drift = bool(not ok and mx.get(2) and pk is not None and pk < 2.0 * mx[2])
    return {"runaway": bool(not ok and not drift), "over_15pct": not ok, "drift": drift, "ca3": ca3, "max1s": mx}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", default="thr")
    ap.add_argument("--dir", default=str(ROOT / "results" / "q6b_cloud" / "full" / "q6b"))
    a = ap.parse_args(argv)
    D = Path(a.dir)
    mem, _ = AR.world_memories()
    rows = {}
    for s in SEEDS:
        tag = f"r6a_q10_q5_q6_a36_q6b{a.arm}_s{s}"
        x = json.loads((D / f"{tag}.json").read_text(encoding="utf-8"))
        r = json.loads((D / f"{tag}_run.json").read_text(encoding="utf-8"))
        r0 = json.loads((A36 / f"r6a_q10_q5_q6_a36_s{s}_run.json").read_text(encoding="utf-8"))
        q = x["q6b"]
        T, T0 = tpl(r), tpl(r0)
        own, oth, oth_ratio = [], [], []
        same_sched = [sorted(int(k) for k in g["scheduled"]) for g in r["d36a"]["log"]] == \
                     [sorted(int(k) for k in g["scheduled"]) for g in r0["d36a"]["log"]]
        ca3_0 = q["ca3_0"]
        for w in q["log"]:
            P = w["place"]
            if P is None or P not in T:
                continue
            for cell in w["cells"]:
                i = cell - ca3_0
                own.append(T[P][i])
                o = [T[Q][i] for Q in T if Q != P]
                o0 = [T0[Q][i] for Q in T0 if Q != P]
                oth.append(float(np.mean(o)))
                oth_ratio.append(float(np.mean(o)) / max(float(np.mean(o0)), 0.05))
        ge7 = float(np.mean([np.mean(v >= 7.0) for v in T.values()]))
        ge7_0 = float(np.mean([np.mean(v >= 7.0) for v in T0.values()]))
        G = AR.probes_by_day(r)
        rec = []
        for (g, P), d0 in mem.items():
            d = d0 + 1
            if d in G and P in G[d]:
                here = G[d][P]["ev_hz"][g]
                others = [G[d][Q]["ev_hz"][g] for Q in G[d] if Q != P]
                rec.append(bool(here > 3.0 * max(float(np.median(others)), 0.167)))
        rows[str(s)] = {"same_schedule_as_A36": same_sched, "P7": p7(x), "plateaus": q["plateaus"], "n_pot": q["n_pot"], "n_dep": q["n_dep"],
                        "W_p5_p50_p95_p99_max": q["W_p5_p50_p95_p99_max"],
                        "own_place_hz_mean": float(np.mean(own)) if own else None, "other_places_hz_mean": float(np.mean(oth)) if oth else None,
                        "other_over_A36_mean": float(np.mean(oth_ratio)) if oth_ratio else None,
                        "other_over_A36_max": float(np.max(oth_ratio)) if oth_ratio else None, "n_pairs": len(own),
                        "share_ge7hz": ge7, "share_ge7hz_A36": ge7_0, "recall_share_next_day": float(np.mean(rec)) if rec else None,
                        "recall_rows": len(rec), "cue_mean": x.get("cue_mean"), "filters_days_1_2_pass": x["filters"]["pass"]}
    have = rows.values()
    own_all = [v["own_place_hz_mean"] for v in have if v["own_place_hz_mean"] is not None]
    res = {"arm": a.arm, "rows": rows,
           "Q1_no_runaway": all(not v["P7"]["runaway"] for v in have),
           "Q2_own_ge_18hz": bool(own_all and np.mean(own_all) >= 18.0), "own_hz_mean_all": float(np.mean(own_all)) if own_all else None,
           "Q3_other_below_2x": all((v["other_over_A36_mean"] or 0) < 2.0 for v in have),
           "Q4_ge7_share_ge_1.2pct": float(np.mean([v["share_ge7hz"] for v in have])) >= 0.012,
           "share_ge7_mean": float(np.mean([v["share_ge7hz"] for v in have])),
           "Q5_recall_absent": all((v["recall_share_next_day"] or 0) < 0.20 for v in have),
           "W_max_ok": all(v["W_p5_p50_p95_p99_max"][-1] <= 1.0 + 1e-9 for v in have)}
    res["gated_pass"] = bool(res["Q1_no_runaway"] and res["Q3_other_below_2x"] and res["W_max_ok"])
    (D / f"evaluate_{a.arm}.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}, default=str))
    for s, v in rows.items():
        print(s, {k: v[k] for k in ("same_schedule_as_A36", "plateaus", "own_place_hz_mean", "other_over_A36_mean", "share_ge7hz",
                                     "share_ge7hz_A36", "recall_share_next_day")}, "runaway", v["P7"]["runaway"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
