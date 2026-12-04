"""D31 to D33 (DEVIATIONS.md D31, D32, D33 and the D33 owner addition): the stability package P-A (one sensor and set
point per CA3 cell, O1 with the P-A hand-back, multiplicative scaling of sets 1 to 3 in product form, the settling
phase in a nursery world), R1's reader background with its settled mean, and the two report-only records (per-day trace
retention, per-event BTSP ramp in mV with H at the time). Builds on D27r's runner composition (S10cRunner's slice
re-derivation and D24b's runaway stop) and on cpm/circuit_pkg.py. Every switch absent or false reproduces the base.

Build checks (D31 item 8, D32 item 6; outputs are marked "build check, not a result"):
    python -m a0.pkg check-gen                 # the kernel and run() text equal their generated form from circuit_d21
    python -m a0.pkg check-c                   # single-cell and unit checks (O1, hand-back, H, product form, settling)
    python -m a0.pkg check-r1                  # D32 item 6 single-cell reader checks
    python -m a0.pkg check-a1 --arm B          # 800 cells, switches off == results/d21 w1_s101_B.json (and --arm T)
    python -m a0.pkg check-a2                  # 800 cells, switches off, day 1 state hash == check_build.json
    python -m a0.pkg check-b                   # neutral settings == off, 800 cells, 2 lived days
    python -m a0.pkg check-a3                  # S10c B01, switches off, days 1 to 4 == the B01 d4 summary
    python -m a0.pkg nursery                   # the nursery world seed (first from 9001 that builds) and its hash
    python -m a0.pkg settle --base 800 --seed 101    # D31 8 (d): the settling pilot at the centre
"""
from __future__ import annotations

import argparse
import dataclasses
import hashlib
import inspect
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d18 as D18, d19 as D19, d20 as D20, d21 as D21, d27r as R, s10c as S  # noqa: E402
from a0 import d13 as D13, guards as G, runner as A  # noqa: E402
from cpm import circuit as C, circuit_d21 as C21, world as W  # noqa: E402
from cpm import circuit_pkg as CP  # noqa: E402
from cpm.circuit import DT  # noqa: E402
from cpm.circuit_pkg import PkgCircuit, _kernel_pkg  # noqa: E402

RT = D18.RT
OUT = ROOT / "results" / "pkg"
CHECKS = OUT / "checks"
LABEL_CHECK = "build check, not a result"
VERSION_FILES = R.VERSION_FILES + ("cpm/circuit_pkg.py", "a0/pkg.py")
TAG = "  # D31/D32"
NURSERY_FROM = 9001
S10C_CHECK = ROOT / "results" / "s10c_retune" / "check_build.json"
B01_D4 = ROOT / "results" / "s10c_retune" / "cloud" / "B01_s101_d4_summary.json"

# D31 to D33 centre values (axes of D33 item 1 change these per point)
PKG_CENTRE = {"pkg_o1": True, "pkg_scaling": True, "pkg_handback": True, "pkg_settle": True, "pkg_settle_max_days": 8,
              "pkg_tau_h_days": 2.0, "pkg_tau_o1_days": 1.0, "pkg_tw_s": 72.4, "pkg_set4_init_mv": 3.0,
              "pkg_exc_scale": 1.0, "pkg_closure_dlnr": 0.06, "pkg_closure_rate": 0.05, "pkg_h_bounds": [0.5, 2.0],
              "r1_background": True, "r1_sigma_mv": 2.0, "r1_r_spont_hz": 1.5, "r1_j_e_mv": 0.131, "r1_j_i_mv": 0.45,
              "relay_rule": "1/N", "istdp_from_day": 1, "istdp_r0_days": 99}


def fsha(f):
    return hashlib.sha256((ROOT / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def version() -> str:
    return hashlib.sha256("".join(f"{f} {fsha(f)}\n" for f in VERSION_FILES).encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- the generated kernel (check-gen)
def gen_kernel_text():
    src = inspect.getsource(C21._kernel_d21.py_func)
    lines = src.splitlines()
    out, n = [], [0, 0, 0, 0]
    for ln in lines:
        s = ln.strip()
        if ln.startswith("@"):
            continue
        if ln.rstrip().endswith("gate):  # D21 gate"):
            out.append(ln.replace("gate):  # D21 gate", "gate,  # D21 gate"))
            out.append("                o1_on, o1d, r1_on, r1_mask, lamE, lamI, jE, jI, nf):" + TAG)
            continue
        ln2 = ln.replace("def _kernel_d21(", "def _kernel_pkg(")
        if "noise_mv * sq * np.random.normal()" in ln2:
            ln2 = ln2.replace("noise_mv * sq * np.random.normal()", "noise_mv * nf[i] * sq * np.random.normal()") + TAG
            n[0] += 1
        out.append(ln2)
        ind = ln[:len(ln) - len(ln.lstrip())]
        if s == "Ii[i] *= di" and n[1] == 0:
            n[1] += 1
            out += [ind + "if r1_on and r1_mask[i]:" + TAG,
                    ind + "    Ie[i] += jE * np.random.poisson(lamE[i] * dt * 1e-3)" + TAG,
                    ind + "    Ii[i] += jI * np.random.poisson(lamI[i] * dt * 1e-3)" + TAG]
        if s == "v = w[k] + eta4 * (ypost[post[k]] - alpha[post[k]])":
            n[2] += 1
            out += [ind + "if o1_on:" + TAG, ind + "    v = w[k] * o1d[post[k]]" + TAG]
        if s == "for q in range(i4_ptr[i], i4_ptr[i + 1]):":
            n[3] += 1
            out += [ind + "    if o1_on:" + TAG, ind + "        break" + TAG]
    if n != [1, 1, 1, 1]:
        raise SystemExit(f"check-gen: anchor lines not found once each: {n}")
    kern = "\n".join(out) + "\n"
    back = []
    for ln in kern.splitlines():
        if ln.endswith(TAG) and "nf[i]" not in ln:
            continue
        ln = ln.replace("noise_mv * nf[i] * sq", "noise_mv * sq").replace(TAG, "")
        ln = ln.replace("_kernel_pkg(", "_kernel_d21(").replace("gate,  # D21 gate", "gate):  # D21 gate")
        back.append(ln)
    if back != [ln for ln in lines if not ln.startswith("@")]:
        raise SystemExit("check-gen: the tagged lines removed do not give _kernel_d21")
    run_src = inspect.getsource(C21.D21Circuit.run)
    for o, nw in (("        _kernel_d21(n,", "        _kernel_pkg(n,"),
                  ("onset, et_on, cnt_on, bool(trig and self.gate))",
                   "onset, et_on, cnt_on, bool(trig and self.gate), self.o1_on, self.o1d, self.r1_on, self.r1_mask,\n"
                   "                    self.lamE, self.lamI, self.jE, self.jI, self.nf)")):
        if run_src.count(o) != 1:
            raise SystemExit(f"check-gen: run() anchor {o!r} not found once")
        run_src = run_src.replace(o, nw)
    return kern, run_src


def check_gen():
    kern, run_src = gen_kernel_text()
    t = (ROOT / "cpm" / "circuit_pkg.py").read_text(encoding="utf-8")
    a = t.index("def _kernel_pkg(")
    b = t.index("\n\n\nclass PkgCircuit")
    k_ok = t[a:b + 1] == kern
    r_ok = t[t.index("    def run(self, ms: float"):] == run_src
    res = {"label": LABEL_CHECK, "kernel_equal_generated": k_ok, "run_equal_generated": r_ok,
           "n_tagged_lines": kern.count(TAG), "pass": k_ok and r_ok}
    return res


# ---------------------------------------------------------------- the rules as functions (used by runner and checks)
def o1_factor(rbar, rstar, lam, rfloor):
    """D35 item 1: the per-cell factor held for a window, exp(lambda x e) with e = ln max(rbar, floor) - ln max(r*,
    floor); the kernel multiplies each set-4 weight onto the cell by it at every CA3i spike (gain on), then clips."""
    return np.exp(lam * (np.log(np.maximum(rbar, rfloor)) - np.log(np.maximum(rstar, rfloor))))


def sensor_step(rbar, rate, t_s, Tw):
    """D31 item 2: rbar <- rbar + (n / t - rbar)(1 - exp(-t / T_w))."""
    return rbar + (rate - rbar) * (1.0 - math.exp(-t_s / Tw))


def handback(w, wstar, tauH, wmin, wmax):
    """D31 item 4 (P-A): w <- w* + (w - w*) exp(-1 day / tau_H), clipped."""
    return np.clip(wstar + (w - wstar) * math.exp(-1.0 / tauH), wmin, wmax)


def err(rstar, rbar, rfloor):
    return (rstar - rbar) / np.maximum(rstar, rfloor)


def h_update(H, e, tauH, lo, hi):
    """D31 item 5: H <- clip(H exp(e x 1 day / tau_H), lo, hi)."""
    return np.clip(H * np.exp(e / tauH), lo, hi)


def h_window(H, kappa, t_s, Tw, rstar, rbar, rfloor, lo, hi):
    """D34 items 3 and 4: after a waking window of t_s seconds, ln H += kappa (t / T_w)(ln max(r*, floor) - ln max(rbar,
    floor)), clipped to [ln lo, ln hi]; written multiplicatively so kappa 0 leaves H bit unchanged."""
    return np.clip(H * np.exp(kappa * (t_s / Tw) * (np.log(np.maximum(rstar, rfloor)) - np.log(np.maximum(rbar, rfloor)))),
                   lo, hi)


def track(x, target, tauH):
    """D31 item 6.4: x <- x + (target - x)(1 - exp(-1 day / tau_H))."""
    return x + (target - x) * (1.0 - math.exp(-1.0 / tauH))


def closure_day(hist, thr_dlnr, thr_rate):
    """D31 item 6.5. hist[k] for settling day k (1-based; day 1 has no tracking step): (median |d ln r*|, |rate change|).
    Returns the first day d >= 3 such that days d - 1 and d both satisfy both thresholds, or None."""
    ok = {d: (v is not None and v[0] < thr_dlnr and v[1] < thr_rate and all(x < thr_dlnr for x in v[2:]))
          for d, v in hist.items()}                    # D34 item 6: a third entry, median |d ln H_bg|, if R1 is on
    for d in sorted(hist):
        if d >= 3 and ok.get(d) and ok.get(d - 1):
            return d
    return None


# ---------------------------------------------------------------- R1 constants from the kernel's own PSPs (D32 item 2)
def psp_constants(tau_m=20.0, tau_e=5.0, tau_i=8.0, dt=DT, T_ms=400.0):
    """Unit jump into Ie (Ii), integrated with the kernel's own update order (V uses the input, then it decays):
    peak (mV per unit jump), area (mV s per unit jump) and integral of the PSP squared (mV^2 s per unit jump^2)."""
    out = {}
    for nm, tau_s in (("E", tau_e), ("I", tau_i)):
        d = math.exp(-dt / tau_s)
        V, I, vs = 0.0, 1.0, []
        for _ in range(int(T_ms / dt)):
            V += dt * (-V) / tau_m + I * dt / tau_m
            I *= d
            vs.append(V)
        v = np.asarray(vs)
        out[nm] = {"peak": float(v.max()), "area_mv_s": float(v.sum() * dt / 1000.0),
                   "sq_mv2_s": float((v ** 2).sum() * dt / 1000.0)}
    return out


def brunel_rate(mu, sig_v, tau_s=0.020, ref_s=0.002, th=-50.0, vr=-62.0):
    """Brunel 2000 (Brunel and Hakim 1999) stationary LIF rate; the white-noise amplitude is sqrt(2) x the free Vm SD."""
    sb = math.sqrt(2.0) * sig_v
    a, b = (vr - mu) / sb, (th - mu) / sb
    x = np.linspace(a, b, 20001)
    y = np.array([math.exp(u * u) * math.erfc(-u) for u in x])
    return 1.0 / (ref_s + tau_s * math.sqrt(math.pi) * float(np.trapezoid(y, x)))


def brunel_d0(sig_v, r_hz, rest=-65.0, **kw):
    lo, hi = 0.0, 30.0
    for _ in range(60):
        m = 0.5 * (lo + hi)
        if brunel_rate(rest + m, sig_v, **kw) < r_hz:
            lo = m
        else:
            hi = m
    return 0.5 * (lo + hi)


def r1_fields(p):
    pc = psp_constants(p["tau_pyr"], p["tau_e"], p["tau_i"])
    jE = p["r1_j_e_mv"] / pc["E"]["peak"]
    jI = p["r1_j_i_mv"] / pc["I"]["peak"]
    ratio = (jE * pc["E"]["area_mv_s"]) / (jI * pc["I"]["area_mv_s"])
    var = jE ** 2 * pc["E"]["sq_mv2_s"] + ratio * jI ** 2 * pc["I"]["sq_mv2_s"]
    d0b = brunel_d0(p["r1_sigma_mv"], p["r1_r_spont_hz"], rest=p["v_rest"], tau_s=p["tau_pyr"] / 1000.0,
                    ref_s=p["ref_pyr"] / 1000.0 if "ref_pyr" in p else 0.002, th=p["v_th"], vr=p["v_reset"])
    key = pt_key(p["r1_sigma_mv"], p["r1_r_spont_hz"])
    tab = p.get("r1_d0_table") or {}
    gtab = p.get("r1_g_bg_table") or {}
    return {"r1_jump_e": jE, "r1_jump_i": jI, "r1_i_over_e": ratio, "r1_var_per_hz": var,
            "r1_d0_mv": tab.get(key), "r1_d0_brunel_mv": d0b, "r1_g_bg": gtab.get(key), "r1_psp": pc}


def pt_key(sig, rs):
    return f"{float(sig):g},{float(rs):g}"


def prepare(params):
    """Adds the derived R1 constants (logged in the run file) when r1_background is on; otherwise returns the input."""
    p = dict(params)
    if p.get("relay_rule", "1/N") != "1/N":
        raise NotImplementedError("relay_rule 1/sqrt (A7, S10c only) is built with M2")
    if p.get("r1_background"):
        p.update(r1_fields(p))
        if p["r1_d0_mv"] is None or p["r1_g_bg"] is None:
            raise SystemExit("D34: no numeric D0 / G_bg for this (sigma, r_spont) in the parameter file: run build-d0")
    if p.get("pkg_scaling") and p.get("pkg_g_ref_s") is None and p.get("pkg_tau_h_days") not in (None, "inf") \
            and not p.get("pkg_gain_measure"):
        raise SystemExit("D34: no measured G_ref,S (check f) in the parameter file: refusing")
    if p.get("pkg_o1") and p.get("pkg_g_ref_i") is None and p.get("pkg_tau_o1_days") not in (None, "inf") \
            and not p.get("pkg_gain_measure"):
        raise SystemExit("D35: no measured G_ref,I (check f') in the parameter file: refusing")
    return p


# ---------------------------------------------------------------- nursery world (D31 item 6.2)
def nursery_seed():
    for s in range(NURSERY_FROM, NURSERY_FROM + 200):
        try:
            w = W.build(s)
        except ValueError:
            continue
        return s, w
    raise SystemExit("no nursery world builds in 9001 to 9200")


def schedule_hash(world):
    rows = [[m.t, m.day, m.place, m.dwell_min, list(m.events)] for m in world["moments"]]
    return hashlib.sha256(json.dumps(rows).encode("utf-8")).hexdigest()


def rewire_events(world, circuit_seed):
    """Every group event of a visit gets a group drawn uniformly from the 9 groups by default_rng([seed, 31, day,
    index]); the home sleep moment is kept. A drawn "sleep" group is carried under the alias "sleep#n" so it cannot
    start a sleep (the runner maps it to group 3)."""
    gidx = {g: i for i, g in enumerate(W.GROUPS)}
    moments, k_day = [], {}
    for m in world["moments"]:
        if "sleep" in m.events and m.place == world["home"]:
            moments.append(m)
            continue
        ev = []
        for e in m.events:
            if e not in gidx:
                ev.append(e)
                continue
            k = k_day.get(m.day, 0)
            k_day[m.day] = k + 1
            g = int(np.random.default_rng([circuit_seed, 31, m.day, k]).integers(len(W.GROUPS)))
            ev.append("sleep#n" if W.GROUPS[g] == "sleep" else W.GROUPS[g])
        moments.append(dataclasses.replace(m, events=ev))
    return dict(world, moments=moments)


# ---------------------------------------------------------------- the runner
class PkgRunner(R.D27rRunner):
    def __init__(self, world, params, seed):
        super().__init__(world, params, seed)
        c, p = self.c, self.c.p
        self.seed = seed
        self.on = {k: bool(p.get(k, False)) for k in ("pkg_o1", "pkg_scaling", "pkg_handback", "pkg_settle",
                                                      "r1_background")}
        self.active = any(self.on[k] for k in ("pkg_o1", "pkg_scaling", "pkg_handback", "r1_background"))
        if (self.on["pkg_o1"] or self.on["r1_background"]) and not self.on["pkg_settle"]:
            raise SystemExit("O1 and R1 need the settling phase (their set points come from it): refusing")
        c0, c1 = c.sl["ca3"]
        self.ca3 = slice(c0, c1)
        self.i4 = np.nonzero(c.inh4)[0]
        self.n4 = np.bincount(c.post[self.i4], minlength=c.N)
        self.Tw = float(p.get("pkg_tw_s", 72.4))
        self.rfloor = 1.0 / self.Tw
        th = p.get("pkg_tau_h_days", 2.0)
        self.tauH = math.inf if th in (None, "inf") else float(th)
        self.h_lo, self.h_hi = p.get("pkg_h_bounds", [0.5, 2.0])
        to1 = p.get("pkg_tau_o1_days", 1.0)
        self.tau_o1 = math.inf if to1 in (None, "inf") else float(to1)
        gi, rir = p.get("pkg_g_ref_i"), p.get("pkg_r_i_ref")
        if not (self.on["pkg_o1"] and math.isfinite(self.tau_o1)):
            self.lam_o1 = 0.0
        else:
            self.lam_o1 = None if gi is None else 1.0 / (float(gi) * self.tau_o1) / (float(rir) * self.Tw)
        self.rbar, self.rstar = np.zeros(c.N), np.zeros(c.N)
        self.rbar1 = np.zeros(c.N)                    # D34 item 2: report-only copy with D31's T_w (W6)
        self.Ts = self.Tw * float(p.get("pkg_ts_frac", 0.25))
        fin = math.isfinite(self.tauH)
        gs, gb = p.get("pkg_g_ref_s"), p.get("r1_g_bg")
        if self.on["pkg_scaling"] and fin:
            self.kappa_s = 1.0 / (float(gs) * self.tauH) if gs is not None else None
        else:
            self.kappa_s = 0.0
        if self.on["r1_background"] and fin:
            self.kappa_bg = 1.0 / (float(gb) * self.tauH) if gb is not None else None
        else:
            self.kappa_bg = 0.0
        self.lnHbg_day = None
        self.slow_on = not self.on["pkg_settle"]       # D34 items 3, 4: off on settling day S1 (no set point yet)
        self.measure = None                           # check (f): per-cell waking counts with plasticity off
        self.wstar = c.w[self.i4].copy()
        self.lived_days = 0
        self.settling = False
        self.frozen_sp = False
        self.last_boundary = {}
        self.cohorts, self.ramps = [], []
        self.in_cohort = np.zeros(len(c.w), bool)
        self._win = None
        if self.on["r1_background"]:
            ev0, ec50 = c.sl["ev"][0], c.sl["ec5"][0]
            self.rd = np.nonzero(c.r1_mask)[0]
            self.rd_grp = np.where(self.rd >= ev0, (self.rd - ev0) // C.EV_CELLS, -1)
            in5 = (self.rd >= ec50) & (self.rd < c.sl["ec5"][1])
            self.rd_grp[in5] = (self.rd[in5] - ec50) // int(c.sizes["reg"])
        if float(p.get("pkg_set4_init_mv", 3.0)) != 3.0:                    # D33 axis A3
            c.w[self.i4] = float(p["pkg_set4_init_mv"])
            self.wstar = c.w[self.i4].copy()
        fx = float(p.get("pkg_exc_scale", 1.0))
        if fx != 1.0:                                                         # D33 axis A4: w0 x factor on sets 1 to 3
            m = c.sc_mask
            for a in (c.w, c.w0, c.w0_orig, c.wcap, c.wcap_orig):
                a[m] *= fx
            if c.wstep_orig is not None:
                c.wstep[m] *= fx
                c.wstep_orig[m] *= fx
            c.T0[:, 1:4] *= fx
            c.target[:, 1:4] *= fx
        s1 = np.nonzero(c.plastic == 1)[0]                                    # set-1 synapses by post (ramp record)
        o = np.argsort(c.post[s1], kind="stable")
        self.s1_sorted = s1[o]
        self.s1_ptr = np.searchsorted(c.post[self.s1_sorted], np.arange(c.N + 1))
        self.out["pkg"] = {"daily": [], "boundaries": [], "settle": None, "ramps": self.ramps, "retention": None,
                           "r1": {k: p.get(k) for k in ("r1_jump_e", "r1_jump_i", "r1_i_over_e", "r1_var_per_hz",
                                                        "r1_d0_mv", "r1_psp", "r1_sigma_mv", "r1_r_spont_hz")}
                           if self.on["r1_background"] else None, "switches": self.on, "tau_h_days": th}

    # ------------------------------------------------------------ waking plastic windows: sensor, O1 term, records
    def _waking(self, kw):
        return bool(kw.get("plastic")) and self.plastic and not self.in_sleep and self.frozen is None

    def _run(self, ms, **kw):
        c = self.c
        wk = self._waking(kw)
        own = None
        if wk and self.on["pkg_o1"] and self.slow_on:                     # S1: O1 at gain 0, no set point yet
            c.o1d[self.ca3] = o1_factor(self.rbar[self.ca3], self.rstar[self.ca3], self.lam_o1, self.rfloor)
        if wk and self.on["r1_background"]:
            ev0 = c.sl["ev"][0]
            on = [g for g in range(len(W.GROUPS)) if c.ev_drive[ev0 + g * C.EV_CELLS] > 0.0]
            own = np.isin(self.rd_grp, on)
        res = super()._run(ms, **kw)
        if self.measure is not None and not self.in_sleep and self.frozen is None:
            cnt = res[0] if isinstance(res, tuple) else res
            self.measure[0] += cnt
            self.measure[1] += ms
        if wk and self.active:
            cnt = res[0] if isinstance(res, tuple) else res
            t = ms / 1000.0
            a, a1 = 1.0 - math.exp(-t / self.Ts), 1.0 - math.exp(-t / self.Tw)
            s = self.ca3
            self.rbar1[s] += (cnt[s] / t - self.rbar1[s]) * a1
            self.rbar[s] += (cnt[s] / t - self.rbar[s]) * a
            if self.on["pkg_scaling"] and self.slow_on:                     # D34 item 3, after every waking window
                c.H[s] = h_window(c.H[s], self.kappa_s, t, self.Tw, self.rstar[s], self.rbar[s], self.rfloor,
                                  self.h_lo, self.h_hi)
                c.apply_H()
            if own is not None:
                idx = self.rd[~own]
                self.rbar1[idx] += (cnt[idx] / t - self.rbar1[idx]) * a1
                self.rbar[idx] += (cnt[idx] / t - self.rbar[idx]) * a
                if self.settling and self.slow_on and not self.frozen_sp:   # D34 item 4, settling only
                    rs = np.full(len(idx), c.p["r1_r_spont_hz"])
                    c.Hbg[idx] = h_window(c.Hbg[idx], self.kappa_bg, t, self.Tw, rs, self.rbar[idx], self.rfloor,
                                          self.h_lo, self.h_hi)
                    c.apply_bg()
        if kw.get("bins") and wk:
            self._win = c.last_rec
        return res

    def _groups(self, events):
        return [3 if e == "sleep#n" else self.g_index[e] for e in events if e in self.g_index or e == "sleep#n"]

    def _visit(self, m):
        self._win = None
        groups = self._groups(m.events)
        if not self.settling and groups:
            for co in self.cohorts:
                if co["censored"] is None and co["P"] == m.place and co["G"] in groups:
                    co["censored"] = m.day
        super()._visit(m)
        rec, self._win = self._win, None
        if rec is not None and groups and not self.settling:
            self._btsp_records(m, groups, rec)

    def _btsp_records(self, m, groups, rec):
        """D33 owner addition (ramp) and D33 item 7 (cohorts). Reads the window record only; no random draw."""
        c = self.c
        P = m.place
        e0 = c.sl["ec"][0]
        rP = self.R[P]
        te = c.p["tau_e"] / 1000.0
        dpre = rec["w_end_pre"] - rec["w_start"]
        for g in groups:
            ens = self.ens[g]
            plat = ens[rec["plat_n"][ens] > 0]
            if not len(plat):
                continue
            ramp, hh = [], []
            for i in plat.tolist():
                k = self.s1_sorted[self.s1_ptr[i]:self.s1_ptr[i + 1]]
                ramp.append(float(np.sum(dpre[k] * rP[c.pre[k] - e0]) * te))
                hh.append(float(c.H[i]))
            q = lambda a: [float(np.percentile(a, 10)), float(np.median(a)), float(np.percentile(a, 90))]  # noqa: E731
            self.ramps.append({"day": m.day, "t": m.t, "P": P, "G": g, "cells": (plat - self.ca3.start).tolist(),
                               "ramp_mv": ramp, "H": hh, "ramp_p10_med_p90": q(ramp), "H_p10_med_p90": q(hh)})
            idx = self.syn_p_g(P, g)
            idx = idx[np.isin(c.post[idx], plat) & (rec["w_end_post"][idx] > rec["w_start"][idx]) & ~self.in_cohort[idx]]
            if len(idx):
                self.in_cohort[idx] = True
                self.cohorts.append({"day": m.day, "P": P, "G": g, "idx": idx, "censored": None, "points": [],
                                     "w_form": None, "prev": None})

    def _sleep(self, day):
        if not self.settling and self.frozen is None and self.plastic:
            self._retention_point(day)
        return super()._sleep(day)

    def _retention_point(self, day):
        """t_form and the daily points: the end of the day's waking time, before sleep (D33 item 7)."""
        c = self.c
        for co in self.cohorts:
            if co["censored"] is not None and day >= co["censored"]:
                continue
            idx = co["idx"]
            w = c.w[idx]
            H = c.H[c.post[idx]]
            rho = w / c.w0[idx]
            if co["w_form"] is None:
                if co["day"] != day:
                    continue
                co["w_form"] = float(w.sum())
                co["points"].append({"day": day, "R": 1.0})
            else:
                rp, Hp, wp = co["prev"]
                s_n = float(np.sum(rp * c.w0_orig[idx] * H) / np.sum(rp * c.w0_orig[idx] * Hp))
                Rn = float(w.sum() / co["w_form"])
                co["points"].append({"day": day, "R": Rn, "scaling": s_n, "rest": (Rn / co["points"][-1]["R"]) / s_n})
            co["prev"] = (rho, H, w)

    def retention_summary(self):
        out = []
        for co in self.cohorts:
            out.append({"day": co["day"], "P": co["P"], "G": co["G"], "n_syn": int(len(co["idx"])), "w_form": co["w_form"],
                        "censored_from_day": co["censored"], "points": co["points"],
                        "w0_uniform": bool(np.ptp(self.c.w0_orig[co["idx"]]) == 0.0)})
        return out

    # ------------------------------------------------------------ days and the advance between them
    def _live_day(self, day, by_day):
        c = self.c
        self._w4_start = c.w[self.i4].copy()
        self.lived_days += 1
        r = super()._live_day(day, by_day)
        return r

    def boundary(self, day):
        """The lived-time advance after `day` (D31 item 5 order as amended by D34 item 3, which moves step (2), the H
        update, and the reader's H_bg out of the advance into every waking window): (1) P-A hand-back, then the settling
        tracking of r* and w* (this builder's order: last, so a day's error is read against the set point that day ran
        with). The lived-time decay and D18's BTSP reset follow in the next _advance as before. Settling day S1 only
        initialises the set points and turns the window rules on."""
        c, p = self.c, self.c.p
        s = self.ca3
        b = {"after_day": day, "settling": self.settling}
        wk = self._wake.get(day)
        rate = wk[0] / (wk[1] / 1000.0) if wk and wk[1] > 0 else None
        if self.settling and day == 1:
            if rate is None:
                raise A.HarnessFault("settling S1 has no waking plastic time")
            self.rbar[s] = rate
            self.rbar1[s] = rate
            self.rstar[s] = rate
            self.wstar = c.w[self.i4].copy()
            if self.kappa_s is None or self.kappa_bg is None or self.lam_o1 is None:
                raise SystemExit("D34/D35: the window rules need G_ref,S, G_bg and G_ref,I: refusing to leave S1")
            self.slow_on = True
            if self.on["r1_background"]:
                self.lnHbg_day = np.log(c.Hbg[self.rd])
            b["init"] = True
            self.out["pkg"]["boundaries"].append(b)
            return b
        fin = math.isfinite(self.tauH)
        if self.on["pkg_handback"] and fin:
            w4 = c.w[self.i4].copy()
            c.w[self.i4] = handback(w4, self.wstar, self.tauH, p["istdp_wmin"], p["istdp_wmax"])
            b["handback_per_post"] = (np.bincount(c.post[self.i4], weights=c.w[self.i4] - w4, minlength=c.N)[s]
                                      / np.maximum(self.n4[s], 1))
        if self.on["pkg_scaling"]:
            b["e_log"] = np.log(np.maximum(self.rstar[s], self.rfloor)) - np.log(np.maximum(self.rbar[s], self.rfloor))
        if self.on["r1_background"] and self.settling and not self.frozen_sp:
            ln = np.log(c.Hbg[self.rd])
            b["median_abs_dlnHbg"] = float(np.median(np.abs(ln - self.lnHbg_day)))
            self.lnHbg_day = ln
        if self.settling and not self.frozen_sp:
            old = np.maximum(self.rstar[s], self.rfloor)
            self.rstar[s] = track(self.rstar[s], self.rbar[s], self.tauH)
            self.wstar = track(self.wstar, c.w[self.i4], self.tauH)
            b["median_abs_dlnr"] = float(np.median(np.abs(np.log(np.maximum(self.rstar[s], self.rfloor)) - np.log(old))))
        self.last_boundary = b
        self.out["pkg"]["boundaries"].append({k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in b.items()})
        return b

    def log_day(self, day, phase, rr):
        """D31 item 9 (report only; no random draw)."""
        c = self.c
        s = self.ca3
        wk = self._wake.get(day)
        rate = wk[0] / (wk[1] / 1000.0) if wk and wk[1] > 0 else np.zeros(s.stop - s.start)
        w4 = c.w[self.i4]
        per = lambda v: np.bincount(c.post[self.i4], weights=v, minlength=c.N)[s] / np.maximum(self.n4[s], 1)  # noqa: E731
        sums = c._plastic_sums()
        d = {"day": day, "phase": phase, "rates": {k: rr.get(k) for k in ("dg", "ca3", "ca3i", "ca1", "ca1i", "ev", "eci",
                                                                           "ca1r", "ec5")},
             "rbar": self.rbar[s].tolist(), "rstar": self.rstar[s].tolist(), "waking_rate": np.asarray(rate).tolist(),
             "H": c.H[s].tolist(), "set4_mean_per_post": per(w4).tolist(),
             "set4_at0_per_post": np.bincount(c.post[self.i4], weights=(w4 <= c.p["istdp_wmin"]).astype(float),
                                              minlength=c.N)[s].astype(int).tolist(),
             "o1_amount_per_post": per(w4 - self._w4_start).tolist(),
             "set_sum_over_target": {str(k): float(np.mean(sums[s, k] / np.maximum(c.target[s, k], 1e-12)))
                                     for k in (1, 2, 3)},
             "frac_set4_at_bounds": [float(np.mean(w4 <= c.p["istdp_wmin"])), float(np.mean(w4 >= c.p["istdp_wmax"]))],
             "frac_H_at_bounds": [float(np.mean(c.H[s] <= self.h_lo)), float(np.mean(c.H[s] >= self.h_hi))],
             "set4_mean": float(w4.mean())}
        if self.on["r1_background"]:
            d["Hbg"] = {k: c.Hbg[slice(*c.sl[k])].tolist() for k in ("ev", "ec5")}
            d["reader_rbar"] = {k: self.rbar[slice(*c.sl[k])].tolist() for k in ("ev", "ec5")}
            d["reader_rbar1"] = {k: self.rbar1[slice(*c.sl[k])].tolist() for k in ("ev", "ec5")}
        d["rbar1"] = self.rbar1[s].tolist()
        self.out["pkg"]["daily"].append(d)
        return d

    # ------------------------------------------------------------ settling (D31 item 6)
    def enter_nursery(self, nursery_seed_):
        p = self.c.p
        nw = rewire_events(W.build(nursery_seed_), self.seed)
        saved = (self.w, self.R, self.day_moments, p["istdp_from_day"])
        self.w = nw
        self.R = self.enc.for_places(list(nw["places"]) + list(nw["novel"]))
        self.day_moments = {}
        for m in nw["moments"]:
            self.day_moments.setdefault(m.day, []).append(m)
        p["istdp_from_day"] = 2                                  # S1 is a sensor day: O1 gain 0
        self.settling = True
        return saved

    def settle(self, nursery_seed_):
        c, p = self.c, self.c.p
        maxd = int(p.get("pkg_settle_max_days", 8))
        if not self.on["pkg_settle"] or maxd == 0:
            return None
        saved = self.enter_nursery(nursery_seed_)
        hist, rates, closed = {}, [], None
        t0 = time.perf_counter()
        try:
            for k in range(1, maxd + 1):
                rr = self._live_day(k, self.day_moments)
                rates.append(rr)
                b = self.boundary(k)
                if k >= 2:
                    prev = rates[-2]["ca3"]
                    hist[k] = (b["median_abs_dlnr"], abs(rr["ca3"] / prev - 1.0) if prev > 0 else math.inf)
                    if "median_abs_dlnHbg" in b:
                        hist[k] += (b["median_abs_dlnHbg"],)
                self.log_day(k, "settle", rr)
                print(json.dumps({"settle_day": k, "wall_s": round(time.perf_counter() - t0, 1), "ca3": round(rr["ca3"], 4),
                                  "ca3i": round(rr["ca3i"], 3), "ev": round(rr["ev"], 3), "eci": round(rr.get("eci", 0), 3),
                                  "ec5": round(rr.get("ec5", 0), 3), "hist": hist.get(k),
                                  "H_med": float(np.median(c.H[self.ca3])), "set4_mean": float(c.w[self.i4].mean())}),
                      flush=True)
                closed = closure_day(hist, p["pkg_closure_dlnr"], p["pkg_closure_rate"])
                if closed is not None:
                    break
        finally:
            self.w, self.R, self.day_moments, p["istdp_from_day"] = saved
            self.settling = False
        self.frozen_sp = True
        st = {"nursery_seed": nursery_seed_, "nursery_schedule_hash": schedule_hash(W.build(nursery_seed_)),
              "closed_on_day": closed, "stationary": closed is not None, "days_run": len(rates),
              "hist": {str(k): v for k, v in hist.items()}, "rates": rates, "sim_s": self.sim_s,
              "wall_s": time.perf_counter() - t0}
        # transplant into world 1: lived time restarts, the nursery's logs are moved aside
        self.t_last = 0.0
        self._wake, self._sleep_ms = {}, {}
        self.out["rates"], self.out["sleep"] = [], []
        self.out["templates_ca1"], self.out["templates_ca3"] = {}, {}
        self.windows, self.l4, self.walk, self.route = [], [], [], []
        self.lived_days_settle = self.lived_days
        st["snapshot_hash"] = self.snapshot_hash()
        self.out["pkg"]["settle"] = st
        return st

    def snapshot_hash(self):
        c = self.c
        h = hashlib.sha256(self.state_hash().encode())
        for a in (c.w, c.H, self.rstar, self.wstar, c.Hbg, c.V, c.Ie, c.Ii, c.xpre, c.ypost, c.v_rest):
            h.update(np.ascontiguousarray(a).tobytes())
        return h.hexdigest()

    # ------------------------------------------------------------ world-1 lived days (D13 run_lived form plus the package)
    def run_world(self, days, by_day):
        t0 = time.perf_counter()
        for day in range(1, days + 1):
            if day > 1:
                self.boundary(day - 1)
            r = self._live_day(day, by_day)
            gp, gn = self._guard_cues(day)
            g1 = G.g1_day(r, gp, gn, self.c)
            g1["day"] = day
            self.out["a0"]["g1"].append(g1)
            self._day_probes(day)
            self.log_day(day, "world", r)
            print(json.dumps({"day": day, "wall_s": round(time.perf_counter() - t0, 1), "ca3": round(r["ca3"], 4),
                              "ca3i": round(r["ca3i"], 3), "cue_mean": round(g1["ca3_cue_mean"], 4)}), flush=True)
        self.out["pkg"]["retention"] = self.retention_summary()
        return self.out


# ---------------------------------------------------------------- build checks
def write_check(name, res):
    CHECKS.mkdir(parents=True, exist_ok=True)
    res = {"label": LABEL_CHECK, "version": version(), **res}
    (CHECKS / f"{name}.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({"check": name, "pass": res.get("pass")}, default=str), flush=True)
    return res


def by_day_of(world):
    out = {}
    for m in world["moments"]:
        out.setdefault(m.day, []).append(m)
    return out


def check_a1(arm):
    """(a1): D27r item 3.1.3's harness with PkgCircuit and PkgRunner substituted, switches absent (params_d21 at D16
    sizes), against the committed D21 run file (D20.c1)."""
    R.S10cCircuit = PkgCircuit
    R.D27rRunner = PkgRunner
    vv = "pkg_a1_" + version()[:16]
    R.version = lambda cand_sha=None: vv
    R.OUT = CHECKS / "a1"
    ok = R.identity_d16(arm)
    return write_check(f"a1_{arm}", {"arm": arm, "pass": bool(ok),
                                     "detail": json.loads((R.OUT / f"identity_d16_{arm}.json").read_text(encoding="utf-8"))})


def check_a2():
    """(a2): 800 cells, switches absent, seed 101, day 1 and its guard cues: S10c check_build's hashes."""
    ref = json.loads(S10C_CHECK.read_text(encoding="utf-8"))["hashes"]["S10cCircuit_at_D16_sizes"]
    RT.RouteCircuit = PkgCircuit
    world = W.build(1)
    r = PkgRunner(world, R.d16_params(), 101)
    r._live_day(1, by_day_of(world))
    r._guard_cues(1)
    got = [r.state_hash(), hashlib.sha256(np.ascontiguousarray(r.c.V).tobytes()).hexdigest(), int(r.c.counts.sum()),
           int(len(r.c.w))]
    return write_check("a2", {"ref": ref, "got": got, "pass": got == ref})


def lived_run(params, seed, days, settle_seed=None):
    RT.RouteCircuit = PkgCircuit
    world = W.build(1)
    r = PkgRunner(world, prepare(params), seed)
    if settle_seed is not None:
        r.settle(settle_seed)
    hs = []
    t0 = time.perf_counter()
    for day in range(1, days + 1):
        if day > 1:
            r.boundary(day - 1)
        rr = r._live_day(day, by_day_of(world))
        gp, gn = r._guard_cues(day)
        g1 = G.g1_day(rr, gp, gn, r.c)
        g1["day"] = day
        r.out["a0"]["g1"].append(g1)
        r._day_probes(day)
        hs.append({"day": day, "state": r.state_hash(), "V": hashlib.sha256(np.ascontiguousarray(r.c.V).tobytes()).hexdigest(),
                   "rates": {k: rr.get(k) for k in ("dg", "ca3", "ca3i", "ca1", "ev", "eci", "ca1r", "ec5")},
                   "cue_mean": g1["ca3_cue_mean"], "n_spikes": int(r.c.counts.sum()),
                   "core": hashlib.sha256(b"".join(np.ascontiguousarray(a).tobytes() for a in
                                                   (r.c.w, r.c.V, r.c.Ie, r.c.Ii, r.c.counts))).hexdigest()})
        print(json.dumps({"day": day, "wall_s": round(time.perf_counter() - t0, 1), "ca3": rr["ca3"],
                          "cue_mean": g1["ca3_cue_mean"]}), flush=True)
    return r, hs


def check_b():
    """(b): each rule at its neutral setting equals off, bit identical: scaling on with tau_H infinite, the hand-back on
    with tau_H infinite (skipped by the code), settling on with 0 days. 800 cells, seed 101, lived days 1 and 2."""
    base = R.d16_params()
    arms = {"off": base,
            "scaling_tauH_inf": dict(base, pkg_scaling=True, pkg_tau_h_days="inf"),
            "handback_tauH_inf": dict(base, pkg_handback=True, pkg_tau_h_days="inf"),
            "settle_0_days": dict(base, pkg_settle=True, pkg_settle_max_days=0),
            "o1_tauO1_inf": dict(base, pkg_o1=True, pkg_tau_o1_days="inf", pkg_settle=True, pkg_settle_max_days=0,
                                 istdp_from_day=1)}
    res = {}
    for nm, p in arms.items():
        _, hs = lived_run(p, 101, 2, settle_seed=nursery_seed()[0] if nm in ("settle_0_days", "o1_tauO1_inf") else None)
        res[nm] = hs
    # the O1 arm runs set 4 at gain 1 (D13's state hash includes the gain), so it is compared on weights, V, currents,
    # counts, rates and cue means (D35 neutral setting: lambda 0 multiplies every set-4 weight by exactly 1.0)
    core = lambda hs: [{k: d[k] for k in ("day", "V", "rates", "cue_mean", "n_spikes", "core")} for d in hs]  # noqa: E731
    ok = all(res[nm] == res["off"] for nm in arms if nm != "o1_tauO1_inf") and core(res["o1_tauO1_inf"]) == core(res["off"])
    return write_check("b", {"arms": res, "pass": ok})


def check_a3():
    """(a3): S10c B01, switches absent, seed 101, lived days 1 to 4: day rates, cue means and cues under 5% equal the
    confirmation summary to every stored digit."""
    p, _ = R.load_cand()
    ref = json.loads(B01_D4.read_text(encoding="utf-8"))
    r, hs = lived_run(p, 101, 4)
    g1 = {x["day"]: x for x in r.out["a0"]["g1"]}
    keys = ("ca3", "ca3i", "ca1", "dg", "ev", "eci", "ca1r", "ec5")
    rates_eq = all(a.get(k) == b.get(k) for a, b in zip(r.out["rates"], ref["rates"]) for k in keys) and \
        len(r.out["rates"]) == len(ref["rates"])
    cue_eq = all(g1[d]["ca3_cue_mean"] == ref["cue_mean"][str(d)] for d in range(1, 5))
    low_eq = all(sum(1 for v in g1[d]["ca3_cue"].values() if v < 0.05) == ref["cues_below_5pct"][str(d)] for d in range(1, 5))
    return write_check("a3", {"rates_equal": rates_eq, "cue_mean_equal": cue_eq, "cues_below_5pct_equal": low_eq,
                              "days": hs, "pass": rates_eq and cue_eq and low_eq})


# ---------------------------------------------------------------- single-cell harness on _kernel_pkg
def mini(N, pre, post, w, kind, inh4, is_input):
    M = len(w)
    o = np.argsort(pre, kind="stable")
    pre, post, w, kind, inh4 = (np.asarray(a)[o] for a in (pre, post, w, kind, inh4))
    ptr = np.searchsorted(pre, np.arange(N + 1)).astype(np.int64)
    i4 = np.nonzero(inh4)[0]
    o4 = i4[np.argsort(post[i4], kind="stable")]
    i4_ptr = np.searchsorted(post[o4], np.arange(N + 1)).astype(np.int64)
    S_ = {"V": np.full(N, -65.0), "Ie": np.zeros(N), "Ii": np.zeros(N), "ref": np.zeros(N), "tau": np.full(N, 20.0),
          "ref_t": np.full(N, 2.0), "inhib": np.zeros(N, np.bool_), "is_input": np.asarray(is_input, np.bool_),
          "rates_in": np.zeros(N), "ev_drive": np.zeros(N), "ptr": ptr, "post": post.astype(np.int32),
          "w": w.astype(np.float64), "kind": kind.astype(np.int8), "plastic": np.zeros(M, np.int8),
          "enabled": np.ones(M, np.bool_), "pl_ptr": np.zeros(N + 1, np.int64), "pl_idx": np.zeros(0, np.int64),
          "pre": pre.astype(np.int32), "xpre": np.zeros(N), "ypost": np.zeros(N), "counts": np.zeros(N, np.int64),
          "v_rest": np.full(N, -65.0), "wcap": np.full(M, 1e9), "layer": np.full(N, -1, np.int8),
          "inh4": inh4.astype(np.bool_), "i4_ptr": i4_ptr, "i4_idx": o4.astype(np.int64), "alpha": np.zeros(N),
          "wstep": np.zeros(M), "w0": np.ones(M), "et": np.zeros(N), "isg": np.zeros(N), "plat_t": np.zeros(N),
          "plat_done": np.zeros(N, np.bool_), "thr": np.zeros(N), "ring": np.zeros((4, 1), np.int32),
          "cnt": np.zeros(1, np.int32), "ring_pos": np.zeros(1, np.int64), "cls": np.full(M, -1, np.int8),
          "grp": np.full(N, -1, np.int8), "o1d": np.zeros(N), "r1_mask": np.zeros(N, np.bool_), "lamE": np.zeros(N),
          "lamI": np.zeros(N), "nf": np.ones(N)}
    return S_


def kcall(S_, n, seed, plastic_on=False, eta4=0.0, v_th=-50.0, noise_mv=0.0, o1_on=False, r1_on=False, jE=0.0, jI=0.0):
    N, M = len(S_["V"]), len(S_["w"])
    _kernel_pkg(n, S_["V"], S_["Ie"], S_["Ii"], S_["ref"], S_["tau"], S_["ref_t"], S_["inhib"], S_["is_input"],
                S_["rates_in"], S_["ev_drive"], S_["ptr"], S_["post"], S_["w"], S_["kind"], S_["plastic"], S_["enabled"],
                S_["pl_ptr"], S_["pl_idx"], S_["pre"], S_["xpre"], S_["ypost"], S_["counts"], S_["v_rest"], v_th, -62.0,
                5.0, 8.0, noise_mv, DT, plastic_on, 0.0, 0.0, 20.0, 20.0, S_["wcap"], 1.0, seed,
                np.zeros((0, 0), np.bool_), 0, 0.0, S_["layer"], np.zeros((n // 4000, 6), np.int64), 4000,
                np.zeros(0, np.int64), np.zeros(0, np.int64), 1200, 0, S_["inh4"], S_["i4_ptr"], S_["i4_idx"],
                S_["alpha"], eta4, 0.0, 15.0, False, S_["wstep"], S_["w0"], S_["et"], S_["isg"], S_["plat_t"],
                S_["plat_done"], S_["thr"], S_["ring"], S_["cnt"], S_["ring_pos"], np.zeros(N, np.int64), 0, 0, 0,
                1.0, 1000.0, 1.0, 1000.0, 300.0, 3.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0,
                np.zeros(M), np.zeros(M), np.zeros(M), S_["cls"], np.zeros((n // 400 + 1, 6, 3)), S_["grp"],
                np.zeros((n // 40 + 1, 4), np.int64), np.full(N, -1, np.int64), np.zeros(N), np.zeros(N, np.int64),
                False, o1_on, S_["o1d"], r1_on, S_["r1_mask"], S_["lamE"], S_["lamI"], jE, jI, S_["nf"])


def check_o1():
    """D31 8 (c), O1: one CA3 cell, 120 set-4 inputs at 8 Hz, post Poisson at rbar for 72.4 s, and post spikes locked
    5 ms after pre spikes at the same mean rate."""
    eta, rI, Tw, rstar = 0.0616, 8.0, 72.4, 0.5
    lam = 1.0 / (5.0 * 1.0) / (8.0 * Tw)                  # D35 form at G_ref,I 5, tau_O1 1 day, r_I,ref 8 Hz
    n_in = 120
    N = n_in + 1
    post_i = n_in
    out, ok = [], True
    for ratio in (0.8, 1.0, 1.2):
        rbar = ratio * rstar
        expect = lam * math.log(ratio) * rI * Tw            # mean d ln w per synapse
        for mode in ("poisson", "locked"):
            S_ = mini(N, np.arange(n_in), np.full(n_in, post_i), np.full(n_in, 3.0), np.ones(n_in), np.ones(n_in, bool),
                      np.ones(N, bool))
            S_["o1d"][post_i] = float(o1_factor(np.array([rbar]), np.array([rstar]), lam, 1.0 / Tw)[0])
            S_["rates_in"][:n_in] = rI
            nst = int(round(Tw * 1000.0 / DT))
            if mode == "poisson":
                S_["rates_in"][post_i] = rbar
                kcall(S_, nst, 11, plastic_on=True, eta4=eta, o1_on=True)
            else:
                rng = np.random.default_rng(5)
                p_lock = rbar / (n_in * rI)
                due = {}
                for st in range(nst):
                    S_["rates_in"][post_i] = 1.0 / (DT * 1e-3) if due.pop(st, False) else 0.0
                    c_before = int(S_["counts"][:n_in].sum())
                    kcall(S_, 1, 1000 + st, plastic_on=True, eta4=eta, o1_on=True)
                    for _ in range(int(S_["counts"][:n_in].sum()) - c_before):
                        if rng.random() < p_lock:
                            due[st + 20] = True
            dw = float(np.mean(np.log(S_["w"] / 3.0)))
            post_rate = float(S_["counts"][post_i] / Tw)
            good = (abs(dw) <= 1e-12) if expect == 0.0 else abs(dw / expect - 1.0) <= 0.05
            ok &= good
            out.append({"rbar_over_rstar": ratio, "mode": mode, "mean_dw": dw, "expected": expect, "post_rate_hz": post_rate,
                        "pre_rate_hz": float(S_["counts"][:n_in].mean() / Tw), "pass": good})
    by = {(x["rbar_over_rstar"], x["mode"]): x["mean_dw"] for x in out}
    lock_eq = all(abs(by[(r_, "locked")] - by[(r_, "poisson")]) <= 0.05 * max(abs(by[(r_, "poisson")]), 1e-12)
                  or (by[(r_, "poisson")] == 0.0 and by[(r_, "locked")] == 0.0) for r_ in (0.8, 1.0, 1.2))
    return {"rows": out, "locked_equals_uncorrelated_within_5pct": lock_eq, "pass": bool(ok and lock_eq)}


def check_units():
    res = {}
    rng = np.random.default_rng(3)
    w0, ws = rng.uniform(0, 15, 50), rng.uniform(0, 15, 50)
    w = w0.copy()
    for _ in range(7):
        w = handback(w, ws, 2.0, -1e9, 1e9)
    cf = ws + (w0 - ws) * math.exp(-7 / 2.0)
    res["handback"] = {"max_rel": float(np.max(np.abs(w - cf) / np.maximum(np.abs(cf), 1e-300))),
                       "pass": bool(np.max(np.abs(w - cf) / np.maximum(np.abs(cf), 1e-300)) <= 1e-12)}
    rstar = rng.uniform(0.1, 1.0, 40)
    seq = [rstar * rng.uniform(0.85, 1.15, 40) for _ in range(6)]
    H = np.ones(40)
    ts = rng.uniform(0.025, 9.0, len(seq))               # D34: the per-window log rule, windows of 25 ms to 9 s
    for rb, tw in zip(seq, ts):
        H = h_window(H, 0.04, tw, 72.4, rstar, rb, 0.0138, 0.5, 2.0)
    cf = np.clip(np.exp(sum(0.04 * (tw / 72.4) * (np.log(rstar) - np.log(rb)) for rb, tw in zip(seq, ts))), 0.5, 2.0)
    inside = bool(np.all((cf > 0.5) & (cf < 2.0)))
    Hb = h_window(np.ones(3), 1.0, 72.4, 72.4, np.array([1.0, 1.0, 1.0]), np.array([1e3, 1e-3, 1.0]), 0.0138, 0.5, 2.0)
    k0 = h_window(np.full(4, 1.37), 0.0, 3.0, 72.4, np.array([0.0, 1.0, 2.0, 0.5]), np.array([0.3, 0.0, 9.0, 0.5]),
                  0.0138, 0.5, 2.0)
    inside = inside and bool(np.all(k0 == 1.37))         # kappa 0 leaves H bit unchanged (check b's neutral setting)
    res["H"] = {"max_rel": float(np.max(np.abs(H - cf) / cf)), "inside_bounds": inside, "bounds_clip": Hb.tolist(),
                "pass": bool(np.max(np.abs(H - cf) / cf) <= 1e-12 and inside and Hb.tolist() == [0.5, 2.0, 1.0])}
    # one _scale call with targets T0 x H (rate 0.5) moves each set sum to T0 H x 0.5 + sum x 0.5 (no clip)
    Np, M = 5, 200
    post = rng.integers(0, Np, M).astype(np.int32)
    plastic = rng.integers(1, 4, M).astype(np.int8)
    ww = rng.uniform(0.5, 2.0, M)
    T0 = np.zeros((Np, 4))
    np.add.at(T0, (post, plastic), rng.uniform(0.5, 2.0, M))
    Hc = rng.uniform(0.6, 1.6, Np)
    T = T0 * Hc[:, None]
    sums = np.zeros((Np, 4))
    np.add.at(sums, (post, plastic), ww)
    w2 = ww.copy()
    C._scale(w2, post, plastic, T, sums, 0.5, np.full(M, 1e9))
    s2 = np.zeros((Np, 4))
    np.add.at(s2, (post, plastic), w2)
    want = 0.5 * T + 0.5 * sums
    m = sums > 0
    res["scale_call"] = {"max_rel": float(np.max(np.abs(s2[m] - want[m]) / want[m])),
                         "pass": bool(np.max(np.abs(s2[m] - want[m]) / want[m]) <= 1e-12)}
    # settling bookkeeping on a synthetic series: tracking and closure against a direct computation
    rates = [np.full(4, 0.6), np.full(4, 0.55), np.full(4, 0.52), np.full(4, 0.515), np.full(4, 0.513), np.full(4, 0.512)]
    pop = [0.6, 0.55, 0.52, 0.515, 0.513, 0.512]
    rs, hist = rates[0].copy(), {}
    for k in range(2, 7):
        old = rs.copy()
        rs = track(rs, rates[k - 1], 2.0)
        hist[k] = (float(np.median(np.abs(np.log(rs) - np.log(old)))), abs(pop[k - 1] / pop[k - 2] - 1.0))
    got = closure_day(hist, 0.06, 0.05)
    a = 1.0 - math.exp(-0.5)
    rd, direct = 0.6, None
    okd = {}
    for k in range(2, 7):
        rn = rd + (pop[k - 1] - rd) * a
        okd[k] = abs(math.log(rn) - math.log(rd)) < 0.06 and abs(pop[k - 1] / pop[k - 2] - 1.0) < 0.05
        rd = rn
        if direct is None and k >= 3 and okd[k] and okd.get(k - 1):
            direct = k
    res["settling"] = {"closure_day": got, "direct": direct, "rstar_final": float(rs[0]), "direct_rstar_final": rd,
                       "pass": got == direct and float(rs[0]) == rd}
    res["o1"] = check_o1()
    res["product_form"] = check_product_form()
    res["pass"] = all(v["pass"] for v in res.values())
    return write_check("c", res)


def k18_via_pkg(*args):
    """_kernel_d18's argument list run on _kernel_pkg with the D20 records, gate, O1 and R1 off."""
    N, M = len(args[1]), len(args[13])
    n = args[0]
    _kernel_pkg(*args, np.zeros(M), np.zeros(M), np.zeros(M), np.full(M, -1, np.int8), np.zeros((n // 400 + 1, 6, 3)),
                np.full(N, -1, np.int8), np.zeros((n // 40 + 1, 4), np.int64), np.full(N, -1, np.int64), np.zeros(N),
                np.zeros(N, np.int64), False, False, np.zeros(N), False, np.zeros(N, np.bool_), np.zeros(N), np.zeros(N),
                0.0, 0.0, np.ones(N))


def check_product_form():
    """D19's single-cell harness on _kernel_pkg with H = 1.3: W = w / (w0 H) equals D19's committed kernel values at the
    anchors to 1e-9 (H 1.0 run alongside)."""
    src = inspect.getsource(D19.run_kernel)
    reps = (("def run_kernel(g, c, t0_ms, t1_ms, trig_ms, seed=1, trig_on=True):",
             "def run_kernel_H(g, c, t0_ms, t1_ms, trig_ms, seed=1, trig_on=True, H_=1.0):"),
            ("w = np.concatenate([g.W0, [0.0]]).astype(np.float64)", "w = np.concatenate([g.W0 * H_, [0.0]]).astype(np.float64)"),
            ("w0 = np.concatenate([np.ones(n), [1.0]])", "w0 = np.concatenate([np.full(n, H_), [1.0]])"),
            ('wcap = np.concatenate([np.full(n, c["wmax"]), [1.0]])', 'wcap = np.concatenate([np.full(n, c["wmax"] * H_), [1.0]])'),
            ('return {"W": w[:n].copy(),', 'return {"W": w[:n] / H_,'),
            ("        _kernel_d18(k,", "        k18_via_pkg(k,"))
    for o, nw in reps:
        if src.count(o) != 1:
            raise SystemExit(f"product form: harness anchor {o!r} not found once")
        src = src.replace(o, nw)
    ns = dict(vars(D19))
    ns["k18_via_pkg"] = k18_via_pkg
    exec(compile(src, "<pkg_run_kernel_H>", "exec"), ns)
    rk = ns["run_kernel_H"]
    P = json.loads(D19.PARAMS_FILE.read_text(encoding="utf-8"))
    Gd = D19.grids(P["fitted"], P["d18"], P["single_spike"])
    ref = json.loads(next((ROOT / "results" / "d19").glob("d19_*.json")).read_text(encoding="utf-8"))
    refr = ref["arms"]
    names = ["S_sat_d18"] + [f"S_d18timing_d18_on{on}" for on in (30, 50, 100, 500)]
    rows, ok = [], True
    for nm in names:
        g, c, ta, tb, _ = Gd[nm]
        w13 = rk(g, c, ta, tb, 0.0, H_=1.3)["W"][0]
        w10 = rk(g, c, ta, tb, 0.0, H_=1.0)["W"][0]
        wref = refr[nm]["W_kernel"][0] if nm in refr else None
        good = bool(wref is not None and abs(w13 - wref) <= 1e-9 and abs(w10 - wref) <= 1e-9)
        ok &= good
        rows.append({"grid": nm, "W_H1.3": w13, "W_H1.0": w10, "W_d19_committed": wref, "pass": good})
    return {"rows": rows, "pass": bool(ok)}


# ---------------------------------------------------------------- D34: numeric D0, reader checks, CA3 gain and settling
POINTS = [(s_, r_) for s_ in (1.0, 2.0, 4.0) for r_ in (0.75, 1.5, 3.0)]
PARAM_FILES = {"800": ROOT / "a0" / "params_pkg_800.json", "s10c": ROOT / "a0" / "params_pkg_s10c.json"}


def reader_fields(sig, rs, extra=None):
    p = dict(R.d16_params(), **{k: v for k, v in PKG_CENTRE.items() if k.startswith("r1_")})
    p.update(extra or {})
    p.update(r1_sigma_mv=sig, r1_r_spont_hz=rs)
    return r1_fields(p)


def reader_cell(f, sig, D):
    S_ = mini(1, np.zeros(0, int), np.zeros(0, int), np.zeros(0), np.zeros(0), np.zeros(0, bool), np.zeros(1, bool))
    lamE = sig ** 2 / f["r1_var_per_hz"]
    S_["r1_mask"][0], S_["lamE"][0], S_["lamI"][0], S_["nf"][0] = True, lamE, f["r1_i_over_e"] * lamE, 0.0
    S_["v_rest"][0] = -65.0 + D
    S_["V"][0] = S_["v_rest"][0]
    return S_


def run_cell_D(f, sig, D, T_s, seed):
    S_ = reader_cell(f, sig, D)
    kcall(S_, int(round(2000.0 / DT)), seed, r1_on=True, jE=f["r1_jump_e"], jI=f["r1_jump_i"])
    c0 = int(S_["counts"][0])
    kcall(S_, int(round(T_s * 1000.0 / DT)), seed + 1, r1_on=True, jE=f["r1_jump_e"], jI=f["r1_jump_i"])
    return float((S_["counts"][0] - c0) / T_s)


def run_cell(f, sig, Hb, T_s, seed):
    return run_cell_D(f, sig, Hb * f["r1_d0_mv"], T_s, seed)


def numeric_d0(f, sig, rs, seed):
    """D34 item 1: bisection on D with common random numbers (one seed), at least 1,000 expected spikes per evaluation,
    stopped when the bracket is under 0.01 mV. Bracket: Brunel D0 - 3 mV to + 8 mV (checked to straddle r_spont)."""
    T = 1000.0 / rs
    lo, hi = f["r1_d0_brunel_mv"] - 3.0, f["r1_d0_brunel_mv"] + 8.0
    if not (run_cell_D(f, sig, lo, T, seed) < rs < run_cell_D(f, sig, hi, T, seed)):
        raise SystemExit(f"numeric D0: bracket does not straddle r_spont at {sig}, {rs}")
    n = 0
    while hi - lo >= 0.01:
        m = 0.5 * (lo + hi)
        n += 1
        if run_cell_D(f, sig, m, T, seed) < rs:
            lo = m
        else:
            hi = m
    return 0.5 * (lo + hi), n


def vm_skew(f, sig, D, seed, T_ms=100_000.0):
    S_ = reader_cell(f, sig, D)
    nst = int(round(T_ms / DT))
    Vs = np.empty(nst)
    for st in range(nst):
        kcall(S_, 1, seed + st, v_th=1e9, r1_on=True, jE=f["r1_jump_e"], jI=f["r1_jump_i"])
        Vs[st] = S_["V"][0]
    v = Vs[int(1000.0 / DT):]
    return float(np.mean((v - v.mean()) ** 3) / v.std() ** 3)


def build_d0():
    """D34 item 1: the 9-point D0 table and G_bg (item 4, central difference at D0 x exp(+-0.05), 3,000 expected
    spikes, common random numbers), written to a0/params_pkg_800.json and a0/params_pkg_s10c.json with the seeds and the
    kernel file hash; Brunel logged beside. Skew of free Vm (threshold removed) reported per sigma."""
    d0t, gt, rows = {}, {}, []
    for k, (sig, rs) in enumerate(POINTS):
        f = reader_fields(sig, rs)
        seed = 31_000 + 100 * k
        D0, n = numeric_d0(f, sig, rs, seed)
        T = 3000.0 / rs
        rp = run_cell_D(f, sig, D0 * math.exp(0.05), T, seed + 50)
        rm = run_cell_D(f, sig, D0 * math.exp(-0.05), T, seed + 50)
        G = (math.log(rp) - math.log(rm)) / 0.10
        d0t[pt_key(sig, rs)], gt[pt_key(sig, rs)] = D0, G
        rows.append({"sigma": sig, "r_spont": rs, "D0_numeric": D0, "D0_brunel": f["r1_d0_brunel_mv"],
                     "minus_brunel": D0 - f["r1_d0_brunel_mv"], "bisection_steps": n, "seed": seed, "G_bg": G,
                     "rate_plus": rp, "rate_minus": rm})
        print(json.dumps(rows[-1]), flush=True)
    skew = {f"{sig:g}": vm_skew(reader_fields(sig, 1.5), sig, d0t[pt_key(sig, 1.5)], 8_000_000) for sig in (1.0, 2.0, 4.0)}
    meta = {"r1_d0_table": d0t, "r1_g_bg_table": gt,
            "r1_d0_seeds": {pt_key(r_["sigma"], r_["r_spont"]): r_["seed"] for r_ in rows},
            "r1_d0_kernel_sha256": fsha("cpm/circuit_pkg.py")}
    for pf in PARAM_FILES.values():
        old = json.loads(pf.read_text(encoding="utf-8")) if pf.exists() else {}
        new = dict(PKG_CENTRE, **{k: v for k, v in old.items() if k in ("pkg_g_ref_s", "pkg_g_i", "pkg_gain_meta")}, **meta)
        pf.write_text(json.dumps(new, indent=1, sort_keys=True), encoding="utf-8", newline="\n")
    return write_check("d0_build", {"rows": rows, "free_vm_skew": skew, "pass": True})


def check_r1b():
    """(r1-i) threshold removed as D32 item 6, at the numeric D0; (r1-ii) on 3 held-out seeds per point the rate at H_bg 1
    is within 10% of r_spont at all 9 points (1,000 expected spikes each)."""
    tab = json.loads(PARAM_FILES["800"].read_text(encoding="utf-8"))
    rows, ok = {"r1_i": [], "r1_ii": []}, True
    for sig in (1.0, 2.0, 4.0):
        f = reader_fields(sig, 1.5, tab)
        lamE = sig ** 2 / f["r1_var_per_hz"]
        lamI = f["r1_i_over_e"] * lamE
        D = f["r1_d0_mv"]
        S_ = reader_cell(f, sig, D)
        de, di = math.exp(-DT / 5.0), math.exp(-DT / 8.0)
        nst = int(round(100_000.0 / DT))
        Vs = np.empty(nst)
        kE = kI = 0
        for st in range(nst):
            ie0, ii0 = S_["Ie"][0], S_["Ii"][0]
            kcall(S_, 1, 7_000_000 + st, v_th=1e9, r1_on=True, jE=f["r1_jump_e"], jI=f["r1_jump_i"])
            kE += int(round((S_["Ie"][0] - ie0 * de) / f["r1_jump_e"]))
            kI += int(round((S_["Ii"][0] - ii0 * di) / f["r1_jump_i"]))
            Vs[st] = S_["V"][0]
        Vs = Vs[int(1000.0 / DT):]
        m_, sd = float(Vs.mean() + 65.0), float(Vs.std())
        good = abs(m_ - D) <= 0.10 * D and abs(sd - sig) <= 0.10 * sig and abs(kE / 100.0 / lamE - 1) <= 0.02 \
            and abs(kI / 100.0 / lamI - 1) <= 0.02
        ok &= good
        rows["r1_i"].append({"sigma": sig, "D_mv": D, "vm_mean_above_rest": m_, "vm_sd": sd, "countE_hz": kE / 100.0,
                             "lamE": lamE, "countI_hz": kI / 100.0, "lamI": lamI, "pass": bool(good)})
    for k, (sig, rs) in enumerate(POINTS):
        f = reader_fields(sig, rs, tab)
        rates = [run_cell(f, sig, 1.0, 1000.0 / rs, 41_000 + 100 * k + 10 * j) for j in range(3)]
        good = all(abs(r_ / rs - 1.0) <= 0.10 for r_ in rates)
        ok &= good
        rows["r1_ii"].append({"sigma": sig, "r_spont": rs, "D0": f["r1_d0_mv"], "rates": rates, "pass": bool(good)})
    return write_check("r1b", {**rows, "pass": bool(ok)})


def settle_cell(step_fn, read_fn, h0, kappa, target, tau_rec, n_days=8, n_win=18, Tw=72.4):
    """Shared by (e) and (h): one cell, 72.4 s waking per day in n_win windows; sensor T_s = 0.25 x T_w from 0; day 1 a
    sensor day; the D34 window rule from day 2. step_fn(H, t_s) runs one window and returns its rate; read_fn(H) is a
    300 s read with H frozen. Returns the ln H path after every window; the pass rule is pair_eval (D35)."""
    H, rbar = h0, 0.0
    path, reads = [], {}
    t = Tw / n_win
    for day in range(1, n_days + 1):
        for _ in range(n_win):
            r_ = step_fn(H, t)
            rbar = sensor_step(rbar, r_, t, 0.25 * Tw)
            if day >= 2:
                H = float(h_window(np.array([H]), kappa, t, Tw, np.array([target]), np.array([rbar]), 1.0 / Tw, 0.5, 2.0)[0])
            path.append(math.log(H))
        if day in (6, 8):
            reads[day] = read_fn(H)
    return {"tau_rec": tau_rec, "H_start": h0, "H_final": H, "reads": reads, "path": path,
            "max_abs_lnH": max(abs(x) for x in path)}


def pair_eval(rp, rm, d, target, need, n_win=18, key="path", bound=math.log(2.0)):
    """D35 (owner, declared before the runs): overshoot = the largest -p(t), p(t) = (x+(t) - x-(t)) / 2 after every
    window, limit 25% of d; each run's read on day `need` within 20% of target; ln H never at a bound. The stationary SD
    of ln H over days 4 to 8 is reported only."""
    p = [(a - b) / 2.0 for a, b in zip(rp[key], rm[key])]
    over = max(0.0, max(-x for x in p))
    reads_ok = all(abs(r_["reads"][need] / target - 1.0) <= 0.20 for r_ in (rp, rm))
    bnd_ok = all(r_["max_abs_lnH"] < bound - 1e-12 for r_ in (rp, rm))
    sd = [float(np.std(r_["path"][3 * n_win:8 * n_win])) for r_ in (rp, rm)]
    return {"overshoot_paired": over, "limit": 0.25 * d, "reads": [rp["reads"][need], rm["reads"][need]],
            "read_day": need, "reads_ok": reads_ok, "bounds_ok": bnd_ok, "stationary_sd_days4_8": sd,
            "paired_by_day": p[n_win - 1::n_win], "pass": bool(over <= 0.25 * d and reads_ok and bnd_ok)}


def check_e():
    """(e) re-run on fresh seeds (D35): reader single-cell settling, sigma 2, each r_spont, each tau_rec 1, 2, 4, pairs
    started at H_bg exp(+-0.05) on shared noise seeds; the paired overshoot rule."""
    tab = json.loads(PARAM_FILES["800"].read_text(encoding="utf-8"))
    rows, ok = [], True
    for k, rs in enumerate((0.75, 1.5, 3.0)):
        f = reader_fields(2.0, rs, tab)
        for tau in (1.0, 2.0, 4.0):
            runs = {}
            for sgn in (1, -1):
                S_ = reader_cell(f, 2.0, f["r1_d0_mv"] * math.exp(0.05 * sgn))
                kcall(S_, int(round(2000.0 / DT)), 151_000 + k, r1_on=True, jE=f["r1_jump_e"], jI=f["r1_jump_i"])
                cnt = [0]

                def step(H, t, S_=S_, f=f, cnt=cnt, k=k):
                    S_["v_rest"][0] = -65.0 + H * f["r1_d0_mv"]
                    c0 = int(S_["counts"][0])
                    cnt[0] += 1
                    kcall(S_, int(round(t * 1000.0 / DT)), 152_000 + 1000 * k + cnt[0], r1_on=True, jE=f["r1_jump_e"],
                          jI=f["r1_jump_i"])
                    return (S_["counts"][0] - c0) / t

                runs[sgn] = settle_cell(step, lambda H, f=f, k=k: run_cell(f, 2.0, H, 300.0, 159_000 + k),
                                        math.exp(0.05 * sgn), 1.0 / (f["r1_g_bg"] * tau), rs, tau)
            ev = pair_eval(runs[1], runs[-1], 0.05, rs, 6 if tau < 4 else 8)
            ev.update({"r_spont": rs, "tau_rec": tau, "G_bg": f["r1_g_bg"],
                       "H_final": [runs[1]["H_final"], runs[-1]["H_final"]]})
            ok &= ev["pass"]
            rows.append(ev)
            print(json.dumps({k_: ev[k_] for k_ in ("r_spont", "tau_rec", "overshoot_paired", "reads", "pass")}), flush=True)
    return write_check("e2", {"rows": rows, "pass": bool(ok)})


def ca3_cell(rate_e, H, rate_i=10.0, w4=3.0, inh4=False):
    """(h), (h') one CA3-like cell: 400 excitatory Poisson inputs (jump 1.2, about 0.19 mV PSPs) scaled by H, 60
    inhibitory inputs with set 4's 3.0 weight (as set 4 under O1 in (h')), the circuit's 0.5 mV white noise."""
    nE, nI = 400, 60
    N = nE + nI + 1
    post = np.full(nE + nI, N - 1)
    w = np.concatenate([np.full(nE, 1.2 * H), np.full(nI, w4)])
    kind = np.concatenate([np.zeros(nE), np.ones(nI)])
    S_ = mini(N, np.arange(nE + nI), post, w, kind, np.concatenate([np.zeros(nE, bool), np.full(nI, inh4)]),
              np.concatenate([np.ones(nE + nI, bool), [False]]))
    S_["rates_in"][:nE] = rate_e
    S_["rates_in"][nE:nE + nI] = rate_i
    return S_, nE


def ca3_rate(rate_e, H, T_s, seed, rate_i=10.0, w4=3.0):
    S_, nE = ca3_cell(rate_e, H, rate_i)
    if np.ndim(w4) == 0:
        S_["w"][nE:] = w4
    else:
        S_["w"][nE:] = w4
    kcall(S_, int(round(2000.0 / DT)), seed, noise_mv=0.5)
    c0 = int(S_["counts"][-1])
    kcall(S_, int(round(T_s * 1000.0 / DT)), seed + 1, noise_mv=0.5)
    return float((S_["counts"][-1] - c0) / T_s)


def calib_rate_e(target, seed, rate_i=10.0):
    lo, hi = 1.0, 40.0
    while hi - lo > 1e-3:
        m = 0.5 * (lo + hi)
        lo, hi = (m, hi) if ca3_rate(m, 1.0, 2000.0, seed, rate_i) < target else (lo, m)
    return 0.5 * (lo + hi)


def check_h():
    """(h) re-run on fresh seeds (D35): the (e) harness on one CA3-like cell, sets 1 to 3 scaled by H, O1 off, pairs from
    H exp(+-0.1), each tau_rec, with the measured G_ref,S; the paired overshoot rule."""
    tab = json.loads(PARAM_FILES["800"].read_text(encoding="utf-8"))
    G_ref = tab.get("pkg_g_ref_s")
    if G_ref is None:
        raise SystemExit("check (h) needs G_ref,S")
    target = 0.5
    re_ = calib_rate_e(target, 161_000)
    rp, rm = ca3_rate(re_, math.exp(0.1), 4000.0, 161_500), ca3_rate(re_, math.exp(-0.1), 4000.0, 161_500)
    G_cell = (math.log(rp) - math.log(rm)) / 0.2
    rows, ok = [], True
    for tau in (1.0, 2.0, 4.0):
        runs = {}
        for sgn in (1, -1):
            S_, nE = ca3_cell(re_, math.exp(0.1 * sgn))
            kcall(S_, int(round(2000.0 / DT)), 162_000, noise_mv=0.5)
            cnt = [0]

            def step(H, t, S_=S_, nE=nE, cnt=cnt):
                S_["w"][:nE] = 1.2 * H
                c0 = int(S_["counts"][-1])
                cnt[0] += 1
                kcall(S_, int(round(t * 1000.0 / DT)), 162_100 + cnt[0], noise_mv=0.5)
                return (S_["counts"][-1] - c0) / t

            runs[sgn] = settle_cell(step, lambda H: ca3_rate(re_, H, 300.0, 164_000), math.exp(0.1 * sgn),
                                    1.0 / (G_ref * tau), target, tau)
        ev = pair_eval(runs[1], runs[-1], 0.1, target, 6 if tau < 4 else 8)
        ev.update({"tau_rec": tau, "H_final": [runs[1]["H_final"], runs[-1]["H_final"]]})
        ok &= ev["pass"]
        rows.append(ev)
        print(json.dumps({k_: ev[k_] for k_ in ("tau_rec", "overshoot_paired", "reads", "pass")}), flush=True)
    return write_check("h2", {"input_rate_hz": re_, "G_cell": G_cell, "G_ref_S": G_ref, "rows": rows, "pass": bool(ok)})


def check_hp():
    """(h') D35 item 5: the (h) cell with its 60 inhibitory inputs as set 4 under O1 (Poisson at r_I,ref), S and O1 on
    together at the centre (tau_rec 2, tau_O1 1) with kappa_S and lambda from (f'); pairs H exp(+-0.1) (w4 3.0) and
    w4 x exp(+-0.1) (H 1); the paired overshoot rule on the started variable."""
    tab = json.loads(PARAM_FILES["800"].read_text(encoding="utf-8"))
    G_s, G_i, r_ref = tab.get("pkg_g_ref_s"), tab.get("pkg_g_ref_i"), tab.get("pkg_r_i_ref")
    if None in (G_s, G_i, r_ref):
        raise SystemExit("check (h') needs G_ref,S, G_ref,I and r_I,ref from (f')")
    Tw, target, rf = 72.4, 0.5, 1.0 / 72.4
    kappa_s = 1.0 / (G_s * 2.0)
    lam = 1.0 / (G_i * 1.0) / (r_ref * Tw)
    re_ = calib_rate_e(target, 172_000, rate_i=r_ref)
    rows, ok = {}, True

    def run(h0, w40):
        S_, nE = ca3_cell(re_, h0, rate_i=r_ref, w4=w40, inh4=True)
        kcall(S_, int(round(2000.0 / DT)), 172_500, noise_mv=0.5)
        H, rbar, cnt = h0, 0.0, 0
        pH, pW, reads = [], [], {}
        t = Tw / 18
        for day in range(1, 9):
            for _ in range(18):
                S_["w"][:nE] = 1.2 * H
                if day >= 2:
                    S_["o1d"][-1] = float(o1_factor(np.array([rbar]), np.array([target]), lam, rf)[0])
                c0 = int(S_["counts"][-1])
                cnt += 1
                kcall(S_, int(round(t * 1000.0 / DT)), 173_000 + cnt, plastic_on=day >= 2, eta4=0.0616, noise_mv=0.5,
                      o1_on=True)
                r_ = (S_["counts"][-1] - c0) / t
                rbar = sensor_step(rbar, r_, t, 0.25 * Tw)
                if day >= 2:
                    H = float(h_window(np.array([H]), kappa_s, t, Tw, np.array([target]), np.array([rbar]), rf, 0.5, 2.0)[0])
                pH.append(math.log(H))
                pW.append(math.log(float(np.mean(S_["w"][nE:])) / 3.0))
            if day in (6, 8):
                reads[day] = ca3_rate(re_, H, 300.0, 179_000, rate_i=r_ref, w4=S_["w"][nE:].copy())
        return {"pathH": pH, "pathW": pW, "reads": reads, "max_abs_lnH": max(abs(x) for x in pH),
                "path": pH, "H_final": H, "w4_final": float(np.mean(S_["w"][nE:])),
                "w4_at_bounds": float(np.mean((S_["w"][nE:] <= 0.0) | (S_["w"][nE:] >= 15.0)))}

    for name, (a, b, key) in {"H": ((math.exp(0.1), 3.0), (math.exp(-0.1), 3.0), "pathH"),
                              "w4": ((1.0, 3.0 * math.exp(0.1)), (1.0, 3.0 * math.exp(-0.1)), "pathW")}.items():
        rp, rm = run(*a), run(*b)
        ev = pair_eval(rp, rm, 0.1, target, 6, key=key)
        ev.update({"H_final": [rp["H_final"], rm["H_final"]], "w4_final": [rp["w4_final"], rm["w4_final"]],
                   "w4_at_bounds": [rp["w4_at_bounds"], rm["w4_at_bounds"]]})
        ok &= ev["pass"]
        rows[name] = ev
        print(json.dumps({"pair": name, **{k_: ev[k_] for k_ in ("overshoot_paired", "reads", "pass")}}), flush=True)
    return write_check("hp", {"input_rate_hz": re_, "kappa_s": kappa_s, "lambda": lam, "rows": rows, "pass": bool(ok)})


# ---- check (f'): CA3 gain in the circuit, R = 8, and (g'): the combined-loop damping gate on held-out seed 103
ARMS = ("s+", "s-", "all+", "all-", "i4+", "i4-")
R_REPS = 8


def t_max_check():
    """(g'-2): the longest waking plastic window in world 1 and in the nursery world (visits, rehearsal cues)."""
    import cpm.run as CR
    out = {}
    for nm, w in (("world1", W.build(1)), ("nursery", W.build(nursery_seed()[0]))):
        vis = [CR.window_ms(m.dwell_min) for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN
               and not ("sleep" in m.events and m.place == w["home"])]
        out[nm] = {"visit_max_ms": max(vis), "cue_ms": CR.CUE_MS}
    t_max = max(max(v["visit_max_ms"], v["cue_ms"]) for v in out.values()) / 1000.0
    return write_check("tmax", {**out, "t_max_s": t_max, "pass": True})


def gain_run(seed, arms, smoke=False):
    """(f') nursery seed 9003, the 800-cell centre after day S1, then one waking day (nursery day 2) with plasticity off
    and that night's sleep skipped, from deep copies of the S1 state; repetition j re-seeds the circuit's and the
    runner's generators with default_rng([seed, 35, j]), the same for the + and - arms; counts pooled over j."""
    import copy
    ns, _ = nursery_seed()
    p = prepare(dict(base_params("800"), pkg_gain_measure=True))
    if smoke:                                            # cloud smoke: every code path, time-scaled, not a result
        p = A.apply_time_scale(0.02, p)
    RT.RouteCircuit = PkgCircuit
    r = PkgRunner(W.build(1), p, seed)
    t0 = time.perf_counter()
    r.enter_nursery(ns)
    r._live_day(1, r.day_moments)
    c = r.c
    s = r.ca3
    wk = r._wake[1]
    rstar = wk[0] / (wk[1] / 1000.0)
    n3 = s.stop - s.start
    sel = np.sort(np.random.default_rng([seed, 34]).choice(n3, n3 // 10, replace=False)) + s.start
    ens = sorted(set(np.concatenate([np.asarray(e) for e in c.ev_ca3]).tolist()))
    c4 = c.sl["ca3i"][0]
    pre4, post4 = c.pre[r.i4], c.post[r.i4]
    out = {"seed": seed, "nursery_seed": ns, "sel": (sel - s.start).tolist(), "rstar_S1": rstar.tolist(),
           "ens": [int(x - s.start) for x in ens], "runs": {}, "version": version(), "R": R_REPS,
           "set4_pre_by_post": {str(int(i - s.start)): (pre4[post4 == i] - c4).tolist() for i in sel},
           "w4_mean_by_post": {str(int(i - s.start)): float(c.w[r.i4][post4 == i].mean()) for i in sel}}
    in_sel = np.isin(c.post, sel)
    for nm in arms:
        cnt3, cnti, ms = np.zeros(n3), np.zeros(c.sl["ca3i"][1] - c4), 0.0
        for j in range(1 if smoke else R_REPS):
            q = copy.deepcopy(r)
            cq = q.c
            cq.rng = np.random.default_rng([seed, 35, j])
            q.rng = np.random.default_rng([seed, 35, j])
            fct = math.exp(0.1) if nm.endswith("+") else math.exp(-0.1)
            if nm.startswith("s"):
                cq.w[cq.sc_mask & in_sel] *= fct
            elif nm.startswith("all"):
                cq.w[cq.sc_mask] *= fct
            else:
                m4 = np.zeros(len(cq.w), bool)
                m4[q.i4] = True
                cq.w[m4 & in_sel] *= fct
            q.plastic = False
            q._sleep = lambda day: None
            q.measure = [np.zeros(cq.N), 0.0]
            q._live_day(2, q.day_moments)
            cnt3 += q.measure[0][s]
            cnti += q.measure[0][slice(*cq.sl["ca3i"])]
            ms += q.measure[1]
            print(json.dumps({"seed": seed, "arm": nm, "rep": j, "ca3_mean_hz": float(q.measure[0][s].mean() / (q.measure[1] / 1000.0)),
                              "wall_s": round(time.perf_counter() - t0, 1)}), flush=True)
        out["runs"][nm] = {"ca3_counts": cnt3.tolist(), "ca3i_counts": cnti.tolist(), "ms": ms}
    CHECKS.mkdir(parents=True, exist_ok=True)
    (CHECKS / f"{'smoke_' if smoke else ''}f2_gain_s{seed}_{'_'.join(a.replace('+', 'p').replace('-', 'm') for a in arms)}.json").write_text(
        json.dumps(out), encoding="utf-8")
    return out


def load_f2(seed):
    runs, meta = {}, None
    for fp in sorted(CHECKS.glob(f"f2_gain_s{seed}_*.json")):
        d = json.loads(fp.read_text(encoding="utf-8"))
        runs.update(d["runs"])
        meta = d
    if set(runs) != set(ARMS):
        raise SystemExit(f"(f'): seed {seed} has arms {sorted(runs)}")
    return meta, runs


def cells_f2(seed):
    """Per sampled cell: pooled two-sided secants (G_s, G_I), r_I (mean CA3i rate of its set-4 inputs, pooled over all
    six arms: this builder's reading), r*, w4, class; and the common-mode secants of every CA3 cell."""
    meta, runs = load_f2(seed)

    def sec(a, b):
        return (math.log(a) - math.log(b)) / 0.2 if a > 0 and b > 0 else float("nan")

    C_ = {k: np.asarray(v["ca3_counts"]) for k, v in runs.items()}
    rate_i = sum(np.asarray(v["ca3i_counts"]) for v in runs.values()) / (sum(v["ms"] for v in runs.values()) / 1000.0)
    gcm = [sec(a, b) for a, b in zip(C_["all+"], C_["all-"])]
    ens = set(meta["ens"])
    per = []
    for i in meta["sel"]:
        pre = meta["set4_pre_by_post"][str(i)]
        per.append({"seed": seed, "cell": i, "ens": i in ens, "G_s": sec(C_["s+"][i], C_["s-"][i]),
                    "G_I": -sec(C_["i4+"][i], C_["i4-"][i]), "r_I": float(rate_i[pre].mean()) if pre else 0.0,
                    "rstar": float(meta["rstar_S1"][i]), "w4": meta["w4_mean_by_post"][str(i)],
                    "n_spikes_s": [float(C_["s+"][i]), float(C_["s-"][i])],
                    "n_spikes_i4": [float(C_["i4+"][i]), float(C_["i4-"][i])]})
    return per, gcm


def check_fg():
    """(f') seeds 101 and 102 set G_ref,S = max(90th pct single-cell G, common-mode median), r_I,ref = median r_I and
    G_ref,I = 90th pct of G_I x r_I / r_I,ref (defined cells; undefined counted). (g') on held-out seed 103:
    K_i = G_s / (G_ref,S x 2) + G_I (r_I / r_I,ref) / (G_ref,I x 1); (g'-1) 90th pct at most 2 per day, per class
    (ensemble, other); (g'-2) max K_i x t_max / T_w at most 0.25. tau_O1 0.5 reported, not gated (owner)."""
    Tw = 72.4
    tmax = json.loads((CHECKS / "tmax.json").read_text(encoding="utf-8"))["t_max_s"]
    ref, gcm = [], []
    for s_ in (101, 102):
        p_, g_ = cells_f2(s_)
        ref += p_
        gcm += g_
    nan = lambda a: np.array(a, float)  # noqa: E731
    Gs = nan([x["G_s"] for x in ref])
    Gc = nan(gcm)
    G_ref_S = float(max(np.nanpercentile(Gs, 90), np.nanmedian(Gc)))
    r_ref = float(np.median([x["r_I"] for x in ref]))
    GIn = nan([x["G_I"] * x["r_I"] / r_ref for x in ref])
    G_ref_I = float(np.nanpercentile(GIn, 90))
    q = lambda a: [float(np.nanpercentile(a, z)) for z in (10, 50, 90)]  # noqa: E731
    held, _ = cells_f2(103)
    for x in held:
        x["K_S"] = x["G_s"] / (G_ref_S * 2.0)
        x["K_O1"] = x["G_I"] * (x["r_I"] / r_ref) / (G_ref_I * 1.0)
        x["K"] = x["K_S"] + x["K_O1"]
        x["K_tauO1_0.5"] = x["K_S"] + 2.0 * x["K_O1"]
    res = {"t_max_s": tmax, "G_ref_S": G_ref_S, "G_ref_I": G_ref_I, "r_I_ref": r_ref,
           "ref_G_single_p10_med_p90": q(Gs), "ref_G_common_mode_p10_med_p90": q(Gc), "ref_G_I_norm_p10_med_p90": q(GIn),
           "ref_undefined": {"G_s": int(np.isnan(Gs).sum()), "G_I": int(np.isnan(GIn).sum()), "n": len(ref),
                             "common_mode": int(np.isnan(Gc).sum()), "n_cm": len(Gc)},
           "ref_G_I_median_ens_other": [float(np.nanmedian([x["G_I"] for x in ref if x["ens"]])),
                                        float(np.nanmedian([x["G_I"] for x in ref if not x["ens"]]))]}
    gate, ok = {}, True
    for cls, m in (("ensemble", True), ("other", False)):
        K = nan([x["K"] for x in held if x["ens"] == m])
        K0 = nan([0.0 if math.isnan(x["K"]) else x["K"] for x in held if x["ens"] == m])
        Kh = nan([x["K_tauO1_0.5"] for x in held if x["ens"] == m])
        p90 = float(np.nanpercentile(K, 90)) if np.any(~np.isnan(K)) else float("nan")
        g1 = bool(p90 <= 2.0)
        ok &= g1
        gate[cls] = {"n": int(len(K)), "n_defined": int(np.sum(~np.isnan(K))), "K_p10_med_p90": q(K), "K_p90": p90,
                     "K_p90_undefined_as_0": float(np.percentile(K0, 90)), "pass_g1": g1,
                     "report_tauO1_0.5_K_p90": float(np.nanpercentile(Kh, 90))}
    Kall = nan([x["K"] for x in held])
    marg = float(np.nanmax(Kall) * tmax / Tw)
    gate["g2_margin_max"] = marg
    gate["g2_pass"] = bool(marg <= 0.25)
    ok &= gate["g2_pass"]
    for pf in PARAM_FILES.values():
        tab = json.loads(pf.read_text(encoding="utf-8"))
        tab.update(pkg_g_ref_s=G_ref_S, pkg_g_ref_i=G_ref_I, pkg_r_i_ref=r_ref,
                   pkg_gain_meta={"from": "check f' (D35), 800 cells, seeds 101 and 102, R 8", "version": version()})
        tab.pop("pkg_g_i", None)
        pf.write_text(json.dumps(tab, indent=1, sort_keys=True), encoding="utf-8", newline="\n")
    write_check("f2", {**res, "ref_cells": ref, "pass": True})
    return write_check("g2", {**res, "gate": gate, "held_out_cells": held, "pass": bool(ok)})


# ---------------------------------------------------------------- the settling pilot (D31 8 (d))
def base_params(base):
    if base == "800":
        p = R.d16_params()
    else:
        p, _ = R.load_cand()
    pf = PARAM_FILES[base]
    if not pf.exists():
        raise SystemExit(f"{pf} missing: run build-d0 (D34 item 1)")
    return dict(p, **json.loads(pf.read_text(encoding="utf-8")))


def settle_pilot(base, seed):
    ns, nw = nursery_seed()
    p = prepare(base_params(base))
    RT.RouteCircuit = PkgCircuit
    world = W.build(1)
    t0 = time.perf_counter()
    r = PkgRunner(world, p, seed)
    st = r.settle(ns)
    c = r.c
    s = r.ca3
    w4 = c.w[r.i4]
    q = lambda a: np.percentile(a, [5, 25, 50, 75, 95]).tolist()  # noqa: E731
    out = {"label": "D31 8 (d) settling pilot, build check, not a result", "base": base, "seed": seed,
           "version": version(), "nursery_seed": ns, "closed_on_day": st["closed_on_day"], "stationary": st["stationary"],
           "days_run": st["days_run"], "hist": st["hist"], "rates": st["rates"],
           "rstar_q": q(r.rstar[s]), "H_q": q(c.H[s]), "wstar_q": q(r.wstar), "set4_q": q(w4),
           "frac_set4_at_0_15": [float(np.mean(w4 <= 0.0)), float(np.mean(w4 >= 15.0))],
           "frac_H_at_bounds": [float(np.mean(c.H[s] <= 0.5)), float(np.mean(c.H[s] >= 2.0))],
           "Hbg_q": {k: q(c.Hbg[slice(*c.sl[k])]) for k in ("ev", "ec5")} if r.on["r1_background"] else None,
           "frac_Hbg_at_bounds": {k: [float(np.mean(c.Hbg[slice(*c.sl[k])] <= 0.5)),
                                      float(np.mean(c.Hbg[slice(*c.sl[k])] >= 2.0))] for k in ("ev", "ec5")},
           "r1": r.out["pkg"]["r1"], "daily": r.out["pkg"]["daily"], "boundaries": r.out["pkg"]["boundaries"],
           "snapshot_hash": st["snapshot_hash"], "sim_s": r.sim_s, "wall_s": time.perf_counter() - t0,
           "wall_per_sim_s": (time.perf_counter() - t0) / max(r.sim_s, 1e-9), "peak_rss_mb": A.R.peak_rss_mb()}
    OUT.mkdir(parents=True, exist_ok=True)
    f = OUT / f"settle_pilot_{base}_s{seed}.json"
    f.write_text(json.dumps(out, default=str), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("closed_on_day", "stationary", "days_run", "H_q", "rstar_q", "set4_q",
                                          "frac_set4_at_0_15", "frac_H_at_bounds", "Hbg_q", "wall_s", "wall_per_sim_s",
                                          "peak_rss_mb")}, default=str))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for nm in ("check-gen", "check-c", "check-a2", "check-b", "check-a3", "nursery", "version", "build-d0", "check-r1b",
               "check-e", "check-h", "check-hp", "check-fg", "tmax"):
        sub.add_parser(nm)
    gp = sub.add_parser("gain")
    gp.add_argument("--seed", type=int, required=True)
    gp.add_argument("--arms", required=True)
    gp.add_argument("--smoke", action="store_true")
    a1 = sub.add_parser("check-a1")
    a1.add_argument("--arm", choices=("B", "T"), required=True)
    sp = sub.add_parser("settle")
    sp.add_argument("--base", choices=("800", "s10c"), required=True)
    sp.add_argument("--seed", type=int, required=True)
    a = ap.parse_args(argv)
    if a.cmd == "version":
        print(version())
        return 0
    if a.cmd == "check-gen":
        return 0 if write_check("gen", check_gen())["pass"] else 1
    if a.cmd == "nursery":
        ns, nw = nursery_seed()
        print(json.dumps({"nursery_seed": ns, "schedule_hash": schedule_hash(nw), "days": W.DAYS}))
        return 0
    if D13.busy():
        raise SystemExit(f"{D13.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    if not check_gen()["pass"]:
        raise SystemExit("check-gen failed: refusing")
    fn = {"check-c": check_units, "check-a2": check_a2, "check-b": check_b, "check-a3": check_a3, "build-d0": build_d0,
          "check-r1b": check_r1b, "check-e": check_e, "check-h": check_h, "check-hp": check_hp, "check-fg": check_fg,
          "tmax": t_max_check}
    if a.cmd == "gain":
        gain_run(a.seed, a.arms.split(","), a.smoke)
        return 0
    if a.cmd in fn:
        return 0 if fn[a.cmd]()["pass"] else 1
    if a.cmd == "check-a1":
        return 0 if check_a1(a.arm)["pass"] else 1
    if a.cmd == "settle":
        settle_pilot(a.base, a.seed)
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
