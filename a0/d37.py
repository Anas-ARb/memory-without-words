"""D37 (DEVIATIONS.md D37): build checks C1 to C5 on the PC (outputs results/d36/checks/d37_c.json, "build check, not a
result"). The rule: set 1's pair-STDP step wstep is 0 from construction (switch d37_set1_pstdp_off, a0/d36.py
D36Runner), the kernel unchanged; BTSP, sum conservation, decay and sets 2 to 4 as D36a.

    python -m a0.d37 checks
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d36 as D36, d36_r4 as R4, d36_r5fg as FG, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402


def day1(params, seed=101):
    D36.RT.RouteCircuit = D36Circuit
    world = W.build(1)
    r = D36.D36Runner(world, params, seed)
    r._live_day(1, D36.by_day_of(world))
    c = r.c
    return r, [r.state_hash(), hashlib.sha256(np.ascontiguousarray(c.V).tobytes()).hexdigest(), int(c.counts.sum())]


def checks():
    t0 = time.perf_counter()
    res = {}
    # C1: switch off equals D36a (the same runner without the field, and with the field false)
    _, h_a = day1(D36.d36_params())
    _, h_b = day1(D36.d36_params(d37_set1_pstdp_off=False))
    res["C1"] = {"d36a": h_a, "switch_false": h_b, "pass": h_a == h_b}
    # C2 and C5: one plastic lived day with the switch on
    r, _ = day1(D36.d36_params(d37_set1_pstdp_off=True))
    c = r.c
    s1 = np.nonzero(c.plastic == 1)[0]
    res["C2"] = {"run_calls_checked": r.d37_checks, "max_abs_wstep_set1": float(np.max(np.abs(c.wstep[s1]))),
                 "pass": bool(r.d37_checks > 0 and np.max(np.abs(c.wstep[s1])) == 0.0)}
    plat = set()
    for x in r.sched_log:
        plat |= {int(k) for k in x["scheduled"]}
    non = ~np.isin(c.post[s1], list(plat))
    res["C5"] = {"n_plateau_cells": len(plat), "non_plateau_all_at_w0": bool(np.array_equal(c.w[s1][non], c.w0[s1][non])),
                 "plateau_cells_set1_w_over_w0_p5_p50_p95": [float(v) for v in np.percentile(c.w[s1][~non] / c.w0[s1][~non], [5, 50, 95])]
                 if (~non).any() else None}
    res["C5"]["pass"] = res["C5"]["non_plateau_all_at_w0"]
    # C3: R4's final bisection step (seed 101, r_on 2.8040) under D37 equals it without (plasticity off)
    r4 = json.loads((D36.CHECKS / "r4.json").read_text(encoding="utf-8"))
    r_on = r4["r_on"]
    base = R4.one_day((101, r_on))
    sw = dict(D36.d36_params(), d37_set1_pstdp_off=True)
    orig = D36.d36_params
    D36.d36_params = lambda *a, **k: dict(orig(*a, **k), d37_set1_pstdp_off=True)
    try:
        d37 = R4.one_day((101, r_on))
    finally:
        D36.d36_params = orig
    res["C3"] = {"r_on": r_on, "rates_bit_equal": base["own_event_rates"] == d37["own_event_rates"],
                 "event_only_equal": base["event_only_hz"] == d37["event_only_hz"], "params_checked": bool(sw)}
    res["C3"]["pass"] = bool(res["C3"]["rates_bit_equal"] and res["C3"]["event_only_equal"])
    # C4: D37 T1 on seeds 101 and 102 equals the F rows of r5fg.json
    fg = {(x["arm"], x["seed"]): x for x in json.loads((D36.CHECKS / "r5fg.json").read_text(encoding="utf-8"))["rows"]}
    D36.d36_params = lambda *a, **k: dict(orig(*a, **k), d37_set1_pstdp_off=True)
    try:
        rows = {s: FG.job(("T1", s)) for s in (101, 102)}
    finally:
        D36.d36_params = orig
    c4 = {}
    for s, row in rows.items():
        f = fg[("F", s)]
        c4[str(s)] = {"after_S1_equal": row["after_S1_w_over_w_start_p5_p50_p95"] == f["after_S1_w_over_w_start_p5_p50_p95"],
                      "day2_windows_equal": row["day2_windows"] == f["day2_windows"],
                      "day2_median": [row["day2_window_median_ens_hz"], f["day2_window_median_ens_hz"]]}
    res["C4"] = {**c4, "pass": all(v["after_S1_equal"] and v["day2_windows_equal"] for v in c4.values())}
    return D36.write_check("d37_c", {**res, "wall_s": time.perf_counter() - t0, "pass": all(v["pass"] for v in res.values())})


def main(argv=None):
    from a0 import d13 as D13
    if D13.busy():
        raise SystemExit(f"{D13.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    if not D36.check_gen()["pass"]:
        raise SystemExit("check-gen failed: refusing")
    return 0 if checks()["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
