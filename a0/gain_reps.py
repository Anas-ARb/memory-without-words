"""Per-repetition check (owner 2026-11-03), report only: i4cm+-0.05 on the Q6 base, seeds 101 and 105, each repetition's
per-cell counts saved. Per repetition j (+ and - share their random numbers): the declared gain (mean over cells of the
per-cell secant, floor = that repetition's ms / 1000 / T_w) and the population-total secant. Within-seed scatter (SD and
min to max over the 8 repetitions; SE of the 8-rep mean = SD / sqrt(8)) against the between-seed spread of the q6g wave
(101, 102, 103, 104, 105). Also: the 8-rep sums must equal the q6g files bit for bit (determinism).

    python -m a0.gain_reps [--dir results/gainrep_cloud/results/gainrep]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
Q6G = ROOT / "results" / "q6g_cloud" / "results" / "q6g"
TW = 72.4


def per_rep(x):
    h = x["step"]
    P, M = x["runs"]["i4cm+"], x["runs"]["i4cm-"]
    rows = []
    for j in range(len(P["rep_counts"])):
        p, m = np.asarray(P["rep_counts"][j], float), np.asarray(M["rep_counts"][j], float)
        fl = P["rep_ms"][j] / 1000.0 / TW
        g = -(np.log(np.maximum(p, fl)) - np.log(np.maximum(m, fl))) / (2 * h)
        rows.append({"rep": j, "mean_cell_gain": float(g.mean()), "pop_total_gain": float(-(np.log(p.sum()) - np.log(m.sum())) / (2 * h)),
                     "mean_count_plus": float(p.mean()), "mean_count_minus": float(m.mean()), "share_at_floor": float(np.mean((p <= fl) | (m <= fl)))})
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(ROOT / "results" / "gainrep_cloud" / "results" / "gainrep"))
    a = ap.parse_args(argv)
    d = Path(a.dir)
    between = {}
    for s in (101, 102, 103, 104, 105):
        an = json.loads((Q6G / "analysis.json").read_text(encoding="utf-8"))
        between[str(s)] = an["per_seed"][str(s)]["G_I_pop"]
    bv = np.array(list(between.values()))
    res = {"between_seed": {"values": between, "sd": float(bv.std(ddof=1)), "min": float(bv.min()), "max": float(bv.max())}, "seeds": {}}
    for s in (101, 105):
        x = json.loads((d / f"f2_s{s}_i4cm.json").read_text(encoding="utf-8"))
        ref = json.loads((Q6G / f"f2_s{s}_i4cm.json").read_text(encoding="utf-8"))
        same = all(x["runs"][k]["ca3_counts"] == ref["runs"][k]["ca3_counts"] and x["runs"][k]["ms"] == ref["runs"][k]["ms"] for k in ("i4cm+", "i4cm-"))
        rows = per_rep(x)
        g = np.array([r["mean_cell_gain"] for r in rows])
        gp = np.array([r["pop_total_gain"] for r in rows])
        res["seeds"][str(s)] = {"sums_equal_q6g_file": same, "per_rep": rows,
                                "within_sd_mean_cell": float(g.std(ddof=1)), "within_min_max_mean_cell": [float(g.min()), float(g.max())],
                                "se_of_8rep_mean": float(g.std(ddof=1) / np.sqrt(len(g))), "mean_of_reps": float(g.mean()),
                                "within_sd_pop_total": float(gp.std(ddof=1)), "q6g_8rep_value": between[str(s)]}
    out = ROOT / "results" / "gain_reps.json"
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({"between": res["between_seed"], **{s: {k: v for k, v in r.items() if k != "per_rep"} for s, r in res["seeds"].items()}}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
