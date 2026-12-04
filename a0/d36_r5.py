"""D36 R5 (DEVIATIONS.md D36 item 5, D36a): held-out targets at 800 cells on seeds 103 and 104, with the calibrated
r_on (a0/params_d36_800.json) and the D36a plateau schedule. Nothing is re-calibrated. Outputs results/d36/checks/r5.json
("build check, not a result").
- T1: in-event median 5 to 7 Hz: nursery world 9003, day S1 plastic (the package is off, so no homeostat acts), then
  day 2 plasticity off (that night's sleep skipped), own-event rates as R4.
- T2: ensemble waking mean (waking plastic time, D13's counter) inside 0.5 to 2.0 Hz on world 1 days 1 and 2 (plastic).
- T3: ensemble share of CA3 waking spikes at most 0.50, the same days.
- T4 (reported): non-ensemble CA3 day-1 waking rate within 10% of the base (switch off) on the same seed.
- Reported: plateau cells per own-event window per group, windows with none, onsets, EC(P) W per plateau cell at window
  end before scaling (from the D18 window records), and row D (the ensemble rate on event-only cues).
Pass: both seeds IN for T1, T2 and T3.

    python -m a0.d36_r5 run
"""
from __future__ import annotations

import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d36 as D36, d36_r4 as R4, pkg as K, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402

SEEDS = (103, 104)
OWN = D36.RT


def t1(seed):
    """Nursery S1 plastic, then day 2 plasticity off; own-event rates on day 2 (R4's measure)."""
    D36.RT.RouteCircuit = D36Circuit
    ns, _ = K.nursery_seed()
    r = D36.D36Runner(W.build(1), D36.d36_params(), seed)
    r.enter_nursery(ns)
    r._live_day(1, r.day_moments)
    r.plastic = False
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
    return {"kind": "t1", "seed": seed, "rates": (cnt[cells] / tim[cells]).tolist(), "n_cells": int(len(cells))}


def world_days(seed, d36=True):
    """World 1 lived days 1 and 2 (plastic; day 1 only for the base), D13's waking counters."""
    D36.RT.RouteCircuit = D36Circuit
    world = W.build(1)
    p = D36.d36_params() if d36 else D36.R.d16_params()
    r = D36.D36Runner(world, p, seed)
    c = r.c
    ens_all = np.unique(np.concatenate([np.asarray(e) for e in c.ev_ca3]))
    c0, c1 = c.sl["ca3"]
    ens_m = np.zeros(c1 - c0, bool)
    ens_m[ens_all - c0] = True
    out = {"kind": "world" if d36 else "base", "seed": seed, "days": []}
    for day in ((1, 2) if d36 else (1,)):
        if day > 1:
            r.boundary(day - 1)
        r._live_day(day, D36.by_day_of(world))
        cnt, ms = r._wake[day]
        rate = cnt / (ms / 1000.0)
        out["days"].append({"day": day, "ens_mean_hz": float(rate[ens_m].mean()), "other_mean_hz": float(rate[~ens_m].mean()),
                            "share": float(cnt[ens_m].sum() / max(cnt.sum(), 1)), "waking_s": ms / 1000.0})
    if d36:
        rows = []
        for w in r.windows:
            if not w.get("groups"):
                continue
            rows.append({"day": w["day"], "place": w["place"], "groups": w["groups"],
                         "n_plateau_cells": w.get("n_plateau_cells"), "per_group": w.get("per_group")})
        out["windows"] = rows
        out["sched"] = [{"wi": x["wi"], "place": x["place"], "scheduled": x["scheduled"], "ms": x["ms"]}
                        for x in r.sched_log]
        ev_only = []
        for g in range(len(W.GROUPS)):
            pr = r._probe(groups=[g], tag="event_only")
            ev_only.append(float(np.mean(np.asarray(pr["ca3"])[np.asarray(c.ev_ca3[g]) - c0]) / 0.3))
        out["event_only_hz"] = ev_only
    return out


def job(args):
    kind, seed = args
    if kind == "t1":
        return t1(seed)
    return world_days(seed, d36=(kind == "world"))


def run():
    t0 = time.perf_counter()
    jobs = [(k, s) for s in SEEDS for k in ("t1", "world", "base")]
    with Pool(2) as pool:
        res = pool.map(job, jobs)
    by = {(r["kind"], r["seed"]): r for r in res}
    per = {}
    ok = True
    for s in SEEDS:
        t1r = by[("t1", s)]
        med = float(np.median(t1r["rates"])) if t1r["rates"] else None
        wd = by[("world", s)]["days"]
        b = by[("base", s)]["days"][0]
        T1 = med is not None and 5.0 <= med <= 7.0
        T2 = all(0.5 <= d["ens_mean_hz"] <= 2.0 for d in wd)
        T3 = all(d["share"] <= 0.50 for d in wd)
        T4 = abs(wd[0]["other_mean_hz"] / b["other_mean_hz"] - 1.0) <= 0.10 if b["other_mean_hz"] > 0 else None
        sched = by[("world", s)]["sched"]
        n_sched = [len(x["scheduled"]) for x in sched]
        per[str(s)] = {"T1_in_event_median_hz": med, "T1": T1, "T2_ens_mean_hz": [d["ens_mean_hz"] for d in wd], "T2": T2,
                       "T3_share": [d["share"] for d in wd], "T3": T3,
                       "T4_other_day1_vs_base": [wd[0]["other_mean_hz"], b["other_mean_hz"]], "T4_within_10pct": T4,
                       "plateaus_per_event_window": n_sched,
                       "windows_without_plateau": int(sum(1 for x in n_sched if x == 0)),
                       "onsets_steps": [v for x in sched for v in x["scheduled"].values()],
                       "event_only_hz_mean": float(np.mean(by[("world", s)]["event_only_hz"])),
                       "windows": by[("world", s)]["windows"]}
        ok &= bool(T1 and T2 and T3)
    return D36.write_check("r5", {"per_seed": per, "pass": bool(ok), "wall_s": time.perf_counter() - t0,
                                  "r_on": D36.d36_params()["d36_r_on"]})


def main(argv=None):
    from a0 import d13 as D13
    if D13.busy():
        raise SystemExit(f"{D13.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    if not D36.check_gen()["pass"]:
        raise SystemExit("check-gen failed: refusing")
    return 0 if run()["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
