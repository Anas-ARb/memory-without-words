"""TC (DEVIATIONS TC, owner 2026-11-04): two-population consolidation, option (a) after CX. Declared diagnostic, harness
form like CX (outside VERSION_FILES); needs RP + Q6b (binary) and IL attached first.

Literature (audits/2026-11-04_consolidation_literature.md): about 25 to 57% of potentiations consolidate (F1410, F1412,
F1423); consolidated changes decay with tau 42 to 127 d to a floor of 10 to 24% (F1423, F1424); unconsolidated in vivo
tau 0.7 to 1.0 d (F1422). Mapping MINE.

- Set 3: each Q6b plateau update that raises a synapse draws capture with P_CAP 0.30 (own rng [seed, 77, 3, event]).
  Captured: the change from w0 (delta at that update) decays toward FLOOR x delta with tau TAU_CAP_D (42 d).
  Not captured: the change decays toward w0 with tau TAU_FAST_D (1 d). A later raise draws again (a captured synapse stays
  captured, its delta updated); a plateau update that lowers it clears both marks (base decay again).
- Set 4 (arm "s34" only; MODEL-ASSUMPTION, no source for inhibitory consolidation): each IL iLTD step that lowers a
  synapse draws capture the same way (rng [seed, 77, 4, event]); captured changes decay toward FLOOR x delta (tau 42 d),
  others toward w_start with tau 1 d. Arm "s3": set 4 keeps the IL 6-day restore.
- Everything else (unmarked set-3 changes, other sets) keeps the base 6-day decay.
Implementation: marked weights are computed from their pre-decay values and written after the base (and IL) decay step;
the D45 set-4 guard reference is refreshed after.
"""
from __future__ import annotations

import numpy as np

P_CAP, FLOOR, TAU_CAP_D, TAU_FAST_D = 0.30, 0.20, 42.0, 1.0


def attach(r, arm="s3"):
    from a0 import q6b as QB
    if arm not in ("s3", "s34"):
        raise ValueError(arm)
    if not hasattr(r, "q6b") or not hasattr(r, "iltd"):
        raise RuntimeError("TC needs Q6b and IL attached first")
    c = r.c
    n = len(c.w)
    cap = np.zeros(n, bool)
    fast = np.zeros(n, bool)
    delta = np.zeros(n)
    ref = c.w0.copy()
    i4, w4s = r.iltd["i4"], r.iltd["w_start"]
    ref[i4] = w4s
    st = {"arm": arm, "cap": cap, "fast": fast, "ev3": 0, "ev4": 0, "cap3": 0, "cap4": 0, "drawn3": 0, "drawn4": 0, "decays": 0}
    seed = int(r.seed)
    upd0 = QB._update

    def mark(idx, kind):
        if not len(idx):
            return
        k = st["ev3" if kind == 3 else "ev4"]
        u = np.random.default_rng([seed, 77, kind, k]).random(len(idx))
        st["ev3" if kind == 3 else "ev4"] += 1
        hit = u < P_CAP
        st["drawn3" if kind == 3 else "drawn4"] += len(idx)
        newcap = idx[hit]
        st["cap3" if kind == 3 else "cap4"] += int(hit.sum())
        cap[newcap] = True
        fast[newcap] = False
        keep = idx[~hit]
        still = keep[cap[keep]]                      # already captured: stays captured
        fast[keep[~cap[keep]]] = True
        delta[newcap] = c.w[newcap] - ref[newcap]
        delta[still] = c.w[still] - ref[still]

    def upd(cc, qst, by_post, hits, rec, nn, c0):
        cells = [k for k in sorted(hits) if k in by_post]
        syn = np.concatenate([by_post[k] for k in cells]) if cells else np.zeros(0, np.int64)
        before = cc.w[syn].copy()
        out = upd0(cc, qst, by_post, hits, rec, nn, c0)
        if len(syn):
            after = cc.w[syn]
            up, dn = after > before * (1 + 1e-12), after < before * (1 - 1e-12)
            cap[syn[dn]] = False
            fast[syn[dn]] = False
            mark(syn[up], 3)
        return out
    QB._update = upd
    run0, decay0 = c.run, c.decay

    def run(ms, *a, **kw):
        w4 = c.w[i4].copy()
        res = run0(ms, *a, **kw)
        if arm == "s34":
            dn = c.w[i4] < w4
            if dn.any():
                mark(i4[dn], 4)
        return res

    def decay(lived_s):
        idc, idf = np.nonzero(cap)[0], np.nonzero(fast)[0]
        wc, wf = c.w[idc].copy(), c.w[idf].copy()
        decay0(lived_s)
        if lived_s > 0:
            fc = np.exp(-lived_s / (TAU_CAP_D * 86400.0))
            ff = np.exp(-lived_s / (TAU_FAST_D * 86400.0))
            tgt = ref[idc] + FLOOR * delta[idc]
            c.w[idc] = tgt + (wc - tgt) * fc
            c.w[idf] = ref[idf] + (wf - ref[idf]) * ff
        if hasattr(r, "_w4_build"):
            r._w4_build = c.w[r.i4].copy()
        st["decays"] += 1
    c.run, c.decay = run, decay
    r.tc = st
    return st


def summary(r):
    """Marks, capture shares and the day-5 own-core W (Q6b scale) for the test memories' g66 reference cores."""
    from a0 import cf as CF, cp_probe as CP
    st, c, q = r.tc, r.c, r.q6b
    s3, i4 = q["s3"], r.iltd["i4"]
    out = {"arm": st["arm"], "events3": st["ev3"], "events4": st["ev4"], "captured3_draws": st["cap3"], "captured4_draws": st["cap4"], "drawn3": st["drawn3"], "drawn4": st["drawn4"],
           "cap3_now": int(st["cap"][s3].sum()), "fast3_now": int(st["fast"][s3].sum()),
           "cap4_now": int(st["cap"][i4].sum()), "fast4_now": int(st["fast"][i4].sum()), "decays": st["decays"], "own_core": {}}
    try:
        ref = CP.reference_cores(r, CF.gains("g66"))
    except Exception as e:  # noqa: BLE001  report-only
        out["own_core_error"] = repr(e)
        return out
    Wall = 0.25 * c.w[s3] / q["w_start"]
    for name, key in {"bite": (0, 4), "danger": (4, 1)}.items():
        cl = np.asarray(sorted(ref.get(key, set())))
        if not len(cl):
            continue
        own = np.isin(c.pre[s3], cl) & np.isin(c.post[s3], cl)
        if not own.any():
            continue
        Wo = Wall[own]
        out["own_core"][name] = {"n_core": len(cl), "n_own_syn": int(own.sum()), "W_mean": float(Wo.mean()),
                                 "W_p5_p50_p95": np.percentile(Wo, [5, 50, 95]).tolist(),
                                 "share_captured": float(st["cap"][s3[own]].mean()), "share_fast": float(st["fast"][s3[own]].mean())}
    return out
