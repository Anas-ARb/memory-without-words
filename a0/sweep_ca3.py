"""CA3 sparse/strong sweep (owner 2026-11-03, report only, PC, 0 EUR): two levers on the A36 base, S10c, seed 115.
Protocol as D39's T1-S (a0/d39.py run_job): nursery, S1 plastic (day 1), then day 2 with plasticity off and sleep
skipped, measured. Levers (harness and parameters; P1's connection is gated in cpm/circuit_route.py):
- P1: DG -> CA3i feedforward drive, p_dg_ca3i and w_dg_ca3i (own generator; off when p is 0);
- H: per-cell excitability spread, CA3 resting levels + N(0, sd_ca3) mV (through v_rest0, so theta stays the base),
  CA3i resting levels + N(0, sd_ca3i) mV; draws default_rng([seed, 39, 1]) and ([seed, 39, 2]);
- off: a common CA3 resting-level offset (mV) to hold the CA3 layer mean near 0.5 Hz.
Measured on day 2: visit templates (rate per CA3 cell and place) -> share at or above 3 and 7 Hz, layer mean; guard
probes (300 ms reads) -> share active and spikes per active cell; per-cell day-2 rate log10 SD for CA3 and CA3i; T1 (D39
rule: median in-event rate of ensemble cells with peak above 2 Hz); H1 to H6 on day 2 (a0/s10c.py filters, with day 2's
G1); the CA1r-drive table from the measured map (a0/ca3_drive_from_maps.py, set-5 scale 12.4 Hz as declared).

    python -I a0/sweep_ca3.py --tag control
    python -I a0/sweep_ca3.py --tag p1b --p1 0.1,16 --off 0.0
    python -I a0/sweep_ca3.py --tag h1 --h 1.0,1.5 --off -0.23
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
OUT = ROOT / "results" / "sweep_ca3"


def run(tag, p1=None, h=None, off=0.0, seed=115, scale=1.0, rec=None, cf=None):
    from a0 import world_ship
    world_ship.install()
    from a0 import d36 as D36, d39 as D39, d47 as P, pkg as K, guards as G, s10c as S, runner as A
    from a0 import ca3_drive_from_maps as M
    from cpm import world as W
    from cpm.circuit_d36 import D36Circuit
    A.below_normal()
    t0 = time.perf_counter()
    D36.RT.RouteCircuit = D36Circuit
    p, _ = D36.R.load_cand()
    p = dict(p, d37_set1_pstdp_off=True, q10_set4_static=True, **P.Q56, **P.d36a_fields())
    if cf:                                                 # CF diagnostic arm (DEVIATIONS CF): e 7%, Q6c, Q6b, gains
        from a0 import cf as CF
        p = CF.params(p, cf)
        CF.install(cf)
    if rec:                                                # set-3 connectivity lever (owner 2026-11-03), params only
        p.update(p_ca3_ca3=float(rec[0]), w_ca3_ca3=float(p["w_ca3_ca3"]) * float(rec[1]))
    if p1:
        p.update(p_dg_ca3i=float(p1[0]), w_dg_ca3i=float(p1[1]))
    if scale != 1.0:
        p = A.apply_time_scale(scale, p)
    from cpm import circuit_s10c as Cs
    Cls = next(v for v in vars(Cs).values() if isinstance(v, type) and "_connect" in vars(v))
    orig_conn = Cls._connect

    def conn(self, pre, post, prob, w, plastic=0, kind=0):   # P1, harness only: add DG -> CA3i with CA3 -> CA3i
        out = orig_conn(self, pre, post, prob, w, plastic, kind)
        if p1 and pre == "ca3" and post == "ca3i":
            a0_, a1_ = self.sl["dg"]
            b0_, b1_ = self.sl["ca3i"]
            i_, j_ = np.nonzero(np.random.default_rng([seed, 39, 5]).random((a1_ - a0_, b1_ - b0_)) < float(p1[0]))
            add = (i_ + a0_, j_ + b0_, np.full(len(i_), float(p1[1])), np.zeros(len(i_), np.int8), np.zeros(len(i_), np.int8))
            out = tuple(np.concatenate([x, y.astype(x.dtype)]) for x, y in zip(out, add))
        return out
    Cls._connect = conn
    try:
        r = D36.D36Runner(W.build(1), p, seed)
    finally:
        Cls._connect = orig_conn
    if p.get("q6b"):
        from a0 import q6b as QB
        QB.attach(r)
    c = r.c
    n_dg_ca3i = int(np.sum((c.pre >= c.sl["dg"][0]) & (c.pre < c.sl["dg"][1]) & (c.post >= c.sl["ca3i"][0]) & (c.post < c.sl["ca3i"][1])))
    s3, si = slice(*c.sl["ca3"]), slice(*c.sl["ca3i"])
    sd3, sdi = (h or (0.0, 0.0))
    d3 = np.random.default_rng([seed, 39, 1]).normal(0.0, sd3, s3.stop - s3.start) + off
    di = np.random.default_rng([seed, 39, 2]).normal(0.0, sdi, si.stop - si.start)
    c.v_rest0[s3] = c.v_rest0[s3] + d3
    c.v_rest[s3] = c.v_rest[s3] + d3
    c.v_rest[si] = c.v_rest[si] + di
    ns, _ = K.nursery_seed()
    r.enter_nursery(ns)
    r._live_day(1, r.day_moments)
    t1 = time.perf_counter() - t0
    r.plastic = False
    r._sleep = lambda day: None
    ens = [np.asarray(e) for e in c.ev_ca3]
    member = [np.zeros(c.N, bool) for _ in ens]
    for g, e in enumerate(ens):
        member[g][e] = True
    cnt, tim, ev = np.zeros(c.N), np.zeros(c.N), {}
    base = r._run

    def spy(ms, **kw):
        res = base(ms, **kw)
        if c.eli_groups and not r.in_sleep:
            n = res[0] if isinstance(res, tuple) else res
            gs = sorted(set(int(g) for g in c.eli_groups))
            on = np.unique(np.concatenate([ens[g] for g in gs]))
            cnt[on] += n[on]
            tim[on] += ms / 1000.0
            for cell in on.tolist():
                key = (cell, r._cur_place, tuple(g for g in gs if member[g][cell]))
                a = ev.setdefault(key, [0.0, 0.0])
                a[0] += float(n[cell])
                a[1] += ms / 1000.0
        return res
    r._run = spy
    c_start, s_start = c.counts.copy(), r.sim_s
    r._live_day(2, r.day_moments)
    r._run = base
    day_cnt, day_s = c.counts - c_start, r.sim_s - s_start
    gp, gn = r._guard_cues(2)
    row = r.out["rates"][-1]
    g1 = G.g1_day(row, gp, gn, c)
    g1["day"] = 2
    # T1 (D39 rule)
    cells = np.nonzero(tim > 0)[0]
    rates_ev = cnt[cells] / tim[cells]
    peak = {}
    for (cell, _, _), (sp, s) in ev.items():
        peak[cell] = max(peak.get(cell, 0.0), sp / s)
    pk = np.array([peak[int(x)] for x in cells]) if len(cells) else np.zeros(0)
    keep = pk > D39.PEAK_HZ
    t1_med = float(np.median(rates_ev[keep])) if keep.any() else None
    # tail from the day-2 visit templates
    T = r.out["templates_ca3"]
    Rm = np.array([np.asarray(v["v"], float) / 5.8 for _, v in sorted(T.items(), key=lambda kv: int(kv[0])) if v["day"] == 2]).T
    W_ = M.load_W()
    drive = M.evaluate(Rm, W_) if Rm.size else None
    own15 = oth15 = None
    if Rm.size:
        own, oth = [], []
        for Pp in range(Rm.shape[1]):
            w = W_(Rm[:, Pp])
            own.append(M.K * np.mean(Rm[:, Pp] * w))
            oth += [M.K * np.mean(Rm[:, q] * w) for q in range(Rm.shape[1]) if q != Pp]
        own15, oth15 = float(np.mean(np.array(own) >= 15)), float(np.mean(np.array(oth) >= 15))
    act = np.array([np.asarray(q["ca3"]) >= 1 for q in gp])
    spk = np.array([np.asarray(q["ca3"]) for q in gp])
    r3 = day_cnt[s3] / day_s
    ri = day_cnt[si] / day_s
    l10 = lambda x: float(np.log10(x[x > 0]).std()) if np.any(x > 0) else None  # noqa: E731
    early = dict(r.out, rates=[row], probes=[q for q in r.out["probes"] if q.get("day") == 2], a0=dict(r.out["a0"], g1=[g1]))
    try:
        filt = S.filters(early, c, s3.stop - s3.start)
    except Exception as e:                                # reported, not hidden
        filt = {"error": repr(e)}
    res = {"tag": tag, "p1": p1, "h": h, "rec": rec, "cf": cf, "ev_ens": len(c.ev_ca3[0]), "n_set3": int(np.sum(c.plastic == 3)), "off_mv": off, "seed": seed, "scale": scale, "n_dg_ca3i_synapses": n_dg_ca3i,
           "layer_mean_ca3_hz_templates": float(Rm.mean()) if Rm.size else None, "row_ca3_hz": row["ca3"], "row_ca3i_hz": row["ca3i"],
           "share_ge3hz_at_place": float(np.mean(Rm >= 3)) if Rm.size else None, "share_ge7hz_at_place": float(np.mean(Rm >= 7)) if Rm.size else None,
           "share_active_300ms": float(act.mean()), "spikes_per_active_cell": float(spk[act].mean()) if act.any() else None,
           "ca3_day2_log10_sd": l10(r3), "ca3i_day2_log10_sd": l10(ri), "T1_rule_median_hz": t1_med, "T1_in_band_5_7": bool(t1_med is not None and 5 <= t1_med <= 7),
           "T1_counted": int(keep.sum()), "filters_day2": filt, "rates_ok_day2": D36.D13.rates_ok(row) if hasattr(D36, "D13") else None,
           "drive_table": drive, "own_places_ge15mV": own15, "other_places_ge15mV": oth15,
           "wall_s": time.perf_counter() - t0, "wall_day1_s": t1}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{tag}.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k not in ("filters_day2", "drive_table")}, default=str), flush=True)
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--p1", default=None)
    ap.add_argument("--h", default=None)
    ap.add_argument("--off", type=float, default=0.0)
    ap.add_argument("--rec", default=None, help="p_ca3_ca3,weight factor")
    ap.add_argument("--cf", choices=("g66", "g37", "g1"), default=None)
    ap.add_argument("--seed", type=int, default=115)
    ap.add_argument("--scale", type=float, default=1.0)
    a = ap.parse_args(argv)
    p1 = [float(x) for x in a.p1.split(",")] if a.p1 else None
    h = [float(x) for x in a.h.split(",")] if a.h else None
    rec = [float(x) for x in a.rec.split(",")] if a.rec else None
    run(a.tag, p1, h, a.off, a.seed, a.scale, rec, a.cf)
    return 0


if __name__ == "__main__":
    sys.exit(main())
