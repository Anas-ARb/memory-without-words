"""Item 58 (audits/2026-11-18_item58_declared.md): heterosynaptic placement of the existing set-3 sum normalisation.
Flag --hb (p["hb"]). Python side only (the kernel is not touched); absent in every other run.

The existing rule (cpm/circuit.py homeostasis -> _scale, after every plastic run) moves each cell's incoming plastic sum per
set half way to its start sum by ONE factor on all of the cell's inputs. With --hb, for set 3 and only when a cell is ABOVE
its target, the same amount R = rate x (current - target) is taken from the cell's UNPAIRED inputs first (Field 2020):
- paired = a set-3 synapse whose weight rose since the previous homeostasis call [MODEL-ASSUMPTION];
- the unpaired take R by one factor f_u = 1 - R / U, floored at 1 - FLOOR (FLOOR = 0.217, Field 2020 F0375) [MODEL-ASSUMPTION
  for the floor per call];
- any rest is removed the old way (one factor on all of the cell's set-3 inputs); clip to [0, wcap] as before.
Every other set, and set-3 cells at or below target, use the existing _scale unchanged.
    python -m a0.hb selftest
"""
from __future__ import annotations

import json
import sys

import numpy as np
from numba import njit

FLOOR = 0.217


@njit(cache=True)
def _hb_set3(w, post, idx, prev, target3, rate, wcap, floor, n_post, stats):
    # idx: indices of set-3 synapses; prev: their weights at the previous call
    cur = np.zeros(n_post)
    unp = np.zeros(n_post)
    for j in range(idx.shape[0]):
        k = idx[j]
        cur[post[k]] += w[k]
        if not (w[k] > prev[j]):
            unp[post[k]] += w[k]
    fu = np.ones(n_post)
    fa = np.ones(n_post)
    for p in range(n_post):
        c = cur[p]
        if c <= 0.0:
            continue
        t = target3[p]
        if c > t:
            r = rate * (c - t)
            u = unp[p]
            take = 0.0
            if u > 0.0:
                f = 1.0 - r / u
                if f < 1.0 - floor:
                    f = 1.0 - floor
                    stats[1] += 1
                fu[p] = f
                take = u * (1.0 - f)
            rest = r - take
            if rest > 1e-15:
                fa[p] = 1.0 - rest / (c - take)
            stats[0] += 1
        else:
            fa[p] = 1.0 + rate * (t / c - 1.0)     # below or at target: the existing rule
    for j in range(idx.shape[0]):
        k = idx[j]
        p = post[k]
        v = w[k]
        if not (v > prev[j]):
            v = v * fu[p]
        v = v * fa[p]
        w[k] = 0.0 if v < 0.0 else (wcap[k] if v > wcap[k] else v)


def attach(r):
    from cpm.circuit import _scale
    c = r.c
    idx = np.nonzero(c.plastic == 3)[0].astype(np.int64)
    pl = c.plastic.copy()
    pl[pl == 3] = 0                                   # sets other than 3: the existing rule
    st = {"calls": 0, "prev": c.w[idx].copy(), "stats": np.zeros(2, np.int64)}

    def homeostasis():
        st["calls"] += 1
        sums = c._plastic_sums()
        _scale(c.w, c.post, pl, c.target, sums, c.p["scale_rate"], c.wcap)
        _hb_set3(c.w, c.post, idx, st["prev"], np.ascontiguousarray(c.target[:, 3]), float(c.p["scale_rate"]), c.wcap,
                 FLOOR, c.N, st["stats"])
        st["prev"][:] = c.w[idx]
    c.homeostasis = homeostasis
    snap0, rest0 = c.snapshot, c.restore                # the paired test reads weights since the last call: keep it in state
    c.snapshot = lambda: (snap0(), st["prev"].copy())
    c.restore = lambda s: (rest0(s[0]), st["prev"].__setitem__(slice(None), s[1]))
    r.hb = st
    return st


def selftest():
    """Synthetic: 3 post cells x 10 inputs. Checks (a) the post-call sum equals the existing rule's; (b) paired weights untouched
    when the floor does not bind; (c) the floor holds; (d) a cell below target gets exactly the existing rule."""
    from cpm.circuit import _scale
    rng = np.random.default_rng(58)
    n_post, k_in = 3, 10
    post = np.repeat(np.arange(n_post), k_in).astype(np.int64)
    plastic = np.full(post.size, 3, np.int64)
    w0 = rng.uniform(2.0, 4.0, post.size)
    wcap = np.full(post.size, 40.0)
    target = np.zeros((n_post, 4))
    np.add.at(target, (post, plastic), w0)
    prev = w0.copy()
    w = w0.copy()
    w[0] += 10.0                                       # cell 0: one raise (small excess)
    w[10:19] += 30.0                                   # cell 1: nine raises (floor binds)
    w[20:30] *= 0.8                                    # cell 2: below target
    sums = np.zeros((n_post, 4))
    np.add.at(sums, (post, plastic), w)
    old = w.copy()
    _scale(old, post, plastic, target, sums, 0.5, wcap)
    new = w.copy()
    stats = np.zeros(2, np.int64)
    _hb_set3(new, post, np.arange(post.size, dtype=np.int64), prev, target[:, 3].copy(), 0.5, wcap, FLOOR, n_post, stats)
    s_old = np.bincount(post, weights=old)
    s_new = np.bincount(post, weights=new)
    up0 = new[0] == w[0]
    fu1 = new[19] / w[19]                              # unpaired: floor factor x the shared rest factor
    fa1 = new[10] / w[10]                              # paired: the shared rest factor only
    floor_ok = abs(fu1 / fa1 - (1 - FLOOR)) < 1e-12    # the unpaired took exactly the floor, the rest went the old way
    res = {"sum_old": s_old.tolist(), "sum_new": s_new.tolist(), "sum_equal_1e-12": bool(np.allclose(s_old, s_new, rtol=0, atol=1e-12)),
           "cell0_paired_untouched": bool(up0), "cell0_unpaired_factor": float(new[1] / w[1]),
           "cell1_floor_held": bool(floor_ok), "cell1_unpaired_factor": float(fu1), "cell1_paired_factor": float(fa1),
           "cell2_equals_old_rule": bool(np.array_equal(new[20:30], old[20:30])), "floor_hits": int(stats[1])}
    res["pass"] = res["sum_equal_1e-12"] and res["cell0_paired_untouched"] and res["cell1_floor_held"] and res["cell2_equals_old_rule"]
    return res


if __name__ == "__main__":
    if sys.argv[1:] == ["selftest"]:
        out = selftest()
        print(json.dumps(out, indent=1))
        sys.exit(0 if out["pass"] else 1)
