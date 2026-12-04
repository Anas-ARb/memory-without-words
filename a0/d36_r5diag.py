"""D36 R5 diagnostics (owner 2026-11-01: report-only; no recalibration, no tuning, no change to T1). PC, 0 EUR.
(1) seed effect: R4's own measure (nursery day 1, plasticity off from the start) on seeds 103 and 104;
(2) day effect: T1's day-2 measure (plasticity off) after a day 1 also run with plasticity off, seeds 103 and 104;
(3) plasticity effect: T1 as declared (plastic day S1, then day 2 plasticity off) on seeds 101 and 102.
Recorded in each (report fields): the set-2 weight mean per ensemble cell relative to w0 at the start and end of day 1,
and the in-event set-1 drive (sum of set-1 weight x encoder rate x tau_e over the cell's EC inputs at the window's place,
mV) and the CA3i population rate in own-event windows of the measured day. Output results/d36/checks/r5diag.json.

    python -m a0.d36_r5diag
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

JOBS = [("1_seed", 103), ("1_seed", 104), ("2_day", 103), ("2_day", 104), ("3_plast", 101), ("3_plast", 102)]


def set2_rel(c):
    ens = np.unique(np.concatenate([np.asarray(e) for e in c.ev_ca3]))
    idx = c.eli_set2
    s = np.bincount(c.post[idx], weights=c.w[idx], minlength=c.N)[ens]
    s0 = np.bincount(c.post[idx], weights=c.w0[idx], minlength=c.N)[ens]
    return float(np.mean(s / s0))


def job(args):
    kind, seed = args
    D36.RT.RouteCircuit = D36Circuit
    ns, _ = K.nursery_seed()
    r = D36.D36Runner(W.build(1), D36.d36_params(), seed)
    r.enter_nursery(ns)
    c = r.c
    out = {"kind": kind, "seed": seed, "set2_rel_day1_start": set2_rel(c)}
    if kind in ("2_day",):
        r.plastic = False
    if kind != "1_seed":
        r._live_day(1, r.day_moments)                        # day 1: plastic (3) or plasticity off (2)
        out["set2_rel_day1_end"] = set2_rel(c)
    r.plastic = False
    r._sleep = lambda day: None
    meas_day = 1 if kind == "1_seed" else 2
    ens = [np.asarray(e) for e in c.ev_ca3]
    e0 = c.sl["ec"][0]
    s1 = np.nonzero(c.plastic == 1)[0]
    cnt, tim = np.zeros(c.N), np.zeros(c.N)
    drive, ca3i = [], []
    base = r._run
    a0_, a1_ = c.sl["ca3i"]

    def spy(ms, **kw):
        res = base(ms, **kw)
        if c.eli_groups and not r.in_sleep:
            n = res[0] if isinstance(res, tuple) else res
            on = np.unique(np.concatenate([ens[g] for g in set(c.eli_groups)]))
            cnt[on] += n[on]
            tim[on] += ms / 1000.0
            ca3i.append(float(n[a0_:a1_].mean() / (ms / 1000.0)))
            if r._cur_place is not None:
                rate = r.R[r._cur_place]
                m = np.isin(c.post[s1], on)
                k = s1[m]
                d = np.bincount(c.post[k], weights=c.w[k] * rate[c.pre[k] - e0], minlength=c.N)[on] * c.p["tau_e"] / 1000.0
                drive.append(float(d.mean()))
        return res
    r._run = spy
    r._live_day(meas_day, r.day_moments)
    cells = np.nonzero(tim > 0)[0]
    rates = cnt[cells] / tim[cells]
    out.update({"measured_day": meas_day, "in_event_median_hz": float(np.median(rates)) if len(cells) else None,
                "n_cells": int(len(cells)), "own_event_time_s_median": float(np.median(tim[cells])) if len(cells) else 0.0,
                "in_event_set1_drive_mv_mean": float(np.mean(drive)) if drive else None,
                "in_event_ca3i_hz_mean": float(np.mean(ca3i)) if ca3i else None,
                "set2_rel_measured_day_end": set2_rel(c)})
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
    D36.write_check("r5diag", {"rows": res, "wall_s": time.perf_counter() - t0, "r_on": D36.d36_params()["d36_r_on"],
                               "pass": True, "note": "report-only diagnostics, owner 2026-11-01; not a gate"})
    return 0


if __name__ == "__main__":
    sys.exit(main())
