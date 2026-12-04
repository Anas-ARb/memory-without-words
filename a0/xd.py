"""HARNESS NOTE (owner 2026-11-04): the CA3i "silencing" below is a voltage hold (-1000 mV); at S10c it is overridden by strong CA3 drive (CA3i fired 80 to 228 Hz in XD). Future silencing must block spike emission outright.

XD (DEVIATIONS XD, owner 2026-11-04): the last completion diagnostic, a 2 x 2 on CA3i (as is / silenced during the read)
and own-core set-3 W (as learned / 1.0 during the read), for the upper-bound burst cue (BS0) and the CP2 steady cue.
Harness only: no model file changes; every probe restores the circuit (all per-cell arrays and scalars, the snapshot
including w, the random states, counts, sim time, max 1-s rates, eli_groups; HN1 counting paused).
"""
from __future__ import annotations

import numpy as np

from cpm import world as W

TEST = {"bite": 4, "danger": 1}
CONDS = (("asis", False, False), ("ca3i_off", True, False), ("w1", False, True), ("w1_ca3i_off", True, True))


def probe(r, silent=(), bursts=(), drive=(), v_drive=None, ca3i_off=False, w_idx=None, w_new=None, hn1=None):
    from cpm import run as Rn
    from a0 import bs0 as BS
    c = r.c
    silent = np.asarray(silent, np.int64)
    bcells = np.asarray(sorted({b[0] for b in bursts}), np.int64)
    drive = np.asarray(drive, np.int64)
    i0, i1 = c.sl["ca3i"]
    inh = np.arange(i0, i1)
    touch = np.concatenate([silent, bcells, drive, inh])
    save = (c.rng.bit_generator.state, r.rng.bit_generator.state, c.counts.copy(), r.sim_s, c.max1s.copy(), c.v_rest[touch].copy(),
            list(getattr(c, "eli_groups", []) or []))
    base_v = c.v_rest.copy()
    n_syn = len(c.w)
    gen = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in vars(c).items()
           if (isinstance(v, np.ndarray) and v.size != n_syn) or isinstance(v, (int, float, bool, str)) or v is None}
    snap = c.snapshot()
    if hn1 is not None:
        hn1["paused"] = True
    try:
        c.set_place(None)
        c.set_events([])
        if len(silent):
            c.v_rest[silent] = -1000.0
            c.V[silent] = -1000.0
        pre, read = Rn.CUE_MS - Rn.READ_MS, Rn.READ_MS
        c.run(pre, plastic=False)
        # read-only switches
        if ca3i_off:
            c.v_rest[inh] = -1000.0
            c.V[inh] = -1000.0
        if w_idx is not None and len(w_idx):
            c.w[w_idx] = w_new
        if len(drive):
            c.v_rest[drive] = v_drive
        ev = {}
        for cell, on in bursts:
            ev.setdefault(on, []).append((cell, True))
            ev.setdefault(min(on + BS.BURST_MS, read), []).append((cell, False))
        times = sorted(set([0.0, read] + list(ev)))
        cnt = np.zeros(c.N, np.int64)
        for t0, t1 in zip(times[:-1], times[1:]):
            for cell, start in ev.get(t0, []):
                c.v_rest[cell] = BS.V_BURST if start else base_v[cell]
            if len(silent):
                c.V[silent] = -1000.0
            if t1 - t0 > 1e-9:
                out = c.run(t1 - t0, plastic=False)
                cnt += np.asarray(out[0] if isinstance(out, tuple) else out)
    finally:
        c.set_events([])
        c.set_place(None)
        c.v_rest[touch] = save[5]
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


def attach(r, hn1, world, day=5, conds=None):
    from a0 import bs0 as BS, cf as CF, cp_probe as CP, cp2 as C2
    gains = CF.gains("g66")
    gi = {n: i for i, n in enumerate(W.GROUPS)}
    tg = C2.targets()
    out = {"day": day, "rows": []}
    gc = r._guard_cues
    c = r.c
    i0, i1 = c.sl["ca3i"]

    def guard(d):
        res = gc(d)
        if d != day:
            return res
        ref = CP.reference_cores(r, gains)
        s3 = np.nonzero(c.plastic == 3)[0]
        q6 = r.q6b
        for name, P in TEST.items():
            g = gi[name]
            core = np.asarray(sorted(ref.get((g, P), set())), np.int64)
            if len(core) < 4:
                continue
            perm = np.random.default_rng([r.seed, 40, g, P]).permutation(core)
            A, B = np.sort(perm[: len(core) // 2]), np.sort(perm[len(core) // 2:])
            own = s3[np.isin(c.pre[s3], core) & np.isin(c.post[s3], core)]
            k3 = np.searchsorted(q6["s3"], own)
            w1 = 4.0 * q6["w_start"][k3]
            target = tg.get((int(r.seed), name), 6.0)
            lo, hi, best = float(c.p["v_th"]) - 15.0, float(c.p["v_th"]) + 40.0, None
            for _ in range(10):
                v = 0.5 * (lo + hi)
                cnt = probe(r, drive=A, v_drive=v, hn1=hn1)
                rate = float(cnt[A].mean() / 0.3)
                if best is None or abs(rate - target) < abs(best[1] - target):
                    best = (v, rate)
                if abs(rate - target) <= 0.15 * target:
                    break
                lo, hi = (v, hi) if rate < target else (lo, v)
            v_steady = best[0]
            sch = BS.schedule(r, g, P, A, True)
            row = {"seed": int(r.seed), "group": name, "place": P, "n_core": int(len(core)), "nA": int(len(A)), "nB": int(len(B)),
                   "n_own_syn": int(len(own)), "target_hz": target, "v_steady": v_steady, "conds": {}}
            for cname, off, wset in [c_ for c_ in CONDS if conds is None or c_[0] in conds]:
                kw = dict(ca3i_off=off, w_idx=own if wset else None, w_new=w1 if wset else None, hn1=hn1)
                sil = probe(r, silent=A, **kw)
                up = probe(r, bursts=sch, **kw)
                st = probe(r, drive=A, v_drive=v_steady, **kw)
                row["conds"][cname] = {"B_silent": float(sil[B].mean()), "A_silent_spikes": float(sil[A].sum()),
                                       "B_upper": float(up[B].mean()), "A_spikes_per_burst_upper": float(up[A].sum() / max(len(sch), 1)),
                                       "B_steady": float(st[B].mean()), "A_steady_hz": float(st[A].mean() / 0.3),
                                       "ca3i_hz_silent": float(sil[i0:i1].mean() / 0.3), "ca3i_hz_upper": float(up[i0:i1].mean() / 0.3),
                                       "ca3i_hz_steady": float(st[i0:i1].mean() / 0.3)}
            out["rows"].append(row)
        return res
    r._guard_cues = guard
    return out
