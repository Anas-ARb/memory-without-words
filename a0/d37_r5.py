"""D37 item 7: D36 R5 on the D37 base (set-1 pair STDP off) on fresh held-out seeds 105 and 106, with the owner's paired
plasticity-off arm (S3): the same seed's day 1 run with plasticity off, then T1's day-2 measure. a0/d36_r5.py runs
unedited; the parameters gain d37_set1_pstdp_off and the seeds are substituted at run time. T1/paired ratio reported.
Owner's declaration: if T1 misses on 105/106 with the ratio near 1, the next step is option E (declared first).
Output results/d36/checks/d37_r5.json ("build check, not a result").

    python -m a0.d37_r5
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

from a0 import d36 as D36, d36_r5 as R5, runner as A  # noqa: E402

SEEDS = (105, 106)
_orig = D36.d36_params


def _d37_params(*a, **k):
    return dict(_orig(*a, **k), d37_set1_pstdp_off=True)


def _use():
    D36.d36_params = _d37_params
    R5.SEEDS = SEEDS


def paired(seed):
    """Day 1 with plasticity off, then T1's day-2 measure (R5.t1 with the day-1 plasticity off)."""
    _use()
    import types
    from a0 import pkg as K
    from cpm import world as W
    from cpm.circuit_d36 import D36Circuit
    D36.RT.RouteCircuit = D36Circuit
    ns, _ = K.nursery_seed()
    r = D36.D36Runner(W.build(1), D36.d36_params(), seed)
    r.enter_nursery(ns)
    r.plastic = False
    r._live_day(1, r.day_moments)
    r._sleep = lambda day: None
    c = r.c
    ens = [np.asarray(e) for e in c.ev_ca3]
    cnt, tim = np.zeros(c.N), np.zeros(c.N)
    base = r._run

    def spy(ms, **kw):
        res = base(ms, **kw)
        if c.eli_groups and not r.in_sleep:
            n = res[0] if isinstance(res, tuple) else res
            on = np.unique(np.concatenate([ens[g] for g in set(c.eli_groups)]))
            cnt[on] += n[on]
            tim[on] += ms / 1000.0
        return res
    r._run = spy
    r._live_day(2, r.day_moments)
    cells = np.nonzero(tim > 0)[0]
    del types
    return {"kind": "paired", "seed": seed, "rates": (cnt[cells] / tim[cells]).tolist(), "n_cells": int(len(cells))}


def job(args):
    _use()
    kind, seed = args
    if kind == "paired":
        return paired(seed)
    return R5.job((kind, seed))


def main(argv=None):
    from a0 import d13 as D13
    if D13.busy():
        raise SystemExit(f"{D13.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    if not D36.check_gen()["pass"]:
        raise SystemExit("check-gen failed: refusing")
    _use()
    t0 = time.perf_counter()
    jobs = [(k, s) for s in SEEDS for k in ("t1", "paired", "world", "base")]
    with Pool(2) as pool:
        res = pool.map(job, jobs)
    by = {(r["kind"], r["seed"]): r for r in res}
    per, ok = {}, True
    for s in SEEDS:
        t1 = float(np.median(by[("t1", s)]["rates"])) if by[("t1", s)]["rates"] else None
        pa = float(np.median(by[("paired", s)]["rates"])) if by[("paired", s)]["rates"] else None
        wd = by[("world", s)]["days"]
        b = by[("base", s)]["days"][0]
        T1 = t1 is not None and 5.0 <= t1 <= 7.0
        T2 = all(0.5 <= d["ens_mean_hz"] <= 2.0 for d in wd)
        T3 = all(d["share"] <= 0.50 for d in wd)
        n_sched = [len(x["scheduled"]) for x in by[("world", s)]["sched"]]
        per[str(s)] = {"T1_median_hz": t1, "T1": T1, "paired_median_hz": pa, "T1_over_paired": (t1 / pa) if (t1 and pa) else None,
                       "T2_ens_mean_hz": [d["ens_mean_hz"] for d in wd], "T2": T2, "T3_share": [d["share"] for d in wd], "T3": T3,
                       "T4_other_day1_vs_base": [wd[0]["other_mean_hz"], b["other_mean_hz"]],
                       "T4_within_10pct": abs(wd[0]["other_mean_hz"] / b["other_mean_hz"] - 1) <= 0.10 if b["other_mean_hz"] > 0 else None,
                       "plateaus_per_event_window": n_sched, "event_only_hz_mean": float(np.mean(by[("world", s)]["event_only_hz"]))}
        ok &= bool(T1 and T2 and T3)
    D36.write_check("d37_r5", {"per_seed": per, "pass": bool(ok), "wall_s": time.perf_counter() - t0,
                               "r_on": D36.d36_params()["d36_r_on"], "seeds": list(SEEDS)})
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
