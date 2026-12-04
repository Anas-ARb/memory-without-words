"""BS0 stage 0 (DEVIATIONS BS0, owner 2026-11-04): theta-locked burst cueing of half the core. Harness only: no model file
changes, no weight changes; every probe restores the circuit (all per-cell arrays and scalars, the snapshot, the random
states, counts, sim time, max 1-s rates, eli_groups; HN1 counting paused).

On the last lived day, after the guard probes, for each test memory (bite at 4, danger at 1) with its g66 reference core
and the CP halves A, B: place drive off (EC at the 0.5 Hz background), event off, 500 ms cue, 300 ms read; 8 Hz cycles at
read times 0, 125, 250 ms. Bursty: each A cell bursts in a cycle with p 0.1 (rng [seed, 43, g, P, cycle]); upper bound:
every A cell in every cycle; onset uniform in the cycle's first 10 ms (rng [seed, 44, g, P, cycle]), on the 0.25 ms grid.
A burst = A's resting level at +26.9 mV for 28 ms (about 6 spikes at about 4.9 ms ISI in the model LIF). Silent: A held
far below threshold for the whole probe. Recorded: B mean spikes per cell in the read (bursty, upper, silent), A spikes per
burst achieved, CA3i rate in the read.
"""
from __future__ import annotations

import numpy as np

from cpm import world as W

TEST = {"bite": 4, "danger": 1}
V_BURST, BURST_MS, CYCLES, P_BURST, WIN_MS = 26.9, 28.0, (0.0, 125.0, 250.0), 0.1, 10.0


def schedule(r, g, P, A, upper):
    out = []
    for ci, c0 in enumerate(CYCLES):
        on = np.random.default_rng([int(r.seed), 44, int(g), int(P), ci]).uniform(0.0, WIN_MS, len(A))
        on = np.round(on / 0.25) * 0.25
        pick = np.ones(len(A), bool) if upper else (np.random.default_rng([int(r.seed), 43, int(g), int(P), ci]).random(len(A)) < P_BURST)
        out += [(int(A[i]), c0 + float(on[i])) for i in np.nonzero(pick)[0]]
    return out


def probe(r, silent=(), bursts=(), hn1=None):
    from cpm import run as Rn
    c = r.c
    silent = np.asarray(silent, np.int64)
    bcells = np.asarray(sorted({b[0] for b in bursts}), np.int64)
    both = np.concatenate([silent, bcells])
    save = (c.rng.bit_generator.state, r.rng.bit_generator.state, c.counts.copy(), r.sim_s, c.max1s.copy(), c.v_rest[both].copy(),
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
        ev = {}
        for cell, on in bursts:
            ev.setdefault(on, []).append((cell, True))
            ev.setdefault(min(on + BURST_MS, read), []).append((cell, False))
        times = sorted(set([0.0, read] + list(ev)))
        cnt = np.zeros(c.N, np.int64)
        for t0, t1 in zip(times[:-1], times[1:]):
            for cell, start in ev.get(t0, []):
                c.v_rest[cell] = V_BURST if start else base_v[cell]
            if len(silent):
                c.V[silent] = -1000.0
            if t1 - t0 > 1e-9:
                out = c.run(t1 - t0, plastic=False)
                cnt += np.asarray(out[0] if isinstance(out, tuple) else out)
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
    from a0 import cf as CF, cp_probe as CP
    gains = CF.gains("g66")
    gi = {n: i for i, n in enumerate(W.GROUPS)}
    out = {"day": day, "rows": []}
    gc = r._guard_cues
    c = r.c
    i0, i1 = c.sl["ca3i"]

    def guard(d):
        res = gc(d)
        if d != day:
            return res
        ref = CP.reference_cores(r, gains)
        for name, P in TEST.items():
            g = gi[name]
            core = sorted(ref.get((g, P), set()))
            if len(core) < 4:
                continue
            perm = np.random.default_rng([r.seed, 40, g, P]).permutation(core)
            A, B = np.sort(perm[: len(core) // 2]), np.sort(perm[len(core) // 2:])
            sil = probe(r, silent=A, hn1=hn1)
            row = {"seed": int(r.seed), "group": name, "place": P, "n_core": len(core), "nA": len(A), "nB": len(B),
                   "B_silent": float(sil[B].mean()), "A_silent_spikes": float(sil[A].sum()), "ca3i_hz_silent": float(sil[i0:i1].mean() / 0.3)}
            for arm, upper in (("bursty", False), ("upper", True)):
                sch = schedule(r, g, P, A, upper)
                cnt = probe(r, bursts=sch, hn1=hn1)
                row.update({f"B_{arm}": float(cnt[B].mean()), f"n_bursts_{arm}": len(sch),
                            f"A_spikes_per_burst_{arm}": float(cnt[A].sum() / max(len(sch), 1)),
                            f"ca3i_hz_{arm}": float(cnt[i0:i1].mean() / 0.3)})
            out["rows"].append(row)
        return res
    r._guard_cues = guard
    return out
