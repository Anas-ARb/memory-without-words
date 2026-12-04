"""CP2 (DEVIATIONS CP2, owner 2026-11-04): discriminating CA3 completion test, and the set-3 normalisation switch. Harness
only (no model file changes).

s3_norm_off(r): the circuit's per-cell sum normalisation (cpm/circuit.py homeostasis -> _scale) runs as before for sets
1 and 2 and skips set 3 (instance-level replacement; the forgetting decay and every other rule unchanged). Calls counted.

attach(r, hn1, world, day): after that day's guard probes, for each test memory (bite at place 4, danger at place 1, the
repeat-world memories) with its g66 reference core (a0/cp_probe.reference_cores) and fixed halves A, B (as CP):
- context: place drive off (EC at its 0.5 Hz background, cpm/circuit.py set_place(None)), event off, 500 ms cue,
  300 ms read, the same random state for every probe;
- A silent: A held far below threshold for the whole probe;
- A driven: A at rest for the first 200 ms, then during the 300 ms read A's resting level set so A fires at the target
  rate, found by bisection (at most 10 probes; accepted within 15%, else the closest; achieved rate reported);
- target rate per memory = A's free rate at its place in CP g66 (results/cp_cloud/full/cp, same world, seed and cells),
  identical in every arm so the arms are paired;
- recorded: B's mean spikes per cell in the read (driven, silent), A's achieved rate, CA3i mean rate in the read (driven,
  silent), A's own free rate at its place in this run, the own-core W distribution (Q6b W = 0.25 w / w_start over set-3
  synapses from the core onto core cells) and each core cell's total incoming set-3 weight over its start total.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from cpm import world as W

ROOT = Path(__file__).resolve().parents[1]
TEST = {"bite": 4, "danger": 1}
TOL, MAX_IT = 0.15, 10


def s3_norm_off(r):
    from cpm.circuit import _scale
    c = r.c
    pl = c.plastic.copy()
    pl[pl == 3] = 0
    st = {"calls": 0}

    def homeostasis():
        st["calls"] += 1
        _scale(c.w, c.post, pl, c.target, c._plastic_sums(), c.p["scale_rate"], c.wcap)
    c.homeostasis = homeostasis
    r.s3_norm_off = st
    return st


def targets():
    """CP g66 A free rates at the place (day 5), copied to the tracked a0/cp2_targets.json (results/ is not shipped)."""
    doc = json.loads((ROOT / "a0" / "cp2_targets.json").read_text(encoding="utf-8"))
    return {(int(k.split("_")[0]), k.split("_")[1]): float(v) for k, v in doc["targets_hz"].items()}


def _probe(r, place, silent=(), drive=(), v_drive=None, hn1=None):
    from cpm import run as Rn
    from a0 import cp_probe as CP
    c = r.c
    silent = np.asarray(silent, np.int64)
    drive = np.asarray(drive, np.int64)
    both = np.concatenate([silent, drive])
    save = (c.rng.bit_generator.state, r.rng.bit_generator.state, c.counts.copy(), r.sim_s, c.max1s.copy(), c.v_rest[both].copy())
    n_syn = len(c.w)
    gen = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in vars(c).items()
           if (isinstance(v, np.ndarray) and v.size != n_syn) or isinstance(v, (int, float, bool, str)) or v is None}
    snap = c.snapshot()
    if hn1 is not None:
        hn1["paused"] = True
    try:
        c.set_place(None if place is None else r.R[place].copy())
        c.set_events([])
        if len(silent):
            c.v_rest[silent] = -1000.0
            c.V[silent] = -1000.0
        c.run(Rn.CUE_MS - Rn.READ_MS, plastic=False)
        if len(silent):
            c.V[silent] = -1000.0
        if len(drive):
            c.v_rest[drive] = v_drive
        cnt = c.run(Rn.READ_MS, plastic=False)
        cnt = (cnt[0] if isinstance(cnt, tuple) else cnt).copy()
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
        if hn1 is not None:
            hn1["paused"] = False
    _ = CP
    return cnt


def attach(r, hn1, world, day=5):
    from a0 import cf as CF, cp_probe as CP
    gains = CF.gains("g66")
    gi = {n: i for i, n in enumerate(W.GROUPS)}
    tg = targets()
    out = {"day": day, "rows": [], "targets_from": "a0/cp2_targets.json (CP g66 A_free_hz_P)"}
    gc = r._guard_cues
    c = r.c
    c0 = c.sl["ca3"][0]
    i0, i1 = c.sl["ca3i"]

    def guard(d):
        res = gc(d)
        if d != day:
            return res
        ref = CP.reference_cores(r, gains)
        s3 = np.nonzero(c.plastic == 3)[0]
        q6 = getattr(r, "q6b", None)
        for name, P in TEST.items():
            g = gi[name]
            core = sorted(ref.get((g, P), set()))
            if len(core) < 4:
                continue
            perm = np.random.default_rng([r.seed, 40, g, P]).permutation(core)
            A, B = np.sort(perm[: len(core) // 2]), np.sort(perm[len(core) // 2:])
            target = tg.get((int(r.seed), name))
            tsrc = "CP g66" if target is not None else "default 6 Hz (no CP value: 800-cell check only)"
            target = 6.0 if target is None else target
            free = _probe(r, P, hn1=hn1)
            sil = _probe(r, None, silent=A, hn1=hn1)
            lo, hi, best = float(c.p["v_th"]) - 15.0, float(c.p["v_th"]) + 40.0, None
            for _ in range(MAX_IT):
                v = 0.5 * (lo + hi)
                cnt = _probe(r, None, drive=A, v_drive=v, hn1=hn1)
                rate = float(cnt[A].mean() / 0.3)
                if best is None or abs(rate - target) < abs(best[1] - target):
                    best = (v, rate, cnt)
                if abs(rate - target) <= TOL * target:
                    break
                if rate < target:
                    lo = v
                else:
                    hi = v
            v, rate, drv = best
            cs = np.asarray(core)
            m_own = np.isin(c.post[s3], cs) & np.isin(c.pre[s3], cs)
            own_W = (0.25 * c.w[s3][m_own] / q6["w_start"][m_own]).tolist() if q6 is not None else None
            tot = np.bincount(c.post[s3], weights=c.w[s3], minlength=c.N)[cs]
            tot0 = np.bincount(c.post[s3], weights=q6["w_start"], minlength=c.N)[cs] if q6 is not None else None
            out["rows"].append({"seed": int(r.seed), "group": name, "place": P, "n_core": len(core), "nA": len(A), "nB": len(B),
                                "target_hz": target, "target_source": tsrc, "A_drive_v": v, "A_driven_hz": rate, "A_free_hz_at_P_this_run": float(free[A].mean() / 0.3),
                                "B_driven": float(drv[B].mean()), "B_silent": float(sil[B].mean()), "A_silent_spikes": float(sil[A].sum()),
                                "ca3i_hz_driven": float(drv[i0:i1].mean() / 0.3), "ca3i_hz_silent": float(sil[i0:i1].mean() / 0.3),
                                "own_W_p5_p50_p95_max": (np.percentile(own_W, [5, 50, 95, 100]).tolist() if own_W else None), "n_own_syn": int(m_own.sum()),
                                "total_set3_over_start_p5_p50_p95": (np.percentile(tot / tot0, [5, 50, 95]).tolist() if tot0 is not None else None)})
        return res
    r._guard_cues = guard
    _ = c0
    return out
