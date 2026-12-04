"""D19 (DEVIATIONS.md D19): single-cell reproduction of the Milstein et al. 2021 (eLife 10:e73046, PMID 34882093)
weight-dependent BTSP rule through the real cpm.circuit_d18._kernel_d18, imported unchanged. One CA3 cell, one set-1
synapse per (initial weight, delay) from its own EC input, a forced plateau through the real trigger (one set-2 arrival,
thr 1). No noise, pair STDP and set 4 off by argument values, v_th 1e9. Report-only; licenses nothing (D11). The model
is "reproduced" or "not reproduced"; never "BTSP in vivo".

    python -m a0.d19 run
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm.circuit import DT  # noqa: E402
from cpm.circuit_d18 import _kernel_d18  # noqa: E402

D18_VERSION = "b208875fe074f9097bc7fcdee79330d3cb2c02ef316dd7adee32f47c6f09894a"
PARAMS_FILE = ROOT / "a0" / "params_d19.json"
PLAT_MS = 300.0
LAM_ET = 1.0 / 40.0                       # ET 1 at 40 Hz steady state, as in D18
CHUNK = 4                                 # 1 ms chunks for rate inputs
OUT = ROOT / "results" / "d19"


def q_np(x, a, b):
    s0 = 1.0 / (1.0 + np.exp(b * a))
    s1 = 1.0 / (1.0 + np.exp(-b * (1.0 - a)))
    return (1.0 / (1.0 + np.exp(-b * (x - a))) - s0) / (s1 - s0)


def dwdt_np(w, w0, x, c):
    return (c["wmax"] * w0 - w) * c["kp"] * q_np(x, c["ap"], c["bp"]) - w * c["km"] * q_np(x, c["am"], c["bm"])


class Grid:
    """n synapses; per synapse a rate function rate(t_ms) or a single delta of amplitude A at t_spike_ms."""

    def __init__(self, W0, rate=None, spike_t=None, A=None, et0=None):
        self.W0 = np.asarray(W0, float)
        self.n = len(self.W0)
        self.rate, self.spike_t, self.A, self.et0 = rate, spike_t, A, et0


def schedule(t0_ms, t1_ms, events_ms):
    """Chunks as (start_step, n_steps); every event step gets a chunk of its own."""
    s0, s1 = int(round(t0_ms / DT)), int(round(t1_ms / DT))
    ev = sorted({int(round(e / DT)) for e in events_ms if s0 <= int(round(e / DT)) < s1})
    out, s, k = [], s0, 0
    while s < s1:
        if k < len(ev) and s == ev[k]:
            out.append((s, 1))
            s += 1
            k += 1
            continue
        nxt = min(s + CHUNK, s1, ev[k] if k < len(ev) else s1)
        out.append((s, nxt - s))
        s = nxt
    return out


def rates_for(g, s, n):
    """Rates (Hz) of the n inputs over the chunk starting at step s of length n (midpoint for rate functions)."""
    if g.rate is not None:
        return g.rate((s + 0.5 * n) * DT)
    r = np.zeros(g.n)
    if n == 1:
        hit = np.array([int(round(t / DT)) == s for t in g.spike_t])
        r[hit] = g.A * 1.0 / (LAM_ET * (DT / g.c_tau_et_ms))     # one step sets ET to exactly A from 0
    return r


def run_kernel(g, c, t0_ms, t1_ms, trig_ms, seed=1, trig_on=True):
    """The real _kernel_d18 on a 1-cell circuit; returns W per synapse and diagnostics."""
    g.c_tau_et_ms = c["tau_et_s"] * 1000.0
    n = g.n
    N = n + 2                                             # n EC inputs, 1 trigger input, 1 CA3 cell
    trg, ca3 = n, n + 1
    pre = np.concatenate([np.arange(n), [trg]]).astype(np.int32)
    post = np.full(n + 1, ca3, np.int32)
    w = np.concatenate([g.W0, [0.0]]).astype(np.float64)
    w0 = np.concatenate([np.ones(n), [1.0]])
    plastic = np.concatenate([np.ones(n), [2]]).astype(np.int8)
    kind = np.zeros(n + 1, np.int8)
    enabled = np.ones(n + 1, np.bool_)
    ptr = np.arange(N + 1, dtype=np.int64)
    ptr[n + 1:] = n + 1
    pl_idx = np.arange(n + 1, dtype=np.int64)
    pl_ptr = np.zeros(N + 1, np.int64)
    pl_ptr[ca3 + 1:] = n + 1
    wcap = np.concatenate([np.full(n, c["wmax"]), [1.0]])
    V, Ie, Ii, ref = np.full(N, -65.0), np.zeros(N), np.zeros(N), np.zeros(N)
    tau, ref_t = np.full(N, 20.0), np.full(N, 2.0)
    inhib = np.zeros(N, np.bool_)
    is_input = np.zeros(N, np.bool_)
    is_input[:n + 1] = True
    ev_drive, xpre, ypost, alpha = np.zeros(N), np.zeros(N), np.zeros(N), np.zeros(N)
    counts = np.zeros(N, np.int64)
    v_rest = np.full(N, -65.0)
    layer = np.full(N, -1, np.int8)
    inh4 = np.zeros(n + 1, np.bool_)
    i4_ptr = np.zeros(N + 1, np.int64)
    i4_idx = np.zeros(0, np.int64)
    et, isg, plat_t = np.zeros(N), np.zeros(N), np.zeros(N)
    if g.et0 is not None:
        et[:n] = g.et0
    plat_done = np.zeros(N, np.bool_)
    thr = np.zeros(N)
    thr[ca3] = 1.0
    ring = np.zeros((int(round(50.0 / DT)), 1), np.int32)
    cnt = np.zeros(1, np.int32)
    ring_pos = np.zeros(1, np.int64)
    lam_is = 1.0 / (1.0 - math.exp(-PLAT_MS / (c["tau_is_s"] * 1000.0)))
    rng = np.random.default_rng(seed)
    trig_step = int(round(trig_ms / DT))
    plat_end = trig_step + int(round(PLAT_MS / DT))
    events = [trig_ms, plat_end * DT] + (list(g.spike_t) if g.spike_t is not None else [])
    plat_starts, is_at_end, et_after = [], None, None
    for s, k in schedule(t0_ms, t1_ms, events):
        rates_in = np.zeros(N)
        rates_in[:n] = rates_for(g, s, k)
        if s == trig_step and trig_on:
            rates_in[trg] = 1.0 / (DT * 1e-3)              # the draw is certain: one trigger spike, one arrival
        plat_n = np.zeros(N, np.int64)
        _kernel_d18(k, V, Ie, Ii, ref, tau, ref_t, inhib, is_input, rates_in, ev_drive, ptr, post, w, kind,
                    plastic, enabled, pl_ptr, pl_idx, pre, xpre, ypost, counts, v_rest, 1e9, -65.0, 5.0, 8.0,
                    0.0, DT, True, 0.0, 0.0, 20.0, 20.0, wcap, 1.0, int(rng.integers(1, 2**62)),
                    np.zeros((0, 0), np.bool_), ca3, 0.0, layer, np.zeros((k // 4000, 6), np.int64), 4000,
                    np.zeros(0, np.int64), np.zeros(0, np.int64), 1200, 0, inh4, i4_ptr, i4_idx, alpha, 0.0, 0.0,
                    15.0, trig_on, wcap.copy(), w0, et, isg, plat_t, plat_done, thr, ring, cnt, ring_pos, plat_n,
                    0, n, 1, LAM_ET, c["tau_et_s"] * 1000.0, lam_is, c["tau_is_s"] * 1000.0, PLAT_MS, c["wmax"],
                    c["kp"], c["km"], c["ap"], c["bp"], c["am"], c["bm"])
        if plat_n[ca3] > 0:
            plat_starts.append(s)
        if s + k == plat_end:
            is_at_end = float(isg[ca3])
        if g.spike_t is not None and k == 1 and et_after is None:
            hit = [i for i, t in enumerate(g.spike_t) if int(round(t / DT)) == s]
            if hit:
                et_after = float(et[hit[0]])
    return {"W": w[:n].copy(), "plateau_starts": plat_starts, "trig_step": trig_step, "IS_at_plateau_end": is_at_end,
            "ET_after_first_pulse": et_after, "n_plateaus": int(len(plat_starts))}


def run_ref(g, c, t0_ms, t1_ms, trig_ms, sub=1, trig_on=True):
    """r1 (sub 1): the kernel's own Euler order at DT, step for step, in numpy. r2 (sub 10): DT / 10 with exact ET
    within each piecewise-constant chunk, the pulse as an ET jump to A, stopped once IS has fallen below 1e-6 after the
    plateau (W cannot change after that)."""
    n = g.n
    w = g.W0.copy()
    et = np.zeros(n) if g.et0 is None else np.full(n, g.et0)
    isg, plat_t = 0.0, 0.0
    lam_is = 1.0 / (1.0 - math.exp(-PLAT_MS / (c["tau_is_s"] * 1000.0)))
    tet, tis = c["tau_et_s"] * 1000.0, c["tau_is_s"] * 1000.0
    g.c_tau_et_ms = tet
    trig_step = int(round(trig_ms / DT))
    events = [trig_ms, (trig_step + int(round(PLAT_MS / DT))) * DT] + (list(g.spike_t) if g.spike_t is not None else [])
    started = False
    for s, k in schedule(t0_ms, t1_ms, events):
        r = rates_for(g, s, k)
        pulse = g.spike_t is not None and k == 1 and bool(np.any(r > 0))
        if sub == 1:
            for j in range(k):
                et = et + DT / tet * (LAM_ET * r - et)
                if trig_on and s + j == trig_step:
                    plat_t = PLAT_MS
                drive = 0.0
                if plat_t > 0.0:
                    drive = lam_is
                    plat_t -= DT
                isg += DT / tis * (drive - isg)
                if isg > 1e-6:
                    w = np.clip(w + DT / 1000.0 * dwdt_np(w, 1.0, et * isg, c), 0.0, c["wmax"])
            continue
        if pulse:
            et = np.where(r > 0, g.A, et * math.exp(-DT / tet))
            r = np.zeros(n)
            k_sub = k * sub
        else:
            k_sub = k * sub
        if not started and not (trig_on and s <= trig_step < s + k):
            tgt = LAM_ET * r                              # before the plateau W cannot change: exact ET over the chunk
            et = tgt + (et - tgt) * math.exp(-k * DT / tet)
            continue
        dt = DT / sub
        tgt = LAM_ET * r
        fe = math.exp(-dt / tet)
        for j in range(k_sub):
            if not (pulse and j < sub):
                et = tgt + (et - tgt) * fe
            if trig_on and not started and s * sub + j == trig_step * sub:
                plat_t = PLAT_MS
                started = True
            drive = 0.0
            if plat_t > 0.0:
                drive = lam_is
                plat_t -= dt
            isg += dt / tis * (drive - isg)
            if isg > 1e-6:
                w = np.clip(w + dt / 1000.0 * dwdt_np(w, 1.0, et * isg, c), 0.0, c["wmax"])
        if started and plat_t <= 0.0 and isg <= 1e-6:
            break
    return w


def grids(c_fit, c_d18, c_ss):
    """Arms R, S, F1 (D19 item 2). Times in ms; the plateau starts at t = 0."""
    out = {}
    delays = np.array([-4, -3, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 3, 4], float)
    for v in (10.0, 25.0):
        W0 = np.repeat([1.0, 2.0, 3.0], len(delays))
        dl = np.tile(delays, 3)
        sig_s = 15.0 / v

        def rate(t_ms, dl=dl, sig_s=sig_s):
            return 40.0 * np.exp(-0.5 * ((t_ms / 1000.0 - dl) / sig_s) ** 2)
        out[f"R_v{int(v)}"] = (Grid(W0, rate=rate), c_fit, -12000.0, 12000.0, {"delay_s": dl.tolist()})
    for name, c in (("S_sat_fit", c_fit), ("S_sat_d18", c_d18)):
        W0 = np.array([1.0, 2.0, 3.0])
        out[name] = (Grid(W0, rate=lambda t_ms: np.where(t_ms >= -10000.0, 40.0, 0.0) * np.ones(3)), c,
                     -10000.0, 10000.0, {})
    for name, c in (("S_d18timing_d18", c_d18), ("S_d18timing_fit", c_fit)):
        for on in (30.0, 50.0, 100.0, 500.0):
            out[f"{name}_on{int(on)}"] = (Grid([1.0], rate=lambda t_ms: np.array([40.0]), et0=0.137), c, -on, 10000.0,
                                         {"onset_ms": on})
    return out


def f_grid(c_ss, A, W0s):
    delays = np.arange(-5.0, 5.01, 0.5)
    W0 = np.repeat(W0s, len(delays))
    dl = np.tile(delays, len(W0s))
    return Grid(W0, spike_t=(dl * 1000.0).tolist(), A=A), delays, dl


def held(c_ss, A):
    """D19 item 2: k+ and k- x 1e-4 at W0 1.0 and 2.0 give dQ+ and dQ- per delay; Weq and held changes from them."""
    eps = 1e-4
    ce = dict(c_ss, kp=c_ss["kp"] * eps, km=c_ss["km"] * eps)
    g, delays, dl = f_grid(ce, A, [1.0, 2.0])
    r = run_kernel(g, ce, -6000.0, 14000.0, 0.0)
    d = (r["W"] - g.W0) / eps
    m = len(delays)
    d1, d2 = d[:m], d[m:]
    Wm, kp, km = c_ss["wmax"], c_ss["kp"], c_ss["km"]
    # d(W0) = (Wm - W0) kp Qp - W0 km Qm, two W0 values: solve for Qp, Qm
    Qp = ((d1 * 2.0) - (d2 * 1.0)) / ((Wm - 1.0) * kp * 2.0 - (Wm - 2.0) * kp * 1.0)
    Qm = ((Wm - 1.0) * kp * Qp - d1) / km
    weq = Wm * kp * Qp / (kp * Qp + km * Qm)
    return delays, Qp, Qm, weq


def held_change(c_ss, Qp, Qm, W0):
    return (c_ss["wmax"] - W0) * c_ss["kp"] * Qp - W0 * c_ss["km"] * Qm


def main(argv=None):
    from a0 import d18 as D18
    v0 = D18.version()
    if v0 != D18_VERSION:
        raise SystemExit(f"D19 V0: D18 version {v0[:8]} is not b208875f: refusing")
    P = json.loads(PARAMS_FILE.read_text(encoding="utf-8"))
    psha = hashlib.sha256(json.dumps(P, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    c_fit, c_d18, c_ss = P["fitted"], P["d18"], P["single_spike"]
    t0 = time.perf_counter()
    rows, res = [], {}

    def row(tier, name, value, target, ok):
        rows.append({"tier": tier, "row": name, "value": value, "target": target, "pass": bool(ok)})
        print(json.dumps(rows[-1], default=str), flush=True)

    # ---- G1, G2, G3 on arms R and S
    G = grids(c_fit, c_d18, c_ss)
    maxd1, maxd2 = 0.0, 0.0
    for name, (g, c, ta, tb, meta) in G.items():
        k = run_kernel(g, c, ta, tb, 0.0)
        r1 = run_ref(g, c, ta, tb, 0.0, sub=1)
        r2 = run_ref(g, c, ta, tb, 0.0, sub=10)
        d1 = float(np.max(np.abs(k["W"] - r1)))
        ch = np.abs(k["W"] - g.W0)
        ok2 = bool(np.all(np.abs(k["W"] - r2) <= np.maximum(0.01 * ch, 0.005)))
        maxd1, maxd2 = max(maxd1, d1), max(maxd2, float(np.max(np.abs(k["W"] - r2))))
        res[name] = {"W0": g.W0.tolist(), "W_kernel": k["W"].tolist(), "W_r1": r1.tolist(), "W_r2": r2.tolist(),
                     "max_abs_kernel_minus_r1": d1, "kernel_vs_r2_ok": ok2, "n_plateaus": k["n_plateaus"],
                     "plateau_in_scheduled_step": k["plateau_starts"] == [k["trig_step"]],
                     "IS_at_plateau_end": k["IS_at_plateau_end"], **meta}
        row("G1", f"{name}: kernel = r1", d1, "<= 1e-9", d1 <= 1e-9)
        row("G1", f"{name}: one plateau in the scheduled step", k["plateau_starts"], [k["trig_step"]],
            k["plateau_starts"] == [k["trig_step"]])
        row("G1", f"{name}: IS at plateau end", k["IS_at_plateau_end"], "1.000 +- 1e-3",
            abs(k["IS_at_plateau_end"] - 1.0) <= 1e-3)
        row("G2", f"{name}: kernel vs r2", float(np.max(np.abs(k["W"] - r2))), "1% of change or 0.005", ok2)
    g, c, ta, tb, _ = G["R_v25"]
    a, b = run_kernel(g, c, ta, tb, 0.0, seed=1), run_kernel(g, c, ta, tb, 0.0, seed=2)
    row("G1", "R_v25 seeds 1 and 2 identical", float(np.max(np.abs(a["W"] - b["W"]))), "exact", np.array_equal(a["W"], b["W"]))
    ctl = run_kernel(g, c, ta, tb, 0.0, trig_on=False)
    row("G1", "control: trigger silent, no plateau, W unchanged", [ctl["n_plateaus"], float(np.max(np.abs(ctl["W"] - g.W0)))],
        [0, 0.0], ctl["n_plateaus"] == 0 and np.array_equal(ctl["W"], g.W0))
    W = lambda nm, i=0: res[nm]["W_kernel"][i]  # noqa: E731
    anchors = [("S_sat_d18 W0 1.0", W("S_sat_d18", 0), 2.139)]
    for on, tgt in ((30, 1.944), (50, 1.955), (100, 1.979), (500, 2.070)):
        anchors.append((f"S_d18timing_d18 onset {on} ms", W(f"S_d18timing_d18_on{on}"), tgt))
    for i, tgt in enumerate((2.847, 2.903, 2.960)):
        anchors.append((f"S_sat_fit W0 {i + 1}.0", W("S_sat_fit", i), tgt))
    for nm, val, tgt in anchors:
        row("G3", nm, val, f"{tgt} +- 0.005", abs(val - tgt) <= 0.005)
    dl = np.array(res["R_v25"]["delay_s"])
    W0r = np.array(res["R_v25"]["W0"])
    for v, w0v, d, tgt in ((25, 1.0, 0.0, 1.79), (25, 3.0, 1.0, -0.76), (10, 1.0, 0.0, 1.85), (10, 3.0, 2.0, -0.48)):
        rr = res[f"R_v{v}"]
        i = int(np.nonzero((np.array(rr["W0"]) == w0v) & (np.array(rr["delay_s"]) == d))[0][0])
        ch = rr["W_kernel"][i] - w0v
        row("G3", f"R v{v} W0 {w0v} delay {d}: change", ch, f"{tgt} +- 0.02", abs(ch - tgt) <= 0.02)
    for v in (10, 25):
        rr = res[f"R_v{v}"]
        W0a, da, Wk = np.array(rr["W0"]), np.array(rr["delay_s"]), np.array(rr["W_kernel"])
        m3 = W0a == 3.0
        ch3 = Wk[m3] - 3.0
        dmin = float(da[m3][int(np.argmin(ch3))])
        row("L2", f"R v{v} W0 3.0: most negative change at an intermediate delay (0.5 to 3 s)", dmin, "0.5 <= |d| <= 3",
            0.5 <= abs(dmin) <= 3.0)
        m1 = W0a == 1.0
        ch1 = Wk[m1] - 1.0
        band = da[m1][ch1 > 0.1]
        edge = float(np.max(np.abs(ch1[np.abs(da[m1]) >= 4.0])))
        width = float(band.max() - band.min()) if len(band) else 0.0
        row("L2", f"R v{v} W0 1.0: potentiation band seconds wide, near 0 at +-4 s", [width, edge],
            "band (change > 0.1) >= 1 s wide; |change| at +-4 s < 0.05", width >= 1.0 and edge < 0.05)
    # ---- F1, F2 (single-spike set, Figure 5C)
    gp, _, _ = f_grid(c_ss, 1.0, [1.0])
    kp1 = run_kernel(gp, c_ss, -6000.0, 14000.0, 0.0)
    row("G1", "F: ET after a pulse equals A (A 1.0)", kp1["ET_after_first_pulse"], "1.0 +- 1e-12",
        abs(kp1["ET_after_first_pulse"] - 1.0) <= 1e-12)
    W0s = [0.5, 0.9] + [round(1.0 + 0.1 * i, 1) for i in range(14)]
    fig = {}
    for nm, A in (("F1", 1.0),):
        d_, Qp, Qm, weq = held(c_ss, A)
        hc = {w0v: held_change(c_ss, Qp, Qm, w0v).tolist() for w0v in W0s}
        fig[nm] = {"A": A, "delays": d_.tolist(), "Weq": weq.tolist(), "held_change": hc}
        row("L1", "F1 literal (A 1): Weq peak (predicted MISMATCH with the figure)", float(weq.max()), "3.39 +- 0.05",
            abs(weq.max() - 3.39) <= 0.05)
        row("L1", "F1 literal: largest held change at W0 1.0", float(max(hc[1.0])), "5.5 +- 0.2", abs(max(hc[1.0]) - 5.5) <= 0.2)
    lo, hi = 0.05, 1.0
    for _ in range(20):
        mid = 0.5 * (lo + hi)
        if held(c_ss, mid)[3].max() < 2.0:
            lo = mid
        else:
            hi = mid
    A_fit = 0.5 * (lo + hi)
    d_, Qp, Qm, weq = held(c_ss, A_fit)
    hc = {w0v: held_change(c_ss, Qp, Qm, w0v) for w0v in W0s}
    fig["F2"] = {"A_fit": A_fit, "delays": d_.tolist(), "Weq": weq.tolist(),
                 "held_change": {str(k): v.tolist() for k, v in hc.items()}}
    row("L1", "F2: A_fit inside [0.2, 0.45]", A_fit, "[0.2, 0.45]", 0.2 <= A_fit <= 0.45)
    row("L1", "F2: Weq at -5 s", float(weq[0]), "1.05 +- 0.10", abs(weq[0] - 1.05) <= 0.10)
    row("L1", "F2: Weq at +5 s", float(weq[-1]), "[0.95, 1.25]", 0.95 <= weq[-1] <= 1.25)
    pk = float(d_[int(np.argmax(weq))])
    row("L1", "F2: Weq peak location", pk, "[-0.3, 0.8] s", -0.3 <= pk <= 0.8)
    row("L1", "F2: largest held change at W0 1.0", float(hc[1.0].max()), "0.8 +- 0.2", abs(hc[1.0].max() - 0.8) <= 0.2)
    row("L1", "F2: most negative held change at W0 2.3", float(hc[2.3].min()), "-0.5 +- 0.2", abs(hc[2.3].min() + 0.5) <= 0.2)
    row("L1", "F2: held change >= 0 for W0 0.5 and 0.9 at every delay", [float(hc[0.5].min()), float(hc[0.9].min())],
        ">= 0", hc[0.5].min() >= 0 and hc[0.9].min() >= 0)
    big = [w0v for w0v in W0s if w0v >= 2.1]
    row("L1", "F2: held change <= 0 for W0 >= 2.1 at every delay", float(max(hc[w].max() for w in big)), "<= 0",
        all(hc[w].max() <= 0 for w in big))
    gF2, _, dlF = f_grid(c_ss, A_fit, W0s)
    kF2 = run_kernel(gF2, c_ss, -6000.0, 14000.0, 0.0)
    fig["F2"]["continuous_change"] = (kF2["W"] - gF2.W0).tolist()
    fig["F2"]["continuous_delay"] = dlF.tolist()
    r2F = run_ref(gF2, c_ss, -6000.0, 14000.0, 0.0, sub=10)
    okF = bool(np.all(np.abs(kF2["W"] - r2F) <= np.maximum(0.01 * np.abs(kF2["W"] - gF2.W0), 0.005)))
    row("G2", "F2 continuous: kernel vs r2", float(np.max(np.abs(kF2["W"] - r2F))), "1% of change or 0.005", okF)
    # ---- report only: Figure 5B through the rule
    x = np.linspace(0, 1, 1001)
    f5b = {str(Wv): (dwdt_np(np.full_like(x, Wv), 1.0, x, c_ss)).tolist() for Wv in (1.0, 3.5, 4.45)}
    rep = {"dWdt_x1_W1": float(dwdt_np(np.array(1.0), 1.0, np.array(1.0), c_ss)),
           "min_W3.5": float(min(f5b["3.5"])), "min_W4.45": float(min(f5b["4.45"])),
           "zero_cross_W3.5_x": float(x[np.nonzero(np.diff(np.sign(f5b["3.5"])))[0][-1]])}
    v1 = D18.version()
    row("G1", "V0: D18 version unchanged after D19", v1[:8], "b208875f", v1 == D18_VERSION)
    g123 = all(r_["pass"] for r_ in rows if r_["tier"] in ("G1", "G2", "G3"))
    l1 = all(r_["pass"] for r_ in rows if r_["tier"] == "L1" and r_["row"].startswith("F2"))
    out = {"banner": "D19, report-only; licenses nothing (D11). Model reproduction, not BTSP in vivo.",
           "d18_version": D18_VERSION, "params_sha256": psha, "rows": rows, "arms": res, "figure5c": fig,
           "figure5b_report_only": rep, "max_abs_kernel_minus_r1": maxd1, "max_abs_kernel_minus_r2": maxd2,
           "verdict_kernel": "kernel reproduces the rule" if g123 else "kernel does NOT reproduce the rule",
           "verdict_figure5c": "Figure 5C reproduced" if l1 else "Figure 5C not reproduced",
           "wall_s": time.perf_counter() - t0}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"d19_{psha[:8]}.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("verdict_kernel", "verdict_figure5c", "max_abs_kernel_minus_r1",
                                          "max_abs_kernel_minus_r2", "figure5b_report_only", "wall_s")}, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
