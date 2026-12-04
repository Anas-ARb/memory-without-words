"""D36 R5 options F and G (owner 2026-11-01, report-only, PC), seeds 101 and 102.
Arms: "T1" (plastic S1 as declared, then day 2 plasticity off); "F" (the same with set-1 pair STDP off during S1: set 1's
pair-STDP step wstep set to 0 for S1 and restored after; BTSP, the D21 gate, sum conservation and every other set as
declared); "noplast" (day 1 plasticity off, then day 2, diagnostic (2)).
G, per day-2 own-event window: the ensemble and the non-ensemble CA3 rate in the window, the set-1 drive at the window's
place onto ensemble and onto non-ensemble cells (mV), and the 5th/50th/95th percentiles of non-ensemble cells' set-1
w/w0 from EC(P) (the EC cells active at the place). After S1, per arm: w/w0 percentiles of every plastic set (1 to 4).
Predictions recorded before the run: F recovers the day-2 window median to 6 to 8 Hz and CA3i to about 10 to 11 Hz
(builder P 0.6; owner P 0.6); G: non-ensemble in-event rate higher after the plastic S1 (builder P 0.7; owner P 0.75).
Output results/d36/checks/r5fg.json.

    python -m a0.d36_r5fg
"""
from __future__ import annotations

import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d36 as D36, pkg as K, runner as A  # noqa: E402
from cpm import encoder as E, world as W  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402

JOBS = [(arm, s) for arm in ("T1", "F", "noplast") for s in (101, 102)]


def pct(a):
    return [float(x) for x in np.percentile(a, [5, 50, 95])] if len(a) else None


def set_dists(c, w_ref):
    out = {}
    for s in (1, 2, 3):
        m = (c.plastic == s) & D36.live_mask(c) & (w_ref > 0)
        out[str(s)] = pct(c.w[m] / w_ref[m])
    i4 = np.nonzero(c.inh4)[0]
    out["4"] = pct(c.w[i4] / w_ref[i4])
    return out


def job(args):
    arm, seed = args
    D36.RT.RouteCircuit = D36Circuit
    ns, _ = K.nursery_seed()
    r = D36.D36Runner(W.build(1), D36.d36_params(), seed)
    r.enter_nursery(ns)
    c = r.c
    c0, c1 = c.sl["ca3"]
    ens = [np.asarray(e) for e in c.ev_ca3]
    ens_all = np.unique(np.concatenate(ens))
    non = np.setdiff1d(np.arange(c0, c1), ens_all)
    e0 = c.sl["ec"][0]
    s1 = np.nonzero(c.plastic == 1)[0]
    a0_, a1_ = c.sl["ca3i"]
    w_start = c.w.copy()
    if arm == "noplast":
        r.plastic = False
    saved = None
    if arm == "F":
        saved = c.wstep[s1].copy()
        c.wstep[s1] = 0.0
    r._live_day(1, r.day_moments)
    if saved is not None:
        c.wstep[s1] = saved
    out = {"arm": arm, "seed": seed, "after_S1_w_over_w_start_p5_p50_p95": set_dists(c, w_start),
           "n_plateaus_S1": int(sum(len(x["scheduled"]) for x in r.sched_log))}
    r.plastic = False
    r._sleep = lambda day: None
    recs = []
    base = r._run

    def spy(ms, **kw):
        res = base(ms, **kw)
        if c.eli_groups and not r.in_sleep and r._cur_place is not None:
            n = res[0] if isinstance(res, tuple) else res
            on = np.unique(np.concatenate([ens[g] for g in set(c.eli_groups)]))
            t = ms / 1000.0
            rate = r.R[r._cur_place]
            ecP = e0 + np.nonzero(rate > E.REST_HZ)[0]

            def drive(cells):
                k = s1[np.isin(c.post[s1], cells)]
                return float((np.bincount(c.post[k], weights=c.w[k] * rate[c.pre[k] - e0], minlength=c.N)[cells]
                              * c.p["tau_e"] / 1000.0).mean())
            kp = s1[np.isin(c.post[s1], non) & np.isin(c.pre[s1], ecP)]
            recs.append({"place": int(r._cur_place), "groups": sorted(set(int(g) for g in c.eli_groups)), "ms": ms,
                         "ens_in_event_hz": float((n[on] / t).mean()), "non_ens_hz": float((n[non] / t).mean()),
                         "ca3i_hz": float(n[a0_:a1_].mean() / t), "set1_drive_ens_mv": drive(on),
                         "set1_drive_non_ens_mv": drive(non),
                         "non_ens_set1_from_ECP_w_over_w0_p5_p50_p95": pct(c.w[kp] / c.w0[kp])})
        return res
    r._run = spy
    r._live_day(2, r.day_moments)
    out["day2_windows"] = recs
    out["day2_window_median_ens_hz"] = float(np.median([x["ens_in_event_hz"] for x in recs])) if recs else None
    out["day2_mean_ca3i_hz"] = float(np.mean([x["ca3i_hz"] for x in recs])) if recs else None
    out["day2_mean_non_ens_hz"] = float(np.mean([x["non_ens_hz"] for x in recs])) if recs else None
    return out


def main(argv=None):
    from a0 import d13 as D13
    if D13.busy():
        raise SystemExit(f"{D13.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    if not D36.check_gen()["pass"]:
        raise SystemExit("check-gen failed: refusing")
    t0 = time.perf_counter()
    with Pool(2) as pool:
        res = pool.map(job, JOBS)
    D36.write_check("r5fg", {"rows": res, "wall_s": time.perf_counter() - t0, "pass": True,
                             "predictions": {"F": "day-2 window median 6 to 8 Hz, CA3i about 10 to 11 Hz (builder 0.6, owner 0.6)",
                                             "G": "non-ensemble in-event rate higher after plastic S1 (builder 0.7, owner 0.75)"}})
    return 0


if __name__ == "__main__":
    sys.exit(main())
