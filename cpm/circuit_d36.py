"""D36 (DEVIATIONS.md D36): set 2 as many weak, low-rate LEC-like inputs from a separate event-input population ELI(G);
the event cells become the reader RD(G) only. D36Circuit subclasses PkgCircuit (the D31 to D35 package, its switches
off unless named) and edits no frozen file.

- Switch off (params "d36_set2" absent or false): D36Circuit is its base exactly (no cell, no synapse, no draw added;
  the kernel's tagged lines are skipped by ext_on false).
- Switch on, after the base has built everything with its own generators:
  - ELI: 9 x n_eli Poisson sources appended after every existing cell; they are skipped in the membrane loop (no draw
    from the kernel's stream) and their spikes come from their own generator default_rng([seed, 36, window index]),
    per window, only while their group's events are on (rate d36_r_on; off rate 0);
  - set 2 from ELI(G) to ens(G), p_eli_ca3 per pair, jump w_eli_ca3, drawn from default_rng([seed, 36]), plastic set 2
    with every carried set-2 rule; appended after every existing synapse (pre indices are the largest, so the order by
    pre is kept and no existing synapse index moves);
  - the reader's old set-2 synapses (event cells to ens(G)) are kept in place, disabled, with w, w0, wcap, wstep (and
    the package's scaling copies) at exactly 0, so no rule can move them (D36 build check B7);
  - the reader gets no event kicks (ev_on_hz) and keeps its off kicks or the R1 background;
  - D36a: the BTSP trigger is a per-cell stochastic schedule drawn by the runner (a0/d36.py), passed to the kernel as
    plat_step (the window-local onset step, -1 for none); thr is unused when sched_on (build checks B5', B5'k, B6').
- The kernel _kernel_d36 is generated from cpm.circuit_pkg._kernel_pkg's source by a0/d36_gen.py: lines tagged "# D36"
  skip ELI cells in the membrane loop unconditionally (D36a addendum 2) and set their spikes from the per-step list (ext_ptr, ext_cell); the line tagged
  "# D36a" is the trigger (the scheduled step when sched_on, the base threshold otherwise); with them removed and the
  trigger restored the text is _kernel_pkg's. run() is generated from PkgCircuit.run the same way.
"""
from __future__ import annotations

import numpy as np
from numba import njit

from cpm.circuit import DT
from cpm.circuit_d18 import D18Circuit, btsp_dw  # noqa: F401
from cpm.circuit_pkg import PkgCircuit
from cpm.circuit_route import LAYERS6

ELI_FIELDS = ("n_eli", "p_eli_ca3", "w_eli_ca3", "d36_r_on")


@njit(cache=True)
def _kernel_d36(n_steps, V, Ie, Ii, ref, tau, ref_t, inhib, is_input, rates_in, ev_drive, ptr, post, w, kind, plastic,
                enabled, pl_ptr, pl_idx, pre, xpre, ypost, counts, v_rest, v_th, v_reset, tau_e, tau_i, noise_mv, dt,
                plastic_on, a_plus, a_minus, tau_plus, tau_minus, wcap, ev_plast, seed, rec, ca3_0, w_ev_in, layer, lbin,
                steps_1s, hits, lastb, bin_steps, n_bins, inh4, i4_ptr, i4_idx, alpha, eta4, wmin4, wmax4,
                trig_on, wstep, w0, et, isg, plat_t, plat_done, thr, ring, cnt, ring_pos, plat_n, ec0, ec1, n_ca3,
                lam_et, tau_et_ms, lam_is, tau_is_ms, plat_ms, wmax_f, kp, km, ap, bp, am, bm,
                acc_ltd, acc_ltp, acc_btsp, cls, tc, grp, sc, onset, et_on, cnt_on,  # D20 rec
                gate,  # D21 gate
                o1_on, o1d, r1_on, r1_mask, lamE, lamI, jE, jI, nf,  # D31/D32
                ext_on, ext_skip, ext_ptr, ext_cell, plat_step, sched_on):  # D36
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
            if ext_skip[i]:  # D36
                continue  # D36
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
        if ext_on:  # D36
            for q in range(ext_ptr[step], ext_ptr[step + 1]):  # D36
                spk[ext_cell[q]] = True  # D36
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
                if trig_on and not plat_done[i] and ((sched_on and plat_step[i] >= 0 and step >= plat_step[i]) or (not sched_on and thr[i] > 0.0 and cnt[c] >= thr[i])):  # D36a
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


class D36Circuit(PkgCircuit):
    def __init__(self, n_ec: int, n_groups: int, params: dict, seed: int):
        super().__init__(n_ec, n_groups, params, seed)
        p = self.p
        self.d36 = bool(p.get("d36_set2", False))
        self.ext_skip = np.zeros(self.N, np.bool_)
        self.eli_groups = []
        self.eli_win = 0
        self.circuit_seed = seed
        self.plat_step = np.full(self.N, -1, np.int64)       # D36a: scheduled plateau step per cell
        self.sched_on = False
        if not self.d36:
            return
        if not (self.route and self.btsp):
            raise ValueError("d36_set2 needs the route and BTSP bases")
        N0, M0 = self.N, len(self.w)
        n_in = int(p["n_eli"])
        G = n_groups
        self.sl["eli"] = (N0, N0 + G * n_in)
        N = N0 + G * n_in
        ext = N - N0
        # grow every per-cell array (first dimension N0); per-cell values the ELI rows need are set below
        for k, a in list(vars(self).items()):
            if isinstance(a, np.ndarray) and a.ndim >= 1 and a.shape[0] == N0 and k not in ("ptr", "pl_ptr", "i4_ptr"):
                pad = np.zeros((ext,) + a.shape[1:], dtype=a.dtype)
                setattr(self, k, np.concatenate([a, pad]))
        self.N = N
        e0, e1 = self.sl["eli"]
        self.tau[e0:e1], self.ref_t[e0:e1] = p["tau_pyr"], p["ref_pyr"]
        self.v_rest[e0:e1] = p["v_rest"]
        self.v_rest0[e0:e1] = p["v_rest"]
        self.V[e0:e1] = p["v_rest"]
        self.layer[e0:e1] = -1
        if hasattr(self, "grp"):
            self.grp[e0:e1] = -1
        for k in ("H", "Hbg", "nf", "o1d"):
            getattr(self, k)[e0:e1] = 1.0
        self.ext_skip[e0:e1] = True
        self.plat_step = np.full(N, -1, np.int64)
        self.sched_on = bool(p.get("d36a_sched", True))      # D36a: the stochastic schedule replaces thr
        # set 2 from ELI(G) to ens(G), own generator, in W.GROUPS order
        rr = np.random.default_rng([seed, 36])
        pre_l, post_l = [], []
        for g in range(G):
            src = np.arange(e0 + g * n_in, e0 + (g + 1) * n_in)
            ens = np.asarray(self.ev_ca3[g])
            m = rr.random((n_in, len(ens))) < float(p["p_eli_ca3"])
            i, j = np.nonzero(m)
            pre_l.append(src[i])
            post_l.append(ens[j])
        pre_n = np.concatenate(pre_l).astype(np.int32)
        post_n = np.concatenate(post_l).astype(np.int32)
        o = np.argsort(pre_n, kind="stable")
        pre_n, post_n = pre_n[o], post_n[o]
        m_new = len(pre_n)
        w_n = float(p["w_eli_ca3"])
        new_vals = {"pre": pre_n, "post": post_n, "w": np.full(m_new, w_n), "w0": np.full(m_new, w_n),
                    "plastic": np.full(m_new, 2, np.int8), "kind": np.zeros(m_new, np.int8),
                    "wcap": np.full(m_new, w_n * p["w_max_factor"]), "wstep": np.full(m_new, w_n * p["w_max_factor"]),
                    "enabled": np.ones(m_new, np.bool_), "cls": np.full(m_new, -1, np.int8)}
        new_vals["w0_orig"], new_vals["wcap_orig"] = new_vals["w0"].copy(), new_vals["wcap"].copy()
        new_vals["wstep_orig"] = new_vals["wstep"].copy()
        new_vals["sc_mask"] = np.ones(m_new, np.bool_)
        for k, a in list(vars(self).items()):
            if isinstance(a, np.ndarray) and a.ndim == 1 and a.shape[0] == M0:
                add = new_vals.get(k, np.zeros(m_new, dtype=a.dtype))
                setattr(self, k, np.concatenate([a, add.astype(a.dtype)]))
        bad = [k for k in new_vals if not (isinstance(getattr(self, k, None), np.ndarray)
                                           and len(getattr(self, k)) == M0 + m_new)]
        if bad:
            raise ValueError(f"D36: synapse arrays not grown: {bad}")
        tail_set2 = np.ones(m_new, np.bool_)
        if p.get("ev_dg"):                                   # EVDG (owner queue 2026-11-08 Item 7, phase 1): ELI -> DG, DGI
            tail_set2 = self._add_ev_dg(M0, m_new, e0, n_in, G, seed)
        # the reader's old set 2: disabled, every weight term at exactly 0 (build check B7)
        v0, v1 = self.sl["ev"]
        old2 = (self.plastic == 2) & (self.pre >= v0) & (self.pre < v1)
        self.old_set2 = np.nonzero(old2)[0]
        for k in ("w", "w0", "wcap", "wstep", "w0_orig", "wcap_orig", "wstep_orig"):
            a = getattr(self, k, None)
            if isinstance(a, np.ndarray):
                a[self.old_set2] = 0.0
        self.enabled[self.old_set2] = False
        self.eli_set2 = M0 + np.nonzero(tail_set2)[0]
        # indexes by pre and by post
        self.ptr = np.concatenate([[0], np.cumsum(np.bincount(self.pre, minlength=N))]).astype(np.int64)
        P = np.nonzero(self.plastic > 0)[0]
        o2 = np.argsort(self.post[P], kind="stable")
        self.pl_idx = P[o2].astype(np.int64)
        self.pl_ptr = np.concatenate([[0], np.cumsum(np.bincount(self.post[P], minlength=N))]).astype(np.int64)
        idx4 = np.nonzero(self.inh4)[0]
        o4 = np.argsort(self.post[idx4], kind="stable")
        self.i4_idx = idx4[o4].astype(np.int64)
        self.i4_ptr = np.concatenate([[0], np.cumsum(np.bincount(self.post[idx4], minlength=N))]).astype(np.int64)
        self.s1_idx = np.nonzero(self.plastic == 1)[0]
        self.target = self._plastic_sums()
        self.T0 = self.target.copy()
        # BTSP trigger: 0 (never) until the analysis writes d36_thr (per CA3 cell, after R4)
        c0, c1 = self.sl["ca3"]
        self.thr[:] = 0.0
        if p.get("d36_thr") is not None:
            self.thr[c0:c1] = np.asarray(p["d36_thr"], float)
        self.set_events([])

    def _add_ev_dg(self, M0, m2, e0, n_in, G, seed):
        """EVDG phase 1 (audits/2026-11-08_item7_event_dg_declared.md): fixed excitatory ELI(g) -> DG (p_ev_dg, w_ev_dg)
        and ELI(g) -> DGI (p_ev_dgi, w_ev_dgi), own generator [seed, 37]. Every per-synapse field is copied from an
        existing EC -> DG synapse (same fixed path), then pre, post, w, w0 are set. The tail after M0 (set 2 + these) is
        stably re-sorted by pre so the by-pre index stays valid; returns the set-2 mask over that tail."""
        p = self.p
        rr = np.random.default_rng([seed, 37])
        d0, d1 = self.sl["dg"]
        i0, i1 = self.sl["dgi"]
        ec0, ec1 = self.sl["ec"]
        tmpl = int(np.nonzero((self.pre[:M0] >= ec0) & (self.pre[:M0] < ec1) & (self.post[:M0] >= d0) & (self.post[:M0] < d1))[0][0])
        pre_l, post_l, w_l = [], [], []
        k_sel = int(p.get("ev_dg_k") or 0)                # Item 17b (owner queue 2026-11-08): each granule cell takes event input from k random groups only
        if k_sel:
            rk = np.random.default_rng([seed, 38])
            n_gc = d1 - d0
            own = np.zeros((G, n_gc), bool)
            for jj in range(n_gc):
                own[rk.choice(G, k_sel, replace=False), jj] = True
            self.ev_dg_own = own                          # read by a0/dgi.py (Item 19b); set only with ev_dg_k
        for g in range(G):
            src = np.arange(e0 + g * n_in, e0 + (g + 1) * n_in)
            for (a, b, pk, wk) in ((d0, d1, "p_ev_dg", "w_ev_dg"), (i0, i1, "p_ev_dgi", "w_ev_dgi")):
                if float(p[pk]) <= 0.0 or float(p[wk]) <= 0.0:
                    continue                                 # Item 17b: a path set to 0 is left out (never in Item 7's settings)
                m = rr.random((n_in, b - a)) < float(p[pk])
                if k_sel and a == d0:
                    m &= own[g][None, :]
                i, j = np.nonzero(m)
                pre_l.append(src[i])
                post_l.append(a + j)
                w_l.append(np.full(len(i), float(p[wk])))
        pre_n = np.concatenate(pre_l)
        post_n = np.concatenate(post_l)
        w_n = np.concatenate(w_l)
        k = len(pre_n)
        M = len(self.w)
        for name, a in list(vars(self).items()):
            if isinstance(a, np.ndarray) and a.ndim == 1 and a.shape[0] == M:
                setattr(self, name, np.concatenate([a, np.full(k, a[tmpl], dtype=a.dtype)]))
        self.pre[M:], self.post[M:] = pre_n, post_n
        for name in ("w", "w0", "w0_orig"):
            a = getattr(self, name, None)
            if isinstance(a, np.ndarray) and len(a) == M + k:
                a[M:] = w_n
        is2 = np.concatenate([np.ones(m2, np.bool_), np.zeros(k, np.bool_)])
        o = np.argsort(self.pre[M0:], kind="stable")
        for name, a in list(vars(self).items()):
            if isinstance(a, np.ndarray) and a.ndim == 1 and a.shape[0] == M + k:
                a[M0:] = a[M0:][o]
        self.ev_dg_n = int(k)
        return is2[o]

    def set_events(self, groups):
        super().set_events(groups)
        if getattr(self, "d36", False):
            self.eli_groups = list(groups)
            e0, e1 = self.sl["ev"]
            self.ev_drive[e0:e1] = self.p["ev_off_hz"]        # the reader gets no event kicks

    def _eli_raster(self, n):
        """Per-step ELI spike list for one window from default_rng([seed, 36, window index]); empty when off."""
        if not getattr(self, "d36", False):
            return False, np.zeros(1, np.int64), np.zeros(0, np.int64)
        self.eli_win += 1
        r_on = float(self.p.get("d36_r_on", 0.0))
        if not self.eli_groups or r_on <= 0.0:
            return False, np.zeros(1, np.int64), np.zeros(0, np.int64)
        rr = np.random.default_rng([self.circuit_seed, 36, self.eli_win])
        n_in = int(self.p["n_eli"])
        e0 = self.sl["eli"][0]
        cells, steps = [], []
        for g in self.eli_groups:
            src = np.arange(e0 + g * n_in, e0 + (g + 1) * n_in)
            k = rr.poisson(r_on * n * DT / 1000.0, size=n_in)
            cells.append(np.repeat(src, k))
            steps.append(rr.integers(0, n, size=int(k.sum())))
        cells, steps = np.concatenate(cells), np.concatenate(steps)
        o = np.argsort(steps, kind="stable")
        ext_cell = cells[o].astype(np.int64)
        ext_ptr = np.searchsorted(steps[o], np.arange(n + 1)).astype(np.int64)
        return True, ext_ptr, ext_cell

    def run(self, ms: float, plastic: bool = True, noise_mv: float | None = None, plast_gain: float = 1.0,
            record: bool = False, bins: bool = False):
        if not (self.btsp and self.route):
            return D18Circuit.run(self, ms, plastic=plastic, noise_mv=noise_mv, plast_gain=plast_gain, record=record, bins=bins)
        p = self.p
        n = int(round(ms / DT))
        ext_on, ext_ptr, ext_cell = self._eli_raster(n)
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
        _kernel_d36(n, self.V, self.Ie, self.Ii, self.ref, self.tau, self.ref_t, self.inhib, self.is_input,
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
                    self.lamE, self.lamI, self.jE, self.jI, self.nf, ext_on, self.ext_skip, ext_ptr, ext_cell,
                    self.plat_step, self.sched_on)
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
