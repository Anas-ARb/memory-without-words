"""D46 (DEVIATIONS.md D46): set-2 pair STDP removed from the base (q5_set2_pstdp_off: set 2's wstep 0 at construction).
C1 to C7 on the PC (800 cells); step 2 (D44 test with the switch, PC); step 3 (neura-1: 3a T1-S, T2, T3 on 109 and 110
with D41's r_on; 3b the R6a form on 111 to 114 to 4 days, days 1 and 2 gated, days 3 and 4 a declared diagnostic).
Outputs results/d46/.

    python -m a0.d46 checks
    python -m a0.d46 step2
    python -m a0.d46 job --kind t1|world|r6a --seed 109 [--scale 0.01]
    python -m a0.d46 evaluate3 [--d41-dir ...] [--d45-dir ...]
"""
from __future__ import annotations

import argparse
import hashlib
import json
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

from a0 import d36 as D36, d36_r4 as R4, d36_r5 as R5, d39 as D39, d41 as D41, d42 as X, d43 as Z, d44 as Q, d45 as P45  # noqa: E402
from a0 import pkg as K, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402

OUT = ROOT / "results" / "d46"
Q5 = {"q5_set2_pstdp_off": True}
D37_REF = ["05f01d09676e989d8edbb711447020a4ada017da21508ef58cf052eb54ea86ab",
           "2de130898ddd654f5bc6e4b1d0f1cd9e11c6fe5051ad05cbbeed5e1a7f58ec6a", 512974]


def write(name, res):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    return res


def day1(params, lesion_ev=False):
    D36.RT.RouteCircuit = D36Circuit
    world = W.build(1)
    r = D36.D36Runner(world, params, 101)
    if lesion_ev:
        r.c.lesion("ev_plast", True)
    r._live_day(1, D36.by_day_of(world))
    c = r.c
    return r, [r.state_hash(), hashlib.sha256(np.ascontiguousarray(c.V).tobytes()).hexdigest(), int(c.counts.sum())]


# ---------------------------------------------------------------- C1 to C7
def checks():
    t0 = time.perf_counter()
    res = {}
    base = D36.d36_params(d37_set1_pstdp_off=True)
    _, h_off = day1(base)
    res["C1"] = {"got": h_off, "ref": D37_REF, "pass": h_off == D37_REF}
    # C3: R4's final step, plasticity off, equals itself with the switch (bit for bit)
    r4 = json.loads((D36.CHECKS / "r4.json").read_text(encoding="utf-8"))
    a = R4.one_day((101, r4["r_on"]))
    orig = D36.d36_params
    D36.d36_params = lambda *x, **k: dict(orig(*x, **k), **Q5)
    try:
        b = R4.one_day((101, r4["r_on"]))
    finally:
        D36.d36_params = orig
    res["C3"] = {"rates_equal": a["own_event_rates"] == b["own_event_rates"], "event_only_equal": a["event_only_hz"] == b["event_only_hz"]}
    res["C3"]["pass"] = all(res["C3"].values())
    # C4: base, switch on, 2 lived days: set 2 static after every call; m_i exactly 1; sets 1 and 3 change
    D36.RT.RouteCircuit = D36Circuit
    world = W.build(1)
    r = D36.D36Runner(world, dict(base, **Q5), 101)
    c = r.c
    s2 = c.plastic == 2
    w2 = c.w[s2].copy()
    w_start = c.w.copy()
    moved = {"n": 0}
    base_run = r._run

    def spy(ms, **kw):
        out = base_run(ms, **kw)
        if not np.array_equal(c.w[s2], w2):
            moved["n"] += 1
        return out
    r._run = spy
    for day in (1, 2):
        if day > 1:
            r.boundary(day - 1)
        r._live_day(day, D36.by_day_of(world))
    ms = [v for x in r.sched_log for g in x.get("groups", []) for v in g.get("m", [])]
    res["C4"] = {"calls_with_set2_moved": moved["n"], "q5_calls": r.q5_checks, "n_m_values": len(ms),
                 "all_m_exactly_1": bool(ms) and all(v == 1.0 for v in ms),
                 "set1_changed": bool(np.any(c.w[c.plastic == 1] != w_start[c.plastic == 1])),
                 "set3_changed": bool(np.any(c.w[c.plastic == 3] != w_start[c.plastic == 3]))}
    res["C4"]["pass"] = bool(moved["n"] == 0 and res["C4"]["all_m_exactly_1"] and res["C4"]["set1_changed"]
                             and res["C4"]["set3_changed"])
    # C5: pkg_v2 + switch, S1 to S4: set 2 static S1, S2; one factor per cell on S3, S4 (spread at most 1e-12); no wcap
    rp = Z.new_runner(W.build(1), Z.v2_params(pkg_settle_max_days=4, **Q5), 101)
    cp = rp.c
    s2p = np.nonzero((cp.plastic == 2) & (cp.w > 0))[0]       # live set 2 only (D36 zeroes the reader's old set 2)
    wb = cp.w[s2p].copy()
    post = cp.post[s2p]
    c0 = cp.sl["ca3"][0]
    rows = {}
    live = rp._live_day

    def spyd(day, by_day):
        out = live(day, by_day)
        ratio = cp.w[s2p] / wb
        mx = np.full(cp.N, -np.inf)
        mn = np.full(cp.N, np.inf)
        np.maximum.at(mx, post, ratio)
        np.minimum.at(mn, post, ratio)
        cells = np.unique(post)
        spread = float(np.max(mx[cells] - mn[cells]))
        fac = mx[cells]
        H = cp.H[cells]
        rows[str(day)] = {"max_spread_in_cell": spread, "static": bool(np.array_equal(cp.w[s2p], wb)),
                          "factor_p5_p50_p95": np.percentile(fac, [5, 50, 95]).tolist(),
                          "H_p5_p50_p95": np.percentile(H, [5, 50, 95]).tolist(),
                          "at_wcap": int(np.sum(cp.w[s2p] >= cp.wcap[s2p] - 1e-12)), "q5_calls": rp.q5_checks}
        return out
    rp._live_day = spyd
    rp.settle(K.nursery_seed()[0])
    res["C5"] = {"days": rows, "pass": bool(rows["1"]["static"] and rows["2"]["static"]
                                            and all(rows[d]["max_spread_in_cell"] <= 1e-12 for d in ("3", "4"))
                                            and all(rows[d]["at_wcap"] == 0 for d in rows))}
    # C2: counted in C4 and C5 (the runner raises a harness fault otherwise), apply_H included in C5
    res["C2"] = {"q5_calls_base": r.q5_checks, "q5_calls_pkg": rp.q5_checks, "pass": r.q5_checks > 0 and rp.q5_checks > 0}
    # C6: switch on equals switch off plus lesion("ev_plast") from construction, one plastic day
    _, h_on = day1(dict(base, **Q5))
    _, h_les = day1(base, lesion_ev=True)
    res["C6"] = {"switch_on": h_on, "lesion_ev_plast": h_les, "pass": h_on == h_les}
    # C7: guard against evoff1 (the default condition is given evoff1's lesion key for the test); version differs
    from a0 import runner as RN
    saved = dict(RN.CONDS["main"])
    RN.CONDS["main"] = dict(saved, lesion_ev_plast_from=1)
    try:
        D36.RT.RouteCircuit = D36Circuit
        D36.D36Runner(W.build(1), dict(base, **Q5), 101)
        refused = "not refused"
    except SystemExit as e:
        refused = f"refused: {e}"
    finally:
        RN.CONDS["main"] = saved
    v_new = D36.version()
    res["C7"] = {"evoff1_guard": refused, "version_new": v_new, "version_d45": "69aee544",
                 "pass": refused.startswith("refused") and not v_new.startswith("69aee544")}
    res["wall_s"] = time.perf_counter() - t0
    res["pass"] = all(res[k]["pass"] for k in ("C1", "C2", "C3", "C4", "C5", "C6", "C7"))
    print(json.dumps({k: (v["pass"] if isinstance(v, dict) else v) for k, v in res.items()}))
    return write("checks", res)


# ---------------------------------------------------------------- step 2: the D44 test with the switch (PC)
def _step2_one(seed):
    orig = Z.v2_params
    Z.v2_params = lambda **o: orig(**dict(o, **Q5))
    Q.OUT = OUT
    try:
        o = Q.run_pilot(seed, True, full=True, tag=f"step2_pilot_s{seed}")
    finally:
        Z.v2_params = orig
    return str(seed), {k: o[k] for k in ("closed_on_day", "days_run", "hist")}


def step2(procs=2):
    with Pool(procs) as pool:
        rows = dict(pool.map(_step2_one, [104, 105, 106, 107]))
    gate = all(rows[s]["closed_on_day"] is not None for s in ("104", "105"))
    print(json.dumps({"gate_104_105": gate, **{s: v["closed_on_day"] for s, v in rows.items()}}))
    return write("step2", {"rows": rows, "gate_104_105_close_by_S8": gate, "pass": gate})


# ---------------------------------------------------------------- step 3 jobs (neura-1)
def job(kind, seed, scale=1.0):
    OUT.mkdir(parents=True, exist_ok=True)
    if kind == "r6a":
        days_extra = dict(Q5)
        return P45.run_job(seed, scale, extra=days_extra, out_dir=OUT, tag_prefix="r6a_q10_q5")
    r_on = json.loads((ROOT / "a0" / "params_d41_s10c.json").read_text(encoding="utf-8"))["d36_r_on"]
    pf = D41.s10c_params(r_on, scale)
    pfun = lambda *a, **k: dict(pf(*a, **k), **Q5)  # noqa: E731
    if kind == "t1":
        return D39.run_job("s10c", seed, scale, pfun=pfun, out=OUT)
    D36.d36_params = pfun
    res = R5.world_days(seed, d36=True)
    tag = f"world_s{seed}" + ("_smoke" if scale != 1.0 else "")
    return write(tag, res)


def evaluate3(d41_dir, d45_dir):
    rows = {}
    for s in (109, 110):
        f = OUT / f"s10c_s{s}.json"
        g = OUT / f"world_s{s}.json"
        ref = Path(d41_dir) / f"s10c_s{s}.json"
        if f.exists():
            x = json.loads(f.read_text(encoding="utf-8"))
            y = json.loads(ref.read_text(encoding="utf-8")) if ref.exists() else {}
            wd = json.loads(g.read_text(encoding="utf-8"))["days"] if g.exists() else []
            m = x["median_rule_hz"]
            rows[f"t1_{s}"] = {"rule_median_hz": m, "IN": bool(m is not None and 5.0 <= m <= 7.0),
                               "d41_rule_median_hz": y.get("median_rule_hz"),
                               "change_hz": (m - y["median_rule_hz"]) if y.get("median_rule_hz") is not None else None,
                               "T2_ens_mean_hz": [d["ens_mean_hz"] for d in wd], "T2": bool(wd) and all(0.5 <= d["ens_mean_hz"] <= 2.0 for d in wd),
                               "T3_share": [d["share"] for d in wd], "T3": bool(wd) and all(d["share"] <= 0.50 for d in wd)}
    for s in (111, 112, 113, 114):
        f = OUT / f"r6a_q10_q5_s{s}.json"
        if not f.exists():
            continue
        x = json.loads(f.read_text(encoding="utf-8"))
        ref = Path(d45_dir) / f"r6a_q10_s{s}.json"
        y = json.loads(ref.read_text(encoding="utf-8")) if ref.exists() else {}
        g = (x.get("smoke_gate") or {}).get("c_cue_mean_day4_vs_day2") or {}
        rows[f"r6a_{s}"] = {"filters_days_1_2_pass": x["filters"]["pass"], "filters_all_4_days_report": x["filters_all_days_report"]["pass"],
                            "gate_c_report": g, "cue_mean": x["cue_mean"], "ens_other": x["ens_other"],
                            "rates": [{k: r_.get(k) for k in ("day", "ca3", "ca3i")} for r_ in x["rates"]],
                            "sets": x["set_w_over_w_start_p5_p50_p95_by_day"], "rate_over_r0": x["rate_over_r0_by_day"],
                            "d45_cue_mean": y.get("cue_mean"), "d45_ens_other": y.get("ens_other")}
    gate = all(rows[k]["filters_days_1_2_pass"] for k in rows if k.startswith("r6a_")) and \
        all(rows[f"t1_{s}"]["T2"] and rows[f"t1_{s}"]["T3"] for s in (109, 110) if f"t1_{s}" in rows)
    res = {"label": "D46 step 3, build check, not a result", "rows": rows, "gated_pass": bool(gate)}
    print(json.dumps({"gated_pass": gate}))
    return write("evaluate3", res)


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("checks")
    s2 = sub.add_parser("step2")
    s2.add_argument("--procs", type=int, default=2)
    j = sub.add_parser("job")
    j.add_argument("--kind", choices=("t1", "world", "r6a"), required=True)
    j.add_argument("--seed", type=int, required=True)
    j.add_argument("--scale", type=float, default=1.0)
    e = sub.add_parser("evaluate3")
    e.add_argument("--d41-dir", default=str(ROOT / "results" / "d41_cloud" / "results" / "d41"))
    e.add_argument("--d45-dir", default=str(ROOT / "results" / "d45"))
    a = ap.parse_args(argv)
    if a.cmd == "evaluate3":
        return 0 if evaluate3(a.d41_dir, a.d45_dir)["gated_pass"] else 1
    A.below_normal()
    if a.cmd == "checks":
        return 0 if checks()["pass"] else 1
    if a.cmd == "step2":
        return 0 if step2(a.procs)["pass"] else 1
    job(a.kind, a.seed, a.scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
