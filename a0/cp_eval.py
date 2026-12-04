"""CP evaluation (DEVIATIONS CP), report plus the pre-set pass rule. From results/cp_cloud/full/cp.

Per arm (g66, g1), seed, probe day, aversive memory (g, P): dP = B_free(P) - B_mutedA(P) (A left active vs A silenced); dQ = mean over non-memory places of
the same; floor = 1 / |B| (one spike over B in the read); pass if dP >= 2 x max(dQ, floor). Exposures = own-event
windows of (g, P) in the D36a log through the probe day (world 1001 visits). Arm result: pass share among memories with 4 or
more exposures on probe day 5. Also: (b) dP in g66 against dP of the same cells in g1; the raw ratio B_free(P) / mean B_free(Q)
(confounded by place tuning; not the rule); A's achieved rate; P7 and the peak 1-s rule over days 2 to 5; measured times.
Predictions (owner sheet, Claude): g66 pass share >= 50%, P 0.35; g1, P 0.05; no runaway, P 0.65.

    python -m a0.cp_eval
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

D = ROOT / "results" / "cp_cloud" / "full" / "cp"
SEEDS = (115, 116, 117, 118)


def vis_days():
    from cpm import world as W
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    gi = set(W.GROUPS)
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and any(e in gi for e in m.events)
           and not ("sleep" in m.events and m.place == w["home"])]
    return [m.day for m in vis]


def p7(x):
    ca3 = {q["day"]: q.get("ca3") for q in x["rates"]}
    mx = {q["day"]: q.get("max1s_ca3") for q in x["rates"]}
    later = [d for d in sorted(ca3) if d >= 3]
    over = not all(ca3.get(d) is not None and ca3.get(2) and abs(ca3[d] / ca3[2] - 1.0) <= 0.15 for d in later)
    pk = max((mx[d] for d in later if mx.get(d) is not None), default=None)
    drift = bool(over and mx.get(2) and pk is not None and pk < 2.0 * mx[2])
    return {"runaway": bool(over and not drift), "over_15pct": over, "drift": drift, "ca3": ca3, "max1s": mx}


def main():
    vd = vis_days()
    out, pair = {}, {}
    for arm in ("g66", "g1"):
        rows, p7s, aon = [], {}, []
        for s in SEEDS:
            tag = f"r6a_q10_q5_q6_a36_cf{arm}_w1001_d5_cp_s{s}"
            x = json.loads((D / f"{tag}.json").read_text(encoding="utf-8"))
            r = json.loads((D / f"{tag}_run.json").read_text(encoding="utf-8"))
            exp = {}
            for rec, d in zip(r["d36a"]["log"], vd):
                for grp in rec["groups"]:
                    exp.setdefault((grp["g"], rec["place"]), []).append(d)
            p7s[str(s)] = p7(x)
            cp = x["cp"]
            if arm == "g66":
                pair.setdefault("replay_checks", []).extend([c["replay_equals_actual"] for c in cp["checks"]])
            for q in cp["rows"]:
                P = str(q["place"])
                on, off = q["B_free"], q["B_mutedA"]             # A left active vs A silenced (CP amendment)
                Qs = [k for k in on if k != P]
                dP = on[P] - off[P]
                dQ = float(np.mean([on[k] - off[k] for k in Qs]))
                floor = 1.0 / len(q["B"])
                n_exp = sum(1 for d in exp.get((q["g"], q["place"]), []) if d <= q["day"])
                row = {"seed": s, "day": q["day"], "group": q["group"], "place": q["place"], "n_core": q["n_core"], "n_exp": n_exp,
                       "dP": dP, "dQ": dQ, "floor": floor, "pass": bool(dP >= 2.0 * max(dQ, floor)),
                       "raw_ratio_onP_over_onQ": on[P] / max(float(np.mean([on[k] for k in Qs])), 1e-9),
                       "B_mutedA_P": off[P], "B_free_P": on[P], "A_free_hz_P": q["A_free_hz"][P],
                       "A_muted_spikes_max": max(q["A_muted_spikes"].values())}
                rows.append(row)
                aon.append(q["A_free_hz"][P])
                pair.setdefault((s, q["day"], q["group"], q["place"]), {})[arm] = dP
        test = [q for q in rows if q["day"] == 5 and q["n_exp"] >= 4]
        out[arm] = {"rows": rows, "test_rows_day5_ge4": test, "n_test": len(test),
                    "pass_share_day5_ge4": float(np.mean([q["pass"] for q in test])) if test else None,
                    "pass_by_exposure_all_days": {str(k): {"n": len([q for q in rows if min(q["n_exp"], 4) == k]),
                                                           "share": float(np.mean([q["pass"] for q in rows if min(q["n_exp"], 4) == k])) if any(min(q["n_exp"], 4) == k for q in rows) else None}
                                                  for k in (1, 2, 3, 4)},
                    "A_on_hz_median": float(np.median(aon)) if aon else None, "p7": p7s,
                    "no_runaway": not any(v["runaway"] for v in p7s.values())}
    b = [(v["g66"], v["g1"]) for k, v in pair.items() if k != "replay_checks" and "g66" in v and "g1" in v and k[1] == 5]
    res = {"g66": {k: v for k, v in out["g66"].items() if k != "rows"}, "g1": {k: v for k, v in out["g1"].items() if k != "rows"},
           "b_day5_dP_g66_vs_g1": b, "replay_equals_actual_all": all(pair.get("replay_checks", [False])),
           "pred_g66_ge_50pct_P0.35": (out["g66"]["pass_share_day5_ge4"] or 0) >= 0.5,
           "pred_g1_ge_50pct_P0.05": (out["g1"]["pass_share_day5_ge4"] or 0) >= 0.5,
           "pred_no_runaway_P0.65": out["g66"]["no_runaway"] and out["g1"]["no_runaway"], "all_rows": {a: out[a]["rows"] for a in out}}
    (D / "evaluate.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "all_rows"}, default=str, indent=1)[:6000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
