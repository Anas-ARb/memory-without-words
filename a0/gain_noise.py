"""Report only (owner 2026-11-03): is the 2.5-fold G_I,pop spread across seeds real or measurement noise? Per-repetition
counts are not stored (the job files hold 8-rep sums), so from the existing i4cm+- files this reports, per seed:
the declared measure (mean over cells of the per-cell secant with the count floor), a 95% bootstrap interval over cells,
the median over cells, the population-total secant -(ln sum n+ - ln sum n-) / 2h, the share of cells at the floor,
and the low-count cells' share of the mean.

    python -m a0.gain_noise
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SETS = {"q6": (ROOT / "results" / "q6g_cloud" / "results" / "q6g", (101, 102, 103, 104, 105)),
        "q5": (ROOT / "results" / "d46" / "step4b", (101, 102, 103))}
TW = 72.4


def one(f):
    x = json.loads(Path(f).read_text(encoding="utf-8"))
    h = x.get("step", 0.1)
    p, m = np.asarray(x["runs"]["i4cm+"]["ca3_counts"]), np.asarray(x["runs"]["i4cm-"]["ca3_counts"])
    fl = x["runs"]["i4cm+"]["ms"] / 1000.0 / TW
    g = -(np.log(np.maximum(p, fl)) - np.log(np.maximum(m, fl))) / (2 * h)
    rng = np.random.default_rng(0)
    boot = [float(np.mean(g[rng.integers(0, len(g), len(g))])) for _ in range(2000)]
    low = (p < 5) | (m < 5)
    return {"step": h, "mean_cell_gain": float(g.mean()), "boot95_over_cells": np.percentile(boot, [2.5, 97.5]).tolist(),
            "median_cell_gain": float(np.median(g)), "pop_total_gain": float(-(np.log(p.sum()) - np.log(m.sum())) / (2 * h)),
            "share_cells_at_floor": float(np.mean((p <= fl) | (m <= fl))), "share_cells_count_lt5": float(np.mean(low)),
            "low_count_cells_share_of_mean": float(g[low].sum() / g.sum()) if g.sum() else None,
            "mean_gain_cells_count_ge5": float(g[~low].mean()), "mean_count_per_cell_plus": float(p.mean()),
            "mean_count_per_cell_minus": float(m.mean()), "sd_cell_gain": float(g.std())}


def main():
    res = {}
    for nm, (d, seeds) in SETS.items():
        res[nm] = {str(s): one(d / f"f2_s{s}_i4cm.json") for s in seeds}
    (ROOT / "results" / "gain_noise.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for nm, rows in res.items():
        for s, r in rows.items():
            print(nm, s, {k: (round(v, 3) if isinstance(v, float) else [round(t, 3) for t in v] if isinstance(v, list) else v) for k, v in r.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
