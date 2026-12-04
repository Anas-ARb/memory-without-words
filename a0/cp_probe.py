"""CP pattern-completion probe (DEVIATIONS CP, owner 2026-11-03). Harness only: no model file changes, no weight changes,
every probe restores the circuit (as d45.mute_probe, plus the window counter eli_win and eli_groups), HN1 counting paused.

After each day's guard probes, for each aversive memory (bite or danger group g, place P met with g in the world's days
1 to 5) with a reference core of at least 4 cells:
- reference core = the D36a plateau cells the g66 gains give for (g, P) up to that day, recomputed from this run's
  scheduler log (draws u, onsets, modulation m are the same in every arm, set 2 being static); in the g66 arm it equals
  the actual core (checked); in the g1 arm it is the same cell set (the owner's "same-sized cell sets", matched cell for
  cell);
- halves: a fixed random half A (default_rng([seed, 40, g, P]) permutation, first floor(n/2)) and the other half B;
- probes (the guard cue: place drive on, event off, 500 ms, 300 ms read; same random state for every probe of the day):
  at P and at every non-memory place Q of g (places never met with g), with A left active (no manipulation) and with A
  silenced (CP amendment, before any S10c run: the first declared 12.4 Hz drive gave A 33 to 62 Hz at 800 cells and
  lowered B).
Recorded per row: day, g, P, core size, B's mean spikes per cell at P and at each Q with A free and A silenced, A's free
rate, A's spikes when silenced (must be 0).
"""
from __future__ import annotations

import numpy as np

from cpm import world as W

AVERSIVE = ("bite", "danger")


def probe(r, place, mute_cells=(), hn1=None):
    """The guard cue (500 ms, 300 ms read, no event) at a place with the given CA3 cells held far below threshold (as
    d45.mute_probe); everything restored after, including the circuit's window counter eli_win and eli_groups (which
    d45.mute_probe does not restore: each probe there advances eli_win and so shifts later event-input rasters)."""
    from cpm import run as Rn
    c = r.c
    cells = np.asarray(mute_cells, dtype=np.int64)
    save = (c.rng.bit_generator.state, r.rng.bit_generator.state, c.counts.copy(), r.sim_s, c.max1s.copy(), c.v_rest[cells].copy(),
            getattr(c, "eli_win", None), list(getattr(c, "eli_groups", []) or []))
    n_syn = len(c.w)
    gen = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in vars(c).items()
           if (isinstance(v, np.ndarray) and v.size != n_syn) or isinstance(v, (int, float, bool, str)) or v is None}
    snap = c.snapshot()
    if hn1 is not None:
        hn1["paused"] = True
    try:
        c.set_place(r.R[place].copy())
        c.set_events([])
        if len(cells):
            c.v_rest[cells] = -1000.0
            c.V[cells] = -1000.0
        c.run(Rn.CUE_MS - Rn.READ_MS, plastic=False)
        if len(cells):
            c.V[cells] = -1000.0
        cnt = c.run(Rn.READ_MS, plastic=False)
        cnt = (cnt[0] if isinstance(cnt, tuple) else cnt).copy()
    finally:
        c.set_events([])
        c.set_place(None)
        c.v_rest[cells] = save[5]
        for k, v in gen.items():                           # every per-cell array and scalar of the circuit as before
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
        if save[6] is not None:
            c.eli_win = save[6]
        if hasattr(c, "eli_groups"):
            c.eli_groups = save[7]
        if hn1 is not None:
            hn1["paused"] = False
    return cnt


def reference_cores(r, gains):
    """Replay the D36a scheduler log with the given per-group gains on eligibility (a0/cf.py form)."""
    from a0 import d36 as D36
    base = getattr(D36, "_eligibility_base", D36.eligibility)
    c, p = r.c, r.c.p
    q = float(p["btsp_q"])
    pools, cores = {}, {}
    if any("dg_cells" in grp for rec in r.sched_log for grp in rec["groups"]):   # Item 19b (a0/dgi.py): the DG chose the plateau cells; the cores are those
        for rec in r.sched_log:
            for grp in rec["groups"]:
                cells = grp["dg_ref_cells"] if "dg_ref_cells" in grp else grp.get("dg_cells")   # g1 controls: the reference arm's DG cores
                if cells:
                    cores.setdefault((grp["g"], rec["place"]), set()).update(int(x) for x in cells)
        return cores
    for rec in r.sched_log:
        best = set()
        P = rec["place"]
        for grp in rec["groups"]:
            g = grp["g"]
            ens = np.asarray(c.ev_ca3[g])
            key = (g, P)
            if key not in pools:
                pools[key] = {"elig": base(r.seed, g, P, len(ens), min(1.0, gains[g] * q)), "formed": np.zeros(len(ens), bool)}
            pl = pools[key]
            m = np.asarray(grp["m"], float)
            pw = 1.0 - np.exp(-r.h_s * m * rec["ms"] / 1000.0)
            hit = pl["elig"] & ~pl["formed"] & (np.asarray(grp["u"], float) < pw)
            best |= set(ens[hit].tolist())
            if hit.any():
                cores.setdefault(key, set()).update(ens[hit].tolist())
        for grp in rec["groups"]:
            ens = np.asarray(c.ev_ca3[grp["g"]])
            pools[(grp["g"], P)]["formed"] |= np.isin(ens, list(best))
    return cores


def attach(r, hn1, world, ref_arm="g66"):
    from a0 import cf as CF
    gains = CF.gains(ref_arm)
    gi = {n: i for i, n in enumerate(W.GROUPS)}
    av = [gi[n] for n in AVERSIVE]
    vis = [m for m in world["moments"] if m.dwell_min >= W.MIN_VISIT_MIN]
    mem_places = {g: sorted({m.place for m in vis if W.GROUPS[g] in m.events and m.day <= 5}) for g in av}
    n_places = len(world["places"])
    rows, checks = [], []
    gc = r._guard_cues
    c0 = r.c.sl["ca3"][0]

    def guard(day):
        res = gc(day)
        ref = reference_cores(r, gains)
        if r.c.p.get("cf_arm") == ref_arm:                  # the replay must give the actual cores in the reference arm
            actual = {}
            for rec in r.sched_log:
                for grp in rec["groups"]:
                    hit = np.asarray(grp["hit"], bool)
                    if hit.any():
                        actual.setdefault((grp["g"], rec["place"]), set()).update(np.asarray(r.c.ev_ca3[grp["g"]])[hit].tolist())
            checks.append({"day": day, "replay_equals_actual": ref == actual})
        free = {}
        for g in av:
            for P in mem_places[g]:
                core = sorted(ref.get((g, P), set()))
                if len(core) < 4:
                    continue
                perm = np.random.default_rng([r.seed, 40, g, P]).permutation(core)
                A, B = np.sort(perm[: len(core) // 2]), np.sort(perm[len(core) // 2:])
                Qs = [q for q in range(n_places) if q not in mem_places[g]]
                row = {"day": day, "g": g, "group": W.GROUPS[g], "place": P, "n_core": len(core), "A": (A - c0).tolist(), "B": (B - c0).tolist(),
                       "B_free": {}, "B_mutedA": {}, "A_free_hz": {}, "A_muted_spikes": {}}
                for place in [P] + Qs:
                    if place not in free:
                        free[place] = probe(r, place, (), hn1)
                    mu = probe(r, place, A, hn1)
                    row["B_free"][place] = float(free[place][B].mean())
                    row["B_mutedA"][place] = float(mu[B].mean())
                    row["A_free_hz"][place] = float(free[place][A].mean() / 0.3)
                    row["A_muted_spikes"][place] = float(mu[A].sum())
                rows.append(row)
        return res
    r._guard_cues = guard
    return {"rows": rows, "checks": checks, "mem_places": {W.GROUPS[g]: v for g, v in mem_places.items()}, "ref_arm": ref_arm}
