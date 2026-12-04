"""CA1REC (Items 35 / 35b; audits/2026-11-10_item35_declared.md, design audits/ca1_design_note.md). Read-only CA1 recorder for the CA1 stage's
first test. Item 35's content check showed CA1 silent under CA3 drive alone (place input off), so 35b probes with the EC place input ON.

Off unless the environment variable NEURA_CA1REC is set; then a0/d45.py attaches it after cue30 and writes <tag>_ca1rec.json next to the run.
It chains cue30's read-only HOOK (keep's hook still runs). At the first cue30 call per test memory at drive 0.75 (f = 0.5, rep 0; the cue's
own random half A and the memory's core), it runs, on the trained day-5 network and with the same CA3 -> CA3i drive:
  a0  EC place input at the memory's own place P, no CA3 cue          a1  P + the 50% cue A          a2  P + the whole core cued
  aB  P + the uncued half B cued alone (Item 35c: CA1 under A can resemble CA1 under B only through CA3 completion of B from A)
  b0  EC place input at a wrong place Q, no cue                        b   Q + the 50% cue A
  c0  P, no cue, every CA3 -> CA1 weight at 0 for the probe only       c   P + A, with the same cut
Q = the first place index after P (cyclic) that is neither test memory's place. Each probe is BS0's probe (place on instead of off): the
circuit, counts, sim time and every random state are restored after, so the run's other outputs are unchanged (bit identity: flag on vs
flag off on every file but this one). Stored: CA1 counts (400 cells), CA3 recruited share of the uncued core, CA1i spikes.
"""
from __future__ import annotations

import json
import os

import numpy as np

DRIVE = 0.75
TEST_PLACES = (4, 1)        # bite at 4, danger at 1 (a0/cue30.TEST)


def probe_place(r, rates, bursts=(), hn1=None):
    """a0/bs0.probe with the EC place input set to `rates` during the probe instead of off (everything else identical, full restore)."""
    from a0 import bs0 as BS
    from cpm import run as Rn
    c = r.c
    bcells = np.asarray(sorted({b[0] for b in bursts}), np.int64)
    save = (c.rng.bit_generator.state, r.rng.bit_generator.state, c.counts.copy(), r.sim_s, c.max1s.copy(), c.v_rest[bcells].copy(),
            list(getattr(c, "eli_groups", []) or []))
    base_v = c.v_rest.copy()
    n_syn = len(c.w)
    gen = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in vars(c).items()
           if (isinstance(v, np.ndarray) and v.size != n_syn) or isinstance(v, (int, float, bool, str)) or v is None}
    snap = c.snapshot()
    if hn1 is not None:
        hn1["paused"] = True
    try:
        c.set_place(rates)
        c.set_events([])
        pre, read = Rn.CUE_MS - Rn.READ_MS, Rn.READ_MS
        c.run(pre, plastic=False)
        ev = {}
        for cell, on in bursts:
            ev.setdefault(on, []).append((cell, True))
            ev.setdefault(min(on + BS.BURST_MS, read), []).append((cell, False))
        times = sorted(set([0.0, read] + list(ev)))
        cnt = np.zeros(c.N, np.int64)
        for t0, t1 in zip(times[:-1], times[1:]):
            for cell, start in ev.get(t0, []):
                c.v_rest[cell] = BS.V_BURST if start else base_v[cell]
            if t1 - t0 > 1e-9:
                out = c.run(t1 - t0, plastic=False)
                cnt += np.asarray(out[0] if isinstance(out, tuple) else out)
    finally:
        c.set_events([])
        c.set_place(None)
        c.v_rest[bcells] = save[5]
        for k, v in gen.items():
            if isinstance(v, np.ndarray):
                cur = getattr(c, k)
                if isinstance(cur, np.ndarray) and cur.shape == v.shape:
                    cur[...] = v
                else:
                    setattr(c, k, v)
            else:
                setattr(c, k, v)
        c.restore(snap)
        c.rng.bit_generator.state = save[0]
        r.rng.bit_generator.state = save[1]
        c.counts[:] = save[2]
        r.sim_s = save[3]
        c.max1s[:] = save[4]
        if hasattr(c, "eli_groups"):
            c.eli_groups = save[6]
        if hn1 is not None:
            hn1["paused"] = False
    return cnt


def attach(r, hn1):
    from a0 import bs0 as BS, cue30 as C30
    c = r.c
    a0_, a1_ = c.sl["ca1"]
    j0, j1 = c.sl["ca1i"]
    c0, c1 = c.sl["ca3"]
    syn = np.nonzero((c.pre >= c0) & (c.pre < c1) & (c.post >= a0_) & (c.post < a1_))[0]
    n_places = len(r.R)
    st = {"mode": os.environ.get("NEURA_CA1REC", ""), "n_ca1": int(a1_ - a0_), "n_ca3_ca1_syn": int(len(syn)), "n_places": int(n_places), "mem": {}}
    hook0 = C30.HOOK

    def rec(cnt, B, base3):
        return {"ca1": np.asarray(cnt[a0_:a1_], np.int32).tolist(), "ca1_sum": int(cnt[a0_:a1_].sum()), "ca1i_sum": int(cnt[j0:j1].sum()),
                "ca3_rec": round(float(np.mean(cnt[B] > base3[B])), 4) if len(B) else None}

    def hook(r_, name, g, P, f, rep, dr, A, B, core, cnt, base, ref):
        if abs(float(dr) - DRIVE) < 1e-9 and abs(float(f) - 0.5) < 1e-9 and int(rep) == 0 and name not in st["mem"]:
            Q = next(q for q in [(P + k) % n_places for k in range(1, n_places)] if q not in TEST_PLACES)
            bA = BS.schedule(r_, g, P, A, True)
            bC = BS.schedule(r_, g, P, np.asarray(core), True)
            m = {"P": int(P), "Q": int(Q), "n_core": int(len(core)), "n_cue": int(len(A))}
            m["a0"] = rec(probe_place(r_, r_.R[P], (), hn1), B, base)
            m["a1"] = rec(probe_place(r_, r_.R[P], bA, hn1), B, base)
            x2 = probe_place(r_, r_.R[P], bC, hn1)
            m["a2"] = rec(x2, B, base)
            if os.environ.get("NEURA_CA1L_DRIVE", "") == "1":
                m["drive"] = core_drive(r_, g, P, Q, np.asarray(core), x2)
            bB = BS.schedule(r_, g, P, np.asarray(B), True)       # Item 35c: the uncued half B cued alone (A never drives B directly)
            m["aB"] = rec(probe_place(r_, r_.R[P], bB, hn1), B, base)
            m["b0"] = rec(probe_place(r_, r_.R[Q], (), hn1), B, base)
            m["b"] = rec(probe_place(r_, r_.R[Q], bA, hn1), B, base)
            m["bB"] = rec(probe_place(r_, r_.R[Q], bB, hn1), B, base)   # Item 36b: the uncued half at the wrong place (r_B at Q)
            w0 = c.w[syn].copy()
            c.w[syn] = 0.0
            try:
                m["c0"] = rec(probe_place(r_, r_.R[P], (), hn1), B, base)
                m["c"] = rec(probe_place(r_, r_.R[P], bA, hn1), B, base)
            finally:
                c.w[syn] = w0
            m["cue30_ca3_rec"] = round(float(np.mean(cnt[B] > base[B])), 4)
            st["mem"][name] = m
        if hook0 is not None:
            hook0(r_, name, g, P, f, rep, dr, A, B, core, cnt, base, ref)
    def core_drive(r_, g, P, Q, core, x2):
        """Item 38 (review: test the suprathreshold hypothesis directly). Mean-field excitatory drive in mV per CA1 cell, in the kernel's
        current-kick units (a weight w adds w x tau_e mV.ms per presynaptic spike, so a rate r in Hz gives w x r x tau_e / 1000 mV):
        the memory's whole core at its rates in probe a2 (core cued at P) through the learned set-6 weights W (and the start weights w0),
        and the EC place input at P and at the wrong place Q. Threshold distance = v_th - v_rest of each CA1 cell. Inhibition is left
        out [MODEL-ASSUMPTION: mean-field upper bound]. Reported for the cells that plateaued for (g, P) and for all CA1 cells."""
        from cpm import run as Rn
        u = float(c.p["tau_e"]) / 1000.0
        n1 = a1_ - a0_
        core = core[(core >= c0) & (core < c1)] if core.min() >= c0 else core + c0
        r3 = np.zeros(c.N)
        r3[core] = x2[core] / (Rn.READ_MS / 1000.0)
        L = getattr(r_, "ca1l", None)
        w0s = np.zeros(len(c.w))
        if L is not None:
            w0s[L["s6"]] = L["w0"]
        sel = syn
        v_core = np.bincount(c.post[sel] - a0_, weights=c.w[sel] * r3[c.pre[sel]], minlength=n1) * u
        v_core0 = np.bincount(c.post[sel] - a0_, weights=np.where(w0s[sel] > 0, w0s[sel], c.w[sel]) * r3[c.pre[sel]], minlength=n1) * u
        e0, e1 = c.sl["ec"]
        ecs = np.nonzero((c.pre >= e0) & (c.pre < e1) & (c.post >= a0_) & (c.post < a1_))[0]
        rP = np.asarray(r_.R[P], float)
        rQ = np.asarray(r_.R[Q], float)
        v_ecP = np.bincount(c.post[ecs] - a0_, weights=c.w[ecs] * rP[c.pre[ecs] - e0], minlength=n1) * u
        v_ecQ = np.bincount(c.post[ecs] - a0_, weights=c.w[ecs] * rQ[c.pre[ecs] - e0], minlength=n1) * u
        th = float(c.p["v_th"]) - np.asarray(c.v_rest0[a0_:a1_], float)
        fm = None
        if L is not None and (int(g), int(P)) in L["formed"]:
            fm = np.asarray(L["formed"][(int(g), int(P))], bool)

        def stats(mask):
            if mask is None or not mask.any():
                return None
            d = {"n": int(mask.sum()), "theta_mv": round(float(np.median(th[mask])), 3),
                 "core_mv_p50_p95": [round(float(x), 3) for x in np.percentile(v_core[mask], [50, 95])],
                 "core_learned_gain_mv_p50_p95": [round(float(x), 3) for x in np.percentile((v_core - v_core0)[mask], [50, 95])],
                 "ec_P_mv_p50": round(float(np.median(v_ecP[mask])), 3), "ec_Q_mv_p50": round(float(np.median(v_ecQ[mask])), 3),
                 "frac_core_alone_supra": round(float(np.mean(v_core[mask] >= th[mask])), 4),
                 "frac_core_plus_ecQ_supra": round(float(np.mean(v_core[mask] + v_ecQ[mask] >= th[mask])), 4),
                 "frac_core_plus_ecP_supra": round(float(np.mean(v_core[mask] + v_ecP[mask] >= th[mask])), 4),
                 "frac_coremax_plus_ecQ_supra": round(float(np.mean(2.5 * v_core0[mask] + v_ecQ[mask] >= th[mask])), 4),
                 "coremax_mv_p50": round(float(np.median(2.5 * v_core0[mask])), 3),
                 "frac_ecQ_alone_supra": round(float(np.mean(v_ecQ[mask] >= th[mask])), 4)}
            return d
        dv_ok = v_core0 > 0
        G = np.where(dv_ok, 6.7 / np.maximum(v_core0, 1e-12), np.nan)
        return {"u_mv_per_w_hz": u, "core_rate_hz_mean": round(float(r3[core].mean()), 3), "n_core": int(len(core)),
                "G_cap_frac_p50": round(float(np.nanmedian(G)), 4) if dv_ok.any() else None,
                "plateau_cells": stats(fm), "all_cells": stats(np.ones(n1, bool))}

    C30.HOOK = hook
    return st


def save(st, path):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(st, fh)
