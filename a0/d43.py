"""D43 (DEVIATIONS.md D43): package redesign stage 1 (Option B) on the D42 base (800 cells, D37, r_on 2.804).
pkg_v2 (runner only, kernel untouched): S1 warm-up, S2 sensing, r* frozen at the end of S2 as the time-weighted mean of
ln max(rbar, floor) over S2's waking plastic windows; per-cell S unchanged from S3; per-cell O1, the hand-back and w*
removed (O1 kept on with tau_O1 infinite, so its factor is exactly 1.0 and the Vogels path stays overwritten); one
population inhibitory factor on set 4 per window, w4 <- clip(w4 exp(kappa_pop (t / T_w) E_pop)); closure on |E_pop,day|,
median |delta ln H|, the 5% rate rule and the reader rule, from S4, at most S8. Outputs results/d43/.

    python -m a0.d43 gains        # 4.0, writes a0/params_redesign_800.json
    python -m a0.d43 checks       # 4.1, gated
    python -m a0.d43 hpp          # 4.2, (h'')
    python -m a0.d43 pilot        # 4.3, seeds 101 (gated) and 103 (report-only)
"""
from __future__ import annotations

import argparse
import dataclasses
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

from a0 import d42 as X  # noqa: E402  (installs the D38 world loader when NEURA_WORLD_DIR is set)
from a0 import d36 as D36, pkg as K, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit import DT  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402

OUT = ROOT / "results" / "d43"
PFR = ROOT / "a0" / "params_redesign_800.json"
R7_DIR = ROOT / "results" / "d42_cloud" / "results" / "d42"
THR = 0.06
TAU_I = 1.0


def pct(a, q=(5, 50, 95)):
    a = np.asarray(a, float)
    a = a[np.isfinite(a)]
    return np.percentile(a, q).tolist() if a.size else None


def write(name, res):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    return res


# ---------------------------------------------------------------- 4.0 gain derivation
def pop_gain(f, Tw=72.4):
    d = json.loads(Path(f).read_text(encoding="utf-8"))
    runs = d["runs"]
    (a, b), = [(k, k[:-1] + "-") for k in runs if k.endswith("+")]
    fl = runs[a]["ms"] / 1000.0 / Tw
    npl, nmi = np.maximum(np.asarray(runs[a]["ca3_counts"]), fl), np.maximum(np.asarray(runs[b]["ca3_counts"]), fl)
    return float(np.mean((np.log(npl) - np.log(nmi)) / 0.2))


def gains():
    gi = {s: -pop_gain(R7_DIR / f"f2_s{s}_i4cmp_i4cmm.json") for s in (101, 102, 103)}
    gs = {s: pop_gain(R7_DIR / f"f2_s{s}_allp_allm.json") for s in (101, 102, 103)}
    G_I = (gi[101] + gi[102]) / 2.0
    G_S = (gs[101] + gs[102]) / 2.0
    kpop = 1.0 / (G_I * TAU_I)
    ks = json.loads(X.PF.read_text(encoding="utf-8"))
    kappa_s = 1.0 / (ks["pkg_g_ref_s"] * 2.0)
    res = {"label": "D43 4.0 gain derivation, analysis only", "G_I_pop": gi, "G_S_pop": gs, "G_I_pop_ref": G_I,
           "G_S_pop_ref": G_S, "kappa_pop": kpop, "kappa_s": kappa_s, "tau_I_days": TAU_I,
           "K_pop_ref": kpop * G_I + kappa_s * G_S, "K_pop_held_103": kpop * gi[103] + kappa_s * gs[103],
           "source": {s: str(R7_DIR / f"f2_s{s}_i4cmp_i4cmm.json") for s in (101, 102, 103)}}
    PFR.write_text(json.dumps({"pkg_v2_kappa_pop": kpop, "pkg_v2_G_I_pop": G_I, "pkg_v2_G_S_pop": G_S,
                               "pkg_v2_tau_I_days": TAU_I, "from": "D43 4.0, R7 files seeds 101 and 102"},
                              indent=1, sort_keys=True), encoding="utf-8", newline="\n")
    res["pass"] = True
    return write("gains", res)


# ---------------------------------------------------------------- the pkg_v2 runner
def pop_update(w4, kpop, t, Tw, E, wmin, wmax):
    return np.clip(w4 * math.exp(kpop * (t / Tw) * E), wmin, wmax)


def closure_v2(hist, thr=THR, thr_rate=0.05):
    """First day k from S4 such that days k - 1 and k each pass: |E_pop,day|, median |delta ln H|, rate change, and
    the reader's median |delta ln H_bg| (when present)."""
    ok = {k: (v[0] < thr and v[1] < thr and v[2] < thr_rate and (len(v) < 4 or v[3] < thr)) for k, v in hist.items()}
    for k in sorted(hist):
        if k >= 4 and ok.get(k) and ok.get(k - 1):
            return k
    return None


def s10c_guard(r, p):
    """Owner 2026-11-03: a0/params_pkg_s10c.json is unsafe for S10c runs until replaced: it holds the 800-cell gains
    (G_ref,S 15.89 and G_ref,I 5.15, D35 check f'). Refuse an S10c pkg_v2 run with a working loop while its gains say
    800 cells. Gain measurement (pkg_gain_measure, kappa_pop 0) stays allowed: it does not use the gains."""
    if not p.get("pkg_v2"):
        return
    n_ca3 = r.c.sl["ca3"][1] - r.c.sl["ca3"][0]
    src = str((p.get("pkg_gain_meta") or {}).get("from", ""))
    if n_ca3 > 800 and "800 cells" in src and not p.get("pkg_gain_measure"):
        raise SystemExit(f"S10c pkg_v2 run with 800-cell package gains ({src}; {n_ca3} CA3 cells): refusing until "
                         "a0/params_pkg_s10c.json holds declared S10c gains")


class D43Runner(X.D42Runner):
    def __init__(self, world, params, seed):
        super().__init__(world, params, seed)
        p = self.c.p
        self.v2 = bool(p.get("pkg_v2", False))
        self.kpop = float(p.get("pkg_v2_kappa_pop", 0.0))
        s10c_guard(self, p)
        self.lnH_prev = None
        self.jl = None                                     # per-day Jensen accumulators
        self.epop = None
        self.epop_log = []
        self.const_sched = False                           # D43 addendum 2: every nursery day = day 1
        self.no_stop = False                               # D43 addendum 3: run to S8, closure recorded only

    def _run(self, ms, **kw):
        if not self.v2:
            return super()._run(ms, **kw)
        c = self.c
        wk = self._waking(kw)
        s = self.ca3
        E = None
        if wk and self.slow_on:
            E = float(np.mean(np.log(np.maximum(self.rbar[s], self.rfloor)) - np.log(np.maximum(self.rstar[s], self.rfloor))))
        res = super()._run(ms, **kw)
        if wk:
            t = ms / 1000.0
            if self.jl is not None:
                self.jl[0] += t * np.log(np.maximum(self.rbar[s], self.rfloor))
                self.jl[1] += t
            if E is not None:
                c.w[self.i4] = pop_update(c.w[self.i4], self.kpop, t, self.Tw, E, c.p["istdp_wmin"], c.p["istdp_wmax"])
                self.epop[0] += t * E
                self.epop[1] += t
                self.epop[2] += self.kpop * (t / self.Tw) * E
                self.epop_log.append({"day": self.cur_day, "t": t, "E_pop": E})
        return res

    def _live_day(self, day, by_day):
        if self.v2:
            n3 = self.ca3.stop - self.ca3.start
            self.jl = [np.zeros(n3), 0.0]
            self.epop = [0.0, 0.0, 0.0]
        return super()._live_day(day, by_day)

    def log_day(self, day, phase, rr):
        d = super().log_day(day, phase, rr)
        if self.v2 and self.jl is not None and self.jl[1] > 0:
            tm = self.jl[0] / self.jl[1]
            rate = np.maximum(np.asarray(d["waking_rate"], float), self.rfloor)
            d["time_mean_ln_rbar"] = tm.tolist()
            d["jensen_gap"] = (np.log(rate) - tm).tolist()
            d["E_pop_day"] = self.epop[0] / self.epop[1] if self.epop[1] > 0 else None
            d["pop_factor_day"] = math.exp(self.epop[2])
        return d

    def boundary(self, day):
        if not self.v2 or not self.settling:
            return super().boundary(day)
        c = self.c
        s = self.ca3
        if day == 1:                                       # S1 warm-up: the existing initialisation, rules stay off
            b = super().boundary(day)
            self.slow_on = False
            b["v2_warmup"] = True
            return b
        b = {"after_day": day, "settling": True}
        if day == 2:                                       # S2 sensing: r* frozen in the controllers' own statistic
            if self.jl is None or self.jl[1] <= 0:
                raise A.HarnessFault("D43: S2 has no waking plastic time")
            self.rstar[s] = np.exp(self.jl[0] / self.jl[1])
            self.slow_on = True
            if self.on["r1_background"]:
                self.lnHbg_day = np.log(c.Hbg[self.rd])
            self.lnH_prev = np.log(c.H[s]).copy()
            b["v2_rstar_frozen"] = True
            b["rstar_p5_p50_p95"] = pct(self.rstar[s])
            self.out["pkg"]["boundaries"].append(b)
            return b
        lnH = np.log(c.H[s])
        b["median_abs_dlnH"] = float(np.median(np.abs(lnH - self.lnH_prev)))
        self.lnH_prev = lnH.copy()
        b["E_pop_day"] = self.epop[0] / self.epop[1] if self.epop and self.epop[1] > 0 else float("nan")
        b["e_log"] = (np.log(np.maximum(self.rstar[s], self.rfloor)) - np.log(np.maximum(self.rbar[s], self.rfloor))).tolist()
        if self.on["r1_background"] and not self.frozen_sp:
            ln = np.log(c.Hbg[self.rd])
            b["median_abs_dlnHbg"] = float(np.median(np.abs(ln - self.lnHbg_day)))
            self.lnHbg_day = ln
        self.last_boundary = b
        self.out["pkg"]["boundaries"].append(b)
        return b

    def _end_of_day(self, day, rr):
        """D44 hook: nothing in D43."""

    def _rate_term(self, day, rates):
        """D43 rate clause: the whole-day CA3 rate change (rr["ca3"], all simulated time of the day)."""
        prev = rates[-2]["ca3"]
        return abs(rates[-1]["ca3"] / prev - 1.0) if prev > 0 else math.inf

    def settle(self, nursery_seed_):
        if not self.v2:
            return super().settle(nursery_seed_)
        c, p = self.c, self.c.p
        maxd = int(p.get("pkg_settle_max_days", 8))
        if not self.on["pkg_settle"] or maxd == 0:
            return None
        saved = self.enter_nursery(nursery_seed_)
        if self.const_sched:
            self.day_moments = constant_days(self.day_moments)
        hist, rates, closed = {}, [], None
        t0 = time.perf_counter()
        try:
            for k in range(1, maxd + 1):
                rr = self._live_day(k, self.day_moments)
                rates.append(rr)
                self._end_of_day(k, rr)                    # D44 hook (no-op here)
                self.log_day(k, "settle", rr)
                b = self.boundary(k)
                if k >= 3:
                    hist[k] = (abs(b["E_pop_day"]), b["median_abs_dlnH"], self._rate_term(k, rates))
                    if "median_abs_dlnHbg" in b:
                        hist[k] += (b["median_abs_dlnHbg"],)
                print(json.dumps({"settle_day": k, "wall_s": round(time.perf_counter() - t0, 1), "ca3": round(rr["ca3"], 4),
                                  "ca3i": round(rr["ca3i"], 3), "hist": hist.get(k), "H_med": float(np.median(c.H[self.ca3])),
                                  "set4_mean": float(c.w[self.i4].mean())}), flush=True)
                closed = closure_v2(hist)
                if closed is not None and not self.no_stop:
                    break
        finally:
            self.w, self.R, self.day_moments, p["istdp_from_day"] = saved
            self.settling = False
        self.frozen_sp = True
        st = {"nursery_seed": nursery_seed_, "closed_on_day": closed, "stationary": closed is not None,
              "days_run": len(rates), "hist": {str(k): v for k, v in hist.items()}, "rates": rates,
              "wall_s": time.perf_counter() - t0}
        self.t_last = 0.0
        self._wake, self._sleep_ms = {}, {}
        self.out["rates"], self.out["sleep"] = [], []
        st["snapshot_hash"] = self.snapshot_hash()
        self.out["pkg"]["settle"] = st
        return st


def constant_days(dm, day_s=86_400.0):
    """D43 addendum 2: every nursery day k is a copy of day 1 (same places, dwell, events, order), t shifted."""
    base = dm[1]
    return {k: [dataclasses.replace(m, day=k, t=m.t + (k - 1) * day_s) for m in base] for k in sorted(dm)}


def new_runner(world, p, seed):
    D36.RT.RouteCircuit = D36Circuit
    return D43Runner(world, p, seed)


def v2_params(**over):
    g = json.loads(PFR.read_text(encoding="utf-8"))
    p = X.raw(new=True, pkg_v2=True, pkg_handback=False, pkg_tau_o1_days="inf", **{k: g[k] for k in ("pkg_v2_kappa_pop",)})
    p.update(over)
    return K.prepare(p)


# ---------------------------------------------------------------- 4.1 build checks
def _replay(_):
    """pkg_v2 off, D42 package on, settle S1 and S2: compared with R10's daily[0:2]."""
    ref = json.loads((ROOT / "results" / "d42" / "settle_s101.json").read_text(encoding="utf-8"))["daily"][:2]
    orig_nr, orig_base, orig_out = X.new_runner, X.base, X.OUT
    X.new_runner = lambda w, p, s: (setattr(D36.RT, "RouteCircuit", D36Circuit), D43Runner(w, p, s))[1]
    X.base = lambda new=False, **o: orig_base(new, **dict(o, pkg_settle_max_days=2))
    X.OUT = OUT / "replay"
    try:
        got = json.loads(json.dumps(X.settle(101)["daily"][:2], default=str))
    finally:
        X.new_runner, X.base, X.OUT = orig_nr, orig_base, orig_out
    return "replay", {"equal": got == ref, "n_days": len(got)}


def _neutral(nm):
    ns = K.nursery_seed()[0]
    if nm == "kpop0":
        p = v2_params(pkg_v2_kappa_pop=0.0, pkg_settle_max_days=3)
    elif nm == "ks0":
        p = v2_params(pkg_settle_max_days=3)
    r = new_runner(W.build(1), p, 101)
    if nm == "ks0":
        r.kappa_s = 0.0
    c = r.c
    w4_0, H0 = c.w[r.i4].copy(), c.H.copy()
    r.settle(ns)
    if nm == "kpop0":
        return nm, {"set4_bit_unchanged": bool(np.array_equal(c.w[r.i4], w4_0)), "d37_c2_calls": r.d37_checks}
    return nm, {"H_bit_unchanged": bool(np.array_equal(c.H, H0)), "d37_c2_calls": r.d37_checks}


def _settle0(nm):
    off = X.raw(**X.OFF)
    p = off if nm == "off" else dict(off, pkg_v2=True, pkg_settle=True, pkg_settle_max_days=0)
    world = W.build(1)
    r = new_runner(world, K.prepare(p), 101)
    if nm != "off":
        r.settle(K.nursery_seed()[0])
    hs = []
    for day in (1, 2):
        if day > 1:
            r.boundary(day - 1)
        r._live_day(day, K.by_day_of(world))
        hs.append([r.state_hash(), hashlib.sha256(np.ascontiguousarray(r.c.V).tobytes()).hexdigest(), int(r.c.counts.sum())])
    return nm, hs


def _job(a):
    kind, arg = a
    return {"replay": _replay, "neutral": _neutral, "settle0": _settle0}[kind](arg)


def units():
    rng = np.random.default_rng(43)
    w = rng.uniform(0, 15, 1000)
    got = pop_update(w, 2.75, 3.7, 72.4, 0.13, 0.0, 15.0)
    want = np.clip(w * np.exp(2.75 * 3.7 / 72.4 * 0.13), 0.0, 15.0)
    u1 = float(np.max(np.abs(got - want)))
    ts = rng.uniform(1, 9, 20)
    rb = rng.uniform(0.05, 2.0, (20, 5))
    acc, tt = np.zeros(5), 0.0
    for t, x in zip(ts, rb):
        acc += t * np.log(np.maximum(x, 1 / 72.4))
        tt += t
    rs = np.exp(acc / tt)
    direct = np.exp(np.sum(ts[:, None] * np.log(rb), 0) / ts.sum())
    u2 = float(np.max(np.abs(rs - direct)))
    h1 = {3: (0.1, 0.01, 0.01), 4: (0.01, 0.01, 0.01), 5: (0.01, 0.01, 0.01)}
    h2 = {3: (0.01, 0.01, 0.01), 4: (0.01, 0.01, 0.01)}
    h3 = {3: (0.01, 0.01, 0.01), 4: (0.01, 0.07, 0.01), 5: (0.01, 0.01, 0.01), 6: (0.01, 0.01, 0.01, 0.01)}
    u3 = [closure_v2(h1), closure_v2(h2), closure_v2(h3)]
    return {"pop_update_max_abs_err": u1, "rstar_log_average_max_abs_err": u2, "closure_synthetic": u3,
            "pass": bool(u1 <= 1e-12 and u2 <= 1e-12 and u3 == [5, 4, 6])}


def checks(procs=3):
    t0 = time.perf_counter()
    res = {"gen": {"d36": D36.check_gen()["pass"], "pkg": K.check_gen()["pass"]}}
    rb, hb = X.day1(X.raw(**X.OFF), D43Runner)
    ref = ["05f01d09676e989d8edbb711447020a4ada017da21508ef58cf052eb54ea86ab",
           "2de130898ddd654f5bc6e4b1d0f1cd9e11c6fe5051ad05cbbeed5e1a7f58ec6a", 512974]
    res["identity"] = {"got": hb, "ref_d37": ref, "pass": hb == ref, "d37_c2_calls": rb.d37_checks}
    res["units"] = units()
    with Pool(procs) as pool:
        out = dict(pool.map(_job, [("replay", None), ("neutral", "kpop0"), ("neutral", "ks0"), ("settle0", "off"),
                                   ("settle0", "v2_0days")]))
    res["replay"] = {**out["replay"], "pass": out["replay"]["equal"]}
    res["neutral"] = {"kpop0": out["kpop0"], "ks0": out["ks0"], "settle0": {"off": out["off"], "v2_0days": out["v2_0days"]},
                      "pass": bool(out["kpop0"]["set4_bit_unchanged"] and out["ks0"]["H_bit_unchanged"]
                                   and out["off"] == out["v2_0days"])}
    res["wall_s"] = time.perf_counter() - t0
    res["pass"] = bool(all(res["gen"].values()) and res["identity"]["pass"] and res["units"]["pass"]
                       and res["replay"]["pass"] and res["neutral"]["pass"])
    return write("checks", res)


# ---------------------------------------------------------------- 4.2 single-cell (h'')
PAIRS = {"H": ((math.exp(0.1), 3.0), (math.exp(-0.1), 3.0)), "w4": ((1.0, 3.0 * math.exp(0.1)), (1.0, 3.0 * math.exp(-0.1)))}
N_PAIRS = 6


def hpp_consts():
    g = json.loads(X.PF.read_text(encoding="utf-8"))
    r_ref = g["pkg_r_i_ref"]
    re_ = K.calib_rate_e(0.5, 191_000, rate_i=r_ref)
    cnt = {"+": 0.0, "-": 0.0}
    for j in range(8):
        for sg, h in (("+", math.exp(0.1)), ("-", math.exp(-0.1))):
            S_, nE = K.ca3_cell(re_, h, rate_i=r_ref, w4=3.0, inh4=True)
            K.kcall(S_, int(round(2000.0 / DT)), 190_000 + 10 * j, noise_mv=0.5)
            c0 = int(S_["counts"][-1])
            K.kcall(S_, int(round(300.0 * 1000.0 / DT)), 190_001 + 10 * j, noise_mv=0.5)
            cnt[sg] += float(S_["counts"][-1] - c0)
    G = (math.log(cnt["+"]) - math.log(cnt["-"])) / 0.2
    return {"re": re_, "r_ref": r_ref, "G_S_cell": G, "counts": cnt, "kappa_law": 1.0 / (G * 2.0),
            "kappa_net": 1.0 / (g["pkg_g_ref_s"] * 2.0), "Tw": 72.4}


def hpp_run(args):
    c, variant, typ, k, sign = args
    h0, w40 = PAIRS[typ][0] if sign == "+" else PAIRS[typ][1]
    ti = list(PAIRS).index(typ)
    noise = 192_000 + 1_000 * k + 100 * ti
    read = 194_000 + 1_000 * k + 100 * ti + (0 if sign == "+" else 10)
    kap = c["kappa_law"] if variant == "law" else c["kappa_net"]
    Tw, target, rf = c["Tw"], 0.5, 1.0 / c["Tw"]
    S_, nE = K.ca3_cell(c["re"], h0, rate_i=c["r_ref"], w4=w40, inh4=True)
    K.kcall(S_, int(round(2000.0 / DT)), noise, noise_mv=0.5)
    H, rbar, cnt = h0, 0.0, 0
    pH, reads, days = [], {}, []
    t = Tw / 18
    for day in range(1, 9):
        for _ in range(18):
            S_["w"][:nE] = 1.2 * H
            c0 = int(S_["counts"][-1])
            cnt += 1
            K.kcall(S_, int(round(t * 1000.0 / DT)), noise + 1 + cnt, noise_mv=0.5)        # set 4 fixed (eta4 0)
            r_ = (S_["counts"][-1] - c0) / t
            rbar = K.sensor_step(rbar, r_, t, 0.25 * Tw)
            if day >= 2:
                H = float(K.h_window(np.array([H]), kap, t, Tw, np.array([target]), np.array([rbar]), rf, 0.5, 2.0)[0])
            pH.append(math.log(H))
        days.append({"day": day, "rbar": rbar, "lnH": math.log(H)})
        if day in (6, 8):
            reads[day] = K.ca3_rate(c["re"], H, 300.0, read + day, rate_i=c["r_ref"], w4=w40)
    return {"variant": variant, "type": typ, "pair": k, "sign": sign, "pathH": pH, "reads": reads, "days": days,
            "max_abs_lnH": max(abs(x) for x in pH), "H_final": H}


def pair_eval2(rp, rm, typ):
    r6p, r6m = rp["reads"][6], rm["reads"][6]
    gm = math.sqrt(r6p * r6m) if r6p > 0 and r6m > 0 else 0.0
    half = abs(math.log(r6p / r6m)) / 2.0 if r6p > 0 and r6m > 0 else math.inf
    p = [(a - b) / 2.0 for a, b in zip(rp["pathH"], rm["pathH"])]
    over = max(0.0, max(-x for x in p)) if typ == "H" else None
    ok = {"geo_mean_read_within_20pct": abs(gm / 0.5 - 1.0) <= 0.20, "half_log_diff_under_ln1.2": half < math.log(1.2),
          "overshoot_ok": (over <= 0.025) if typ == "H" else "vacuous (w4 fixed in h'')",
          "bounds_ok": all(r_["max_abs_lnH"] < math.log(2.0) - 1e-12 for r_ in (rp, rm))}
    return {"reads_day6": [r6p, r6m], "reads_day8": [rp["reads"][8], rm["reads"][8]], "geo_mean": gm, "half_log_diff": half,
            "overshoot": over, "checks": ok, "lnH_paired_by_day": p[17::18],
            "pass": bool(ok["geo_mean_read_within_20pct"] and ok["half_log_diff_under_ln1.2"] and ok["bounds_ok"]
                         and (ok["overshoot_ok"] is True or typ == "w4"))}


def hpp(procs=8):
    t0 = time.perf_counter()
    c = hpp_consts()
    jobs = [(c, v, typ, k, sg) for v in ("law", "net") for typ in PAIRS for k in range(N_PAIRS) for sg in "+-"]
    with Pool(procs) as pool:
        runs = pool.map(hpp_run, jobs)
    by = {(r["variant"], r["type"], r["pair"], r["sign"]): r for r in runs}
    pairs, ok = {}, True
    for v in ("law", "net"):
        for typ in PAIRS:
            for k in range(N_PAIRS):
                ev = pair_eval2(by[(v, typ, k, "+")], by[(v, typ, k, "-")], typ)
                ev["gated"] = v == "law" and k == 0
                pairs[f"{v}_{typ}_{k}"] = ev
                if ev["gated"]:
                    ok &= ev["pass"]
    res = {"label": "D43 4.2 (h''), build check, not a result", "consts": c, "pairs": pairs,
           "report_pass_counts": {f"{v}_{typ}": sum(pairs[f"{v}_{typ}_{k}"]["pass"] for k in range(N_PAIRS) if not (v == "law" and k == 0))
                                  for v in ("law", "net") for typ in PAIRS},
           "runs": runs, "wall_s": time.perf_counter() - t0, "pass": bool(ok)}
    return write("hpp", res)


# ---------------------------------------------------------------- 4.3 settling pilot
def pilot_one(seed, const=False, full=False, maxd=None, tag=None):
    ns, _ = K.nursery_seed()
    p = v2_params() if maxd is None else v2_params(pkg_settle_max_days=maxd)
    world = W.build(1)
    t0 = time.perf_counter()
    r = new_runner(world, p, seed)
    r.const_sched = const
    r.no_stop = full
    c = r.c
    s = r.ca3
    w_start = c.w.copy()
    n3 = s.stop - s.start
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
                      "ens_other_ratio": float(rate[ens_m].mean() / max(rate[~ens_m].mean(), 1e-12)),
                      "sets_p5_p50_p95": X.set_dists(c, w_start), "H_p5_p50_p95": pct(c.H[s]),
                      "mean_lnH": float(np.mean(np.log(c.H[s]))), "set4_factor": float(c.w[r.i4].mean() / 3.0),
                      "rstar_p5_p50_p95": pct(r.rstar[s]), "rbar_p5_p50_p95": pct(r.rbar[s]),
                      "Hbg_p5_p50_p95": {k: pct(c.Hbg[slice(*c.sl[k])]) for k in ("ev", "ec5")},
                      "frac_set4_at_0_15": [float(np.mean(c.w[r.i4] <= 0.0)), float(np.mean(c.w[r.i4] >= 15.0))],
                      "frac_H_at_bounds": [float(np.mean(c.H[s] <= 0.5)), float(np.mean(c.H[s] >= 2.0))]})
        return rr
    r._live_day = spy
    st = r.settle(ns)
    r._live_day = live
    pk = r.out["pkg"]["daily"]
    jg = {}
    for d in pk:
        if "jensen_gap" in d:
            g_ = np.asarray(d["jensen_gap"])
            jg[str(d["day"])] = {"ens_median": float(np.median(g_[ens_m])), "other_median": float(np.median(g_[~ens_m])),
                                 "E_pop_day": d["E_pop_day"], "pop_factor_day": d["pop_factor_day"]}
    out = {"label": "D43 4.3 settling pilot, build check, not a result", "seed": seed, "gated": seed == 101,
           "closed_on_day": st["closed_on_day"], "stationary": st["stationary"], "days_run": st["days_run"],
           "hist": st["hist"], "snapshot_hash": st["snapshot_hash"], "daily": daily, "jensen_summary": jg,
           "boundaries": r.out["pkg"]["boundaries"], "pkg_daily": pk, "epop_log": r.epop_log,
           "d37_c2_calls_checked": r.d37_checks}
    if hasattr(r, "extra_out"):                       # D44: the block records
        out.update(r.extra_out())
    nd = (st["days_run"] if full else (st["closed_on_day"] or st["days_run"])) + 1
    r.enter_nursery(ns)
    if const:
        r.day_moments = constant_days(r.day_moments)
    out["constant_schedule"] = const
    out["run_to_s8"] = full
    out["t1_report_only_after_closure"] = X.t1_read(r, nd)
    out["wall_s"] = time.perf_counter() - t0
    out["pass"] = bool(st["stationary"])
    write(tag or f"pilot{'_const' if const else ''}{'full' if full else ''}_s{seed}", out)
    return seed, {k: out[k] for k in ("closed_on_day", "stationary", "days_run", "hist", "pass", "wall_s")}


def pilot(procs=2):
    with Pool(procs) as pool:
        res = dict(pool.map(pilot_one, [101, 103]))
    return write("pilot", {"rows": {str(k): v for k, v in res.items()}, "pass": bool(res[101]["pass"])})


def _const_one(seed):
    return pilot_one(seed, const=True)


def _constfull_one(seed):
    return pilot_one(seed, const=True, full=True)


def pilot_constfull(procs=2):
    """D43 addendum 3: report-only, constant schedule run to S8 without stopping at closure."""
    with Pool(procs) as pool:
        res = dict(pool.map(_constfull_one, [101, 103]))
    return write("pilot_constfull", {"label": "D43 addendum 3 diagnostic, report-only", "rows": {str(k): v for k, v in res.items()},
                                     "pass": True})


def pilot_const(procs=2):
    """D43 addendum 2: report-only diagnostic, constant daily event schedule."""
    with Pool(procs) as pool:
        res = dict(pool.map(_const_one, [101, 103]))
    return write("pilot_const", {"label": "D43 addendum 2 diagnostic, report-only", "rows": {str(k): v for k, v in res.items()},
                                 "pass": True})


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for nm in ("gains", "checks", "hpp", "pilot", "pilot-const", "pilot-constfull"):
        sub.add_parser(nm)
    a = ap.parse_args(argv)
    if a.cmd == "gains":
        return 0 if gains()["pass"] else 1
    A.below_normal()
    fn = {"checks": checks, "hpp": hpp, "pilot": pilot, "pilot-const": pilot_const, "pilot-constfull": pilot_constfull}[a.cmd]
    return 0 if fn()["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
