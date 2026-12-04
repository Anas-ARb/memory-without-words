"""D14 (DEVIATIONS.md D14): the return route CA3 -> CA1r -> EC5 -> event cells, with EC interneurons, on D13.

RouteCircuit subclasses D13Circuit and edits no frozen file.
- Switch off (params "route" absent or false): RouteCircuit is D13Circuit exactly (no cell, no synapse, no draw added).
- Switch on, after D13Circuit has built everything with its own generator (so every D13 draw is unchanged):
  - removed: the D2/D4 fixed synapses from each ensemble cell to the event cells of its group (2,160; no random draw
    made them);
  - added, appended after the existing cells: CA1r(G) 12 x 9, EC5(G) 12 x 9, ECi 36, with the connections of D14
    item 3, drawn from a separate generator default_rng([circuit seed, 14]) in the declared order (CA1r inputs, CA1r
    outputs, EC5 inputs, EC5 outputs, ECi inputs, ECi outputs; each connection is drawn once, at its first listing;
    grouped targets in W.GROUPS order); then the new cells' initial V from the same generator;
  - no route synapse is plastic (plastic = 0; outside sets 1 to 4);
  - ECi rest -65 mV (the D4b rule), CA1r and EC5 pyramidal (tau_pyr, ref_pyr, v_rest);
  - test 7's 1 s window record covers 6 excitatory layers (DG, CA3, CA1, event cells, CA1r, EC5).
"""
from __future__ import annotations

import numpy as np

from cpm import circuit as C
from cpm.circuit import DT, EV_CELLS
from cpm.circuit_d13 import D13Circuit, _kernel_d13

REG = 12                                   # register size per event group (D14 item 3)
N_ECI = 36
LAYERS6 = ("dg", "ca3", "ca1", "ev", "ca1r", "ec5")


class RouteCircuit(D13Circuit):
    def __init__(self, n_ec: int, n_groups: int, params: dict, seed: int):
        super().__init__(n_ec, n_groups, params, seed)
        self.route = bool(self.p.get("route", False))
        if not self.route:
            return
        p = self.p
        rr = np.random.default_rng([seed, 14])
        N0 = self.N
        G = n_groups
        n_r, n_5 = REG * G, REG * G
        self.sl["ca1r"] = (N0, N0 + n_r)
        self.sl["ec5"] = (N0 + n_r, N0 + n_r + n_5)
        self.sl["eci"] = (N0 + n_r + n_5, N0 + n_r + n_5 + N_ECI)
        N = N0 + n_r + n_5 + N_ECI
        self.N = N
        ext = N - N0

        def grow(a, val):
            return np.concatenate([a, np.full(ext, val, dtype=a.dtype)])
        self.is_input = grow(self.is_input, False)
        self.tau = grow(self.tau, p["tau_pyr"])
        self.ref_t = grow(self.ref_t, p["ref_pyr"])
        self.inhib = grow(self.inhib, False)
        e0, e1 = self.sl["eci"]
        self.tau[e0:e1], self.ref_t[e0:e1], self.inhib[e0:e1] = p["tau_int"], p["ref_int"], True
        self.ev_drive = grow(self.ev_drive, 0.0)
        self.v_rest = grow(self.v_rest, p["v_rest"])
        self.v_rest[e0:e1] = p["eci_rest"]
        self.v_rest0 = grow(self.v_rest0, p["v_rest"])
        self.v_rest0[e0:e1] = p["eci_rest"]
        for k in ("Ie", "Ii", "ref", "xpre", "ypost", "rates_in", "alpha"):
            setattr(self, k, grow(getattr(self, k), 0.0))
        self.counts = grow(self.counts, 0)
        self.layer = grow(self.layer, -1)
        self.layer[slice(*self.sl["ca1r"])] = 4
        self.layer[slice(*self.sl["ec5"])] = 5
        self.max1s = np.zeros(6)

        # remove the D2/D4 return synapses (ensemble cell -> event cells of its group; fixed, excitatory)
        c0, c1 = self.sl["ca3"]
        v0, v1 = self.sl["ev"]
        old = ~((self.pre >= c0) & (self.pre < c1) & (self.post >= v0) & (self.post < v1) & (self.plastic == 0)
                & (self.kind == 0))
        self.n_removed = int((~old).sum())
        parts = [(self.pre[old], self.post[old], self.w[old], self.plastic[old], self.kind[old])]

        def conn(pre_idx, post_idx, prob, w, kind=0):
            if prob >= 1.0:
                m = np.ones((len(pre_idx), len(post_idx)), bool)
            else:
                m = rr.random((len(pre_idx), len(post_idx))) < prob
            i, j = np.nonzero(m)
            parts.append((np.asarray(pre_idx)[i], np.asarray(post_idx)[j], np.full(len(i), float(w)),
                          np.zeros(len(i), np.int8), np.full(len(i), kind, np.int8)))

        rng_ = lambda k: np.arange(*self.sl[k])  # noqa: E731
        r0_ = self.sl["ca1r"][0]
        f0_ = self.sl["ec5"][0]
        reg_r = [np.arange(r0_ + g * REG, r0_ + (g + 1) * REG) for g in range(G)]
        reg_5 = [np.arange(f0_ + g * REG, f0_ + (g + 1) * REG) for g in range(G)]
        evg = [np.arange(v0 + g * EV_CELLS, v0 + (g + 1) * EV_CELLS) for g in range(G)]
        eci = rng_("eci")
        # 1. CA1r inputs: CA3 (0.10, 9.0), EC (0.08, 4.5), CA1i (0.30, 1.2, inhibitory), ens(G) in register (1.0, 9.3)
        for g in range(G):
            conn(rng_("ca3"), reg_r[g], p["p_ca3_ca1"], p["w_ca3_ca1"])
            conn(rng_("ec"), reg_r[g], p["p_ec_ca1"], p["w_ec_ca1"])
            conn(rng_("ca1i"), reg_r[g], p["p_ca1i_ca1"], p["w_ca1i_ca1"], kind=1)
            conn(self.ev_ca3[g], reg_r[g], 1.0, p["w_ens_ca1r"])
        # 2. CA1r outputs: EC5(G) in register (1.0, 7.94), CA1i (0.20, 1.5)
        for g in range(G):
            conn(reg_r[g], reg_5[g], 1.0, p["w_relay"])
            conn(reg_r[g], rng_("ca1i"), p["p_ca1_ca1i"], p["w_ca1_ca1i"])
        # 3. EC5 inputs: EC place input (0.08, 4.5), ECi (0.30, 3.0, inhibitory); CA1r(G) already drawn in 2
        for g in range(G):
            conn(rng_("ec"), reg_5[g], p["p_ec_ec5"], p["w_ec_ec5"])
            conn(eci, reg_5[g], p["p_eci_out"], p["w_eci_out"], kind=1)
        # 4. EC5 outputs: event cells of G (1.0, 7.94), ECi (0.20, 16)
        for g in range(G):
            conn(reg_5[g], evg[g], 1.0, p["w_relay"])
            conn(reg_5[g], eci, p["p_eci_in_fb"], p["w_eci_in_fb"])
        # 5. ECi inputs: EC (0.20, 2.5), event cells (0.20, 16); EC5 already drawn in 4
        conn(rng_("ec"), eci, p["p_ec_eci"], p["w_ec_eci"])
        for g in range(G):
            conn(evg[g], eci, p["p_eci_in_fb"], p["w_eci_in_fb"])
        # 6. ECi outputs: event cells (0.30, 3.0, inhibitory); EC5 already drawn in 3
        for g in range(G):
            conn(eci, evg[g], p["p_eci_out"], p["w_eci_out"], kind=1)
        pre = np.concatenate([q[0] for q in parts]).astype(np.int32)
        post = np.concatenate([q[1] for q in parts]).astype(np.int32)
        w = np.concatenate([q[2] for q in parts]).astype(np.float64)
        pl = np.concatenate([q[3] for q in parts]).astype(np.int8)
        kd = np.concatenate([q[4] for q in parts]).astype(np.int8)
        o = np.argsort(pre, kind="stable")                    # old synapses keep their relative order
        self.pre, self.post, self.w, self.plastic, self.kind = pre[o], post[o], w[o], pl[o], kd[o]
        n_old = int(old.sum())
        self.is_route = (np.concatenate([np.zeros(n_old, np.bool_), np.ones(len(pre) - n_old, np.bool_)]))[o]
        self.ptr = np.concatenate([[0], np.cumsum(np.bincount(self.pre, minlength=N))]).astype(np.int64)
        P = np.nonzero(self.plastic > 0)[0]
        o2 = np.argsort(self.post[P], kind="stable")
        self.pl_idx = P[o2].astype(np.int64)
        self.pl_ptr = np.concatenate([[0], np.cumsum(np.bincount(self.post[P], minlength=N))]).astype(np.int64)
        self.w0 = self.w.copy()
        self.wcap = self.w0 * p["w_max_factor"]
        self.enabled = np.ones(len(self.w), np.bool_)
        self.dg_ca3 = np.nonzero((self.pre >= self.sl["dg"][0]) & (self.pre < self.sl["dg"][1]) &
                                 (self.post >= c0) & (self.post < c1))[0]
        self.rec_ca3 = np.nonzero(self.plastic == 3)[0]
        self.target = self._plastic_sums()
        a0_, a1_ = self.sl["ca3i"]
        self.inh4 = ((self.pre >= a0_) & (self.pre < a1_) & (self.post >= c0) & (self.post < c1)) if self.d13 \
            else np.zeros(len(self.w), np.bool_)
        idx4 = np.nonzero(self.inh4)[0]
        o4 = np.argsort(self.post[idx4], kind="stable")
        self.i4_idx = idx4[o4].astype(np.int64)
        self.i4_ptr = np.concatenate([[0], np.cumsum(np.bincount(self.post[idx4], minlength=N))]).astype(np.int64)
        self.V = np.concatenate([self.V, self.v_rest[N0:] + rr.normal(0, 2.0, ext)])
        self.n_route_synapses = int(self.is_route.sum())

    def run(self, ms: float, plastic: bool = True, noise_mv: float | None = None, plast_gain: float = 1.0,
            record: bool = False, bins: bool = False):
        if not self.route:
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
        lbin = np.zeros((n_full, 6), np.int64)               # D14 item 6: 6 excitatory layers
        eta4 = p["istdp_eta"] * self.set4_gain if (plastic and self.d13) else 0.0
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
            sizes = np.array([self.sl[k][1] - self.sl[k][0] for k in LAYERS6], float)
            self.max1s = np.maximum(self.max1s, (lbin / sizes).max(0))
        if plastic:
            self.homeostasis()
        if bins:
            return (self.counts - c0, hits, n_bins) + ((rec,) if record else ())
        return (self.counts - c0, rec) if record else self.counts - c0
