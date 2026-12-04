"""S2L (owner 2026-11-07): exploratory diagnostic, MODEL-ASSUMPTION. Off by default; bit-identical when off.
- Set-2 learning: at each Q6b plateau update, set-2 inputs (ELI event cells to CA3) onto each plateau cell, from the ELI groups of the events on in this window, are multiplied by (1 + factor), capped at the synapse's wcap.
  Then, on later visits with the same event, the plateau cells get more event drive: membership carried by the cell's own event input.
- Burst threshold: the Q6b potentiation test asks for a near-plateau trace peak of at least burst_thr instead of 0.25 (q6b.py, st["burst_thr"]); depotentiation is unchanged.
"""
from __future__ import annotations

import numpy as np


def install(r, factor=None, burst_thr=None):
    from a0 import q6b as QB
    c = r.c
    st = {"factor": factor, "burst_thr": burst_thr, "updates": 0, "raised": 0}
    if burst_thr:
        r.q6b["burst_thr"] = float(burst_thr)
    if factor:
        e0 = c.sl["eli"][0]
        n_in = int(c.p["n_eli"])
        s2 = np.asarray(c.eli_set2)
        post2 = c.post[s2]
        grp2 = (c.pre[s2] - e0) // n_in
        upd0 = QB._update

        def upd(cc, qst, by_post, hits, rec, nn, c0):
            res = upd0(cc, qst, by_post, hits, rec, nn, c0)
            cells = np.fromiter(hits.keys(), np.int64, len(hits))
            groups = list(getattr(cc, "eli_groups", []) or [])
            if len(cells) and groups:
                m = np.isin(post2, cells) & np.isin(grp2, groups)
                idx = s2[m]
                cc.w[idx] = np.minimum(cc.w[idx] * (1.0 + float(factor)), cc.wcap[idx])
                st["updates"] += 1
                st["raised"] += int(len(idx))
            return res
        QB._update = upd
    r.s2l = st
    return st
