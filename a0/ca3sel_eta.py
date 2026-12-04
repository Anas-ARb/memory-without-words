"""Item 45c: eta for a0.ca3sel from 44b reference outputs (reused-constants rule: expected dW before the build is run).
Rule (design note section 3): a CA3 core cell and a CA3i cell, co-active in every window of one memory, reach about half of
w_max (w/w0 = 3 of 6) by day 5, without the guard. With the soft bound, w/w0 = 6 - 5 exp(-eta X n / 6), so 3 needs
eta X n = 6 ln(5/3) = 3.065, where X = r_pre r_post 2 TAU T per window and n = that memory's lived windows over 5 days.
r_pre: a core cell's spikes over the 5 days / (its memory's windows x T) (an upper bound if core cells also fire elsewhere,
so eta is a lower bound: conservative). r_post: mean CA3i wake rate.
Usage: python -m a0.ca3sel_eta <out json> <ref dir> [<ref dir> ...]
"""
from __future__ import annotations

import glob
import json
import math
import sys
from pathlib import Path

import numpy as np

TAU = 0.0625


def one(d):
    z = np.load(glob.glob(f"{d}/*_percell.npz")[0])
    k = json.load(open(glob.glob(f"{d}/*_keep.json")[0]))
    nwin = len(k["visits"])
    T = float(z["ms_wake"].sum()) / nwin / 1000.0
    ca3 = z["ca3_wake"].sum(0)
    r_post = float(z["ca3i_wake"].sum(0).mean() / (z["ms_wake"].sum() / 1000.0))
    out = []
    for key, cells in k["ref"].items():
        g, p = (int(x) for x in key.split("_"))
        n = sum(1 for v in k["visits"] if v["place"] == p and g in v["groups"])
        if n == 0 or not cells:
            continue
        r_pre = float(ca3[np.asarray(cells)].mean() / (n * T))
        X = r_pre * r_post * 2 * TAU * T
        out.append({"mem": key, "n_windows": n, "r_pre_hz": r_pre, "X": X, "eta": 6 * math.log(5 / 3) / (X * n)})
    return {"T_s": T, "r_post_hz": r_post, "mems": out}


def main(argv):
    res = {d: one(d) for d in argv[1:]}
    etas = np.array([m["eta"] for r in res.values() for m in r["mems"]])
    summ = {"n_mem": int(len(etas)), "eta_p25_p50_p75": [float(x) for x in np.percentile(etas, [25, 50, 75])],
            "n_windows_p50": float(np.median([m["n_windows"] for r in res.values() for m in r["mems"]])),
            "r_pre_p50": float(np.median([m["r_pre_hz"] for r in res.values() for m in r["mems"]])),
            "r_post_mean": float(np.mean([r["r_post_hz"] for r in res.values()]))}
    Path(argv[0]).write_text(json.dumps({"summary": summ, "per_run": res}, indent=1), encoding="utf-8")
    print(json.dumps(summ))


if __name__ == "__main__":
    main(sys.argv[1:])
