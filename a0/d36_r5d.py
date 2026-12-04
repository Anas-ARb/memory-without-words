"""D36 R5 option D (owner 2026-11-01, report-only, PC): diagnostic (2) (day 2 after a plasticity-off day 1) on seeds 101
and 102, and T1 (plastic S1, then day 2 plasticity off) on seeds 101 to 104 with the set-1 per-synapse change after
S1. Per seed and day, every own-event window is recorded: place, groups, length, the window's in-event rate (mean over
the ensemble cells of the window's own groups of spikes / window time), mean in-event set-1 drive (mV) and the CA3i rate.
Owner's prediction (recorded before the run): day 2 without plasticity gives 2.5 to 3.5 Hz on 101 and 102 (schedule
effect), P about 0.7. Output results/d36/checks/r5d.json. No calibration change.

    python -m a0.d36_r5d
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
from cpm import world as W  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402

JOBS = [("2_day", 101), ("2_day", 102)] + [("3_plast", s) for s in (101, 102, 103, 104)]


def job(args):
    kind, seed = args
    D36.RT.RouteCircuit = D36Circuit
    ns, _ = K.nursery_seed()
    r = D36.D36Runner(W.build(1), D36.d36_params(), seed)
    r.enter_nursery(ns)
    c = r.c
    ens = [np.asarray(e) for e in c.ev_ca3]
    e0 = c.sl["ec"][0]
    s1 = np.nonzero(c.plastic == 1)[0]
    a0_, a1_ = c.sl["ca3i"]
    w_start = c.w.copy()
    days = {}
    cur = {"day": None}
    base = r._run

    def spy(ms, **kw):
        res = base(ms, **kw)
        if c.eli_groups and not r.in_sleep:
            n = res[0] if isinstance(res, tuple) else res
            on = np.unique(np.concatenate([ens[g] for g in set(c.eli_groups)]))
            rec = {"place": r._cur_place, "groups": sorted(set(int(g) for g in c.eli_groups)), "ms": ms,
                   "in_event_hz": float((n[on] / (ms / 1000.0)).mean()),
                   "ca3i_hz": float(n[a0_:a1_].mean() / (ms / 1000.0))}
            if r._cur_place is not None:
                rate = r.R[r._cur_place]
                k = s1[np.isin(c.post[s1], on)]
                d = np.bincount(c.post[k], weights=c.w[k] * rate[c.pre[k] - e0], minlength=c.N)[on] * c.p["tau_e"] / 1000.0
                rec["set1_drive_mv"] = float(d.mean())
            days.setdefault(cur["day"], []).append(rec)
        return res
    r._run = spy
    if kind == "2_day":
        r.plastic = False
    cur["day"] = 1
    r._live_day(1, r.day_moments)
    out = {"kind": kind, "seed": seed}
    if kind == "3_plast":
        ens_all = np.unique(np.concatenate(ens))
        w1, w0 = c.w[s1], w_start[s1]
        rel = w1 / w0
        to_ens = np.isin(c.post[s1], ens_all)
        out["set1_after_S1"] = {"frac_changed": float(np.mean(w1 != w0)),
                                "onto_ens_mean_w_over_w0": float(rel[to_ens].mean()),
                                "onto_other_mean_w_over_w0": float(rel[~to_ens].mean()),
                                "onto_ens_p5_p50_p95": np.percentile(rel[to_ens], [5, 50, 95]).tolist(),
                                "max_w_over_w0": float(rel.max()), "min_w_over_w0": float(rel.min()),
                                "n_plateaus_S1": int(sum(len(x["scheduled"]) for x in r.sched_log))}
    r.plastic = False
    r._sleep = lambda day: None
    cur["day"] = 2
    r._live_day(2, r.day_moments)
    out["days"] = {}
    for d, recs in days.items():
        wr = [x["in_event_hz"] for x in recs]
        out["days"][str(d)] = {"n_windows": len(recs), "windows": recs,
                               "window_rate_median": float(np.median(wr)) if wr else None,
                               "window_rate_mean": float(np.mean(wr)) if wr else None}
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
    D36.write_check("r5d", {"rows": res, "wall_s": time.perf_counter() - t0, "pass": True,
                            "owner_prediction": "day 2 without plasticity gives 2.5 to 3.5 Hz on 101 and 102, P about 0.7"})
    return 0


if __name__ == "__main__":
    sys.exit(main())
