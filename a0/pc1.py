"""PC1 partial-cue completion test (DEVIATIONS PC1, owner 2026-11-04). Harness only: no model file changes, no weight
changes; every probe restores the circuit (all per-cell arrays and scalars, the snapshot, the random states, counts, sim
time, max 1-s rates; HN1 counting paused).

On the last lived day, after the guard probes:
- for every place Q and f in (0, 0.5, 0.75): a probe with Q's EC place rates, the fraction f of Q's tuned EC inputs (above
  the 0.5 Hz background) set to background (removed set rng [seed, 41, Q, 100 f]); event off; 500 ms cue, 300 ms read;
- a selection probe at each test place P (full cue, circuit random state from rng [seed, 42, P]) for P's active non-core
  cells (at least 1 spike in the read, not in the memory's core);
- theta (EC rates x (1 + 0.8 cos(2 pi 8 Hz t)) in 12.5 ms steps; mean over the 500 ms probe unchanged): the CP2-type
  probe (place off, half A driven at its CP2 target rate or silent; B measured) and the core under the full cue at P.
Per test memory (bite at 4, danger at 1; g66 reference core), recorded per f: the core's mean spikes per cell in the read at
P and at every non-memory place; P's active non-core cells at P; CA1r(G) rate at P and at every other place.
"""
from __future__ import annotations

import numpy as np

from cpm import world as W

TEST = {"bite": 4, "danger": 1}
FRACS = (0.0, 0.5, 0.75)
STEP_MS, THETA_HZ, DEPTH = 12.5, 8.0, 0.8


def partial_rates(r, Q, f):
    base = np.asarray(r.R[Q], float).copy()
    tuned = np.nonzero(base > 0.5 + 1e-9)[0]
    k = int(round(f * len(tuned)))
    if k:
        drop = np.random.default_rng([int(r.seed), 41, int(Q), int(round(100 * f))]).choice(tuned, k, replace=False)
        base[drop] = 0.5
    return base, len(tuned), k


def probe(r, ec_rates=None, silent=(), drive=(), v_drive=None, theta=False, rng_seed=None, hn1=None):
    from cpm import run as Rn
    c = r.c
    silent = np.asarray(silent, np.int64)
    drive = np.asarray(drive, np.int64)
    both = np.concatenate([silent, drive])
    save = (c.rng.bit_generator.state, r.rng.bit_generator.state, c.counts.copy(), r.sim_s, c.max1s.copy(), c.v_rest[both].copy(),
            list(getattr(c, "eli_groups", []) or []))
    n_syn = len(c.w)
    gen = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in vars(c).items()
           if (isinstance(v, np.ndarray) and v.size != n_syn) or isinstance(v, (int, float, bool, str)) or v is None}
    snap = c.snapshot()
    if hn1 is not None:
        hn1["paused"] = True
    e0, e1 = c.sl["ec"]
    try:
        if rng_seed is not None:
            c.rng.bit_generator.state = np.random.default_rng(rng_seed).bit_generator.state
        c.set_place(None if ec_rates is None else np.asarray(ec_rates, float).copy())
        c.set_events([])
        base = c.rates_in[e0:e1].copy()
        if len(silent):
            c.v_rest[silent] = -1000.0
            c.V[silent] = -1000.0
        pre, read = Rn.CUE_MS - Rn.READ_MS, Rn.READ_MS
        cnt = np.zeros(c.N, np.int64)
        if not theta:
            c.run(pre, plastic=False)
            if len(silent):
                c.V[silent] = -1000.0
            if len(drive):
                c.v_rest[drive] = v_drive
            out = c.run(read, plastic=False)
            cnt += np.asarray(out[0] if isinstance(out, tuple) else out)
        else:
            t = 0.0
            n_steps = int(round((pre + read) / STEP_MS))
            for i in range(n_steps):
                mid = t + STEP_MS / 2.0
                c.rates_in[e0:e1] = base * (1.0 + DEPTH * np.cos(2.0 * np.pi * THETA_HZ * mid / 1000.0))
                in_read = t >= pre - 1e-9
                if in_read and len(drive):
                    c.v_rest[drive] = v_drive
                if len(silent):
                    c.V[silent] = -1000.0
                out = c.run(STEP_MS, plastic=False)
                if in_read:
                    cnt += np.asarray(out[0] if isinstance(out, tuple) else out)
                t += STEP_MS
    finally:
        c.set_events([])
        c.set_place(None)
        c.v_rest[both] = save[5]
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


def attach(r, hn1, world, day=5):
    from a0 import cf as CF, cp_probe as CP, cp2 as C2
    gains = CF.gains(CF.ref_arm(r))                    # g66 except for an arm in CF.SELF_REF
    gi = {n: i for i, n in enumerate(W.GROUPS)}
    G9 = len(W.GROUPS)
    tg = C2.targets()
    n_places = len(world["places"])
    vis = [m for m in world["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    mem_places = {n: sorted({m.place for m in vis if n in m.events}) for n in TEST}
    out = {"day": day, "rows": [], "cue_info": {}, "theta": []}
    gc = r._guard_cues
    c = r.c
    r0, r1 = c.sl["ca1r"]

    def ca1r_g(cnt, g):
        a = cnt[r0:r1].astype(float)
        n = len(a) // G9
        return float(a[g * n:(g + 1) * n].mean() / 0.3)

    def guard(d):
        res = gc(d)
        if d != day:
            return res
        ref = CP.reference_cores(r, gains)
        probes = {}
        for Q in range(n_places):
            for f in FRACS:
                rates, n_tuned, k = partial_rates(r, Q, f)
                probes[(Q, f)] = probe(r, rates, hn1=hn1)
                out["cue_info"][f"{Q}_{f}"] = {"n_tuned": n_tuned, "n_removed": k}
        probes_on = {}
        if c.p.get("rmode"):                             # Item 64 G2 (b): recall state forced ON (set-3 x G), no cue, f = 0, every place
            s3_ = r.q6b["s3"]
            w_rec = c.w[s3_].copy()
            for Q in range(n_places):
                rates, _, _ = partial_rates(r, Q, 0.0)
                c.w[s3_] = w_rec * float(c.p["rmode"])
                probes_on[Q] = probe(r, rates, hn1=hn1)
                c.w[s3_] = w_rec
        for name, P in TEST.items():
            g = gi[name]
            core = np.asarray(sorted(ref.get((g, P), set())), np.int64)
            if len(core) < 4:
                continue
            sel = probe(r, np.asarray(r.R[P], float), rng_seed=[int(r.seed), 42, int(P)], hn1=hn1)
            ca3 = np.arange(*c.sl["ca3"])
            noncore = np.setdiff1d(ca3[sel[ca3] >= 1], core)
            for f in FRACS:
                core_P = float(probes[(P, f)][core].mean())
                core_Q = {Q: float(probes[(Q, f)][core].mean()) for Q in range(n_places) if Q not in mem_places[name]}
                out["rows"].append({"seed": int(r.seed), "group": name, "place": P, "f": f, "n_core": int(len(core)), "n_noncore_active": int(len(noncore)),
                                    "core_P": core_P, "core_Q": core_Q,
                                    "noncore_P": float(probes[(P, f)][noncore].mean()) if len(noncore) else None,
                                    "ca1r_g": {Q: ca1r_g(probes[(Q, f)], g) for Q in range(n_places)}})
            if probes_on:                                # Item 64: core mean per place with the recall state ON (no cue, f = 0)
                out.setdefault("rmode", {})[name] = {"core_P_on": float(probes_on[P][core].mean()),
                                                     "core_Q_on": {Q: float(probes_on[Q][core].mean()) for Q in range(n_places) if Q not in mem_places[name]}}
            if c.p.get("cellrec"):                       # CELLREC (owner 2026-11-04): per-cell core counts at P
                out.setdefault("cells", {})[name] = {"core": core.tolist(), **{f"f{f}": probes[(P, f)][core].tolist() for f in FRACS}}
            if c.p.get("probecells"):                    # Item 61 (save only): per-cell core counts at every place in the f = 0 probe
                out.setdefault("probecells", {})[name] = {"core": core.tolist(), "mem_places": sorted(int(x) for x in mem_places[name]),
                                                          "f0": {str(Q): probes[(Q, 0.0)][core].astype(int).tolist() for Q in range(n_places)}}
            # theta: CP2-type B response (place off) and the core under the full cue at P
            perm = np.random.default_rng([r.seed, 40, g, P]).permutation(core)
            A, B = np.sort(perm[: len(core) // 2]), np.sort(perm[len(core) // 2:])
            target = tg.get((int(r.seed), name), 6.0)
            sil = probe(r, None, silent=A, theta=True, hn1=hn1)
            lo, hi, best = float(c.p["v_th"]) - 15.0, float(c.p["v_th"]) + 40.0, None
            for _ in range(10):
                v = 0.5 * (lo + hi)
                cnt = probe(r, None, drive=A, v_drive=v, theta=True, hn1=hn1)
                rate = float(cnt[A].mean() / 0.3)
                if best is None or abs(rate - target) < abs(best[1] - target):
                    best = (v, rate, cnt)
                if abs(rate - target) <= 0.15 * target:
                    break
                lo, hi = (v, hi) if rate < target else (lo, v)
            full_theta = probe(r, np.asarray(r.R[P], float), theta=True, hn1=hn1)
            out["theta"].append({"seed": int(r.seed), "group": name, "place": P, "target_hz": target, "A_driven_hz": best[1],
                                 "B_driven": float(best[2][B].mean()), "B_silent": float(sil[B].mean()), "A_silent_spikes": float(sil[A].sum()),
                                 "core_P_full_theta": float(full_theta[core].mean()), "core_P_full": float(probes[(P, 0.0)][core].mean())})
        return res
    r._guard_cues = guard
    return out
