"""HN1 per-cell rate stability across days, report only (owner 2026-11-03): option A seeds 115 to 122. Spearman of per-cell
wake rate (log is monotone, so Spearman on the rate equals Spearman on log rate), day 1 against day 4 and day 1 against
day 2; and the share of day-4 top-1% cells (whole-session rate) that were in the day-1 top 10%. Ties: average ranks.

    python -m a0.hn1_stability
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "results" / "d47a_cloud" / "results" / "d47a"
SEEDS = tuple(range(115, 123))


def avg_rank(x):
    o = np.argsort(x, kind="stable")
    r = np.empty(len(x))
    r[o] = np.arange(len(x), dtype=float)
    xs = x[o]
    i = 0
    while i < len(xs):
        j = i
        while j + 1 < len(xs) and xs[j + 1] == xs[i]:
            j += 1
        if j > i:
            r[o[i:j + 1]] = (i + j) / 2.0
        i = j + 1
    return r


def spearman(a, b):
    return float(np.corrcoef(avg_rank(a), avg_rank(b))[0, 1])


def main():
    rows = {}
    for s in SEEDS:
        z = np.load(D / f"r6a_q10_q5_q6_s{s}_percell.npz")
        wake = z["ca3_wake"] / (z["ms_wake"][:, None] / 1000.0)
        whole = (z["ca3_wake"] + z["ca3_sleep"] + z["ca3_probe"]) / ((z["ms_wake"] + z["ms_sleep"] + z["ms_probe"])[:, None] / 1000.0)
        n = wake.shape[1]
        top1_d4 = np.argsort(whole[3])[::-1][: n // 100]
        top10_d1 = set(np.argsort(whole[0])[::-1][: n // 10].tolist())
        rows[str(s)] = {"spearman_wake_d1_d2": spearman(wake[0], wake[1]), "spearman_wake_d1_d3": spearman(wake[0], wake[2]),
                        "spearman_wake_d1_d4": spearman(wake[0], wake[3]), "spearman_wake_d3_d4": spearman(wake[2], wake[3]),
                        "pearson_log_wake_d1_d4_both_pos": float(np.corrcoef(np.log(wake[0][(wake[0] > 0) & (wake[3] > 0)]),
                                                                              np.log(wake[3][(wake[0] > 0) & (wake[3] > 0)]))[0, 1]),
                        "top1pct_d4_in_top10pct_d1": float(np.mean([c in top10_d1 for c in top1_d4.tolist()])),
                        "frac_wake_zero_by_day": np.mean(wake == 0, axis=1).tolist()}
    keys = [k for k in rows["115"] if k != "frac_wake_zero_by_day"]
    summ = {k: [float(np.min([rows[s][k] for s in rows])), float(np.median([rows[s][k] for s in rows])),
                float(np.max([rows[s][k] for s in rows]))] for k in keys}
    res = {"label": "HN1 per-cell stability, option A seeds 115 to 122, report only; min/median/max over seeds",
           "reference": "Mizuseki and Buzsaki 2013: CA3 per-cell log-rate correlation across states and mazes within a day 0.57 to 0.89",
           "chance_top1_in_top10": 0.10, "summary": summ, "per_seed": rows}
    (ROOT / "results" / "hn1_stability.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(summ, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
