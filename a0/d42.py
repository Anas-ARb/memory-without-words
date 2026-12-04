"""D42 (DEVIATIONS.md D42): R7 to R10, the stability package on the D37 base at 800 cells (option A), with the
report-only additions (i4 common-mode arm in R7, O1 weighting log in R10, Q7a on B01 without the package).
Base: prepare(dict(d36_params("800"), **params_pkg_800.json, d37_set1_pstdp_off=True)) on D36Runner / D36Circuit.
Outputs results/d42/ ("build check, not a result"); the R8 analysis writes results/d42/params_d42_800.json, copied to
a0/params_d42_800.json by `install` (sha256 checked). params_pkg_800.json and params_d36_800.json are not edited.

    python -m a0.d42 r69                                   # PC, gated build checks
    python -m a0.d42 gain --seed 101 --arms s+,s- [--smoke]   # R7, one job
    python -m a0.d42 fg                                    # R8 analysis (writes the new gain file)
    python -m a0.d42 install --src <fetched params file>
    python -m a0.d42 hp                                    # R9
    python -m a0.d42 settle                                # R10
    python -m a0.d42 q7a [--smoke]                         # Q7a, neura-1 (identity against R6a seed 101)
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import subprocess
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

from a0 import d36 as D36, d39 as D39, guards as G, pkg as K, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit import DT  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402

OUT = ROOT / "results" / "d42"
PF = ROOT / "a0" / "params_d42_800.json"
PF_OUT = OUT / "params_d42_800.json"
ARMS = K.ARMS + ("i4cm+", "i4cm-")
OFF = {"pkg_o1": False, "pkg_scaling": False, "pkg_handback": False, "pkg_settle": False, "r1_background": False,
       "istdp_from_day": 3, "istdp_r0_days": 2}
GAIN_KEYS = ("pkg_g_ref_s", "pkg_g_ref_i", "pkg_r_i_ref")


def raw(new=False, **over):
    """D42 item 1 composition (not yet through prepare)."""
    p = dict(D36.d36_params("800"), **json.loads(K.PARAM_FILES["800"].read_text(encoding="utf-8")),
             d37_set1_pstdp_off=True)
    if new:
        g = json.loads(PF.read_text(encoding="utf-8"))
        p.update({k: g[k] for k in GAIN_KEYS})
    p.update(over)
    return p


def base(new=False, **over):
    return K.prepare(raw(new, **over))


def pct(a, q=(5, 50, 95)):
    a = np.asarray(a, float)
    return np.percentile(a, q).tolist() if a.size else None


def set_dists(c, w_start):
    d = {}
    for s_ in (1, 2, 3):
        m = (c.plastic == s_) & (w_start > 0)
        d[str(s_)] = pct(c.w[m] / w_start[m])
    i4 = np.nonzero(c.inh4)[0]
    d["4"] = pct(c.w[i4] / w_start[i4])
    return d


class D42Runner(D36.D36Runner):
    """D36Runner plus the R10 O1 weighting log (D42 item 6): per CA3 cell, over waking plastic windows with O1 on, the
    CA3i spikes onto the cell and the held O1 error e = ln max(rbar, floor) - ln max(r*, floor)."""

    def __init__(self, world, params, seed):
        super().__init__(world, params, seed)
        c = self.c
        self.wlog = None
        c0 = c.sl["ca3"][0]
        self._pre4, self._post4 = c.pre[self.i4], c.post[self.i4] - c0
        self._n3 = c.sl["ca3"][1] - c0

    def _run(self, ms, **kw):
        c = self.c
        log = self.wlog is not None and self._waking(kw) and self.on["pkg_o1"] and self.slow_on
        if log:
            s = self.ca3
            e = np.log(np.maximum(self.rbar[s], self.rfloor)) - np.log(np.maximum(self.rstar[s], self.rfloor))
        res = super()._run(ms, **kw)
        if log:
            cnt = res[0] if isinstance(res, tuple) else res
            nI = np.bincount(self._post4, weights=cnt[self._pre4], minlength=self._n3)
            t = ms / 1000.0
            L = self.wlog
            L[0] += nI * e
            L[1] += nI
            L[2] += t * e
            L[3] += t
        return res


def new_runner(world, p, seed):
    D36.RT.RouteCircuit = D36Circuit
    return D42Runner(world, p, seed)


def write(name, res):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    return res


# ---------------------------------------------------------------- R6.9 build checks
def day1(params, cls, seed=101):
    D36.RT.RouteCircuit = D36Circuit
    world = W.build(1)
    r = cls(world, params, seed)
    r._live_day(1, D36.by_day_of(world))
    c = r.c
    return r, [r.state_hash(), hashlib.sha256(np.ascontiguousarray(c.V).tobytes()).hexdigest(), int(c.counts.sum())]


def lived(params, seed, days, settle_seed=None):
    """a0/pkg.py lived_run on D42Runner / D36Circuit."""
    world = W.build(1)
    r = new_runner(world, params, seed)
    if settle_seed is not None:
        r.settle(settle_seed)
    hs = []
    for day in range(1, days + 1):
        if day > 1:
            r.boundary(day - 1)
        rr = r._live_day(day, K.by_day_of(world))
        gp, gn = r._guard_cues(day)
        g1 = G.g1_day(rr, gp, gn, r.c)
        r._day_probes(day)
        hs.append({"day": day, "state": r.state_hash(), "V": hashlib.sha256(np.ascontiguousarray(r.c.V).tobytes()).hexdigest(),
                   "rates": {k: rr.get(k) for k in ("dg", "ca3", "ca3i", "ca1", "ev", "eci", "ca1r", "ec5")},
                   "cue_mean": g1["ca3_cue_mean"], "n_spikes": int(r.c.counts.sum()),
                   "core": hashlib.sha256(b"".join(np.ascontiguousarray(a).tobytes() for a in
                                                   (r.c.w, r.c.V, r.c.Ie, r.c.Ii, r.c.counts))).hexdigest()})
    return r, hs


def b_arm(nm):
    off = raw(**OFF)
    arms = {"off": off,
            "scaling_tauH_inf": dict(off, pkg_scaling=True, pkg_tau_h_days="inf"),
            "handback_tauH_inf": dict(off, pkg_handback=True, pkg_tau_h_days="inf"),
            "settle_0_days": dict(off, pkg_settle=True, pkg_settle_max_days=0),
            "o1_tauO1_inf": dict(off, pkg_o1=True, pkg_tau_o1_days="inf", pkg_settle=True, pkg_settle_max_days=0,
                                 istdp_from_day=1)}
    _, hs = lived(K.prepare(arms[nm]), 101, 2,
                  settle_seed=K.nursery_seed()[0] if nm in ("settle_0_days", "o1_tauO1_inf") else None)
    return nm, hs


def r69(procs=3):
    t0 = time.perf_counter()
    res = {"gen": {"d36": D36.check_gen()["pass"], "pkg": K.check_gen()["pass"]}}
    res["gen"]["pass"] = all(res["gen"].values())
    ra, ha = day1(D36.d36_params(d37_set1_pstdp_off=True), D36.D36Runner)
    rb, hb = day1(raw(**OFF), D42Runner)
    res["identity"] = {"d37": ha, "composed_switches_off": hb, "pass": ha == hb,
                       "d37_c2_calls_checked": [ra.d37_checks, rb.d37_checks]}
    with Pool(procs) as pool:
        arms = dict(pool.map(b_arm, ["off", "scaling_tauH_inf", "handback_tauH_inf", "settle_0_days", "o1_tauO1_inf"]))
    core = lambda hs: [{k: d[k] for k in ("day", "V", "rates", "cue_mean", "n_spikes", "core")} for d in hs]  # noqa: E731
    okb = all(arms[nm] == arms["off"] for nm in arms if nm not in ("off", "o1_tauO1_inf")) and \
        core(arms["o1_tauO1_inf"]) == core(arms["off"])
    res["b_prime"] = {"arms": arms, "pass": bool(okb)}
    py = sys.executable
    d35 = {}
    for nm, args in (("a1_B", ["check-a1", "--arm", "B"]), ("a1_T", ["check-a1", "--arm", "T"]), ("a2", ["check-a2"]),
                     ("b", ["check-b"])):
        p_ = subprocess.run([py, "-m", "a0.pkg", *args], cwd=ROOT, capture_output=True, text=True)
        d35[nm] = {"exit": p_.returncode, "tail": p_.stdout[-400:] + p_.stderr[-400:]}
    res["d35_version"] = {**d35, "pass": all(v["exit"] == 0 for v in d35.values())}
    res["wall_s"] = time.perf_counter() - t0
    res["pass"] = bool(res["gen"]["pass"] and res["identity"]["pass"] and okb and res["d35_version"]["pass"])
    return write("r69", res)


# ---------------------------------------------------------------- R7 (f') and the i4 common-mode arm
def gain_run(seed, arms, smoke=False):
    """a0/pkg.py gain_run on the D42 base; arm i4cm+- scales every CA3 cell's set 4 (report-only)."""
    ns, _ = K.nursery_seed()
    p = base(pkg_gain_measure=True)
    if smoke:
        p = A.apply_time_scale(0.02, p)
    r = new_runner(W.build(1), p, seed)
    t0 = time.perf_counter()
    r.enter_nursery(ns)
    c = r.c
    w_start = c.w.copy()
    r._live_day(1, r.day_moments)
    s = r.ca3
    wk = r._wake[1]
    rstar = wk[0] / (wk[1] / 1000.0)
    n3 = s.stop - s.start
    sel = np.sort(np.random.default_rng([seed, 34]).choice(n3, n3 // 10, replace=False)) + s.start
    ens = sorted(set(np.concatenate([np.asarray(e) for e in c.ev_ca3]).tolist()))
    c4 = c.sl["ca3i"][0]
    pre4, post4 = c.pre[r.i4], c.post[r.i4]
    plat = set()
    for x in r.sched_log:
        plat |= {int(k) for k in x["scheduled"]}
    s1 = np.nonzero((c.plastic == 1) & np.isin(c.post, list(plat)))[0] if plat else np.zeros(0, int)
    out = {"seed": seed, "nursery_seed": ns, "sel": (sel - s.start).tolist(), "rstar_S1": rstar.tolist(),
           "ens": [int(x - s.start) for x in ens], "runs": {}, "version": K.version(), "R": K.R_REPS,
           "set4_pre_by_post": {str(int(i - s.start)): (pre4[post4 == i] - c4).tolist() for i in sel},
           "w4_mean_by_post": {str(int(i - s.start)): float(c.w[r.i4][post4 == i].mean()) for i in sel},
           "sets_after_S1_p5_p50_p95": set_dists(c, w_start), "n_plateau_cells_S1": len(plat),
           "plateau_set1_p99_max": [float(np.percentile(c.w[s1] / w_start[s1], 99)), float(np.max(c.w[s1] / w_start[s1]))]
           if len(s1) else None}
    in_sel = np.isin(c.post, sel)
    m4 = np.zeros(len(c.w), bool)
    m4[r.i4] = True
    for nm in arms:
        cnt3, cnti, ms = np.zeros(n3), np.zeros(c.sl["ca3i"][1] - c4), 0.0
        for j in range(1 if smoke else K.R_REPS):
            q = copy.deepcopy(r)
            cq = q.c
            cq.rng = np.random.default_rng([seed, 35, j])
            q.rng = np.random.default_rng([seed, 35, j])
            fct = math.exp(0.1) if nm.endswith("+") else math.exp(-0.1)
            if nm.startswith("i4cm"):
                cq.w[m4] *= fct
            elif nm.startswith("s"):
                cq.w[cq.sc_mask & in_sel] *= fct
            elif nm.startswith("all"):
                cq.w[cq.sc_mask] *= fct
            else:
                cq.w[m4 & in_sel] *= fct
            q.plastic = False
            q._sleep = lambda day: None
            q.measure = [np.zeros(cq.N), 0.0]
            q._live_day(2, q.day_moments)
            cnt3 += q.measure[0][s]
            cnti += q.measure[0][slice(*cq.sl["ca3i"])]
            ms += q.measure[1]
            print(json.dumps({"seed": seed, "arm": nm, "rep": j, "wall_s": round(time.perf_counter() - t0, 1)}), flush=True)
        out["runs"][nm] = {"ca3_counts": cnt3.tolist(), "ca3i_counts": cnti.tolist(), "ms": ms}
    out["d37_c2_calls_checked"] = r.d37_checks
    tag = ("smoke_" if smoke else "") + f"f2_s{seed}_" + "_".join(a.replace("+", "p").replace("-", "m") for a in arms)
    write(tag, out)
    return out


# ---------------------------------------------------------------- R8 (g') analysis
def load_f2(seed):
    runs, meta = {}, None
    for fp in sorted(OUT.glob(f"f2_s{seed}_*.json")):
        d = json.loads(fp.read_text(encoding="utf-8"))
        runs.update(d["runs"])
        meta = d
    if set(runs) != set(ARMS):
        raise SystemExit(f"R7: seed {seed} has arms {sorted(runs)}")
    return meta, runs


def sec(a, b):
    return (math.log(a) - math.log(b)) / 0.2 if a > 0 and b > 0 else float("nan")


def cells_f2(seed):
    meta, runs = load_f2(seed)
    C_ = {k: np.asarray(v["ca3_counts"]) for k, v in runs.items()}
    rate_i = sum(np.asarray(runs[a]["ca3i_counts"]) for a in K.ARMS) / (sum(runs[a]["ms"] for a in K.ARMS) / 1000.0)
    gcm = [sec(a, b) for a, b in zip(C_["all+"], C_["all-"])]
    gicm = [-sec(a, b) for a, b in zip(C_["i4cm+"], C_["i4cm-"])]
    ens = set(meta["ens"])
    per = []
    for i in meta["sel"]:
        pre = meta["set4_pre_by_post"][str(i)]
        per.append({"seed": seed, "cell": i, "ens": i in ens, "G_s": sec(C_["s+"][i], C_["s-"][i]),
                    "G_I": -sec(C_["i4+"][i], C_["i4-"][i]), "r_I": float(rate_i[pre].mean()) if pre else 0.0,
                    "rstar": float(meta["rstar_S1"][i]), "w4": meta["w4_mean_by_post"][str(i)]})
    return per, gcm, gicm, meta


def t_max():
    import cpm.run as CR
    out = {}
    for nm, w in (("world1", W.build(1)), ("nursery", W.build(K.nursery_seed()[0]))):
        vis = [CR.window_ms(m.dwell_min) for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN
               and not ("sleep" in m.events and m.place == w["home"])]
        out[nm] = {"visit_max_ms": max(vis), "cue_ms": CR.CUE_MS}
    return max(max(v["visit_max_ms"], v["cue_ms"]) for v in out.values()) / 1000.0, out


def fg():
    """a0/pkg.py check_fg on the R7 files (D35 limits), plus the report-only common-mode set-4 gain."""
    Tw = 72.4
    tmax, tm = t_max()
    ref, gcm, gicm, sets = [], [], [], {}
    for s_ in (101, 102):
        p_, g_, gi_, meta = cells_f2(s_)
        ref += p_
        gcm += g_
        gicm += gi_
        sets[str(s_)] = meta["sets_after_S1_p5_p50_p95"]
    a = lambda x: np.array(x, float)  # noqa: E731
    Gs, Gc = a([x["G_s"] for x in ref]), a(gcm)
    G_ref_S = float(max(np.nanpercentile(Gs, 90), np.nanmedian(Gc)))
    r_ref = float(np.median([x["r_I"] for x in ref]))
    GIn = a([x["G_I"] * x["r_I"] / r_ref for x in ref])
    G_ref_I = float(np.nanpercentile(GIn, 90))
    q = lambda v: [float(np.nanpercentile(v, z)) for z in (10, 50, 90)]  # noqa: E731
    held, _, gi_h, meta_h = cells_f2(103)
    sets["103"] = meta_h["sets_after_S1_p5_p50_p95"]
    for x in held:
        x["K_S"] = x["G_s"] / (G_ref_S * 2.0)
        x["K_O1"] = x["G_I"] * (x["r_I"] / r_ref) / (G_ref_I * 1.0)
        x["K"] = x["K_S"] + x["K_O1"]
        x["K_tauO1_0.5"] = x["K_S"] + 2.0 * x["K_O1"]
    res = {"label": "D42 R7 and R8, build check, not a result", "t_max_s": tmax, "t_max_detail": tm,
           "G_ref_S": G_ref_S, "G_ref_I": G_ref_I, "r_I_ref": r_ref,
           "ref_G_single_p10_med_p90": q(Gs), "ref_G_common_mode_p10_med_p90": q(Gc),
           "ref_G_I_norm_p10_med_p90": q(GIn),
           "ref_undefined": {"G_s": int(np.isnan(Gs).sum()), "G_I": int(np.isnan(GIn).sum()), "n": len(ref),
                             "common_mode": int(np.isnan(Gc).sum()), "n_cm": len(Gc)},
           "ref_G_I_median_ens_other": [float(np.nanmedian([x["G_I"] for x in ref if x["ens"]])),
                                        float(np.nanmedian([x["G_I"] for x in ref if not x["ens"]]))],
           "report_i4_common_mode_G_I_p10_med_p90": {"ref_101_102": q(a(gicm)), "held_103": q(a(gi_h))},
           "sets_after_S1_p5_p50_p95": sets}
    gate, ok = {}, True
    for cls, m in (("ensemble", True), ("other", False)):
        Kc = a([x["K"] for x in held if x["ens"] == m])
        K0 = a([0.0 if math.isnan(x["K"]) else x["K"] for x in held if x["ens"] == m])
        Kh = a([x["K_tauO1_0.5"] for x in held if x["ens"] == m])
        p90 = float(np.nanpercentile(Kc, 90)) if np.any(~np.isnan(Kc)) else float("nan")
        g1 = bool(p90 <= 2.0)
        ok &= g1
        gate[cls] = {"n": int(len(Kc)), "n_defined": int(np.sum(~np.isnan(Kc))), "K_p10_med_p90": q(Kc), "K_p90": p90,
                     "K_p90_undefined_as_0": float(np.percentile(K0, 90)), "pass_g1": g1,
                     "report_tauO1_0.5_K_p90": float(np.nanpercentile(Kh, 90))}
    marg = float(np.nanmax(a([x["K"] for x in held])) * tmax / Tw)
    gate["g2_margin_max"] = marg
    gate["g2_pass"] = bool(marg <= 0.25)
    ok &= gate["g2_pass"]
    res.update(gate=gate, ref_cells=ref, held_out_cells=held, pass_=bool(ok))
    PF_OUT.parent.mkdir(parents=True, exist_ok=True)
    PF_OUT.write_text(json.dumps({"pkg_g_ref_s": G_ref_S, "pkg_g_ref_i": G_ref_I, "pkg_r_i_ref": r_ref,
                                  "pkg_gain_meta": {"from": "D42 R7, 800 cells, D37 base, seeds 101 and 102, R 8",
                                                    "version": K.version()}}, indent=1, sort_keys=True),
                      encoding="utf-8", newline="\n")
    res["pass"] = res.pop("pass_")
    return write("fg", res)


def install(src):
    b = Path(src).read_bytes()
    PF.write_bytes(b)
    ok = hashlib.sha256(PF.read_bytes()).hexdigest() == hashlib.sha256(b).hexdigest()
    print(json.dumps({"installed": str(PF), "sha256_equal": ok, **{k: json.loads(b)[k] for k in GAIN_KEYS}}))
    return ok


# ---------------------------------------------------------------- R9 (h')
STARTS = {"H": ((math.exp(0.1), 3.0), (math.exp(-0.1), 3.0), "pathH"),
          "w4": ((1.0, 3.0 * math.exp(0.1)), (1.0, 3.0 * math.exp(-0.1)), "pathW")}
N_PAIRS = 6                                    # pair 0 gated, 1 to 5 report-only (D42 item 5)


def hp_consts():
    g = json.loads(PF.read_text(encoding="utf-8"))
    G_s, G_i, r_ref = (g[k] for k in GAIN_KEYS)
    Tw = 72.4
    return {"kappa_s": 1.0 / (G_s * 2.0), "lam": 1.0 / (G_i * 1.0) / (r_ref * Tw), "r_ref": r_ref, "Tw": Tw,
            "re": K.calib_rate_e(0.5, 181_000, rate_i=r_ref)}


def hp_run(args):
    """One run: check (h')'s loop with the P-A hand-back at every day advance from the end of day 2 (as
    a0/d35_hp_diag.py); noise block shared inside the pair, own read seeds."""
    c, typ, k, sign = args
    h0, w40 = STARTS[typ][0] if sign == "+" else STARTS[typ][1]
    ti = list(STARTS).index(typ)
    noise = 182_000 + 1_000 * k + 100 * ti
    read = 184_000 + 1_000 * k + 100 * ti + (0 if sign == "+" else 10)
    Tw, target, rf = c["Tw"], 0.5, 1.0 / c["Tw"]
    S_, nE = K.ca3_cell(c["re"], h0, rate_i=c["r_ref"], w4=w40, inh4=True)
    K.kcall(S_, int(round(2000.0 / DT)), noise, noise_mv=0.5)
    H, rbar, cnt = h0, 0.0, 0
    pH, pW, reads, days = [], [], {}, []
    t = Tw / 18
    for day in range(1, 9):
        o1_amt = 0.0
        for _ in range(18):
            S_["w"][:nE] = 1.2 * H
            if day >= 2:
                S_["o1d"][-1] = float(K.o1_factor(np.array([rbar]), np.array([target]), c["lam"], rf)[0])
            c0 = int(S_["counts"][-1])
            w_b = float(np.mean(S_["w"][nE:]))
            cnt += 1
            K.kcall(S_, int(round(t * 1000.0 / DT)), noise + 1 + cnt, plastic_on=day >= 2, eta4=0.0616, noise_mv=0.5,
                    o1_on=True)
            o1_amt += float(np.mean(S_["w"][nE:])) - w_b
            r_ = (S_["counts"][-1] - c0) / t
            rbar = K.sensor_step(rbar, r_, t, 0.25 * Tw)
            if day >= 2:
                H = float(K.h_window(np.array([H]), c["kappa_s"], t, Tw, np.array([target]), np.array([rbar]), rf, 0.5,
                                     2.0)[0])
            pH.append(math.log(H))
            pW.append(math.log(float(np.mean(S_["w"][nE:])) / 3.0))
        hb = 0.0
        if day >= 2:
            w_b = float(np.mean(S_["w"][nE:]))
            S_["w"][nE:] = np.clip(3.0 + (S_["w"][nE:] - 3.0) * math.exp(-1.0 / 2.0), 0.0, 15.0)
            hb = float(np.mean(S_["w"][nE:])) - w_b
        days.append({"day": day, "rate_rbar": rbar, "lnH": math.log(H), "mean_ln_w4": float(np.mean(np.log(np.maximum(S_["w"][nE:], 1e-12) / 3.0))),
                     "o1_amount": o1_amt, "handback_amount": hb, "w4_p5_p50_p95": pct(S_["w"][nE:]),
                     "exc_p5_p50_p95": pct(S_["w"][:nE])})
        if day in (6, 8):
            reads[day] = K.ca3_rate(c["re"], H, 300.0, read + day, rate_i=c["r_ref"], w4=S_["w"][nE:].copy())
    return {"type": typ, "pair": k, "sign": sign, "pathH": pH, "pathW": pW, "path": pH, "reads": reads,
            "max_abs_lnH": max(abs(x) for x in pH), "H_final": H, "w4_final": float(np.mean(S_["w"][nE:])), "days": days}


def hp(procs=4):
    t0 = time.perf_counter()
    c = hp_consts()
    jobs = [(c, typ, k, sg) for typ in STARTS for k in range(N_PAIRS) for sg in "+-"]
    with Pool(procs) as pool:
        runs = pool.map(hp_run, jobs)
    by = {(r["type"], r["pair"], r["sign"]): r for r in runs}
    pairs, ok = {}, True
    for typ in STARTS:
        key = STARTS[typ][2]
        for k in range(N_PAIRS):
            ev = K.pair_eval(by[(typ, k, "+")], by[(typ, k, "-")], 0.1, 0.5, 6, key=key)
            ev["gated"] = k == 0
            pairs[f"{typ}_{k}"] = ev
            if k == 0:
                ok &= ev["pass"]
    opp = {}
    for typ in STARTS:
        for sg in "+-":
            d = by[(typ, 0, sg)]["days"][1:]
            opp[f"{typ}{sg}"] = all(x["o1_amount"] * x["handback_amount"] < 0 for x in d)
    res = {"label": "D42 R9 (h'), build check, not a result", "consts": c, "pairs": pairs,
           "report_only_pass_count": {typ: sum(pairs[f"{typ}_{k}"]["pass"] for k in range(1, N_PAIRS)) for typ in STARTS},
           "o1_handback_opposite_sign_every_day_after_1": opp, "runs": runs, "wall_s": time.perf_counter() - t0,
           "pass": bool(ok)}
    return write("hp", res)


# ---------------------------------------------------------------- R10 settling pilot
def t1_read(r, day):
    """D39's T1 measure on the runner's current world day `day`, plasticity off, sleep skipped (report-only)."""
    c = r.c
    ens = [np.asarray(e) for e in c.ev_ca3]
    member = [np.zeros(c.N, bool) for _ in ens]
    for g, e in enumerate(ens):
        member[g][e] = True
    cnt, tim, ev = np.zeros(c.N), np.zeros(c.N), {}
    base_ = r._run

    def spy(ms, **kw):
        res = base_(ms, **kw)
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
    r.plastic = False
    r._sleep = lambda d: None
    r._run = spy
    r._live_day(day, r.day_moments)
    r._run = base_
    cells = np.nonzero(tim > 0)[0]
    rates = cnt[cells] / tim[cells]
    peak = {}
    for (cell, _, _), (sp, s) in ev.items():
        peak[cell] = max(peak.get(cell, 0.0), sp / s)
    pk = np.array([peak[int(x)] for x in cells])
    keep = pk > D39.PEAK_HZ
    return {"day": day, "n_candidates": int(len(cells)), "n_counted": int(keep.sum()),
            "median_all_hz": float(np.median(rates)) if len(cells) else None,
            "median_rule_hz": float(np.median(rates[keep])) if keep.any() else None,
            "counted_p5_p50_p95": pct(rates[keep])}


def settle(seed=101, scale=1.0):
    ns, _ = K.nursery_seed()
    p = base(new=True)
    if scale != 1.0:                                     # smoke only, not a result
        p = A.apply_time_scale(scale, p)
    world = W.build(1)
    t0 = time.perf_counter()
    r = new_runner(world, p, seed)
    c = r.c
    s = r.ca3
    w_start = c.w.copy()
    n3 = s.stop - s.start
    r.wlog = [np.zeros(n3), np.zeros(n3), np.zeros(n3), 0.0]
    ens_m = np.zeros(n3, bool)
    ens_m[np.unique(np.concatenate([np.asarray(e) for e in c.ev_ca3])) - s.start] = True
    daily = []
    live = r._live_day

    def spy(day, by_day):
        rr = live(day, by_day)
        cnt, ms = r._wake.get(day, [np.zeros(n3), 1.0])
        rate = cnt / (ms / 1000.0)
        daily.append({"day": day, "rates": {k: rr.get(k) for k in ("ca3", "ca3i", "ca1", "ev", "ec5", "eci")},
                      "ens_waking_hz": float(rate[ens_m].mean()), "other_waking_hz": float(rate[~ens_m].mean()),
                      "sets_p5_p50_p95": set_dists(c, w_start), "H_p5_p50_p95": pct(c.H[s]),
                      "rstar_p5_p50_p95": pct(r.rstar[s]), "rbar_p5_p50_p95": pct(r.rbar[s]),
                      "wstar_p5_p50_p95": pct(r.wstar),
                      "Hbg_p5_p50_p95": {k: pct(c.Hbg[slice(*c.sl[k])]) for k in ("ev", "ec5")},
                      "frac_set4_at_0_15": [float(np.mean(c.w[r.i4] <= 0.0)), float(np.mean(c.w[r.i4] >= 15.0))],
                      "frac_H_at_bounds": [float(np.mean(c.H[s] <= 0.5)), float(np.mean(c.H[s] >= 2.0))]})
        return rr
    r._live_day = spy
    st = r.settle(ns)
    r._live_day = live
    L = r.wlog
    with np.errstate(invalid="ignore", divide="ignore"):
        e_spk = L[0] / L[1]
        e_time = L[2] / L[3] if L[3] > 0 else np.full(n3, np.nan)
    diff = e_spk - e_time
    out = {"label": "D42 R10 settling pilot (D31 8 (d)), build check, not a result", "seed": seed, "nursery_seed": ns,
           "closed_on_day": st["closed_on_day"], "stationary": st["stationary"], "days_run": st["days_run"],
           "hist": st["hist"], "snapshot_hash": st["snapshot_hash"], "daily": daily,
           "boundaries": r.out["pkg"]["boundaries"],
           "o1_weighting_log": {"spike_minus_time_weighted_e_ens_p5_p50_p95": pct(diff[ens_m & np.isfinite(diff)]),
                                "spike_minus_time_weighted_e_other_p5_p50_p95": pct(diff[~ens_m & np.isfinite(diff)]),
                                "spike_weighted_e_ens_median": float(np.nanmedian(e_spk[ens_m])),
                                "time_weighted_e_ens_median": float(np.nanmedian(e_time[ens_m])),
                                "n_finite": int(np.isfinite(diff).sum()), "waking_o1_s": L[3]},
           "d37_c2_calls_checked": r.d37_checks, "sim_s": r.sim_s,
           "pkg_daily": r.out["pkg"]["daily"]}               # owner 2026-11-02: daily per-cell O1 record in every settling run
    nd = (st["closed_on_day"] or st["days_run"]) + 1
    r.enter_nursery(ns)
    out["t1_report_only_after_closure"] = t1_read(r, nd)
    out["wall_s"] = time.perf_counter() - t0
    out["pass"] = bool(st["stationary"])
    return write(f"settle_s{seed}" + ("_smoke" if scale != 1.0 else ""), out)


# ---------------------------------------------------------------- Q7a (B01 without the package)
def q7a(smoke=False):
    """R6a seed 101 (a0/d37_r6.py r6a job) with a Python-side spy; per day, per set-4 synapse (a + b) from the day's
    net change (D42 item 7)."""
    from a0 import d37_r6 as R6
    D36.RT.RouteCircuit = D36Circuit
    p, _ = D36.R.load_cand()
    p = dict(p, d37_set1_pstdp_off=True)
    if smoke:
        p = A.apply_time_scale(0.01, p)
    world = W.build(1)
    r = D36.D36Runner(world, p, 101)
    c = r.c
    days = 3 if smoke else 4
    w_start = c.w.copy()
    i4 = np.nonzero(c.inh4)[0]
    pre4, post4 = c.pre[i4], c.post[i4]
    eta, tau = float(c.p["istdp_eta"]), float(c.p["istdp_tau_s"])
    wmin4, wmax4 = float(c.p["istdp_wmin"]), float(c.p["istdp_wmax"])
    acc = {}
    base_run = r._run

    def run_spy(ms, **kw):
        on = kw.get("plastic") and r.plastic and not r.in_sleep and c.set4_gain > 0 and r.cur_day in acc
        if on:                                   # owner 2026-11-02: per-window clip test (sufficient, conservative)
            ws, x0, y0 = c.w[i4].copy(), c.xpre[pre4].copy(), c.ypost[post4].copy()
            e4 = eta * c.set4_gain
        res = base_run(ms, **kw)
        if on:
            n = res[0] if isinstance(res, tuple) else res
            a = acc[r.cur_day]
            a["n"] += n
            a["ms"] += ms
            npw, nqw = n[pre4], n[post4]
            dmax = e4 * c.alpha[post4] * npw                           # the only decrease: eta alpha per pre spike
            low_ok = ws - dmax > wmin4
            up_loose = ws + e4 * (npw * (y0 + nqw) + nqw * (x0 + npw)) < wmax4
            up_tight = c.w[i4] + dmax < wmax4                         # D42 addendum 2: w(t) <= w_end + eta alpha n_pre
            a["unsafe_loose"] |= ~(low_ok & up_loose)
            a["unsafe"] |= ~(low_ok & up_tight)
        return res
    r._run = run_spy
    dists, per_day = {}, {}
    live = r._live_day

    def day_spy(day, by_day):
        acc[day] = {"n": np.zeros(c.N), "ms": 0.0, "unsafe": np.zeros(len(i4), bool),
                    "unsafe_loose": np.zeros(len(i4), bool)}
        w0 = c.w[i4].copy()
        rr = live(day, by_day)
        w1 = c.w[i4].copy()
        dists[str(day)] = set_dists(c, w_start)
        a = acc[day]
        if a["ms"] > 0:
            T = a["ms"] / 1000.0
            npre, npost = a["n"][pre4], a["n"][post4]
            alpha = c.alpha[post4]
            clip = a["unsafe"] | (w0 <= wmin4) | (w0 >= wmax4) | (w1 <= wmin4) | (w1 >= wmax4)
            ok = ~clip & (npre > 0) & (npost > 0)
            ab = np.full(len(i4), np.nan)
            ab[ok] = ((w1 - w0)[ok] / eta + npre[ok] * alpha[ok]) / (npre[ok] * npost[ok] * tau / T)
            c0 = c.sl["ca3"][0]
            n3 = c.sl["ca3"][1] - c0
            med = np.full(n3, np.nan)
            pc = post4 - c0
            order = np.argsort(pc[ok], kind="stable")
            vals, cells = ab[ok][order], pc[ok][order]
            if len(cells):
                bounds = np.flatnonzero(np.diff(cells)) + 1
                for grp_c, grp_v in zip(np.split(cells, bounds), np.split(vals, bounds)):
                    med[grp_c[0]] = np.median(grp_v)
            r0 = c.alpha[c0:c0 + n3] / (2.0 * tau)
            rate = a["n"][c0:c0 + n3] / T
            ens = np.zeros(n3, bool)
            ens[np.unique(np.concatenate([np.asarray(e) for e in c.ev_ca3])) - c0] = True
            reff = np.where(np.isfinite(med) & (med > 0), 2.0 * r0 / med, np.nan)
            gained = np.zeros(n3, bool)
            dw_post = np.bincount(pc, weights=w1 - w0, minlength=n3)
            gained[dw_post > 0] = True
            row = {"T_s": T, "n_syn_used": int(ok.sum()), "n_syn": int(len(i4)), "n_syn_possibly_clipped": int(clip.sum()),
                   "n_syn_possibly_clipped_loose_test": int((a["unsafe_loose"] | clip).sum())}
            n_syn_c = np.bincount(pc, minlength=n3)
            clip_c = np.bincount(pc, weights=clip.astype(float), minlength=n3)
            fclip = np.where(n_syn_c > 0, clip_c / np.maximum(n_syn_c, 1), np.nan)
            for nm, m in (("ens", ens), ("non", ~ens)):
                f = m & np.isfinite(med)
                qs = np.nanpercentile(rate[m], [25, 50, 75]) if m.any() else [0, 0, 0]
                quart = np.digitize(rate[m], qs)
                row[nm] = {"n_cells": int(f.sum()), "n_cells_no_usable_synapse_clipped_or_no_spikes": int((m & ~np.isfinite(med)).sum()),
                           "n_syn_class": int(n_syn_c[m].sum()), "n_syn_possibly_clipped": int(clip_c[m].sum()),
                           "frac_clipped_by_rate_quartile_low_to_high": [float(np.nanmean(fclip[m][quart == k]))
                                                                         if np.any(quart == k) else None for k in range(4)],
                           "rate_quartile_edges_hz": [float(x) for x in qs],
                           "half_a_plus_b_p5_p50_p95": pct(med[f] / 2.0),
                           "r_eff_over_r0_p5_p50_p95": pct(reff[f & (r0 > 0)] / r0[f & (r0 > 0)]),
                           "frac_gainers_with_r_eff_below_rate": float(np.mean(reff[f & gained] < rate[f & gained]))
                           if (f & gained).any() else None,
                           "rate_hz_p5_p50_p95": pct(rate[m])}
            per_day[str(day)] = row
        return rr
    r._live_day = day_spy
    out = r.run_lived(OUT / f"q7a{'_smoke' if smoke else ''}_run.json", days)
    res = {"label": "D42 Q7a, report-only", "per_day": per_day, "set_dists_by_day": dists, "rates": out.get("rates"),
           "cue_mean": {x["day"]: x["ca3_cue_mean"] for x in out["a0"]["g1"]}, "smoke": smoke}
    del R6
    return write("q7a" + ("_smoke" if smoke else ""), res)


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("r69")
    g = sub.add_parser("gain")
    g.add_argument("--seed", type=int, required=True)
    g.add_argument("--arms", required=True)
    g.add_argument("--smoke", action="store_true")
    sub.add_parser("fg")
    i = sub.add_parser("install")
    i.add_argument("--src", required=True)
    sub.add_parser("hp")
    st_ = sub.add_parser("settle")
    st_.add_argument("--scale", type=float, default=1.0)
    q = sub.add_parser("q7a")
    q.add_argument("--smoke", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "install":
        return 0 if install(a.src) else 1
    if a.cmd == "fg":
        return 0 if fg()["pass"] else 1
    A.below_normal()
    if a.cmd == "r69":
        return 0 if r69()["pass"] else 1
    if a.cmd == "gain":
        gain_run(a.seed, a.arms.split(","), a.smoke)
        return 0
    if a.cmd == "hp":
        return 0 if hp()["pass"] else 1
    if a.cmd == "settle":
        res = settle(scale=a.scale)
        return 0 if res["pass"] or a.scale != 1.0 else 1
    if a.cmd == "q7a":
        q7a(a.smoke)
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
