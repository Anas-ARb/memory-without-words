"""A0 statistics (plan section 2.4, read as DEVIATIONS.md D6g item 17).

Data: {(world, seed): (x, y)} with x, y paired per-item vectors (binary 0/1 or continuous). The statistic is
T = mean over worlds of the mean over seeds of the mean item difference x - y.
- exact McNemar per world on its item x seed pairs (cpm/tests.py mcnemar, the frozen code);
- stratified sign-flip permutation: each item's difference gets a random sign within its (world, seed), N draws,
  two-sided p = (1 + #|T*| >= |T|) / (N + 1);
- hierarchical bootstrap: resample worlds, then seeds within each drawn world, then items within each drawn seed, with
  replacement; percentile interval; the one-sided upper bound is the 95th percentile.
"""
from __future__ import annotations

from collections import defaultdict

import numpy as np

from cpm import tests as T

N_DRAWS = 10_000
SEED = 20261031


def _nest(data):
    by = defaultdict(dict)
    for (w, s), (x, y) in data.items():
        x, y = np.asarray(x, float), np.asarray(y, float)
        if len(x) != len(y):
            raise ValueError("paired vectors differ in length")
        if len(x):
            by[w][s] = x - y
    return by


def hier_mean(by) -> float | None:
    wm = [np.mean([d.mean() for d in seeds.values()]) for seeds in by.values() if seeds]
    return float(np.mean(wm)) if wm else None


def sign_flip(data, n=N_DRAWS, seed=SEED) -> dict:
    by = _nest(data)
    t = hier_mean(by)
    if t is None:
        return {"T": None, "p": None, "n_items": 0}
    rng = np.random.default_rng(seed)
    worlds = list(by)
    acc = np.zeros(n)
    for w in worlds:
        seeds = by[w]
        wsum = np.zeros(n)
        for s, d in seeds.items():
            sg = rng.integers(0, 2, size=(n, len(d))) * 2 - 1
            wsum += (sg * d).mean(1)
        acc += wsum / len(seeds)
    tstar = acc / len(worlds)
    p = (1 + int(np.sum(np.abs(tstar) >= abs(t) - 1e-12))) / (n + 1)
    return {"T": t, "p": float(p), "n_draws": n, "n_items": int(sum(len(d) for s in by.values() for d in s.values()))}


def hier_boot(data, n=N_DRAWS, seed=SEED) -> dict:
    by = _nest(data)
    t = hier_mean(by)
    if t is None:
        return {"T": None}
    rng = np.random.default_rng(seed + 1)
    worlds = list(by)
    seeds = {w: list(by[w]) for w in worlds}
    out = np.empty(n)
    for b in range(n):
        ws = rng.integers(0, len(worlds), len(worlds))
        wm = []
        for wi in ws:
            w = worlds[wi]
            ss = rng.integers(0, len(seeds[w]), len(seeds[w]))
            sm = []
            for si in ss:
                d = by[w][seeds[w][si]]
                sm.append(d[rng.integers(0, len(d), len(d))].mean())
            wm.append(np.mean(sm))
        out[b] = np.mean(wm)
    return {"T": t, "ci95": [float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))],
            "upper95_one_sided": float(np.percentile(out, 95)), "n_draws": n}


def mcnemar_by_world(data) -> dict:
    """Exact McNemar per world over its item x seed pairs (binary data only)."""
    xs, ys = defaultdict(list), defaultdict(list)
    for (w, s), (x, y) in data.items():
        xs[w] += list(np.asarray(x, bool))
        ys[w] += list(np.asarray(y, bool))
    return {str(w): {"p": T.mcnemar(xs[w], ys[w]), "n_pairs": len(xs[w]),
                     "b_x_only": int(np.sum(np.array(xs[w]) & ~np.array(ys[w]))),
                     "c_y_only": int(np.sum(~np.array(xs[w]) & np.array(ys[w])))} for w in xs}


def paired(data, binary=True, n=N_DRAWS) -> dict:
    out = {"sign_flip": sign_flip(data, n), "bootstrap": hier_boot(data, n)}
    if binary:
        out["mcnemar_by_world"] = mcnemar_by_world(data)
    return out
