"""D36 R4 (DEVIATIONS.md D36 item 5, D36a): the one calibrated value r_on. Harness: 800-cell base, nursery world 9003,
one waking day with the S1 schedule (that night's sleep skipped), plasticity off (direct drive only, no plateau, so p*
plays no part), R1 off. Calibration seeds 101 and 102, common random numbers across steps. Target: the pooled median,
over ensemble cells with an own event, of their own in-event rate (spikes in own-event windows divided by own-event
time) equals 6.0 Hz; bisection on ln r_on over [ln 1, ln 5] until within 6.0 +/- 0.2 Hz, at most 8 steps. Stop (O10)
if the bracket does not contain the target (median at 5 Hz under 5, or at 1 Hz over 7). Reported row (D36a part D, not
gated): the ensemble rate on event-only cues (one 300 ms read per group, plasticity off). The value is written to
a0/params_d36_800.json and a0/params_d36_s10c.json by this analysis, never by hand.

    python -m a0.d36_r4 run
"""
from __future__ import annotations

import json
import math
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

SEEDS = (101, 102)
TARGET, TOL, LO, HI, MAX_STEPS = 6.0, 0.2, 1.0, 5.0, 8
PARAM_FILES = {"800": ROOT / "a0" / "params_d36_800.json", "s10c": ROOT / "a0" / "params_d36_s10c.json"}


def one_day(args):
    """Per-cell own-event spikes and time for one seed at r_on; plus the event-only cue rates (row D)."""
    seed, r_on = args
    D36.RT.RouteCircuit = D36Circuit
    ns, _ = K.nursery_seed()
    r = D36.D36Runner(W.build(1), D36.d36_params(d36_r_on=r_on), seed)
    r.enter_nursery(ns)
    r.plastic = False
    r._sleep = lambda day: None
    c = r.c
    ens = [np.asarray(e) for e in c.ev_ca3]
    cnt = np.zeros(c.N)
    tim = np.zeros(c.N)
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
    r._live_day(1, r.day_moments)
    cells = np.nonzero(tim > 0)[0]
    rates = (cnt[cells] / tim[cells]).tolist()
    r._run = base
    ev_only = []
    for g in range(len(W.GROUPS)):
        pr = r._probe(groups=[g], tag="event_only")
        c3 = c.sl["ca3"][0]
        ev_only.append(float(np.mean(np.asarray(pr["ca3"])[ens[g] - c3]) / 0.3))
    return {"seed": seed, "r_on": r_on, "own_event_rates": rates, "n_cells": int(len(cells)),
            "own_event_time_s_median": float(np.median(tim[cells])) if len(cells) else 0.0, "event_only_hz": ev_only}


def evaluate(pool, r_on):
    out = pool.map(one_day, [(s, r_on) for s in SEEDS])
    pooled = [x for o in out for x in o["own_event_rates"]]
    return {"r_on": r_on, "median": float(np.median(pooled)), "n": len(pooled), "per_seed": out}


def run():
    t0 = time.perf_counter()
    steps = []
    with Pool(2) as pool:
        lo, hi = evaluate(pool, LO), evaluate(pool, HI)
        steps += [lo, hi]
        print(json.dumps({"r_on": LO, "median": lo["median"]}), {"r_on": HI, "median": hi["median"]}, flush=True)
        if hi["median"] < TARGET - 1.0 or lo["median"] > TARGET + 1.0:
            return finish(steps, None, "STOP (O10): the bracket does not contain the target", t0)
        a, b = math.log(LO), math.log(HI)
        best = None
        for k in range(MAX_STEPS):
            mid = math.exp(0.5 * (a + b))
            ev = evaluate(pool, mid)
            steps.append(ev)
            print(json.dumps({"step": k + 1, "r_on": mid, "median": ev["median"]}), flush=True)
            if abs(ev["median"] - TARGET) <= TOL:
                best = ev
                break
            if ev["median"] < TARGET:
                a = math.log(mid)
            else:
                b = math.log(mid)
    if best is None:
        return finish(steps, None, f"no step within {TARGET} +/- {TOL} Hz in {MAX_STEPS} steps", t0)
    return finish(steps, best, "calibrated", t0)


def finish(steps, best, status, t0):
    lean = [{"r_on": s["r_on"], "median": s["median"], "n": s["n"],
             "event_only_hz_mean_per_seed": [float(np.mean(o["event_only_hz"])) for o in s["per_seed"]],
             "own_event_time_s_median": [o["own_event_time_s_median"] for o in s["per_seed"]]} for s in steps]
    res = {"status": status, "r_on": best["r_on"] if best else None, "median_at_r_on": best["median"] if best else None,
           "steps": lean, "event_only_row": best and {"per_seed_per_group_hz": [o["event_only_hz"] for o in best["per_seed"]]},
           "wall_s": time.perf_counter() - t0, "pass": best is not None}
    if best:
        for base, pf in PARAM_FILES.items():
            p = dict(D36.D36_FIELDS, d36_r_on=best["r_on"], btsp_t_ref_ms=D36.t_ref_ms(),
                     r4={"median_hz": best["median"], "seeds": list(SEEDS), "version": D36.version()})
            pf.write_text(json.dumps(p, indent=1, sort_keys=True), encoding="utf-8", newline="\n")
    return D36.write_check("r4", res)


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
