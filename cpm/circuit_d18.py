"""D18 (DEVIATIONS.md D18): BTSP on set 1 at cap 3 x w0, one plateau per CA3 cell per visit window, on D16.

D18Circuit subclasses D16Circuit. With params "btsp" absent or false, run() is D16's own code path (super().run), so the
switch off is D16 bit for bit (the BTSP-off twin). With the switch on:
- BTSP (Milstein et al. 2021, eLife 10:e73046, PMID 34882093, eq. 1, 8, 9; Bittner et al. 2017, Science 357:1033, PMID
  28883072), reimplemented from the equations: dW/dt = (Wmax - W) k+ q+(ET x IS) - W k- q-(ET x IS) on set-1 synapses,
  q = a sigmoid normalised to 0 at 0 and 1 at 1; ET per EC cell, tau_ET dET/dt = -ET + lambda_ET R with R the encoder
  rate (ET 1 at MAX_HZ); IS per CA3 cell, tau_IS dIS/dt = -IS + lambda_IS P(t), peak 1 at the end of a plateau;
- plateau (departure b): a CA3 cell starts a 300 ms plateau when its set-2 input spikes in the last 50 ms reach
  0.5 x n_set2 x ev_on_hz x 50 ms; only inside a visit window (the run call with bins), at most once per cell per window;
- cap (departure a): set-1 clip at 3 x w0; the pair-STDP step stays a x 2 w0 (wstep), D16's step;
- ET, IS, plateaus and the 50 ms counters reset at every lived-time advance (decay()).
The kernel is _kernel_d13 step for step (same random draws, same order) plus the BTSP lines, which draw nothing.
"""
from __future__ import annotations

import numpy as np
from numba import njit

from cpm.circuit import DT
from cpm.circuit_d16 import D16Circuit
from cpm.circuit_route import LAYERS6


@njit(cache=True)
def btsp_q(x, a, b):
    s0 = 1.0 / (1.0 + np.exp(b * a))
    s1 = 1.0 / (1.0 + np.exp(-b * (1.0 - a)))
    return (1.0 / (1.0 + np.exp(-b * (x - a))) - s0) / (s1 - s0)


@njit(cache=True)
def btsp_dw(w, w0, x, dt_s, wmax_f, kp, km, ap, bp, am, bm):
    """Milstein eq. 1 for one synapse over dt_s, in mV (W = w / w0)."""
    return dt_s * ((wmax_f * w0 - w) * kp * btsp_q(x, ap, bp) - w * km * btsp_q(x, am, bm))


@njit(cache=True)
def _kernel_d18(n_steps, V, Ie, Ii, ref, tau, ref_t, inhib, is_input, rates_in, ev_drive, ptr, post, w, kind, plastic,
                enabled, pl_ptr, pl_idx, pre, xpre, ypost, counts, v_rest, v_th, v_reset, tau_e, tau_i, noise_mv, dt,
                plastic_on, a_plus, a_minus, tau_plus, tau_minus, wcap, ev_plast, seed, rec, ca3_0, w_ev_in, layer, lbin,
                steps_1s, hits, lastb, bin_steps, n_bins, inh4, i4_ptr, i4_idx, alpha, eta4, wmin4, wmax4,
                trig_on, wstep, w0, et, isg, plat_t, plat_done, thr, ring, cnt, ring_pos, plat_n, ec0, ec1, n_ca3,
                lam_et, tau_et_ms, lam_is, tau_is_ms, plat_ms, wmax_f, kp, km, ap, bp, am, bm):
    np.random.seed(seed)
    N = V.shape[0]
    de, di = np.exp(-dt / tau_e), np.exp(-dt / tau_i)
    dp, dm = np.exp(-dt / tau_plus), np.exp(-dt / tau_minus)
    sq = np.sqrt(dt)
    spk = np.zeros(N, np.bool_)
    do4 = plastic_on and eta4 != 0.0
    L = ring.shape[0]
    dt_s = dt / 1000.0
    for step in range(n_steps):
        if plastic_on:                                   # D18: the 50 ms window of set-2 arrivals slides by one step
            pos = ring_pos[0]
            for c in range(n_ca3):
                cnt[c] -= ring[pos, c]
                ring[pos, c] = 0
        for i in range(N):
            spk[i] = False
            if is_input[i]:
                if np.random.random() < rates_in[i] * dt * 1e-3:
                    spk[i] = True
                continue
            if ev_drive[i] > 0.0 and np.random.random() < ev_drive[i] * dt * 1e-3:
                Ie[i] += w_ev_in
            if ref[i] > 0.0:
                ref[i] -= dt
                V[i] = v_reset
            else:
                V[i] += dt * (v_rest[i] - V[i]) / tau[i] + (Ie[i] - Ii[i]) * dt / tau[i] \
                    + noise_mv * sq * np.random.normal() / np.sqrt(tau[i]) * np.sqrt(2.0)
                if V[i] >= v_th:
                    spk[i] = True
                    V[i] = v_reset
                    ref[i] = ref_t[i]
            Ie[i] *= de
            Ii[i] *= di
        for i in range(N):
            xpre[i] *= dp
            ypost[i] *= dm
        for i in range(N):
            if not spk[i]:
                continue
            counts[i] += 1
            if layer[i] >= 0:
                bi = step // steps_1s
                if bi < lbin.shape[0]:
                    lbin[bi, layer[i]] += 1
            if rec.shape[0] > 0 and i >= ca3_0 and i - ca3_0 < rec.shape[1]:
                rec[step, i - ca3_0] = True
            if n_bins > 0 and i >= ca3_0 and i - ca3_0 < hits.shape[0]:
                b = step // bin_steps
                if b < n_bins and lastb[i - ca3_0] != b:
                    lastb[i - ca3_0] = b
                    hits[i - ca3_0] += 1
            for k in range(ptr[i], ptr[i + 1]):
                if not enabled[k]:
                    continue
                if kind[k] == 1:
                    Ii[post[k]] += w[k]
                else:
                    Ie[post[k]] += w[k]
                if plastic_on and plastic[k] == 2:       # D18: count the set-2 arrival
                    pc = post[k] - ca3_0
                    if pc >= 0 and pc < n_ca3:
                        ring[ring_pos[0], pc] += 1
                        cnt[pc] += 1
                if plastic_on and plastic[k] > 0:
                    g = ev_plast if plastic[k] == 2 else 1.0
                    v = w[k] - g * a_minus * wstep[k] * ypost[post[k]]
                    w[k] = 0.0 if v < 0.0 else v
                elif do4 and inh4[k]:
                    v = w[k] + eta4 * (ypost[post[k]] - alpha[post[k]])
                    w[k] = wmin4 if v < wmin4 else (wmax4 if v > wmax4 else v)
            if plastic_on:
                for q in range(pl_ptr[i], pl_ptr[i + 1]):
                    k = pl_idx[q]
                    if not enabled[k]:
                        continue
                    g = ev_plast if plastic[k] == 2 else 1.0
                    v = w[k] + g * a_plus * wstep[k] * xpre[pre[k]]
                    w[k] = wcap[k] if v > wcap[k] else v
            if do4:
                for q in range(i4_ptr[i], i4_ptr[i + 1]):
                    k = i4_idx[q]
                    if not enabled[k]:
                        continue
                    v = w[k] + eta4 * xpre[pre[k]]
                    w[k] = wmin4 if v < wmin4 else (wmax4 if v > wmax4 else v)
        for i in range(N):
            if spk[i]:
                xpre[i] += 1.0
                ypost[i] += 1.0
        if plastic_on:                                   # D18: ET, plateau trigger, IS and the set-1 update
            for i in range(ec0, ec1):
                et[i] += dt / tau_et_ms * (lam_et * rates_in[i] - et[i])
            for c in range(n_ca3):
                i = ca3_0 + c
                if trig_on and thr[i] > 0.0 and not plat_done[i] and cnt[c] >= thr[i]:
                    plat_t[i] = plat_ms
                    plat_done[i] = True
                    plat_n[i] += 1
                drive = 0.0
                if plat_t[i] > 0.0:
                    drive = lam_is
                    plat_t[i] -= dt
                isg[i] += dt / tau_is_ms * (drive - isg[i])
                if isg[i] > 1e-6:
                    for q in range(pl_ptr[i], pl_ptr[i + 1]):
                        k = pl_idx[q]
                        if plastic[k] != 1 or not enabled[k]:
                            continue
                        v = w[k] + btsp_dw(w[k], w0[k], et[pre[k]] * isg[i], dt_s, wmax_f, kp, km, ap, bp, am, bm)
                        w[k] = 0.0 if v < 0.0 else (wcap[k] if v > wcap[k] else v)
            ring_pos[0] = (ring_pos[0] + 1) % L


class D18Circuit(D16Circuit):
    def __init__(self, n_ec: int, n_groups: int, params: dict, seed: int):
        super().__init__(n_ec, n_groups, params, seed)
        self.btsp = bool(self.p.get("btsp", False))
        self.last_window = None
        if not self.btsp:
            return
        p = self.p
        s1 = self.plastic == 1
        self.wstep = self.wcap.copy()                    # pair-STDP step a x 2 w0 everywhere (D16's)
        self.wcap = self.wcap.copy()
        self.wcap[s1] = p["btsp_wmax"] * self.w0[s1]     # departure (a): clip at 3 x w0 on set 1
        N = self.N
        c0, c1 = self.sl["ca3"]
        self.n_ca3_ = c1 - c0
        n2 = np.bincount(self.post[(self.plastic == 2) & self.enabled], minlength=N).astype(float)
        self.thr = np.zeros(N)
        self.thr[c0:c1] = p["btsp_trig_frac"] * n2[c0:c1] * p["ev_on_hz"] * p["btsp_trig_ms"] / 1000.0
        self.thr[c0:c1][n2[c0:c1] == 0] = 0.0
        self.et, self.isg, self.plat_t = np.zeros(N), np.zeros(N), np.zeros(N)
        self.plat_done = np.zeros(N, np.bool_)
        self.ring = np.zeros((int(round(p["btsp_trig_ms"] / DT)), self.n_ca3_), np.int32)
        self.cnt = np.zeros(self.n_ca3_, np.int32)
        self.ring_pos = np.zeros(1, np.int64)
        self.lam_is = 1.0 / (1.0 - np.exp(-p["btsp_plateau_ms"] / (p["btsp_tau_is_s"] * 1000.0)))
        self.s1_idx = np.nonzero(s1)[0]

    def reset_btsp(self):
        for a in (self.et, self.isg, self.plat_t, self.cnt, self.ring):
            a[...] = 0
        self.plat_done[:] = False
        self.ring_pos[0] = 0

    def decay(self, lived_s: float):
        super().decay(lived_s)
        if self.btsp and lived_s > 0:
            self.reset_btsp()

    def run(self, ms: float, plastic: bool = True, noise_mv: float | None = None, plast_gain: float = 1.0,
            record: bool = False, bins: bool = False):
        if not (self.btsp and self.route):
            return super().run(ms, plastic=plastic, noise_mv=noise_mv, plast_gain=plast_gain, record=record, bins=bins)
        p = self.p
        n = int(round(ms / DT))
        n_ca3 = self.sl["ca3"][1] - self.sl["ca3"][0]
        bin_steps = int(round(p["theta_bin_ms"] / DT))
        n_bins = n // bin_steps if bins else 0
        hits = np.zeros(n_ca3 if bins else 0, np.int64)
        lastb = np.full(n_ca3 if bins else 0, -1, np.int64)
        c0 = self.counts.copy()
        ev_plast = 0.0 if getattr(self, "ev_plast_off", False) else 1.0
        rec = np.zeros((n, n_ca3), np.bool_) if record else np.zeros((0, 0), np.bool_)
        steps_1s = int(round(1000.0 / DT))
        n_full = n // steps_1s
        lbin = np.zeros((n_full, 6), np.int64)
        eta4 = p["istdp_eta"] * self.set4_gain if (plastic and self.d13) else 0.0
        trig = bool(plastic and bins)                    # plateaus only in visit windows
        if trig:
            self.plat_done[:] = False                    # one plateau per cell per window
        plat_n = np.zeros(self.N, np.int64)
        e0, e1 = self.sl["ec"]
        _kernel_d18(n, self.V, self.Ie, self.Ii, self.ref, self.tau, self.ref_t, self.inhib, self.is_input,
                    self.rates_in, self.ev_drive, self.ptr, self.post, self.w, self.kind, self.plastic, self.enabled,
                    self.pl_ptr, self.pl_idx, self.pre, self.xpre, self.ypost, self.counts,
                    self.v_rest, p["v_th"], p["v_reset"], p["tau_e"], p["tau_i"],
                    p["noise_mv"] if noise_mv is None else noise_mv, DT,
                    bool(plastic), p["a_plus"] * plast_gain, p["a_minus"] * plast_gain, p["tau_plus"], p["tau_minus"],
                    self.wcap, ev_plast, self.rng.integers(1, 2**62), rec, self.sl["ca3"][0], p["w_ev_in"],
                    self.layer, lbin, steps_1s, hits, lastb, bin_steps, n_bins,
                    self.inh4, self.i4_ptr, self.i4_idx, self.alpha, eta4, p["istdp_wmin"], p["istdp_wmax"],
                    trig, self.wstep, self.w0, self.et, self.isg, self.plat_t, self.plat_done, self.thr, self.ring,
                    self.cnt, self.ring_pos, plat_n, e0, e1, n_ca3,
                    1.0 / p["btsp_et_full_hz"], p["btsp_tau_et_s"] * 1000.0, self.lam_is, p["btsp_tau_is_s"] * 1000.0,
                    p["btsp_plateau_ms"], p["btsp_wmax"], p["btsp_kp"], p["btsp_km"], p["btsp_ap"], p["btsp_bp"],
                    p["btsp_am"], p["btsp_bm"])
        if n_full:
            sizes = np.array([self.sl[k][1] - self.sl[k][0] for k in LAYERS6], float)
            self.max1s = np.maximum(self.max1s, (lbin / sizes).max(0))
        if trig:
            self.last_window = {"plat_n": plat_n, "w_pre_scale": self.w[self.s1_idx].copy()}
        if plastic:
            self.homeostasis()
        if trig:
            self.last_window["w_post_scale"] = self.w[self.s1_idx].copy()
        if bins:
            return (self.counts - c0, hits, n_bins) + ((rec,) if record else ())
        return (self.counts - c0, rec) if record else self.counts - c0
