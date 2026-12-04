"""D41 (DEVIATIONS.md D41): r_on calibrated at S10c under the D39 field-cell rule, then T1-S confirmed on fresh seeds.
- cal: R4's harness (a0/d36_r4.py one_day: nursery world 9003, S1 day, sleep skipped, plasticity off, R1 off) at S10c
  with d36_r_on overridden; per-cell own-event keys and peak(c) as D39 item 1; counted if peak(c) > 2 Hz.
- calibrate: the pooled field-cell median over seeds 101, 102, 107 and 108 to 6.0 +/- 0.2 Hz; step 1 from R4's slope,
  then secant in ln-ln (bisection inside a bracket if the secant leaves it); limits [1, 5] Hz; at most 6 steps.
  Writes results/d41/params_d41_s10c.json (install copies it to a0/ after the fetch, sha256 checked).
- confirm: a0/d39 T1-S measure at the calibrated r_on on seeds 109 and 110.
Outputs results/d41/ ("build check, not a result"). D38: run with NEURA_WORLD_DIR set on neura-1.

    python -m a0.d41 cal --seed 101 --r-on 2.692 [--scale 0.01]
    python -m a0.d41 calibrate [--procs 4]
    python -m a0.d41 confirm --seed 109 [--scale 0.01]
    python -m a0.d41 evaluate
    python -m a0.d41 install                       # PC, after the fetch
"""
from __future__ import annotations

import argparse
import hashlib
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

from a0 import world_ship  # noqa: E402

world_ship.install()

from a0 import d36 as D36, d39 as D39, pkg as K, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402

OUT = ROOT / "results" / "d41"
CAL_SEEDS = (101, 102, 107, 108)
CONF_SEEDS = (109, 110)
TARGET, TOL, LO, HI, MAX_STEPS = 6.0, 0.2, 1.0, 5.0, 6
R0, M0, SLOPE = 2.8039977385209403, 6.5654300098116245, 2.199379948513124   # D41 item 2 (r4.json, D39 pooled)
PARAMS = OUT / "params_d41_s10c.json"
_orig = D36.d36_params


def s10c_params(r_on, scale=1.0):
    def f(*a, **k):
        p = dict(_orig("s10c", **k), d37_set1_pstdp_off=True, d36_r_on=r_on)
        return A.apply_time_scale(scale, p) if scale != 1.0 else p
    return f


def cal_day(args):
    """One calibration day (R4's one_day at S10c) with D39's per-cell own-event keys."""
    seed, r_on, scale = args
    D36.d36_params = s10c_params(r_on, scale)
    D36.RT.RouteCircuit = D36Circuit
    ns, _ = K.nursery_seed()
    r = D36.D36Runner(W.build(1), D36.d36_params(), seed)
    r.enter_nursery(ns)
    r.plastic = False
    r._sleep = lambda day: None
    c = r.c
    ens = [np.asarray(e) for e in c.ev_ca3]
    member = [np.zeros(c.N, bool) for _ in ens]
    for g, e in enumerate(ens):
        member[g][e] = True
    cnt, tim = np.zeros(c.N), np.zeros(c.N)
    ev = {}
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
                a = ev.setdefault((cell, r._cur_place, tuple(g for g in gs if member[g][cell])), [0.0, 0.0])
                a[0] += float(n[cell])
                a[1] += ms / 1000.0
        return res
    r._run = spy
    r._live_day(1, r.day_moments)
    cells = np.nonzero(tim > 0)[0]
    rates = cnt[cells] / tim[cells]
    peak = {}
    for (cell, _, _), (sp, s) in ev.items():
        peak[cell] = max(peak.get(cell, 0.0), sp / s)
    pk = np.array([peak[int(x)] for x in cells])
    keep = pk > D39.PEAK_HZ
    return {"seed": seed, "r_on": r_on, "n_candidates": int(len(cells)), "n_counted": int(keep.sum()),
            "counted_rates": rates[keep].tolist(), "median_rule_hz": float(np.median(rates[keep])) if keep.any() else None,
            "median_all_hz": float(np.median(rates)) if len(cells) else None}


def step(pool, r_on, scale=1.0):
    out = pool.map(cal_day, [(s, r_on, scale) for s in CAL_SEEDS])
    pooled = [x for o in out for x in o["counted_rates"]]
    lean = [{k: v for k, v in o.items() if k != "counted_rates"} for o in out]
    return {"r_on": r_on, "median": float(np.median(pooled)) if pooled else float("nan"), "n": len(pooled),
            "per_seed": lean}


def next_r(steps):
    """Secant in ln-ln through the last two steps (step 2: R4's slope from step 1); bisection inside a bracket."""
    last = steps[-1]
    if len(steps) == 1:
        e = SLOPE
    else:
        p = steps[-2]
        dm = math.log(last["median"]) - math.log(p["median"])
        dr = math.log(last["r_on"]) - math.log(p["r_on"])
        e = dm / dr if dr != 0 and dm / dr > 0 else SLOPE
    x = math.log(last["r_on"]) + (math.log(TARGET) - math.log(last["median"])) / e
    below = [math.log(s["r_on"]) for s in steps if s["median"] < TARGET]
    above = [math.log(s["r_on"]) for s in steps if s["median"] > TARGET]
    if below and above:
        a, b = max(below), min(above)
        if not (a < x < b):
            x = 0.5 * (a + b)
    return math.exp(x)


def calibrate(procs=4, scale=1.0):
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    steps, best, status = [], None, None
    r_on = R0 * (TARGET / M0) ** (1.0 / SLOPE)
    with Pool(procs) as pool:
        for k in range(MAX_STEPS):
            if not (LO <= r_on <= HI):
                status = f"STOP: step {k + 1} r_on {r_on:.4f} leaves [{LO}, {HI}]"
                break
            ev = step(pool, r_on, scale)
            steps.append(ev)
            print(json.dumps({"step": k + 1, "r_on": r_on, "median": ev["median"], "n": ev["n"],
                              "per_seed": [x["median_rule_hz"] for x in ev["per_seed"]]}), flush=True)
            if ev["n"] == 0 or not math.isfinite(ev["median"]):       # owner 2026-11-02: NaN guard
                status = f"STOP: step {k + 1} has no counted cells (median {ev['median']})"
                break
            if abs(ev["median"] - TARGET) <= TOL:
                best, status = ev, "calibrated"
                break
            r_on = next_r(steps)
    status = status or f"no step within {TARGET} +/- {TOL} Hz in {MAX_STEPS} steps"
    res = {"label": "D41 calibration, build check, not a result", "status": status, "scale": scale,
           "r_on": best["r_on"] if best else None, "median_at_r_on": best["median"] if best else None,
           "steps": steps, "wall_s": time.perf_counter() - t0, "pass": best is not None}
    tag = "calibration" + ("_smoke" if scale != 1.0 else "")
    (OUT / f"{tag}.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    if best and scale == 1.0:
        p = json.loads((ROOT / "a0" / "params_d36_s10c.json").read_text(encoding="utf-8"))
        p.update(d36_r_on=best["r_on"], d41={"median_hz": best["median"], "seeds": list(CAL_SEEDS), "rule": "D39 peak > 2 Hz",
                                             "steps": len(steps), "version": D36.version()})
        PARAMS.write_text(json.dumps(p, indent=1, sort_keys=True), encoding="utf-8", newline="\n")
    return res


def calibrated_r_on():
    return json.loads(PARAMS.read_text(encoding="utf-8"))["d36_r_on"]


def confirm(seed, scale=1.0):
    r_on = calibrated_r_on() if scale == 1.0 else R0
    return D39.run_job("s10c", seed, scale, pfun=s10c_params(r_on, scale), out=OUT)


def evaluate():
    cal = json.loads((OUT / "calibration.json").read_text(encoding="utf-8"))
    res = {"label": "D41 evaluate, build check, not a result", "calibration_status": cal["status"], "r_on": cal["r_on"],
           "median_at_r_on": cal["median_at_r_on"], "n_steps": len(cal["steps"]),
           "steps": [{"r_on": s["r_on"], "median": s["median"], "per_seed": [x["median_rule_hz"] for x in s["per_seed"]]}
                     for s in cal["steps"]]}
    if cal["pass"]:
        per = [x["median_rule_hz"] for x in cal["steps"][-1]["per_seed"]]
        s = float(np.std(per, ddof=1))
        n = len(per)
        res["seed_spread"] = {"per_seed_medians": per, "max_minus_min": max(per) - min(per), "sd": s,
                              "sd_90ci": [s * math.sqrt((n - 1) / 7.815), s * math.sqrt((n - 1) / 0.352)],
                              "p_one_seed_in": math.erf(1.0 / (s * math.sqrt(2.0))) if s > 0 else 1.0}
        res["seed_spread"]["finding"] = res["seed_spread"]["p_one_seed_in"] < 0.8
    conf = {}
    for sd in CONF_SEEDS:
        f = OUT / f"s10c_s{sd}.json"
        if f.exists():
            x = json.loads(f.read_text(encoding="utf-8"))
            m = x["median_rule_hz"]
            conf[str(sd)] = {"rule_median_hz": m, "IN": bool(m is not None and D39.BAND[0] <= m <= D39.BAND[1]),
                             "median_all_hz": x["median_all_hz"], "n_candidates": x["n_candidates"],
                             "n_counted": x["n_counted"], "frac_of_candidates": x["frac_of_candidates"],
                             "frac_of_ca3": x["frac_of_ca3"], "rates_counted_p5_p50_p95": x["rates_counted_p5_p50_p95"],
                             "peak_p5_p50_p95": x["peak_p5_p50_p95"]}
    res["confirm"] = conf
    res["pass"] = bool(cal["pass"] and len(conf) == 2 and all(v["IN"] for v in conf.values()))
    (OUT / "evaluate.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps(res, default=str))
    return res


def install(src):
    """PC, after the fetch: copy the fetched params file to a0/params_d41_s10c.json; sha256 checked against the copy."""
    src = Path(src)
    dst = ROOT / "a0" / "params_d41_s10c.json"
    b = src.read_bytes()
    dst.write_bytes(b)
    ok = hashlib.sha256(dst.read_bytes()).hexdigest() == hashlib.sha256(b).hexdigest()
    print(json.dumps({"installed": str(dst), "r_on": json.loads(b)["d36_r_on"], "sha256_equal": ok}))
    return ok


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("cal")
    c.add_argument("--seed", type=int, required=True)
    c.add_argument("--r-on", type=float, required=True)
    c.add_argument("--scale", type=float, default=1.0)
    k = sub.add_parser("calibrate")
    k.add_argument("--procs", type=int, default=4)
    k.add_argument("--scale", type=float, default=1.0)
    f = sub.add_parser("confirm")
    f.add_argument("--seed", type=int, required=True)
    f.add_argument("--scale", type=float, default=1.0)
    sub.add_parser("evaluate")
    i = sub.add_parser("install")
    i.add_argument("--src", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "evaluate":
        evaluate()
        return 0
    if a.cmd == "install":
        return 0 if install(a.src) else 1
    A.below_normal()
    if a.cmd == "cal":
        x = cal_day((a.seed, a.r_on, a.scale))
        x.pop("counted_rates")
        print(json.dumps(x))
        return 0
    if a.cmd == "calibrate":
        return 0 if calibrate(a.procs, a.scale)["pass"] or a.scale != 1.0 else 1
    confirm(a.seed, a.scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
