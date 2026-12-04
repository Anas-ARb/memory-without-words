"""Redistribution diagnostic evaluation (owner 2026-11-03), report only: arms ON (option A files), B (BTSP and its sum
normalisation frozen from day 2), F (all weights frozen from day 2), seeds 115 to 118. Per arm, seed and day: CA3 rate,
p95/p5 and top-1% spike share (HN1 whole-session), ensemble/other, cue mean, gate (c), set-1 distribution; freeze checks.
Predictions: R1 / owner-added: F day-3 top 1% share >= 0.20 on all 4 (P 0.6; owner-added P 0.65); R2 / owner-added:
B day-4 ensemble/other <= 1.4 on all 4 (P 0.55; owner-added P 0.5); R3: F day-4 ensemble/other within 0.1 of its day 2
on all 4 (P 0.6); R4: B gate (c) passes on >= 2 of 4 (P 0.3).

    python -m a0.frz_eval
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DIRS = {"ON": (ROOT / "results" / "d47a_cloud" / "results" / "d47a", "r6a_q10_q5_q6"),
        "B": (ROOT / "results" / "frz_cloud" / "results" / "frz", "r6a_q10_q5_q6_frzbtsp"),
        "F": (ROOT / "results" / "frz_cloud" / "results" / "frz", "r6a_q10_q5_q6_frzall"),
        "N": (ROOT / "results" / "frzn_cloud" / "results" / "frzn", "r6a_q10_q5_q6_frznorm")}
SEEDS = (115, 116, 117, 118)


def spread(z, i):
    c = z["ca3_wake"][i] + z["ca3_sleep"][i] + z["ca3_probe"][i]
    m = z["ms_wake"][i] + z["ms_sleep"][i] + z["ms_probe"][i]
    r = c / (m / 1000.0)
    pos = r[r > 0]
    top = np.sort(c)[::-1][: len(c) // 100].sum() / c.sum()
    return {"p95_over_p5": float(np.percentile(pos, 95) / np.percentile(pos, 5)), "log10_sd": float(np.log10(pos).std()),
            "top1_share": float(top), "share_under_0p1": float(np.mean(pos < 0.1))}


def main():
    res = {}
    for arm, (d, pre) in DIRS.items():
        res[arm] = {}
        for s in SEEDS:
            x = json.loads((d / f"{pre}_s{s}.json").read_text(encoding="utf-8"))
            z = np.load(d / f"{pre}_s{s}_percell.npz")
            g = (x.get("smoke_gate") or {}).get("c_cue_mean_day4_vs_day2") or {}
            days = {}
            for i, day in enumerate(z["days"].tolist()):
                rr = [y for y in x["rates"] if y["day"] == day][0]
                days[str(day)] = {"ca3": rr["ca3"], "max1s_ca3": rr.get("max1s_ca3"), **spread(z, i),
                                  "ens_other": x["ens_other"].get(str(day)), "cue_mean": x["cue_mean"].get(str(day)),
                                  "set1_p5_p50_p95": x["set_w_over_w_start_p5_p50_p95_by_day"][str(day)]["1"]}
            res[arm][str(s)] = {"days": days, "gate_c_pass": bool(g.get("pass")), "hn1_pass": x["hn1_percell"]["pass"],
                                "freeze": x.get("freeze"), "filters_days_1_2": x["filters"]["pass"]}
    B, F, N = res["B"], res["F"], res["N"]
    pred = {
        "R1_F_day3_top1_ge_0.20_all4": all(F[s]["days"]["3"]["top1_share"] >= 0.20 for s in F),
        "R2_B_day4_ens_other_le_1.4_all4": all(B[s]["days"]["4"]["ens_other"] <= 1.4 for s in B),
        "R3_F_day4_ens_other_within_0.1_of_day2_all4": all(abs(F[s]["days"]["4"]["ens_other"] - F[s]["days"]["2"]["ens_other"]) <= 0.1 for s in F),
        "R4_B_gate_c_pass_ge2": sum(B[s]["gate_c_pass"] for s in B) >= 2,
        "N1_cue_mean_day4_ge_0.105_on_ge3": sum(N[s]["days"]["4"]["cue_mean"] >= 0.105 for s in N) >= 3,
        "N2_ens_other_day4_le_1.4_all4": all(N[s]["days"]["4"]["ens_other"] <= 1.4 for s in N),
        "N3_set1_p5_ge_0.97_all_days_all4": all(N[s]["days"][d]["set1_p5_p50_p95"][0] >= 0.97 for s in N for d in ("1", "2", "3", "4")),
        "N_btsp_fired_all4": all(N[s]["freeze"]["btsp_fired"] for s in N),
        "freeze_checks_all_pass": all(all(c["pass"] for c in r["freeze"]["checks"]) for arm in ("B", "F", "N") for r in res[arm].values()),
        "hn1_all_pass": all(r["hn1_pass"] for arm in res for r in res[arm].values())}
    out = {"label": "Redistribution diagnostic, report only", "predictions": pred, "arms": res}
    (ROOT / "results" / "frz_eval.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(pred, indent=1))
    for k in ("ca3", "max1s_ca3", "p95_over_p5", "top1_share", "ens_other", "cue_mean"):
        print(k)
        for arm in res:
            print(" ", arm, [[round(res[arm][s]["days"][d][k], 3) for d in ("1", "2", "3", "4")] for s in res[arm]])
    print("gate_c", {arm: [res[arm][s]["gate_c_pass"] for s in res[arm]] for arm in res})
    print("N set1 by day", {s: [[round(v, 3) for v in N[s]["days"][d]["set1_p5_p50_p95"]] for d in ("1", "2", "3", "4")] for s in N})
    print("N set1 sum/target by day", {s: [[round(v, 3) for v in c["set1_sum_over_target_p5_p50_p95"]] for c in N[s]["freeze"]["checks"]] for s in N})
    print("N new plateau cells total", {s: N[s]["freeze"]["new_plateau_cells_total"] for s in N})
    print("set1 p5/p50/p95 day 4", {arm: [[round(v, 3) for v in res[arm][s]["days"]["4"]["set1_p5_p50_p95"]] for s in res[arm]] for arm in res})
    return 0


if __name__ == "__main__":
    sys.exit(main())
