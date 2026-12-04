"""HN1 per-cell spread, report only (owner 2026-11-03): D47 option A's 8 per-cell files (seeds 115 to 122).
Whole-session rate per cell (wake + sleep + probe counts over all ms) per day and over days 1 to 4; log10 SD over cells with
rate > 0 (ddof 0), share under 0.1 Hz, p95/p5 (numpy linear), as a0/hc3_rates.py does for hc-3. Wake-only against
sleep-only per cell: Spearman and Pearson (log10, both > 0) correlation and the median sleep/wake ratio, plus how many
cells are quiet (< 0.1 Hz) whole-session but not wake-only. CA3i the same where it applies.

    python -m a0.hn1_spread [--dir results/d47a_cloud/results/d47a]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SEEDS = tuple(range(115, 123))
HC3 = {"ca3": {"log10_sd_pooled_within_session": 0.437, "log10_sd_median_session": 0.409, "share_under_0p1_median": 0.217,
               "p95_over_p5_median": 16.8},
       "ca3i": {"log10_sd_within_animal": 0.555, "log10_sd_all": 0.585, "p95_over_p5_all": 25.168 / 0.360,
                "share_under_1hz_all": 0.126}}


def stats(rate):
    pos = rate[rate > 0]
    lg = np.log10(pos)
    return {"n": int(rate.size), "frac_zero": float(np.mean(rate == 0)), "log10_sd": float(lg.std()),
            "share_under_0p1": float(np.mean(pos < 0.1)), "share_under_1": float(np.mean(pos < 1.0)),
            "p95_over_p5": float(np.percentile(pos, 95) / np.percentile(pos, 5)), "median_hz": float(np.median(pos)),
            "mean_hz": float(rate.mean())}


def rank(x):
    o = np.argsort(x, kind="stable")
    r = np.empty(len(x))
    r[o] = np.arange(len(x))
    return r


def wake_sleep(cw, mw, cs, ms):
    w, s = cw / (mw / 1000.0), cs / (ms / 1000.0)
    both = (w > 0) & (s > 0)
    rw, rs = rank(w), rank(s)
    return {"spearman": float(np.corrcoef(rw, rs)[0, 1]),
            "pearson_log10_both_pos": float(np.corrcoef(np.log10(w[both]), np.log10(s[both]))[0, 1]) if both.sum() > 2 else None,
            "median_sleep_over_wake_both_pos": float(np.median(s[both] / w[both])) if both.any() else None,
            "frac_sleep_zero": float(np.mean(s == 0)), "frac_wake_zero": float(np.mean(w == 0)),
            "sleep_ms": float(ms), "wake_ms": float(mw)}


def one(path):
    z = np.load(path)
    days = z["days"].tolist()
    out = {}
    for k in ("ca3", "ca3i"):
        rows = {}
        tot_c, tot_m, wc, wm, sc, sm = 0, 0.0, 0, 0.0, 0, 0.0
        for i, d in enumerate(days):
            c = z[f"{k}_wake"][i] + z[f"{k}_sleep"][i] + z[f"{k}_probe"][i]
            m = z["ms_wake"][i] + z["ms_sleep"][i] + z["ms_probe"][i]
            whole = stats(c / (m / 1000.0))
            wake = stats(z[f"{k}_wake"][i] / (z["ms_wake"][i] / 1000.0))
            q_whole = (c / (m / 1000.0)) < 0.1
            q_wake = (z[f"{k}_wake"][i] / (z["ms_wake"][i] / 1000.0)) < 0.1
            rows[str(d)] = {"whole": whole, "wake_only": wake,
                            "wake_vs_sleep": wake_sleep(z[f"{k}_wake"][i], z["ms_wake"][i], z[f"{k}_sleep"][i], z["ms_sleep"][i]),
                            "quiet_whole_not_quiet_wake": float(np.mean(q_whole & ~q_wake)),
                            "ms": {"wake": float(z["ms_wake"][i]), "sleep": float(z["ms_sleep"][i]), "probe": float(z["ms_probe"][i])}}
            tot_c, tot_m = tot_c + c, tot_m + m
            wc, wm = wc + z[f"{k}_wake"][i], wm + z["ms_wake"][i]
            sc, sm = sc + z[f"{k}_sleep"][i], sm + z["ms_sleep"][i]
        rows["all"] = {"whole": stats(tot_c / (tot_m / 1000.0)), "wake_only": stats(wc / (wm / 1000.0)),
                       "wake_vs_sleep": wake_sleep(wc, wm, sc, sm)}
        out[k] = rows
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(ROOT / "results" / "d47a_cloud" / "results" / "d47a"))
    a = ap.parse_args(argv)
    d = Path(a.dir)
    per = {str(s): one(d / f"r6a_q10_q5_q6_s{s}_percell.npz") for s in SEEDS}
    summ = {}
    for k in ("ca3", "ca3i"):
        summ[k] = {}
        for day in ("1", "2", "3", "4", "all"):
            sd = [per[s][k][day]["whole"]["log10_sd"] for s in per]
            u = [per[s][k][day]["whole"]["share_under_0p1"] for s in per]
            u1 = [per[s][k][day]["whole"]["share_under_1"] for s in per]
            rr = [per[s][k][day]["whole"]["p95_over_p5"] for s in per]
            wsd = [per[s][k][day]["wake_only"]["log10_sd"] for s in per]
            wu = [per[s][k][day]["wake_only"]["share_under_0p1"] for s in per]
            sp = [per[s][k][day]["wake_vs_sleep"]["spearman"] for s in per]
            mr = [per[s][k][day]["wake_vs_sleep"]["median_sleep_over_wake_both_pos"] for s in per]
            fz = [per[s][k][day]["wake_vs_sleep"]["frac_sleep_zero"] for s in per]
            qd = [per[s][k][day].get("quiet_whole_not_quiet_wake") for s in per]
            mm = lambda v: [float(np.min(v)), float(np.median(v)), float(np.max(v))] if all(x is not None for x in v) else None  # noqa: E731
            summ[k][day] = {"whole_log10_sd": mm(sd), "whole_share_under_0p1": mm(u), "whole_share_under_1": mm(u1),
                            "whole_p95_over_p5": mm(rr), "wake_log10_sd": mm(wsd), "wake_share_under_0p1": mm(wu),
                            "wake_sleep_spearman": mm(sp), "median_sleep_over_wake": mm(mr), "frac_sleep_zero": mm(fz),
                            "quiet_whole_not_quiet_wake": mm(qd)}
    res = {"label": "HN1 per-cell spread, D47 option A seeds 115 to 122, report only; values are min/median/max over 8 seeds",
           "hc3": HC3, "summary": summ, "per_seed": per}
    out = ROOT / "results" / "hn1_spread.json"
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(summ, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
