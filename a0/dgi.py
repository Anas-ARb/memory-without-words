"""DGI, DG-instructed plateau choice (owner queue 2026-11-09 Item 19b, audits/2026-11-09_item19b_declared.md). Flag --dg-instruct dose|core:F, off by
default; when off nothing here is imported, so every run is unchanged. Needs --dg-e3 (event input to DG from one group per granule cell).
[MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells]

At each plastic visit window, after D36a's own draw (kept, so its rng stream and dose are unchanged):
1. a DG probe of the window's own input (place and events as the visit set them), plasticity off, min(window, 6 s), with every dynamic state,
   counter and generator restored afterwards (the a0/bs0.probe pattern);
2. for each event group g of the visit: N = D36a's plateau count for g in this window ("dose"), or round(F x N) ("core:F"); the plateau cells
   are the top N CA3 cells (all CA3) by drive = number of active granule cells of group g projecting to the cell (mossy wiring), ties by a
   fixed jitter rng [seed, 19, window, g];
3. onsets: the D36a onsets of that group's hit cells, reused in order; extra cells (F > 1) get onsets from rng [seed, 19, window, g, 1] on
   D36a's own range. The chosen cells are written into the log record as grp["dg_cells"] (global ids); readers of the cores
   (a0/cp_probe.reference_cores, a0/mg.py, a0/cf.summary) use them when present.
"""
from __future__ import annotations

import numpy as np

from cpm.circuit import DT


def install(r, spec):
    from a0 import d36 as D36
    c = r.c
    assert hasattr(c, "ev_dg_own"), "--dg-instruct needs --dg-e3 (ev_dg_k)"
    mode = str(spec)
    F = 1.0 if mode == "dose" else float(mode.split(":")[1])
    d0, d1 = c.sl["dg"]
    c0, c1 = c.sl["ca3"]
    mf = np.nonzero((c.pre >= d0) & (c.pre < d1) & (c.post >= c0) & (c.post < c1))[0]
    mpre, mpost = (c.pre[mf] - d0).astype(np.int64), (c.post[mf] - c0).astype(np.int64)
    own = np.asarray(c.ev_dg_own)                       # (G, n_granule) bool, one True per granule cell (k = 1)
    grp_of = np.argmax(own, axis=0)
    n3 = c1 - c0
    out = {"mode": mode, "F": F, "windows": 0, "chosen": 0, "d36a": 0, "probe_ms": 0.0}
    r.out["dgi"] = out
    sched0 = r.schedule
    done = {"n": len(r.sched_log)}
    # g1 controls (--ref-arm differs from the run's own arm): the reference cores are what the reference arm's D36a counts
    # would give, chosen by the same DG drive; replayed as a0/cp_probe.reference_cores does, logged as grp["dg_ref_cells"].
    from a0 import cf as CF
    ref_name, own_name = CF.ref_arm(r), c.p.get("cf_arm")
    ref_gains = CF.gains(ref_name) if (own_name and ref_name != own_name) else None
    ref_pools = {}
    base = getattr(D36, "_eligibility_base", D36.eligibility)

    def ref_hits(rec):
        out_n, best = {}, set()
        P = rec["place"]
        for grp in rec["groups"]:
            g = grp["g"]
            ens = np.asarray(c.ev_ca3[g])
            key = (g, P)
            if key not in ref_pools:
                ref_pools[key] = {"elig": base(r.seed, g, P, len(ens), min(1.0, ref_gains[g] * float(c.p["btsp_q"]))), "formed": np.zeros(len(ens), bool)}
            pl = ref_pools[key]
            pw = 1.0 - np.exp(-r.h_s * np.asarray(grp["m"], float) * rec["ms"] / 1000.0)
            hit = pl["elig"] & ~pl["formed"] & (np.asarray(grp["u"], float) < pw)
            out_n[g] = int(hit.sum())
            best |= set(ens[hit].tolist())
        for grp in rec["groups"]:
            ens = np.asarray(c.ev_ca3[grp["g"]])
            ref_pools[(grp["g"], P)]["formed"] |= np.isin(ens, list(best))
        return out_n

    def dg_probe(ms):
        save = (c.rng.bit_generator.state, r.rng.bit_generator.state, c.counts.copy(), r.sim_s, c.max1s.copy(), list(getattr(c, "eli_groups", []) or []))
        n_syn = len(c.w)
        gen = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in vars(c).items()
               if (isinstance(v, np.ndarray) and v.size != n_syn) or isinstance(v, (int, float, bool, str)) or v is None}
        snap = c.snapshot()
        hn1 = getattr(r, "_hn1", None)
        if hn1 is not None:
            hn1["paused"] = True
        try:
            res = c.run(ms, plastic=False)
            cnt = np.asarray(res[0] if isinstance(res, tuple) else res)[d0:d1].copy()
        finally:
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
                c.eli_groups = save[5]
            if hn1 is not None:
                hn1["paused"] = False
        return cnt

    def schedule(ms, groups, place):
        res = sched0(ms, groups, place)
        if len(r.sched_log) <= done["n"]:
            return res
        done["n"] = len(r.sched_log)
        rec = r.sched_log[-1]
        wi = int(rec["wi"])
        n_steps = int(round(ms / DT))
        lim = max(n_steps - int(round(D36.PLAT_MS / DT)), 0)
        pm = min(float(ms), 6000.0)
        act = dg_probe(pm) > 0
        r._dgi_last = {"wi": wi, "act": act, "ms": float(ms)}   # read by a0/dgt.py (Items 20, 21)
        out["probe_ms"] += pm
        best = {}
        rn = ref_hits(rec) if ref_gains is not None else None
        for grp in rec["groups"]:
            g = int(grp["g"])
            hit = np.asarray(grp["hit"], bool)
            n_hit = int(hit.sum())
            nn = int(round(F * n_hit))
            sel = act[mpre] & (grp_of[mpre] == g)
            drive = np.bincount(mpost[sel], minlength=n3)[:n3] + np.random.default_rng([int(r.seed), 19, wi, g]).random(n3) * 0.5
            if rn is not None:
                nr = int(round(F * rn.get(g, 0)))
                grp["dg_ref_cells"] = (np.argsort(-drive)[:nr] + c0).tolist() if nr > 0 else []
            if nn <= 0:
                grp["dg_cells"] = []
                continue
            top = np.argsort(-drive)[:nn] + c0
            ons = [int(o) for o in np.asarray(grp["onset"])[hit]]
            if nn > len(ons):
                extra = np.random.default_rng([int(r.seed), 19, wi, g, 1]).integers(0, lim + 1, size=nn - len(ons)).tolist()
                ons = ons + [int(x) for x in extra]
            for cell, o in zip(top.tolist(), ons[:nn]):
                best[cell] = min(best.get(cell, o), o)
            grp["dg_cells"] = top.tolist()
            out["chosen"] += nn
            out["d36a"] += n_hit
        rec["scheduled_d36a"] = rec.get("scheduled")
        rec["scheduled"] = {str(k): v for k, v in best.items()}
        out["windows"] += 1
        return best

    r._dgi_probe = dg_probe                          # a0/dgt.py Item 21 whole-window tag (state restored as above)
    r.schedule = schedule
    return out
