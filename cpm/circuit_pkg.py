"""D31/D32 (DEVIATIONS.md D31, D32): the package circuit. PkgCircuit subclasses S10cCircuit (sizes from the parameter
file, chunked draw) and edits no frozen file. Its kernel _kernel_pkg is GENERATED from cpm.circuit_d21._kernel_d21's
source (a0/pkg.py check-gen rebuilds it and compares the text): lines tagged "# D31/D32" add O1 (set-4 update at CA3i
spikes, w x the per-cell held factor o1d (D35), no update at CA3 spikes), R1 (Poisson counts per step of a balanced E/I
background onto EC5 and event cells, drawn only when r1_on), and a per-cell noise factor nf (1.0 for every cell when R1
is off, so the arithmetic is unchanged). With o1_on and r1_on false and nf all 1.0, _kernel_pkg is _kernel_d21 step for
step with the same random draws. Synaptic scaling (D31 item 5) acts through arrays only (w0, target, wcap, wstep).
"""
from __future__ import annotations

import numpy as np
from numba import njit

from cpm.circuit import DT
from cpm.circuit_d18 import D18Circuit, btsp_dw  # noqa: F401
from cpm.circuit_route import LAYERS6
from cpm.circuit_s10c import S10cCircuit


@njit(cache=True)
def _kernel_pkg(n_steps, V, Ie, Ii, ref, tau, ref_t, inhib, is_input, rates_in, ev_drive, ptr, post, w, kind, plastic,
                enabled, pl_ptr, pl_idx, pre, xpre, ypost, counts, v_rest, v_th, v_reset, tau_e, tau_i, noise_mv, dt,
                plastic_on, a_plus, a_minus, tau_plus, tau_minus, wcap, ev_plast, seed, rec, ca3_0, w_ev_in, layer, lbin,
                steps_1s, hits, lastb, bin_steps, n_bins, inh4, i4_ptr, i4_idx, alpha, eta4, wmin4, wmax4,
                trig_on, wstep, w0, et, isg, plat_t, plat_done, thr, ring, cnt, ring_pos, plat_n, ec0, ec1, n_ca3,
                lam_et, tau_et_ms, lam_is, tau_is_ms, plat_ms, wmax_f, kp, km, ap, bp, am, bm,
                acc_ltd, acc_ltp, acc_btsp, cls, tc, grp, sc, onset, et_on, cnt_on,  # D20 rec
                gate,  # D21 gate
                o1_on, o1d, r1_on, r1_mask, lamE, lamI, jE, jI, nf):  # D31/D32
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
                    + noise_mv * nf[i] * sq * np.random.normal() / np.sqrt(tau[i]) * np.sqrt(2.0)  # D31/D32
                if V[i] >= v_th:
                    spk[i] = True
                    V[i] = v_reset
                    ref[i] = ref_t[i]
            Ie[i] *= de
            Ii[i] *= di
            if r1_on and r1_mask[i]:  # D31/D32
                Ie[i] += jE * np.random.poisson(lamE[i] * dt * 1e-3)  # D31/D32
                Ii[i] += jI * np.random.poisson(lamI[i] * dt * 1e-3)  # D31/D32
        for i in range(N):
            xpre[i] *= dp
            ypost[i] *= dm
        for i in range(N):
            if not spk[i]:
                continue
            counts[i] += 1
            if grp[i] >= 0:  # D20 rec
                sc[step // 40, grp[i]] += 1  # D20 rec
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
                    wo = w[k]  # D20 rec
                    v = w[k] - g * a_minus * wstep[k] * ypost[post[k]]
                    if gate and plastic[k] == 1 and plat_done[post[k]]:  # D21 gate
                        v = w[k]  # D21 gate
                    w[k] = 0.0 if v < 0.0 else v
                    acc_ltd[k] += w[k] - wo  # D20 rec
                    if cls[k] >= 0:  # D20 rec
                        tc[step // 400, cls[k], 0] += w[k] - wo  # D20 rec
                elif do4 and inh4[k]:
                    v = w[k] + eta4 * (ypost[post[k]] - alpha[post[k]])
                    if o1_on:  # D31/D32
                        v = w[k] * o1d[post[k]]  # D31/D32
                    w[k] = wmin4 if v < wmin4 else (wmax4 if v > wmax4 else v)
            if plastic_on:
                for q in range(pl_ptr[i], pl_ptr[i + 1]):
                    k = pl_idx[q]
                    if not enabled[k]:
                        continue
                    if gate and plastic[k] == 1 and plat_done[i]:  # D21 gate
                        continue  # D21 gate
                    g = ev_plast if plastic[k] == 2 else 1.0
                    wo = w[k]  # D20 rec
                    v = w[k] + g * a_plus * wstep[k] * xpre[pre[k]]
                    w[k] = wcap[k] if v > wcap[k] else v
                    acc_ltp[k] += w[k] - wo  # D20 rec
                    if cls[k] >= 0:  # D20 rec
                        tc[step // 400, cls[k], 1] += w[k] - wo  # D20 rec
            if do4:
                for q in range(i4_ptr[i], i4_ptr[i + 1]):
                    if o1_on:  # D31/D32
                        break  # D31/D32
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
                    onset[i] = step  # D20 rec
                    cnt_on[i] = cnt[c]  # D20 rec
                    for q2 in range(pl_ptr[i], pl_ptr[i + 1]):  # D20 rec
                        k2 = pl_idx[q2]  # D20 rec
                        if plastic[k2] == 1 and cls[k2] == 0:  # D20 rec
                            et_on[i] += et[pre[k2]]  # D20 rec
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
                        wo = w[k]  # D20 rec
                        v = w[k] + btsp_dw(w[k], w0[k], et[pre[k]] * isg[i], dt_s, wmax_f, kp, km, ap, bp, am, bm)
                        w[k] = 0.0 if v < 0.0 else (wcap[k] if v > wcap[k] else v)
                        acc_btsp[k] += w[k] - wo  # D20 rec
                        if cls[k] >= 0:  # D20 rec
                            tc[step // 400, cls[k], 2] += w[k] - wo  # D20 rec
            ring_pos[0] = (ring_pos[0] + 1) % L


class PkgCircuit(S10cCircuit):
    def __init__(self, n_ec: int, n_groups: int, params: dict, seed: int):
        super().__init__(n_ec, n_groups, params, seed)
        p = self.p
        N = self.N
        self.o1_on = bool(p.get("pkg_o1", False))
        self.o1d = np.ones(N)                            # D35: a multiplicative factor, 1.0 neutral
        self.r1_on = bool(p.get("r1_background", False))
        self.r1_mask = np.zeros(N, np.bool_)
        self.lamE, self.lamI = np.zeros(N), np.zeros(N)
        self.jE, self.jI = float(p.get("r1_jump_e", 0.0)), float(p.get("r1_jump_i", 0.0))
        self.nf = np.ones(N)
        self.Hbg = np.ones(N)
        self.D0 = float(p.get("r1_d0_mv", 0.0))
        if self.r1_on:                                   # D32 items 1 and 2
            if not self.route:
                raise ValueError("r1_background needs the route (EC5 and event cells)")
            for k in ("ec5", "ev"):
                self.r1_mask[slice(*self.sl[k])] = True
            lam_e = float(p["r1_sigma_mv"]) ** 2 / float(p["r1_var_per_hz"])
            self.lamE[self.r1_mask] = lam_e
            self.lamI[self.r1_mask] = float(p["r1_i_over_e"]) * lam_e
            self.nf[self.r1_mask] = 0.0
            self.p["ev_off_hz"] = 0.0                    # event cells: no off kicks; the event signal is unchanged
            self.set_events([])
            self.apply_bg()
        # D31 item 5: scaling through arrays only; H = 1.0 leaves every array bit identical
        self.H = np.ones(N)
        c0, c1 = self.sl["ca3"]
        self.sc_mask = (self.plastic > 0) & (self.post >= c0) & (self.post < c1)
        self.w0_orig = self.w0.copy()
        self.T0 = self.target.copy()
        self.wcap_orig = self.wcap.copy()
        self.wstep_orig = self.wstep.copy() if getattr(self, "btsp", False) else None

    def apply_bg(self):
        """D32 item 2: the reader's mean, D_i = H_bg,i x D0 above the resting level, on EC5 and event cells only."""
        m = self.r1_mask
        self.v_rest[m] = self.v_rest0[m] + self.Hbg[m] * self.D0

    def apply_H(self):
        """D31 item 5 (product form): every place the excitatory rules read w0 reads w0 x H(post) on sets 1 to 3 onto
        CA3: the conserved sums (target), the lived-time decay target (w0), the caps (wcap), BTSP's Wmax x w0 term (w0)
        and the pair-STDP step (wstep)."""
        m = self.sc_mask
        hp = self.H[self.post[m]]
        self.w0[m] = self.w0_orig[m] * hp
        self.wcap[m] = self.wcap_orig[m] * hp
        if self.wstep_orig is not None:
            self.wstep[m] = self.wstep_orig[m] * hp
        for s in (1, 2, 3):
            self.target[:, s] = self.T0[:, s] * self.H

    def run(self, ms: float, plastic: bool = True, noise_mv: float | None = None, plast_gain: float = 1.0,
            record: bool = False, bins: bool = False):
        if not (self.btsp and self.route):
            return D18Circuit.run(self, ms, plastic=plastic, noise_mv=noise_mv, plast_gain=plast_gain, record=record, bins=bins)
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
        trig = bool(plastic and bins) and not self.trig_off   # plateaus only in visit windows
        if trig:
            self.plat_done[:] = False                    # one plateau per cell per window
        plat_n = np.zeros(self.N, np.int64)
        e0, e1 = self.sl["ec"]
        nb100, nb10 = n // 400 + 1, n // 40 + 1
        acc = [np.zeros(len(self.w)) for _ in range(3)]
        tc = np.zeros((nb100, 6, 3))
        sc = np.zeros((nb10, 4), np.int64)
        onset = np.full(self.N, -1, np.int64)
        et_on = np.zeros(self.N)
        cnt_on = np.zeros(self.N, np.int64)
        win = bool(plastic and bins)                     # D20: record every visit window
        w_start = self.w.copy() if win else None
        _kernel_pkg(n, self.V, self.Ie, self.Ii, self.ref, self.tau, self.ref_t, self.inhib, self.is_input,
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
                    p["btsp_am"], p["btsp_bm"], acc[0], acc[1], acc[2], self.cls, tc, self.grp, sc,
                    onset, et_on, cnt_on, bool(trig and self.gate), self.o1_on, self.o1d, self.r1_on, self.r1_mask,
                    self.lamE, self.lamI, self.jE, self.jI, self.nf)
        if n_full:
            sizes = np.array([self.sl[k][1] - self.sl[k][0] for k in LAYERS6], float)
            self.max1s = np.maximum(self.max1s, (lbin / sizes).max(0))
        if win:
            self.last_rec = {"acc_ltd": acc[0], "acc_ltp": acc[1], "acc_btsp": acc[2], "tc": tc,
                             "sc": sc, "onset": onset, "et_on": et_on, "cnt_on": cnt_on,
                             "w_start": w_start, "w_end_pre": self.w.copy(), "plat_n": plat_n}
        if trig:
            self.last_window = {"plat_n": plat_n, "w_pre_scale": self.w[self.s1_idx].copy()}
        if plastic:
            self.homeostasis()
        if trig:
            self.last_window["w_post_scale"] = self.w[self.s1_idx].copy()
        if win:
            self.last_rec["w_end_post"] = self.w.copy()
            self.keep_rec = self.last_rec
        if bins:
            return (self.counts - c0, hits, n_bins) + ((rec,) if record else ())
        return (self.counts - c0, rec) if record else self.counts - c0
