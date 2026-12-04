"""D36 R5 option C (owner 2026-11-01, report-only, PC): locate the in-event rate fall after a plastic day S1, on the
calibration seeds 101 and 102 (the T1 protocol of diagnostic (3): nursery day S1 plastic, day 2 plasticity off).
(i) S1 with D4 excitability homeostasis off (the end-of-day theta update skipped);
(ii) S1 as declared, recording after S1: theta for ensemble against other CA3 cells; set-3 w/w0 onto and from ensemble
     cells; set-4 weights onto ensemble against other cells and the set-4 gain used on S1; the spread of set-2 weights
     per ensemble cell (SD / mean, max / w0); and the Vogels target rate rho0 = alpha / (2 tau) against the in-event rate;
(iii) S1 with set-4 (Vogels) plasticity off (istdp_from_day 99).
Output results/d36/checks/r5c.json. No recalibration, no tuning, no change to T1.

    python -m a0.d36_r5c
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

JOBS = [(v, s) for v in ("i_no_d4", "ii_record", "iii_no_set4") for s in (101, 102)]


def job(args):
    var, seed = args
    D36.RT.RouteCircuit = D36Circuit
    ns, _ = K.nursery_seed()
    r = D36.D36Runner(W.build(1), D36.d36_params(), seed)
    r.enter_nursery(ns)
    c = r.c
    c0, c1 = c.sl["ca3"]
    ens = [np.asarray(e) for e in c.ev_ca3]
    ens_all = np.unique(np.concatenate(ens))
    ens_m = np.zeros(c1 - c0, bool)
    ens_m[ens_all - c0] = True
    if var == "i_no_d4":
        c.excitability_homeostasis = lambda active_frac: None
    if var == "iii_no_set4":
        c.p["istdp_from_day"] = 99
    w0_all = c.w.copy()
    gains = []
    orig = r._run

    def gspy(ms, **kw):
        if kw.get("plastic") and r.plastic and not r.in_sleep:
            gains.append(float(c.set4_gain))
        return orig(ms, **kw)
    r._run = gspy
    r._live_day(1, r.day_moments)
    r._run = orig
    out = {"variant": var, "seed": seed, "set4_gain_on_S1_max": max(gains) if gains else None}
    th = c.theta
    out["theta_ens_mean_mv"], out["theta_other_mean_mv"] = float(th[ens_m].mean()), float(th[~ens_m].mean())
    s3 = c.plastic == 3
    into = s3 & np.isin(c.post, ens_all)
    frm = s3 & np.isin(c.pre, ens_all)
    out["set3_w_over_w0_onto_ens"] = float(np.mean(c.w[into] / c.w0[into]))
    out["set3_w_over_w0_from_ens"] = float(np.mean(c.w[frm] / c.w0[frm]))
    out["set3_w_over_w0_all"] = float(np.mean(c.w[s3] / c.w0[s3]))
    i4 = np.nonzero(c.inh4)[0]
    on_e = np.isin(c.post[i4], ens_all)
    d4 = c.w[i4] - w0_all[i4]
    out["set4_change_onto_ens_mv"], out["set4_change_onto_other_mv"] = float(d4[on_e].mean()), float(d4[~on_e].mean())
    idx = c.eli_set2
    cv, mx = [], []
    for cell in ens_all.tolist():
        k = idx[c.post[idx] == cell]
        w = c.w[k]
        cv.append(float(w.std() / w.mean()))
        mx.append(float(w.max() / c.w0[k][0]))
    out["set2_cv_per_cell_median"], out["set2_max_over_w0_median"] = float(np.median(cv)), float(np.median(mx))
    tau = float(c.p.get("istdp_tau_s", 0.020))
    rho0 = c.alpha[c0:c1] / (2.0 * tau)
    out["rho0_ens_mean_hz"], out["rho0_other_mean_hz"] = float(rho0[ens_m].mean()), float(rho0[~ens_m].mean())
    r.plastic = False
    r._sleep = lambda day: None
    cnt, tim = np.zeros(c.N), np.zeros(c.N)
    a0_, a1_ = c.sl["ca3i"]
    ca3i = []
    base = r._run

    def spy(ms, **kw):
        res = base(ms, **kw)
        if c.eli_groups and not r.in_sleep:
            n = res[0] if isinstance(res, tuple) else res
            on = np.unique(np.concatenate([ens[g] for g in set(c.eli_groups)]))
            cnt[on] += n[on]
            tim[on] += ms / 1000.0
            ca3i.append(float(n[a0_:a1_].mean() / (ms / 1000.0)))
        return res
    r._run = spy
    r._live_day(2, r.day_moments)
    cells = np.nonzero(tim > 0)[0]
    out["in_event_median_hz"] = float(np.median(cnt[cells] / tim[cells])) if len(cells) else None
    out["in_event_ca3i_hz_mean"] = float(np.mean(ca3i)) if ca3i else None
    out["n_cells"] = int(len(cells))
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
    D36.write_check("r5c", {"rows": res, "wall_s": time.perf_counter() - t0, "pass": True,
                            "note": "report-only, owner 2026-11-01; diagnostic (3) gave 2.90 and 3.17 Hz"})
    return 0


if __name__ == "__main__":
    sys.exit(main())
