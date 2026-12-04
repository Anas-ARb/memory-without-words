"""Mossy transfer sample (owner queue Item 6, folded into Item 7): P(CA3 target spike 2 to 6 ms after a granule spike),
for isolated granule spikes and for the 2nd / 3rd spike of a granule burst (spikes within 20 ms), against the chance
rate of the same targets in a random 5 ms window. The kernel is unchanged: the circuit is run 1 ms per call with
plasticity off, so DG spike times are read from the per-call count change (1 ms resolution). Untrained circuit (day 0),
place cue plus one event group on, the first 5 places x 9 groups x 250 ms. Read-only; nothing is saved into a model.
    python -m a0.mossy_sample [seed] [w_dg_ca3] [ev 0|1]
Biology: single 0.12, third burst spike 0.82 (Vyleta 2016, F1766); 45 of 48 pairs needed >= 2 spikes (Henze 2002, F1768).
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import evdg_check as EC  # noqa: E402
from cpm import world as W  # noqa: E402

OUT = ROOT / "results" / "evdg"


def main(seed=115, w_mf=None, ev=1):
    t0 = time.perf_counter()
    over = {"_ev": bool(ev)}
    if w_mf:
        over["w_dg_ca3"] = float(w_mf)
    r = EC.build_runner("s10c", seed, over)
    c = r.c
    d0, d1 = c.sl["dg"]
    c0, c1 = c.sl["ca3"]
    m = (c.pre >= d0) & (c.pre < d1) & (c.post >= c0) & (c.post < c1) & c.enabled
    tg = [[] for _ in range(d1 - d0)]
    for a, b in zip(c.pre[m] - d0, c.post[m] - c0):
        tg[a].append(b)
    w_used = float(np.unique(c.w[m])[0]) if m.any() else None
    dg_sp, ca3_sp = [], []           # (cell, ms)
    T = 0
    for pl in range(5):
        for g in range(len(W.GROUPS)):
            c.set_place(r.R[pl])
            c.set_events([g])
            for _ in range(250):
                before = c.counts[d0:d1].copy()
                cnt, rec = c.run(1.0, plastic=False, record=True)
                for i in np.nonzero(c.counts[d0:d1] - before)[0]:
                    dg_sp.append((int(i), T))
                for j in np.nonzero(rec.any(axis=0))[0]:
                    ca3_sp.append((int(j), T))
                T += 1
    c.set_events([])
    c.set_place(None)
    ca3 = np.zeros((c1 - c0, T), bool)
    for j, t in ca3_sp:
        ca3[j, t] = True
    by = {}
    for i, t in dg_sp:
        by.setdefault(i, []).append(t)
    kinds = {"isolated": [], "burst2": [], "burst3": []}
    for i, ts in by.items():
        ts = sorted(ts)
        for k, t in enumerate(ts):
            prev = [u for u in ts[:k] if t - u <= 20]
            nxt = [u for u in ts[k + 1:] if u - t <= 20]
            if t + 6 >= T or not tg[i]:
                continue
            hit = ca3[tg[i], t + 2:t + 7].any(axis=1)
            if not prev and not nxt:
                kinds["isolated"].append(hit.mean())
            elif len(prev) == 1:
                kinds["burst2"].append(hit.mean())
            elif len(prev) >= 2:
                kinds["burst3"].append(hit.mean())
    rng = np.random.default_rng(1)
    tt = rng.integers(0, T - 5, 2000)
    chance = float(np.mean([ca3[:, t:t + 5].any(axis=1).mean() for t in tt]))
    res = {"seed": seed, "ev_dg": bool(ev), "w_dg_ca3": w_used, "sim_ms": T, "dg_spikes": len(dg_sp), "dg_rate_hz": len(dg_sp) / ((d1 - d0) * T / 1000.0),
           "targets_per_granule": float(np.mean([len(x) for x in tg])), "chance_5ms": round(chance, 4),
           **{f"p_{k}": (round(float(np.mean(v)), 4) if v else None) for k, v in kinds.items()}, **{f"n_{k}": len(v) for k, v in kinds.items()},
           "biology": {"single": 0.12, "third_of_burst": 0.82}, "wall_s": round(time.perf_counter() - t0, 1),
           "note": "1 ms resolution; untrained circuit; 5 places x 9 groups x 250 ms; P is per (granule spike, target) in 2 to 6 ms"}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"mossy_s{seed}_mf{w_used:g}_ev{int(bool(ev))}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res))


if __name__ == "__main__":
    a = sys.argv[1:]
    main(int(a[0]) if a else 115, float(a[1]) if len(a) > 1 else None, int(a[2]) if len(a) > 2 else 1)
