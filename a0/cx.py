"""CX (DEVIATIONS CX, owner 2026-11-04): consolidation diagnostic. Harness only (outside VERSION_FILES); needs RP + Q6b
(binary) and IL attached first.

- Set 3: a synapse raised by a Q6b plateau update (a0/q6b.py _update) is marked; the forgetting decay leaves it as is. A
  later plateau update that lowers it clears the mark.
- Set 4: a synapse lowered by the IL iLTD (inside a plastic window; nothing else moves set 4) is marked; the IL lived-time
  restore leaves it as is.
- Marked weights are saved before each decay step and written back after it; the D45 set-4 guard reference is refreshed.
Every other rule (sum normalisation in base i, decay of unmarked synapses, plateaus, probes) is unchanged.
"""
from __future__ import annotations

import numpy as np

W_START = 0.25


def attach(r):
    from a0 import q6b as QB
    c = r.c
    if not hasattr(r, "q6b") or not hasattr(r, "iltd"):
        raise RuntimeError("CX needs Q6b and IL attached first")
    m3 = np.zeros(len(c.w), bool)
    m4 = np.zeros(len(c.w), bool)
    i4 = r.iltd["i4"]
    st = {"m3": m3, "m4": m4, "marked3": 0, "unmarked3": 0, "marked4": 0, "decays": 0, "restored_max_abs": 0.0}
    upd0 = QB._update

    def upd(cc, qst, by_post, hits, rec, n, c0):
        cells = [k for k in sorted(hits) if k in by_post]
        syn = np.concatenate([by_post[k] for k in cells]) if cells else np.zeros(0, np.int64)
        before = cc.w[syn].copy()
        out = upd0(cc, qst, by_post, hits, rec, n, c0)
        if len(syn):
            after = cc.w[syn]
            up, dn = after > before * (1 + 1e-12), after < before * (1 - 1e-12)
            st["marked3"] += int(np.sum(up & ~m3[syn]))
            st["unmarked3"] += int(np.sum(dn & m3[syn]))
            m3[syn[up]] = True
            m3[syn[dn]] = False
        return out
    QB._update = upd
    run0, decay0 = c.run, c.decay

    def run(ms, *a, **kw):
        w4 = c.w[i4].copy()
        res = run0(ms, *a, **kw)
        dn = c.w[i4] < w4
        if dn.any():
            st["marked4"] += int(np.sum(dn & ~m4[i4]))
            m4[i4[dn]] = True
        return res

    def decay(lived_s):
        idx = np.nonzero(m3 | m4)[0]
        keep = c.w[idx].copy()
        decay0(lived_s)
        if len(idx):
            st["restored_max_abs"] = max(st["restored_max_abs"], float(np.max(np.abs(c.w[idx] - keep))))
            c.w[idx] = keep
        if hasattr(r, "_w4_build"):
            r._w4_build = c.w[r.i4].copy()
        st["decays"] += 1
    c.run, c.decay = run, decay
    r.cx = st
    return st


def summary(r):
    """Marks and the day-5 own-core W (Q6b W scale) for the test memories' g66 reference cores (as XD/CP2)."""
    from a0 import cf as CF, cp_probe as CP
    st, c = r.cx, r.c
    q = r.q6b
    out = {"marked3_now": int(st["m3"].sum()), "marked4_now": int(st["m4"].sum()), "marked3_events": st["marked3"],
           "unmarked3_events": st["unmarked3"], "marked4_events": st["marked4"], "decays": st["decays"],
           "decay_change_undone_max_abs": st["restored_max_abs"], "own_core": {}}
    try:
        ref = CP.reference_cores(r, CF.gains("g66"))
    except Exception as e:  # noqa: BLE001  report-only
        out["own_core_error"] = repr(e)
        return out
    s3 = q["s3"]
    Wall = W_START * c.w[s3] / q["w_start"]
    for name, P in {"bite": 4, "danger": 1}.items():
        core = set()
        for (g, place), cells in ref.items():
            if place == P and g == {"bite": 0, "danger": 4}[name]:
                core |= set(cells)
        if not core:
            continue
        cl = np.asarray(sorted(core))
        own = np.isin(c.pre[s3], cl) & np.isin(c.post[s3], cl)
        if not own.any():
            continue
        Wo = Wall[own]
        out["own_core"][name] = {"n_core": len(cl), "n_own_syn": int(own.sum()), "W_mean": float(Wo.mean()),
                                 "W_p5_p50_p95": np.percentile(Wo, [5, 50, 95]).tolist(),
                                 "share_marked": float(st["m3"][s3[own]].mean())}
    return out
