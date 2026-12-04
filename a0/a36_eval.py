"""A36 test evaluation (owner 2026-11-03), report only: ON-C (D18 trigger, with the plateau counter) and A36 (D36a trigger),
seeds 115 to 118, D47 R6a form, 4 days. ON-C must equal option A's ON files bit for bit (the counter is output only).
Predictions: A36 day-4 ensemble/other <= 1.4 on all 4 (P 0.55); A36 day-4 p95/p5 <= 58.1 on all 4 (P 0.5); A36 day-2 cue
mean more than 5% below ON-C on >= 3 of 4 (P 0.5); ON-C: days 2 to 4 plateau cells with a day-1 plateau >= 60% (P 0.6).

    python -m a0.a36_eval
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "results" / "a36_cloud" / "results" / "a36"
ONA = ROOT / "results" / "d47a_cloud" / "results" / "d47a"
ARMS = {"ON-C": "r6a_q10_q5_q6", "A36": "r6a_q10_q5_q6_a36"}
SEEDS = (115, 116, 117, 118)


def day_stats(z, i):
    c = z["ca3_wake"][i] + z["ca3_sleep"][i] + z["ca3_probe"][i]
    m = z["ms_wake"][i] + z["ms_sleep"][i] + z["ms_probe"][i]
    r = c / (m / 1000.0)
    pos = r[r > 0]
    pl = z["ca3_plateaus"][i]
    pct = np.argsort(np.argsort(c)) / (len(c) - 1)
    return {"p95_over_p5": float(np.percentile(pos, 95) / np.percentile(pos, 5)),
            "top1_share": float(np.sort(c)[::-1][: len(c) // 100].sum() / c.sum()),
            "plateaus": int(pl.sum()), "plateau_cells": int(np.sum(pl > 0)),
            "plateau_cells_median_rate_pct": float(np.median(pct[pl > 0])) if np.any(pl > 0) else None}


def main():
    res = {}
    for arm, pre in ARMS.items():
        res[arm] = {}
        for s in SEEDS:
            x = json.loads((D / f"{pre}_s{s}.json").read_text(encoding="utf-8"))
            z = np.load(D / f"{pre}_s{s}_percell.npz")
            g = (x.get("smoke_gate") or {}).get("c_cue_mean_day4_vs_day2") or {}
            days = {}
            for i, d in enumerate(z["days"].tolist()):
                rr = [y for y in x["rates"] if y["day"] == d][0]
                days[str(d)] = {"ca3": rr["ca3"], "max1s_ca3": rr.get("max1s_ca3"), **day_stats(z, i),
                                "ens_other": x["ens_other"].get(str(d)), "cue_mean": x["cue_mean"].get(str(d)),
                                "set1": x["set_w_over_w_start_p5_p50_p95_by_day"][str(d)]["1"]}
            pl = z["ca3_plateaus"]
            later = np.any(pl[1:] > 0, axis=0)
            res[arm][str(s)] = {"days": days, "gate_c_pass": bool(g.get("pass")), "filters_days_1_2": x["filters"]["pass"],
                                "hn1_pass": x["hn1_percell"]["pass"],
                                "later_plateau_cells_with_day1_plateau": float(np.mean(pl[0][later] > 0)) if later.any() else None}
            if arm == "ON-C":
                a = json.loads((ONA / f"{pre}_s{s}.json").read_text(encoding="utf-8"))
                res[arm][str(s)]["equals_option_A"] = bool(a["rates"] == x["rates"] and a["cue_mean"] == x["cue_mean"])
    A, O = res["A36"], res["ON-C"]
    pred = {"A36_ens_other_day4_le_1.4_all4": all(A[s]["days"]["4"]["ens_other"] <= 1.4 for s in A),
            "A36_p95p5_day4_le_58.1_all4": all(A[s]["days"]["4"]["p95_over_p5"] <= 58.1 for s in A),
            "A36_day2_cue_gt5pct_below_ONC_on_ge3": sum(A[s]["days"]["2"]["cue_mean"] < 0.95 * O[s]["days"]["2"]["cue_mean"] for s in A) >= 3,
            "ONC_P-ONC_ge0.6_all4": all((O[s]["later_plateau_cells_with_day1_plateau"] or 0) >= 0.6 for s in O),
            "ONC_equals_option_A_all4": all(O[s]["equals_option_A"] for s in O),
            "hn1_all_pass": all(r["hn1_pass"] for arm in res for r in res[arm].values())}
    (ROOT / "results" / "a36_eval.json").write_text(json.dumps({"predictions": pred, "arms": res}, indent=1), encoding="utf-8")
    print(json.dumps(pred, indent=1))
    for k in ("ca3", "max1s_ca3", "plateaus", "plateau_cells", "plateau_cells_median_rate_pct", "p95_over_p5", "top1_share", "ens_other", "cue_mean"):
        for arm in res:
            print(k, arm, [[None if res[arm][s]["days"][d][k] is None else round(res[arm][s]["days"][d][k], 3) for d in ("1", "2", "3", "4")] for s in res[arm]])
    for arm in res:
        print(arm, "gate_c", [res[arm][s]["gate_c_pass"] for s in res[arm]], "filters d1-2", [res[arm][s]["filters_days_1_2"] for s in res[arm]],
              "later w/ day1", [None if res[arm][s]["later_plateau_cells_with_day1_plateau"] is None else round(res[arm][s]["later_plateau_cells_with_day1_plateau"], 3) for s in res[arm]])
        print(arm, "set1 day4", [[round(v, 3) for v in res[arm][s]["days"]["4"]["set1"]] for s in res[arm]])
    return 0


if __name__ == "__main__":
    sys.exit(main())
