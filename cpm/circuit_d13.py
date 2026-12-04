"""D13 (DEVIATIONS.md D13): per-cell inhibitory homeostasis at CA3 interneuron to CA3 synapses, behind a switch.

The frozen D4b circuit (cpm/circuit.py, D6a) is not edited. D13Circuit subclasses it:
- switch off (params "set4_istdp" absent or False): every method is D4b's own code path (run() calls Circuit.run, the
  excitability rule is D4b's), so the default reproduces D4b bit for bit (build check (a)).
- switch on:
  - set 4 = the CA3i to CA3 synapses (p 0.30, start 3.0 mV). They stay outside D4b's plastic sets 1 to 3 (plastic = 0
    for them), so pair STDP, the caps, sum conservation and lived-time decay never touch them;
  - Vogels et al. 2011 (PMID 22075724), as used at I to E by Litwin-Kumar and Doiron 2014 (PMID 25395015),
    reimplemented from the equations: at each CA3i spike, w += eta (y_post - alpha_post); at each CA3 spike, w += eta
    x_pre; clipped to [istdp_wmin, istdp_wmax]; the traces are D4b's xpre and ypost (tau_plus = tau_minus = 20 ms);
  - alpha_i = 2 r0_i tau, set by the driver from each cell's own waking rate of lived days 1 and 2 (a0/d13.py);
  - the driver sets the gain set4_gain: 0 on days 1 and 2 and in sleep, 1 in waking plastic time from day 3. With
    plasticity off (probes, the plasticity-off control) set 4 never changes. When the gain is 0 no set-4 update is
    executed at all, so days 1 and 2 are D4b's (build check (c));
  - theta (D4/D4b) is retired: excitability_homeostasis keeps D4b's running mean pbar for reporting and leaves theta at 0.
"""
from __future__ import annotations

import numpy as np
from numba import njit

from cpm import circuit as C
from cpm.circuit import DT


class D13Circuit(C.Circuit):
    def __init__(self, n_ec: int, n_groups: int, params: dict, seed: int):
        super().__init__(n_ec, n_groups, params, seed)
        self.d13 = bool(self.p.get("set4_istdp", False))
        n_ca3 = self.sl["ca3"][1] - self.sl["ca3"][0]
        a0, a1 = self.sl["ca3i"]
        c0, c1 = self.sl["ca3"]
        self.inh4 = ((self.pre >= a0) & (self.pre < a1) & (self.post >= c0) & (self.post < c1)) if self.d13 \
            else np.zeros(len(self.w), np.bool_)
        idx4 = np.nonzero(self.inh4)[0]
        o = np.argsort(self.post[idx4], kind="stable")
        self.i4_idx = idx4[o].astype(np.int64)                    # set-4 synapses sorted by post cell
        self.i4_ptr = np.concatenate([[0], np.cumsum(np.bincount(self.post[idx4], minlength=self.N))]).astype(np.int64)
        self.alpha = np.zeros(self.N)                             # alpha_i = 2 r0_i tau (trace units), set by the driver
        self.set4_gain = 0.0
        self.n_ca3 = n_ca3

    def excitability_homeostasis(self, active_frac: np.ndarray):
        if not self.d13:
            return super().excitability_homeostasis(active_frac)
        a = np.asarray(active_frac, float)                       # D13 item 1: theta retired (fixed at 0)
        self.pbar = a.copy() if self.pbar is None else self.pbar + self.p["theta_avg"] * (a - self.pbar)

    def run(self, ms: float, plastic: bool = True, noise_mv: float | None = None, plast_gain: float = 1.0,
            record: bool = False, bins: bool = False):
        if not self.d13:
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
        rec = np.zeros((n, self.sl["ca3"][1] - self.sl["ca3"][0]), np.bool_) if record else np.zeros((0, 0), np.bool_)
        steps_1s = int(round(1000.0 / DT))
        n_full = n // steps_1s
        lbin = np.zeros((n_full, 4), np.int64)
        eta4 = p["istdp_eta"] * self.set4_gain if plastic else 0.0
        _kernel_d13(n, self.V, self.Ie, self.Ii, self.ref, self.tau, self.ref_t, self.inhib, self.is_input,
                    self.rates_in, self.ev_drive, self.ptr, self.post, self.w, self.kind, self.plastic, self.enabled,
                    self.pl_ptr, self.pl_idx, self.pre, self.xpre, self.ypost, self.counts,
                    self.v_rest, p["v_th"], p["v_reset"], p["tau_e"], p["tau_i"],
                    p["noise_mv"] if noise_mv is None else noise_mv, DT,
                    bool(plastic), p["a_plus"] * plast_gain, p["a_minus"] * plast_gain, p["tau_plus"], p["tau_minus"],
                    self.wcap, ev_plast, self.rng.integers(1, 2**62), rec, self.sl["ca3"][0], p["w_ev_in"],
                    self.layer, lbin, steps_1s, hits, lastb, bin_steps, n_bins,
                    self.inh4, self.i4_ptr, self.i4_idx, self.alpha, eta4, p["istdp_wmin"], p["istdp_wmax"])
        if n_full:
            sizes = np.array([self.sl[k][1] - self.sl[k][0] for k in ("dg", "ca3", "ca1", "ev")], float)
            self.max1s = np.maximum(self.max1s, (lbin / sizes).max(0))
        if plastic:
            self.homeostasis()
        if bins:
            return (self.counts - c0, hits, n_bins) + ((rec,) if record else ())
        return (self.counts - c0, rec) if record else self.counts - c0


@njit(cache=True)
def _kernel_d13(n_steps, V, Ie, Ii, ref, tau, ref_t, inhib, is_input, rates_in, ev_drive, ptr, post, w, kind, plastic,
                enabled, pl_ptr, pl_idx, pre, xpre, ypost, counts, v_rest, v_th, v_reset, tau_e, tau_i, noise_mv, dt,
                plastic_on, a_plus, a_minus, tau_plus, tau_minus, wcap, ev_plast, seed, rec, ca3_0, w_ev_in, layer, lbin,
                steps_1s, hits, lastb, bin_steps, n_bins, inh4, i4_ptr, i4_idx, alpha, eta4, wmin4, wmax4):
    """cpm/circuit.py _kernel step for step (same random draws, same order), plus the set-4 Vogels updates, which
    are executed only when plastic_on and eta4 != 0."""
    np.random.seed(seed)
    N = V.shape[0]
    de, di = np.exp(-dt / tau_e), np.exp(-dt / tau_i)
    dp, dm = np.exp(-dt / tau_plus), np.exp(-dt / tau_minus)
    sq = np.sqrt(dt)
    spk = np.zeros(N, np.bool_)
    do4 = plastic_on and eta4 != 0.0
    for step in range(n_steps):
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
                if plastic_on and plastic[k] > 0:
                    g = ev_plast if plastic[k] == 2 else 1.0
                    v = w[k] - g * a_minus * wcap[k] * ypost[post[k]]
                    w[k] = 0.0 if v < 0.0 else v
                elif do4 and inh4[k]:                     # D13: CA3i spike, w += eta (y_post - alpha_post)
                    v = w[k] + eta4 * (ypost[post[k]] - alpha[post[k]])
                    w[k] = wmin4 if v < wmin4 else (wmax4 if v > wmax4 else v)
            if plastic_on:
                for q in range(pl_ptr[i], pl_ptr[i + 1]):
                    k = pl_idx[q]
                    if not enabled[k]:
                        continue
                    g = ev_plast if plastic[k] == 2 else 1.0
                    v = w[k] + g * a_plus * wcap[k] * xpre[pre[k]]
                    w[k] = wcap[k] if v > wcap[k] else v
            if do4:                                       # D13: CA3 spike, w += eta x_pre on its set-4 inputs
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
