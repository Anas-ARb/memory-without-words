"""D47 (DEVIATIONS.md D47): set-3 pair STDP removed from the base (q6_set3_pstdp_off: set 3's wstep 0 at construction),
on top of D37 (set 1) and D46 (set 2). C1 to C6 on the PC (800 cells); step 2 (D44 test with the switches, PC); step 3
(neura-1: 3a T1-S, T2, T3 on 109 and 110 with D41's r_on; 3b the R6a form on 111 to 114 to 4 days, days 1 and 2 gated,
days 3 and 4 a declared base diagnostic, O2); step 5 (PC, after D46 step 4: i4cm+- on held-out seed 103).
Outputs results/d47/.

    python -m a0.d47 checks
    python -m a0.d47 step2
    python -m a0.d47 job --kind t1|world|r6a --seed 109 [--scale 0.01]
    python -m a0.d47 evaluate3 [--d46-dir ...]
    python -m a0.d47 step5 [--scale 0.01]
"""
from __future__ import annotations

import argparse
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
from a0 import d46 as P46, d46_step4 as S4, pkg as K, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402

OUT = ROOT / "results" / "d47"
Q5 = {"q5_set2_pstdp_off": True}
Q6 = {"q6_set3_pstdp_off": True}
Q56 = dict(Q5, **Q6)
D46_REF = ["a8e1fa461a72e21ba8bf28978ce3661beff39e514b60ed56473d88ecb66a2848",
           "94ab4fb11360aa6e118635dcef5fc8d997133bddb73ee6b7299b7c249df64d8d", 513251]   # D46 C6 switch_on
D46_VERSION = "e353a6b39aa4b7325dd2cec506b134456cc3adeae3cc2b1892d2888b4575dff6"


def write(name, res):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    return res


def _refused(make, exc=SystemExit):
    try:
        D36.RT.RouteCircuit = D36Circuit
        make()
        return "not refused"
    except exc as e:
        return f"refused: {e}"


# ---------------------------------------------------------------- C1 to C6
def checks():
    t0 = time.perf_counter()
    res = {}
    base = D36.d36_params(d37_set1_pstdp_off=True)
    # C1: switch off equals D46's base (d37 + q5) over one plastic day, seed 101
    _, h_off = P46.day1(dict(base, **Q5))
    res["C1"] = {"got": h_off, "ref": D46_REF, "pass": h_off == D46_REF}
    # C3: R4's final step, plasticity off, with the switch equals without (bit for bit)
    r4 = json.loads((D36.CHECKS / "r4.json").read_text(encoding="utf-8"))
    a = R4.one_day((101, r4["r_on"]))
    orig = D36.d36_params
    D36.d36_params = lambda *x, **k: dict(orig(*x, **k), **Q6)
    try:
        b = R4.one_day((101, r4["r_on"]))
    finally:
        D36.d36_params = orig
    res["C3"] = {"rates_equal": a["own_event_rates"] == b["own_event_rates"], "event_only_equal": a["event_only_hz"] == b["event_only_hz"]}
    res["C3"]["pass"] = all(res["C3"].values())
    # C4: base (d37 + q5 + q6), 2 lived days: every set-3 weight equals its build value after every call; set 1
    # changes (BTSP); sets 2 and 4 static
    D36.RT.RouteCircuit = D36Circuit
    world = W.build(1)
    r = D36.D36Runner(world, dict(base, **Q56), 101)
    c = r.c
    sm = {s: (c.plastic == s) for s in (1, 2, 3)}
    sm[4] = np.zeros(len(c.w), bool)
    sm[4][r.i4] = True
    w_build = c.w.copy()
    moved = {s: 0 for s in (2, 3, 4)}
    base_run = r._run

    def spy(ms, **kw):
        out = base_run(ms, **kw)
        for s in (2, 3, 4):
            if not np.array_equal(c.w[sm[s]], w_build[sm[s]]):
                moved[s] += 1
        return out
    r._run = spy
    for day in (1, 2):
        if day > 1:
            r.boundary(day - 1)
        r._live_day(day, D36.by_day_of(world))
    res["C4"] = {"calls_with_set3_moved": moved[3], "calls_with_set2_moved": moved[2], "calls_with_set4_moved": moved[4],
                 "q6_calls": r.q6_checks, "q5_calls": r.q5_checks, "d37_calls": r.d37_checks,
                 "set1_changed": bool(np.any(c.w[sm[1]] != w_build[sm[1]]))}
    res["C4"]["pass"] = bool(moved[3] == 0 and moved[2] == 0 and moved[4] == 0 and res["C4"]["set1_changed"]
                             and r.q6_checks > 0)
    # C5: pkg_v2 + switches, S1 to S4: set 3 static S1, S2; one factor per CA3 cell on S3, S4 (spread at most 1e-12)
    rp = Z.new_runner(W.build(1), Z.v2_params(pkg_settle_max_days=4, **Q56), 101)
    cp = rp.c
    s3p = np.nonzero((cp.plastic == 3) & (cp.w > 0))[0]       # live synapses only
    wb = cp.w[s3p].copy()
    post = cp.post[s3p]
    rows = {}
    live = rp._live_day

    def spyd(day, by_day):
        out = live(day, by_day)
        ratio = cp.w[s3p] / wb
        mx = np.full(cp.N, -np.inf)
        mn = np.full(cp.N, np.inf)
        np.maximum.at(mx, post, ratio)
        np.minimum.at(mn, post, ratio)
        cells = np.unique(post)
        fac = mx[cells]
        rows[str(day)] = {"max_spread_in_cell": float(np.max(mx[cells] - mn[cells])),
                          "static": bool(np.array_equal(cp.w[s3p], wb)),
                          "factor_p5_p50_p95": np.percentile(fac, [5, 50, 95]).tolist(),
                          "H_p5_p50_p95": np.percentile(cp.H[cells], [5, 50, 95]).tolist(),
                          "factor_minus_H_max_abs": float(np.max(np.abs(fac - cp.H[cells]))),
                          "at_wcap_report": int(np.sum(cp.w[s3p] >= cp.wcap[s3p] - 1e-12)), "q6_calls": rp.q6_checks}
        return out
    rp._live_day = spyd
    rp.settle(K.nursery_seed()[0])
    res["C5"] = {"days": rows, "pass": bool(rows["1"]["static"] and rows["2"]["static"]
                                            and all(rows[d]["max_spread_in_cell"] <= 1e-12 for d in ("3", "4")))}
    # C2: counted in C4 and C5 (the runner raises a harness fault otherwise), apply_H included in C5
    res["C2"] = {"q6_calls_base": r.q6_checks, "q6_calls_pkg": rp.q6_checks, "pass": r.q6_checks > 0 and rp.q6_checks > 0}
    # C6: guards. L-N refusal; version differs from D46; D37, D45, D46 checks still hold (refusals and faults)
    g = {"lesion_L_N_refused": _refused(lambda: D36.D36Runner(W.build(1), dict(base, **Q56, lesion_L_N=True), 101))}
    g["d45_finite_tau_o1"] = _refused(lambda: D36.D36Runner(W.build(1), X.base(new=True, q10_set4_static=True, **Q56), 101))
    g["d45_pkg_o1_false"] = _refused(lambda: D36.D36Runner(W.build(1), X.base(new=True, q10_set4_static=True, pkg_o1=False, **Q56), 101))
    from a0 import runner as RN
    saved = dict(RN.CONDS["main"])
    RN.CONDS["main"] = dict(saved, lesion_ev_plast_from=1)
    try:
        g["d46_evoff1"] = _refused(lambda: D36.D36Runner(W.build(1), dict(base, **Q56), 101))
    finally:
        RN.CONDS["main"] = saved
    for nm, key, s in (("d37_fault", "d37", 1), ("d46_fault", "q5", 2), ("d47_fault", "q6", 3)):
        D36.RT.RouteCircuit = D36Circuit
        rb = D36.D36Runner(W.build(1), X.raw(**X.OFF, d37_set1_pstdp_off=True, q10_set4_static=True, **Q56), 101)
        rb.c.wstep[rb.c.plastic == s] = 1e-3
        try:
            rb._run(1.0, plastic=False)
            g[nm] = "not refused"
        except A.HarnessFault as e:
            g[nm] = f"refused: {e}"
    rb = D36.D36Runner(W.build(1), X.raw(**X.OFF, d37_set1_pstdp_off=True, q10_set4_static=True, **Q56), 101)
    rb.c.p["istdp_eta"] = 0.0616
    try:
        rb._run(1.0, plastic=False)
        g["d45_fault"] = "not refused"
    except A.HarnessFault as e:
        g["d45_fault"] = f"refused: {e}"
    v_new = D36.version()
    res["C6"] = {**g, "version_new": v_new, "version_d46": D46_VERSION,
                 "pass": all(str(v).startswith("refused") for v in g.values()) and v_new != D46_VERSION}
    res["wall_s"] = time.perf_counter() - t0
    res["pass"] = all(res[k]["pass"] for k in ("C1", "C2", "C3", "C4", "C5", "C6"))
    print(json.dumps({k: (v["pass"] if isinstance(v, dict) else v) for k, v in res.items()}))
    return write("checks", res)


# ---------------------------------------------------------------- step 2: the D44 test with the switches (PC)
def _step2_one(seed):
    orig = Z.v2_params
    Z.v2_params = lambda **o: orig(**dict(o, **Q56))
    Q.OUT = OUT
    try:
        o = Q.run_pilot(seed, True, full=True, tag=f"step2_pilot_s{seed}")
    finally:
        Z.v2_params = orig
    return str(seed), {k: o[k] for k in ("closed_on_day", "days_run", "hist")}


def step2(procs=2):
    with Pool(procs) as pool:
        rows = dict(pool.map(_step2_one, [104, 105, 106, 107]))
    ref = json.loads((ROOT / "results" / "d46" / "step2.json").read_text(encoding="utf-8"))["rows"]
    gate = all(rows[s]["closed_on_day"] is not None for s in ("104", "105"))
    paired = {s: {"d47": rows[s]["closed_on_day"], "d46": ref[s]["closed_on_day"]} for s in rows}
    print(json.dumps({"gate_104_105": gate, "closed": paired}))
    return write("step2", {"rows": rows, "closed_d47_vs_d46": paired, "gate_104_105_close_by_S8": gate, "pass": gate})


# ---------------------------------------------------------------- step 3 jobs (neura-1)
def d36a_fields():
    """Owner 2026-11-03 (A36): the D36a trigger in the R6a form, built as D41.s10c_params builds T1-S: D36_FIELDS, the
    calibrated a0/params_d36_s10c.json (R4, 800 cells), and D41's S10c r_on (a0/params_d41_s10c.json)."""
    f = dict(D36.D36_FIELDS)
    f.update(json.loads((ROOT / "a0" / "params_d36_s10c.json").read_text(encoding="utf-8")))
    f["d36_r_on"] = json.loads((ROOT / "a0" / "params_d41_s10c.json").read_text(encoding="utf-8"))["d36_r_on"]
    return f


DGE3 = {"ev_dg_k": 1, "p_ev_dg": 0.2, "w_ev_dg": 4.5, "w_ev_dgi": 0.0, "dg_rec": True}   # Item 17b E3, the DG-stage reference (audits/2026-11-08_item17b_declared.md) [MODEL-ASSUMPTION: LEC-like event input]
EVDG = {"ev_dg": True, "p_ev_dg": 0.05, "w_ev_dg": 2.7, "p_ev_dgi": 0.05, "w_ev_dgi": 2.5}   # audits/2026-11-08_item7_event_dg_declared.md


def job(kind, seed, scale=1.0, out=None, freeze=None, freeze_from=2, trigger="d18", b1r=False, mute_core=None, q6b=None, cf=None, world=1, days=4, cp=False, cp2=False, s3norm_off=False, pc1=False, bs0=False, xd=False, rp=False, iltd=False, cx=False, cellrec=False, tc=None, lean=True, noise=None, noise_seed=None, cue30=False, cap=None, member_gate=False, s2_factor=None, burst_thr=None, memory_gate=False, ref_arm=None, win_ms=None, win_n=None, rel=None, reuse_bias=None, ev_dg=False, w_dg_ca3=None, gate_leak=None, rcu=None, branch_gate=None, dg_e3=False, dg_instruct=None, dg_gate=None, w_ca3i_ca3=None, nmda=False, dend=False, dend_cap=False, hb=False, probecells=False, rmode=None, rgate=False, rgate_G=1.25, gate_pct=0.30, gate_window=40, gate_warmup=10, gate_f1=None, save_replay=False, cortex_rest=False):
    """out (D47 option A, owner 2026-11-02): another output folder for the r6a kind. freeze (redistribution diagnostic,
    owner 2026-11-03): btsp or all, from the start of day freeze_from (a0/d45.py run_job)."""
    o = Path(out) if out else OUT
    o.mkdir(parents=True, exist_ok=True)
    if (noise or noise_seed is not None) and (not lean or b1r or cellrec):
        raise SystemExit("--noise and --noise-seed need the lean path")
    lean = bool(lean and not (b1r or cellrec))          # owner 2026-11-06: lean is the wave default; these two read the 0.25 ms raster
    if kind == "r6a":
        tp = "r6a_q10_q5_q6" + (f"_frz{freeze}" if freeze else "") + ("_a36" if trigger == "d36a" else "") + ("_b1r" if b1r else "") + (f"_q6b{q6b}" if q6b else "") + (f"_cf{cf}" if cf else "") + (f"_w{world}" if world != 1 else "") + (f"_d{days}" if days != 4 else "") + ("_cp" if cp else "") + ("_cp2" if cp2 else "") + ("_s3n0" if s3norm_off else "") + ("_pc1" if pc1 else "") + ("_bs0" if bs0 else "") + ("_xd" if xd else "") + ("_rp" if rp else "") + ("_il" if iltd else "") + ("_cx" if cx else "") + ("_crec" if cellrec else "") + (f"_tc{tc}" if tc else "") + ("" if lean else "_study") + (f"_n{noise}" if noise else "") + (f"_ns{noise_seed}" if noise_seed is not None else "") + ("_c30" if cue30 else "") + (f"_cap{cap}" if cap else "") + ("_mg" if member_gate else "") + ("_mm" if memory_gate else "") + (f"_ref{ref_arm}" if ref_arm else "") + (f"_s2f{s2_factor:g}" if s2_factor else "") + (f"_bt{burst_thr:g}" if burst_thr else "") + (f"_win{win_ms}n{win_n or 1}" if win_ms else "") + (f"_rel{rel:g}" if rel else "") + (f"_rb{reuse_bias:g}" if reuse_bias else "") + ("_evdg" if ev_dg else "") + (f"_mf{w_dg_ca3:g}" if w_dg_ca3 else "") + (f"_lk{gate_leak:g}" if gate_leak is not None else "") + (f"_rcu{rcu.replace(':', '')}" if rcu else "") + (f"_bg{branch_gate.replace(':', '')}" if branch_gate else "") + ("_dge3" if dg_e3 else "") + (f"_dgi{dg_instruct.replace(':', '')}" if dg_instruct else "") + (f"_dgg{dg_gate.replace(':', '')}" if dg_gate else "") + (f"_ii{w_ca3i_ca3:g}" if w_ca3i_ca3 else "") + ("_nm" if nmda else "") + ("_dd" if dend else "") + ("c" if dend_cap else "") + ("_hb" if hb else "") + ("_pcl" if probecells else "") + (f"_rm{rmode:g}" if rmode else "") + (f"_rg{rgate_G:g}" if rgate else "") + (f"_f1c{gate_f1:g}" if gate_f1 else "") + ("_srp" if save_replay else "") + ("_crs" if cortex_rest else "")
        ex = dict(Q56, **(d36a_fields() if trigger == "d36a" else {}), **({"b1r": True} if b1r else {}), **({"q6b": True, "q6b_thr": q6b == "thr"} if q6b else {}), **({"cf": cf} if cf else {}), **({"world_id": world} if world != 1 else {}), **({"days": days} if days != 4 else {}), **({"cp": True} if cp else {}), **({"cp2": True} if cp2 else {}), **({"s3_norm_off": True} if s3norm_off else {}), **({"pc1": True} if pc1 else {}), **({"bs0": True} if bs0 else {}), **({"xd": True} if xd else {}), **({"rp": True, "q6b_rule": "binary", "xd": True, "xd_conds": ["asis"]} if rp else {}), **({"iltd": True} if iltd else {}), **({"cx": True} if cx else {}), **({"cellrec": True} if cellrec else {}), **({"tc": tc} if tc else {}), **({"lean": True} if lean else {}), **({"noise": noise} if noise else {}), **({"noise_seed": noise_seed} if noise_seed is not None else {}), **({"member_gate": True} if member_gate else {}), **({"memory_gate": True} if memory_gate else {}), **({"ref_arm": ref_arm} if ref_arm else {}), **({"s2_factor": float(s2_factor)} if s2_factor else {}), **({"burst_thr": float(burst_thr)} if burst_thr else {}), **({"cue30": True} if cue30 else {}), **({"q6b_cap": float(cap)} if cap else {}), **({"q6b_win_ms": int(win_ms), "q6b_win_n": int(win_n or 1)} if win_ms else {}), **({"q6b_rel": float(rel)} if rel else {}), **({"reuse_bias": float(reuse_bias)} if reuse_bias else {}), **(EVDG if ev_dg else {}), **({"w_dg_ca3": float(w_dg_ca3)} if w_dg_ca3 else {}), **({"gate_leak": float(gate_leak)} if gate_leak is not None else {}), **({"rcu": rcu} if rcu else {}), **({"branch_gate": branch_gate} if branch_gate else {}), **(dict(EVDG, **DGE3) if dg_e3 else {}), **({"dg_instruct": dg_instruct} if dg_instruct else {}), **({"dg_gate": dg_gate} if dg_gate else {}), **({"w_ca3i_ca3": float(w_ca3i_ca3)} if w_ca3i_ca3 else {}), **({"nmda": True} if nmda else {}), **({"dend": True} if dend else {}), **({"dend_cap": True} if dend_cap else {}), **({"hb": True} if hb else {}), **({"probecells": True} if probecells else {}), **({"rmode": float(rmode)} if rmode else {}), **({"rgate": True, "rgate_G": float(rgate_G), "gate_pct": float(gate_pct), "gate_window": int(gate_window), "gate_warmup": int(gate_warmup)} if rgate else {}), **({"gate_f1": float(gate_f1)} if gate_f1 else {}), **({"save_replay": True} if save_replay else {}), **({"cortex_rest": True} if cortex_rest else {}))
        return P45.run_job(seed, scale, extra=ex, out_dir=o, tag_prefix=tp, freeze=freeze, freeze_from=freeze_from, mute_core=mute_core)
    r_on = json.loads((ROOT / "a0" / "params_d41_s10c.json").read_text(encoding="utf-8"))["d36_r_on"]
    pf = D41.s10c_params(r_on, scale)
    pfun = lambda *a, **k: dict(pf(*a, **k), **Q56)  # noqa: E731
    if kind == "t1":
        return D39.run_job("s10c", seed, scale, pfun=pfun, out=OUT)
    D36.d36_params = pfun
    res = R5.world_days(seed, d36=True)
    tag = f"world_s{seed}" + ("_smoke" if scale != 1.0 else "")
    return write(tag, res)


def evaluate3(d46_dir):
    rows = {}
    d46 = Path(d46_dir)
    for s in (109, 110):
        f, g = OUT / f"s10c_s{s}.json", OUT / f"world_s{s}.json"
        if not f.exists():
            continue
        x = json.loads(f.read_text(encoding="utf-8"))
        y = json.loads((d46 / f"s10c_s{s}.json").read_text(encoding="utf-8"))
        wd = json.loads(g.read_text(encoding="utf-8"))["days"] if g.exists() else []
        m, m46 = x["median_rule_hz"], y.get("median_rule_hz")
        rows[f"t1_{s}"] = {"rule_median_hz": m, "IN": bool(m is not None and 5.0 <= m <= 7.0), "d46_rule_median_hz": m46,
                           "change_hz": (m - m46) if (m is not None and m46 is not None) else None,
                           "T2_ens_mean_hz": [d["ens_mean_hz"] for d in wd], "T2": bool(wd) and all(0.5 <= d["ens_mean_hz"] <= 2.0 for d in wd),
                           "T3_share": [d["share"] for d in wd], "T3": bool(wd) and all(d["share"] <= 0.50 for d in wd)}
    for s in (111, 112, 113, 114):
        f = OUT / f"r6a_q10_q5_q6_s{s}.json"
        if not f.exists():
            continue
        x = json.loads(f.read_text(encoding="utf-8"))
        y = json.loads((d46 / f"r6a_q10_q5_s{s}.json").read_text(encoding="utf-8"))
        g = (x.get("smoke_gate") or {}).get("c_cue_mean_day4_vs_day2") or {}
        ca3 = {r_["day"]: r_.get("ca3") for r_ in x["rates"]}
        p7 = all(ca3.get(d) is not None and abs(ca3[d] / ca3[2] - 1.0) <= 0.15 for d in (3, 4)) if ca3.get(2) else None
        rows[f"r6a_{s}"] = {"filters_days_1_2_pass": x["filters"]["pass"], "filters_all_4_days_report": x["filters_all_days_report"]["pass"],
                            "gate_c_report": g, "cue_mean": x["cue_mean"], "ens_other": x["ens_other"],
                            "rates": [{k: r_.get(k) for k in ("day", "ca3", "ca3i")} for r_ in x["rates"]],
                            "P7_no_runaway_days_3_4_within_15pct_of_day_2": p7,
                            "sets": x["set_w_over_w_start_p5_p50_p95_by_day"], "rate_over_r0": x["rate_over_r0_by_day"],
                            "d46_cue_mean": y.get("cue_mean"), "d46_ens_other": y.get("ens_other"),
                            "d46_rates": [{k: r_.get(k) for k in ("day", "ca3", "ca3i")} for r_ in y["rates"]],
                            "d46_gate_c_report": (y.get("smoke_gate") or {}).get("c_cue_mean_day4_vs_day2")}
    gate = all(rows[k]["filters_days_1_2_pass"] for k in rows if k.startswith("r6a_")) and \
        all(rows[f"t1_{s}"]["T2"] and rows[f"t1_{s}"]["T3"] for s in (109, 110) if f"t1_{s}" in rows)
    n_ok = sum(k.startswith("r6a_") for k in rows) == 4 and sum(k.startswith("t1_") for k in rows) == 2
    res = {"label": "D47 step 3, build check, not a result", "rows": rows, "complete": n_ok, "gated_pass": bool(gate and n_ok)}
    print(json.dumps({"gated_pass": res["gated_pass"], "complete": n_ok}))
    return write("evaluate3", res)


# ---------------------------------------------------------------- option A (owner 2026-11-02): confirmation, declared diagnostic under D45
OPT_A = tuple(range(115, 123))


def evaluate_a(d):
    """Seeds 115 to 122, D47 R6a form, 4 days. Runaway as D47 P7 (CA3 day 3 or 4 more than 15% from day 2, or a
    missing day). Gate (c) as D13 smoke_gates. Report only; predictions on record: 0 of 8 runaways (P 0.7), gate (c)
    fails on at least 6 of 8 (P 0.8)."""
    d = Path(d)
    rows = {}
    for s in OPT_A:
        f = d / f"r6a_q10_q5_q6_s{s}.json"
        if not f.exists():
            rows[str(s)] = {"missing": True}
            continue
        x = json.loads(f.read_text(encoding="utf-8"))
        ca3 = {r_["day"]: r_.get("ca3") for r_ in x["rates"]}
        ok = all(ca3.get(k) is not None for k in (2, 3, 4)) and all(abs(ca3[k] / ca3[2] - 1.0) <= 0.15 for k in (3, 4))
        mx = {r_["day"]: r_.get("max1s_ca3") for r_ in x["rates"]}
        # owner 2026-11-02: over 15% with the peak 1-s rate under 2x the seed's own day-2 peak (control) is a drift, not a runaway
        ctl = mx.get(2)
        pk1 = max((mx[k] for k in (3, 4) if mx.get(k) is not None), default=None)
        drift = bool(not ok and ctl and pk1 is not None and pk1 < 2.0 * ctl)
        g = (x.get("smoke_gate") or {}).get("c_cue_mean_day4_vs_day2") or {}
        rows[str(s)] = {"runaway": bool(not ok and not drift), "p7_over_15pct": not ok, "drift_not_runaway": drift,
                        "peak_ca3_daily_hz": max(v for v in ca3.values() if v is not None),
                        "peak_ca3_1s_hz": max(v for v in mx.values() if v is not None), "control_day2_1s_hz": ctl,
                        "ca3_by_day": ca3, "max1s_ca3_by_day": mx,
                        "gate_c_pass": bool(g.get("pass")), "gate_c": g, "cue_mean": x["cue_mean"], "ens_other": x["ens_other"],
                        "filters_days_1_2_pass": x["filters"]["pass"], "hn1_pass": (x.get("hn1_percell") or {}).get("pass")}
    have = [v for v in rows.values() if not v.get("missing")]
    n_run = sum(v["runaway"] for v in have)
    n_drift = sum(v["drift_not_runaway"] for v in have)
    n_gc_fail = sum(not v["gate_c_pass"] for v in have)
    res = {"label": "D47 option A, declared diagnostic under D45, report only", "rows": rows, "n": len(have),
           "runaways": n_run, "drifts_over_15pct_not_runaway": n_drift, "gate_c_fails": n_gc_fail,
           "rule": "runaway = CA3 day 3 or 4 more than 15% from day 2 (D47 P7) and peak 1-s CA3 on days 3-4 at or over 2x day 2's",
           "pred_0_runaways_P0.7": "MATCHED" if (len(have) == 8 and n_run == 0) else "MISSED",
           "pred_gate_c_fails_ge6_P0.8": "MATCHED" if n_gc_fail >= 6 else "MISSED",
           "hn1_all_pass": all(v["hn1_pass"] for v in have)}
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}))
    (d / "evaluate_a.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    return res


# ---------------------------------------------------------------- step 5: i4cm+- on held-out 103 (PC, after D46 step 4)
def step5(scale=1.0):
    orig = S4.params
    S4.params = lambda scale=1.0: dict(orig(scale), **Q6)
    S4.OUT = OUT / "step5"
    h0 = S4.STEP["i4cm"]
    S4.STEP["i4cm"] = 0.05            # D46 step 4 re-declared (owner 2026-11-02): step 5 follows it at +-0.05
    try:
        out = S4.job(103, "i4cm", scale)
    finally:
        S4.params = orig
        S4.STEP["i4cm"] = h0
    if scale != 1.0:
        return out
    Tw = 72.4
    fl = out["runs"]["i4cm+"]["ms"] / 1000.0 / Tw
    gi = float(np.mean(-S4._sec(np.asarray(out["runs"]["i4cm+"]["ca3_counts"]), np.asarray(out["runs"]["i4cm-"]["ca3_counts"]), fl,
                                out["step"])))
    a4 = json.loads((ROOT / "results" / "d46" / "step4b" / "analysis.json").read_text(encoding="utf-8"))
    g4 = a4["per_seed"]["103"]["G_I_pop"]
    k4, k6 = a4["kappa_pop"] * g4, a4["kappa_pop"] * gi
    ratio = k6 / k4
    res = {"label": "D47 step 5, gains check on the Q6 base, held-out seed 103, i4cm+- only",
           "G_I_pop_103_q6": gi, "G_I_pop_103_step4": g4, "K_pop_103_q6": k6, "K_pop_103_step4": k4, "ratio": ratio,
           "P10_within_20pct": bool(0.8 <= ratio <= 1.2), "complete": bool(out.get("complete")),
           "pass": bool(out.get("complete") and 0.8 <= ratio <= 1.2)}
    print(json.dumps(res))
    return write("step5", res)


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
    j.add_argument("--out", default=None)
    j.add_argument("--freeze", choices=("btsp", "all", "norm"), default=None)
    j.add_argument("--freeze-from", type=int, default=2)
    j.add_argument("--trigger", choices=("d18", "d36a"), default="d18")
    j.add_argument("--b1r", action="store_true")
    j.add_argument("--mute-core", choices=("d36a", "test"), default=None)
    j.add_argument("--q6b", choices=("thr", "nothr"), default=None)
    j.add_argument("--cf", choices=("g66", "g37", "g1", "g66d34", "g66d50"), default=None)
    j.add_argument("--world", type=int, default=1)
    j.add_argument("--days", type=int, default=4)
    j.add_argument("--cp", action="store_true")
    j.add_argument("--cp2", action="store_true")
    j.add_argument("--s3norm-off", action="store_true")
    j.add_argument("--nmda", action="store_true")                 # Item 52 NMDA-like recurrent term (a0/kernel_nmda.py)
    j.add_argument("--dend", action="store_true")                 # Item 53 CA3 branch spikes (a0/kernel_dend.py)
    j.add_argument("--dend-cap", action="store_true")             # Item 55: --dend with each synapse capped at w_start on a branch
    j.add_argument("--hb", action="store_true")                   # Item 58: set-3 sum normalisation cut taken from unpaired inputs first (a0/hb.py)
    j.add_argument("--probecells", action="store_true")           # Item 61 (save only): per-cell core counts at every place in the pc1 f = 0 probe
    j.add_argument("--rmode", type=float, default=None)            # Item 64: oracle recall state, set-3 (CA3 E-to-E) weights x G in cue trials and a state-on place probe
    j.add_argument("--rgate", action="store_true")                # Item 67: monitor-gated recall state (a0/cue30.py)
    j.add_argument("--G", dest="rgate_G", type=float, default=1.25)
    j.add_argument("--gate-pct", type=float, default=0.30)
    j.add_argument("--gate-window", type=int, default=40)
    j.add_argument("--gate-warmup", type=int, default=10)
    j.add_argument("--gate-f1", type=float, default=None)          # Item 67e: F1 ceiling multiplier (own history), needs --rgate
    j.add_argument("--save-replay", action="store_true")          # Item 68 A: save recall-time CA3 activity (needs --rgate)
    j.add_argument("--cortex-rest", action="store_true")          # Item 69: disinhibited rest replay on a copy after each night
    j.add_argument("--pc1", action="store_true")
    j.add_argument("--bs0", action="store_true")
    j.add_argument("--xd", action="store_true")
    j.add_argument("--rp", action="store_true")
    j.add_argument("--iltd", action="store_true")
    j.add_argument("--cx", action="store_true")
    j.add_argument("--cellrec", action="store_true")
    j.add_argument("--tc", choices=("s3", "s34"), default=None)
    j.add_argument("--noise", choices=("zig",), default=None, help="live mode noise; not the exact stream")
    j.add_argument("--cap", type=int, default=None, help="within-memory Q6b cap as a multiple of w_start (default 4)")
    j.add_argument("--member-gate", action="store_true", help="MG diagnostic: a plateau raises only inputs from members of this visit's memories")
    j.add_argument("--win-ms", type=int, default=None, help="R1 diagnostic: pre spikes counted within this many ms of the plateau (owner 2026-11-07)")
    j.add_argument("--win-n", type=int, default=None, help="R1: at least this many spikes in the window (default 1)")
    j.add_argument("--rel", type=float, default=None, help="R2 diagnostic: trace at least rel x the post cell's strongest input")
    j.add_argument("--ref-arm", choices=("g66", "g37", "g1", "g66d34", "g66d50"), default=None, help="reference cores for cue30 and PC1 from this arm (default g66, or the arm itself for g66d34)")
    j.add_argument("--reuse-bias", type=float, default=None, help="owner queue 2026-11-08: schedule variant, recently plateaued cells (any memory, tau 6 h) are B x more likely to be picked; off by default")
    j.add_argument("--ev-dg", action="store_true", help="EVDG phase 1 (owner queue 2026-11-08 Item 7): event cells (ELI) to DG and DGI, fixed")
    j.add_argument("--w-dg-ca3", type=float, default=None, help="mossy weight override (Item 7 main test: 25 model, 59 sized from 9.6 mV)")
    j.add_argument("--w-ca3i-ca3", type=float, default=None, help="Item 22b: CA3i to CA3 weight override (model 3.0; 22b uses 4.5 = x 1.5)")
    j.add_argument("--dg-gate", default=None, help="Item 20: DG-tag gate, hard or soft:G (needs --dg-instruct)")
    j.add_argument("--dg-instruct", default=None, help="Item 19b: DG-instructed plateau choice, dose or core:F (needs --dg-e3)")
    j.add_argument("--dg-e3", action="store_true", help="Item 17b E3 DG stage: event input to DG from 1 of 9 groups per granule cell, no event-to-DGI path, per-visit DG counts kept")
    j.add_argument("--branch-gate", default=None, help="BG (owner queue 2026-11-08 Item 14b): K:alloc, K:random or K:shuffle; branch gate with allocated ownership, replaces the memory gate [MODEL-ASSUMPTION: context given]")
    j.add_argument("--rcu", choices=("A:bite", "A:danger", "C:bite", "C:danger", "P:bite", "P:danger", "I:bite", "I:danger", "B:bite", "B:danger"), default=None, help="RCU (owner queue 2026-11-08 Item 13 line 8): one recall with plasticity on before the last day's probes; A recall plateaus on recruited cells [ORACLE gate], C control; line 8b: P plateaus at the D36a chance, I = A plus iLTD")
    j.add_argument("--gate-leak", type=float, default=None, help="LEAK (owner queue 2026-11-08 Item 10): with --memory-gate, a wrong-memory input passes with probability eps (own RNG [seed, 41])")
    j.add_argument("--memory-gate", action="store_true", help="MM diagnostic: a plateau raises only inputs from cells that plateaued for the same memory at this place as the post cell")
    j.add_argument("--s2-factor", type=float, default=None, help="S2L diagnostic: a plateau multiplies set-2 inputs from active ELI groups onto the plateau cell by 1 + factor")
    j.add_argument("--burst-thr", type=float, default=None, help="S2L diagnostic: Q6b potentiation needs a near-plateau trace peak of at least this")
    j.add_argument("--cue30", action="store_true", help="target cue test: 30, 50, 70% of the core cued together")
    j.add_argument("--noise-seed", type=int, default=None, help="another noise stream, same wiring")
    j.add_argument("--study", action="store_true", help="full research path: D20, D21 and pkg.ramps reports, 4.4 GB a job")
    ea = sub.add_parser("evaluate-a")
    ea.add_argument("--dir", default=str(ROOT / "results" / "d47a"))
    e = sub.add_parser("evaluate3")
    e.add_argument("--d46-dir", default=str(ROOT / "results" / "d46"))
    s5 = sub.add_parser("step5")
    s5.add_argument("--scale", type=float, default=1.0)
    a = ap.parse_args(argv)
    if a.cmd == "evaluate-a":
        evaluate_a(a.dir)
        return 0
    if a.cmd == "evaluate3":
        return 0 if evaluate3(a.d46_dir)["gated_pass"] else 1
    A.below_normal()
    if a.cmd == "checks":
        return 0 if checks()["pass"] else 1
    if a.cmd == "step2":
        return 0 if step2(a.procs)["pass"] else 1
    if a.cmd == "step5":
        o = step5(a.scale)
        return 0 if (a.scale != 1.0 or o["pass"]) else 1
    job(a.kind, a.seed, a.scale, a.out, a.freeze, a.freeze_from, a.trigger, a.b1r, a.mute_core, a.q6b, a.cf, a.world, a.days, a.cp, a.cp2, a.s3norm_off, a.pc1, a.bs0, a.xd, a.rp, a.iltd, a.cx, a.cellrec, a.tc, not a.study, a.noise, a.noise_seed, a.cue30, a.cap, a.member_gate, a.s2_factor, a.burst_thr, a.memory_gate, a.ref_arm, a.win_ms, a.win_n, a.rel, a.reuse_bias, a.ev_dg, a.w_dg_ca3, a.gate_leak, a.rcu, a.branch_gate, a.dg_e3, a.dg_instruct, a.dg_gate, a.w_ca3i_ca3, a.nmda, a.dend or a.dend_cap, a.dend_cap, a.hb, a.probecells, a.rmode, a.rgate, a.rgate_G, a.gate_pct, a.gate_window, a.gate_warmup, a.gate_f1, a.save_replay, a.cortex_rest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
