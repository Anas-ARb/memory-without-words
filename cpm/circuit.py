"""The spiking circuit (TESTS_DECLARED.md section 7): about 4,400 LIF cells, 0.25 ms step, one compiled kernel.

Populations: EC (place input, Poisson at the encoder's rates), DG granule cells and DG basket cells, CA3 pyramidal
cells and CA3 interneurons, CA1 pyramidal cells and CA1 interneurons, event cells (one group of EV_CELLS per event
group). Synapses are current-based (exponential, tau 5 ms excitatory, 8 ms inhibitory; weight = mV jump per spike).

Plastic synapse sets (the only ones, section 7): EC->CA3 (perforant path), event->CA3, CA3->CA3 recurrent. Pair STDP
with traces, each weight bounded in [0, w_max_factor x its starting weight]. Weight sum conservation: each CA3 cell's
incoming plastic weight sum per set moves toward its initial sum (fixed targets, never rescaled), after every simulated
window. Owner 2026-10-29: this sum normalisation counts as part of the plasticity rule (a heterosynaptic weight
bound, Royer and Pare 2003), not as a homeostasis rule and not a rate set point. Between windows, lived-time decay of plastic weights toward their initial
values (closed form, time constant TAU_FORGET_DAYS of lived time).

Event binding without extra plastic paths (DEVIATIONS.md D2 as amended by D4, audits/2026-10-29_d4_ca3_events_design.md):
each event group reaches a random ensemble of EV_ENS CA3 cells (LEC style; circuit RNG, W.GROUPS order, overlap
allowed; no CA3 cell is reserved) with p_ev_ca3 from each event cell at the EC->CA3 start weight (event->CA3, plastic
set 2); each ensemble cell projects back to every cell of its group by fixed synapses (w_ca3_ev). Recall of an event
from a place goes place input -> CA3 place assembly -> learned recurrent synapses -> the event's CA3 ensemble -> event
cells.

CA3 homeostasis (D4, the only rate rule; measured quantity as amended by D4b): per-cell intrinsic excitability
theta_i (mV) added to each CA3 pyramidal cell's resting level, updated once per lived day from the fraction of that
day's whole theta_bin_ms (300 ms) visit bins in which the cell fired at least once (test 7's place-cue read; 2-day
running mean pbar), theta += clip(gain x (set point - pbar), +/-step), bounded +/-bound.

D4b (DEVIATIONS.md, audits/2026-10-30_d4b_design.md): CA3 interneurons rest at ca3i_rest (-65 mV, 15 mV below
threshold) and receive CA3 pyramidal input at w_ca3_ca3i 16 (unitary EPSP 4 mV), so they fire because CA3 fires, not
tonically. DG and CA1 interneurons are unchanged.
"""
from __future__ import annotations

import numpy as np
from numba import njit

DT = 0.25                                   # ms
EV_CELLS = 20
EV_ENS = 12                                 # D4: CA3 ensemble size per event group (1.5% of CA3)
POP = {"dg": 1600, "dgi": 80, "ca3": 800, "ca3i": 100, "ca1": 400, "ca1i": 50}


def default_params() -> dict:
    """Every tunable constant. Tuning happens on world seed 1, days 1 to 38 only; the frozen copy is hashed."""
    return {
        "tau_pyr": 20.0, "tau_int": 10.0, "v_rest": -65.0, "dg_rest": -70.0, "int_rest": -52.0, "v_th": -50.0, "v_reset": -62.0,
        "ref_pyr": 2.0, "ref_int": 1.0, "tau_e": 5.0, "tau_i": 8.0, "noise_mv": 0.5,
        "p_ec_dg": 0.20, "w_ec_dg": 4.0, "p_ec_dgi": 0.20, "w_ec_dgi": 2.5, "p_dg_dgi": 0.10, "w_dg_dgi": 8.0, "p_dgi_dg": 0.30, "w_dgi_dg": 12.0,
        "p_ec_ca3": 0.15, "w_ec_ca3": 4.5, "p_dg_ca3": 0.0125, "w_dg_ca3": 25.0,
        "ca3i_rest": -65.0,                     # D4b: CA3 interneurons 15 mV below threshold (feedback-driven)
        "p_ca3_ca3": 0.10, "w_ca3_ca3": 1.0, "p_ca3_ca3i": 0.20, "w_ca3_ca3i": 16.0, "p_ca3i_ca3": 0.30,  # D4b: 4 mV unitary
        "w_ca3i_ca3": 3.0, "p_ev_ca3": 0.75, "w_ca3_ev": 40.0 / EV_ENS,    # D4; event->CA3 starts at w_ec_ca3
        "p_ca3_ca1": 0.10, "w_ca3_ca1": 9.0, "p_ec_ca1": 0.08, "w_ec_ca1": 4.5, "p_ca1_ca1i": 0.20,
        "w_ca1_ca1i": 1.5, "p_ca1i_ca1": 0.30, "w_ca1i_ca1": 1.2,
        "w_max_factor": 2.0, "a_plus": 0.020, "a_minus": 0.021, "tau_plus": 20.0, "tau_minus": 20.0,
        "tau_forget_days": 6.0, "scale_rate": 0.5,
        # D4/D4b CA3 excitability homeostasis: D4b measures the fraction of whole 300 ms visit bins with >= 1 spike
        # (test 7's place-cue read)
        "theta_bin_ms": 300.0, "theta_setpoint": 0.10, "theta_avg": 0.5, "theta_gain_mv": 10.0,
        "theta_step_mv": 1.5, "theta_bound_mv": 5.0,
        "ev_on_hz": 40.0, "ev_off_hz": 0.5, "w_ev_in": 80.0,
        "sleep_noise_mv": 3.0, "sleep_plast": 0.5,
    }


class Circuit:
    def __init__(self, n_ec: int, n_groups: int, params: dict, seed: int):
        self.p = dict(params)
        self.rng = np.random.default_rng(seed)
        sizes = [("ec", n_ec)] + list(POP.items()) + [("ev", n_groups * EV_CELLS)]
        self.sl, o = {}, 0
        for k, n in sizes:
            self.sl[k] = (o, o + n)
            o += n
        self.N = o
        self.n_groups = n_groups
        p = self.p
        self.is_input = np.zeros(self.N, np.bool_)
        self.is_input[slice(*self.sl["ec"])] = True
        self.tau = np.full(self.N, p["tau_pyr"])
        self.ref_t = np.full(self.N, p["ref_pyr"])
        self.inhib = np.zeros(self.N, np.bool_)
        for k in ("dgi", "ca3i", "ca1i"):
            s = slice(*self.sl[k])
            self.tau[s], self.ref_t[s], self.inhib[s] = p["tau_int"], p["ref_int"], True
        self.ev_drive = np.zeros(self.N)                 # external Poisson rate (Hz) onto event cells
        self.v_rest = np.full(self.N, p["v_rest"])       # granule cells rest lower (far below threshold)
        self.v_rest[slice(*self.sl["dg"])] = p["dg_rest"]
        for k in ("ca3i", "ca1i"):                       # CA1 interneurons fire tonically (rest near threshold)
            self.v_rest[slice(*self.sl[k])] = p["int_rest"]
        self.v_rest[slice(*self.sl["ca3i"])] = p["ca3i_rest"]   # D4b: CA3 interneurons driven by CA3 feedback
        self._build()
        self.V = self.v_rest.copy() + self.rng.normal(0, 2.0, self.N)
        self.Ie = np.zeros(self.N)
        self.Ii = np.zeros(self.N)
        self.ref = np.zeros(self.N)
        self.xpre = np.zeros(self.N)                     # STDP traces
        self.ypost = np.zeros(self.N)
        self.rates_in = np.zeros(self.N)                 # Poisson rate per input cell (Hz)
        self.counts = np.zeros(self.N, np.int64)
        c0, c1 = self.sl["ca3"]
        self.v_rest0 = self.v_rest.copy()                # resting levels before any excitability offset
        self.theta = np.zeros(c1 - c0)                   # D4: CA3 excitability offsets (mV)
        self.pbar = None                                 # D4: running mean of the visit-window active fraction
        # excitatory layers for the 1 s window check of test 7: 0 DG, 1 CA3, 2 CA1, 3 event cells
        self.layer = np.full(self.N, -1, np.int8)
        for li, k in enumerate(("dg", "ca3", "ca1", "ev")):
            self.layer[slice(*self.sl[k])] = li
        self.max1s = np.zeros(4)                         # highest 1 s bin mean rate per layer since the last reset
        self.lesion_dg = False
        self.lesion_rec = False

    # ------------------------------------------------------------------ wiring
    def _connect(self, pre, post, prob, w, plastic=0, kind=0):
        a0, a1 = self.sl[pre]
        b0, b1 = self.sl[post]
        n_pre, n_post = a1 - a0, b1 - b0
        m = self.rng.random((n_pre, n_post)) < prob
        if pre == post:
            np.fill_diagonal(m, False)
        i, j = np.nonzero(m)
        return i + a0, j + b0, np.full(len(i), w), np.full(len(i), plastic, np.int8), np.full(len(i), kind, np.int8)

    def _build(self):
        p, parts = self.p, []
        # kind: 0 excitatory, 1 inhibitory; plastic set: 0 fixed, 1 EC->CA3, 2 event->CA3, 3 CA3->CA3
        parts.append(self._connect("ec", "dg", p["p_ec_dg"], p["w_ec_dg"]))
        parts.append(self._connect("dg", "dgi", p["p_dg_dgi"], p["w_dg_dgi"]))
        parts.append(self._connect("ec", "dgi", p["p_ec_dgi"], p["w_ec_dgi"]))      # feedforward inhibition
        parts.append(self._connect("dgi", "dg", p["p_dgi_dg"], p["w_dgi_dg"], kind=1))
        parts.append(self._connect("ec", "ca3", p["p_ec_ca3"], p["w_ec_ca3"], plastic=1))
        parts.append(self._connect("dg", "ca3", p["p_dg_ca3"], p["w_dg_ca3"], kind=0))
        parts.append(self._connect("ca3", "ca3", p["p_ca3_ca3"], p["w_ca3_ca3"], plastic=3))
        parts.append(self._connect("ca3", "ca3i", p["p_ca3_ca3i"], p["w_ca3_ca3i"]))
        parts.append(self._connect("ca3i", "ca3", p["p_ca3i_ca3"], p["w_ca3i_ca3"], kind=1))
        parts.append(self._connect("ca3", "ca1", p["p_ca3_ca1"], p["w_ca3_ca1"]))
        parts.append(self._connect("ec", "ca1", p["p_ec_ca1"], p["w_ec_ca1"]))
        parts.append(self._connect("ca1", "ca1i", p["p_ca1_ca1i"], p["w_ca1_ca1i"]))
        parts.append(self._connect("ca1i", "ca1", p["p_ca1i_ca1"], p["w_ca1i_ca1"], kind=1))
        # D4 event ensembles: per group in W.GROUPS order, EV_ENS CA3 cells drawn without replacement (independent
        # draws, so groups may share cells); each event cell -> each ensemble cell with p_ev_ca3 at the EC->CA3 start
        # weight (plastic set 2); each ensemble cell -> every cell of its group (p 1.0, fixed, w_ca3_ev)
        c0, c1 = self.sl["ca3"]
        e0, _ = self.sl["ev"]
        self.ev_ca3 = []
        for g in range(self.n_groups):
            cells = self.rng.choice(np.arange(c0, c1), EV_ENS, replace=False)
            self.ev_ca3.append(np.sort(cells))
            grp = np.arange(e0 + g * EV_CELLS, e0 + (g + 1) * EV_CELLS)
            gi, cj = np.meshgrid(grp, cells, indexing="ij")
            keep = self.rng.random(gi.shape) < p["p_ev_ca3"]
            parts.append((gi[keep], cj[keep], np.full(keep.sum(), p["w_ec_ca3"]), np.full(keep.sum(), 2, np.int8),
                          np.zeros(keep.sum(), np.int8)))
            parts.append((cj.ravel(), gi.ravel(), np.full(gi.size, p["w_ca3_ev"]), np.zeros(gi.size, np.int8),
                          np.zeros(gi.size, np.int8)))
        pre = np.concatenate([q[0] for q in parts]).astype(np.int32)
        post = np.concatenate([q[1] for q in parts]).astype(np.int32)
        w = np.concatenate([q[2] for q in parts]).astype(np.float64)
        pl = np.concatenate([q[3] for q in parts]).astype(np.int8)
        kd = np.concatenate([q[4] for q in parts]).astype(np.int8)
        o = np.argsort(pre, kind="stable")
        self.pre, self.post, self.w, self.plastic, self.kind = pre[o], post[o], w[o], pl[o], kd[o]
        self.ptr = np.concatenate([[0], np.cumsum(np.bincount(self.pre, minlength=self.N))]).astype(np.int64)
        P = np.nonzero(self.plastic > 0)[0]
        o2 = np.argsort(self.post[P], kind="stable")
        self.pl_idx = P[o2].astype(np.int64)                 # plastic synapses sorted by post cell
        self.pl_ptr = np.concatenate([[0], np.cumsum(np.bincount(self.post[P], minlength=self.N))]).astype(np.int64)
        self.w0 = self.w.copy()
        # each plastic synapse is bounded in [0, w_max_factor x its starting weight] (a per-set ceiling: the starting
        # weights differ by set, so one shared ceiling clamped whole sets at once)
        self.wcap = self.w0 * self.p["w_max_factor"]
        self.enabled = np.ones(len(self.w), np.bool_)        # lesions switch synapses off here
        self.dg_ca3 = np.nonzero((self.pre >= self.sl["dg"][0]) & (self.pre < self.sl["dg"][1]) &
                                 (self.post >= self.sl["ca3"][0]) & (self.post < self.sl["ca3"][1]))[0]
        self.rec_ca3 = np.nonzero(self.plastic == 3)[0]
        # the incoming plastic sum per (post cell, set) at the start: the homeostatic target
        self.target = self._plastic_sums()

    def _plastic_sums(self):
        out = np.zeros((self.N, 4))
        np.add.at(out, (self.post[self.plastic > 0], self.plastic[self.plastic > 0]), self.w[self.plastic > 0])
        return out

    # ------------------------------------------------------------------ control
    def set_place(self, rates_ec: np.ndarray | None):
        e0, e1 = self.sl["ec"]
        self.rates_in[e0:e1] = 0.5 if rates_ec is None else rates_ec

    def set_events(self, groups):
        e0, e1 = self.sl["ev"]
        self.ev_drive[e0:e1] = self.p["ev_off_hz"]
        for g in groups:
            self.ev_drive[e0 + g * EV_CELLS:e0 + (g + 1) * EV_CELLS] = self.p["ev_on_hz"]

    def lesion(self, what: str, on: bool = True):
        if what == "dg":
            self.enabled[self.dg_ca3] = not on
        elif what == "rec":
            self.enabled[self.rec_ca3] = not on
        elif what == "ev_plast":
            self.ev_plast_off = on

    def snapshot(self):
        return (self.w.copy(), self.V.copy(), self.Ie.copy(), self.Ii.copy(), self.ref.copy(), self.xpre.copy(),
                self.ypost.copy())

    def restore(self, s):
        self.w[:], self.V[:], self.Ie[:], self.Ii[:], self.ref[:], self.xpre[:], self.ypost[:] = s

    def decay(self, lived_s: float):
        """Lived-time forgetting between windows: plastic weights relax toward their initial values."""
        if lived_s <= 0:
            return
        f = np.exp(-lived_s / (self.p["tau_forget_days"] * 86400.0))
        m = self.plastic > 0
        self.w[m] = self.w0[m] + (self.w[m] - self.w0[m]) * f

    def homeostasis(self):
        """Weight sum conservation: each CA3 cell's incoming plastic sum per set moves toward its initial sum (fixed
        targets, set once in _build)."""
        _scale(self.w, self.post, self.plastic, self.target, self._plastic_sums(), self.p["scale_rate"], self.wcap)

    def excitability_homeostasis(self, active_frac: np.ndarray):
        """D4: once per lived day. active_frac[i] = (D4b) fraction of the day's whole theta_bin_ms visit bins in which
        CA3 cell i fired at least once. Running mean pbar (weight theta_avg; pbar = p on the first update), then
        theta += clip(theta_gain_mv x (theta_setpoint - pbar), +/-theta_step_mv), bounded to +/-theta_bound_mv, and the
        offset is added to the cell's resting level. Weights, interneurons, DG and CA1 are not touched."""
        p = self.p
        a = np.asarray(active_frac, float)
        self.pbar = a.copy() if self.pbar is None else self.pbar + p["theta_avg"] * (a - self.pbar)
        step = np.clip(p["theta_gain_mv"] * (p["theta_setpoint"] - self.pbar), -p["theta_step_mv"], p["theta_step_mv"])
        self.theta = np.clip(self.theta + step, -p["theta_bound_mv"], p["theta_bound_mv"])
        self.apply_theta(self.theta)

    def apply_theta(self, theta: np.ndarray):
        """Set the CA3 resting levels to their base plus the given offsets (also used by the theta-mean guard)."""
        c0, c1 = self.sl["ca3"]
        self.v_rest[c0:c1] = self.v_rest0[c0:c1] + theta

    def theta_stats(self) -> dict:
        b, t = self.p["theta_bound_mv"], self.theta
        lo, hi = t <= -b + 1e-9, t >= b - 1e-9
        return {"theta_mean": float(t.mean()), "theta_sd": float(t.std()), "theta_min": float(t.min()),
                "theta_max": float(t.max()), "theta_at_lo": float(lo.mean()), "theta_at_hi": float(hi.mean()),
                "theta_at_bound": float((lo | hi).mean()),
                "pbar_mean": float(self.pbar.mean()) if self.pbar is not None else None}

    def run(self, ms: float, plastic: bool = True, noise_mv: float | None = None, plast_gain: float = 1.0,
            record: bool = False, bins: bool = False):
        """Simulate ms; returns spike counts per cell over the window (and per-step CA3 spikes if record). With bins
        (D4b, visit windows only) it returns (counts, hits, n_bins[, rec]): hits[i] = number of whole theta_bin_ms bins of this
        window, counted from its start (partial last bin dropped), in which CA3 cell i fired at least once."""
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
        n_full = n // steps_1s                           # whole 1 s bins of this window (test 7: no 1 s window > 50 Hz)
        lbin = np.zeros((n_full, 4), np.int64)
        _kernel(n, self.V, self.Ie, self.Ii, self.ref, self.tau, self.ref_t, self.inhib, self.is_input,
                self.rates_in, self.ev_drive, self.ptr, self.post, self.w, self.kind, self.plastic, self.enabled,
                self.pl_ptr, self.pl_idx, self.pre, self.xpre, self.ypost, self.counts,
                self.v_rest, p["v_th"], p["v_reset"], p["tau_e"], p["tau_i"],
                p["noise_mv"] if noise_mv is None else noise_mv, DT,
                bool(plastic), p["a_plus"] * plast_gain, p["a_minus"] * plast_gain, p["tau_plus"], p["tau_minus"],
                self.wcap, ev_plast, self.rng.integers(1, 2**62), rec, self.sl["ca3"][0], p["w_ev_in"],
                self.layer, lbin, steps_1s, hits, lastb, bin_steps, n_bins)
        if n_full:
            sizes = np.array([self.sl[k][1] - self.sl[k][0] for k in ("dg", "ca3", "ca1", "ev")], float)
            self.max1s = np.maximum(self.max1s, (lbin / sizes).max(0))
        if plastic:
            self.homeostasis()
        if bins:
            return (self.counts - c0, hits, n_bins) + ((rec,) if record else ())
        return (self.counts - c0, rec) if record else self.counts - c0


@njit(cache=True)
def _scale(w, post, plastic, target, sums, rate, wcap):
    for k in range(w.shape[0]):
        s = plastic[k]
        if s > 0:
            cur = sums[post[k], s]
            if cur > 0.0:
                f = 1.0 + rate * (target[post[k], s] / cur - 1.0)
                v = w[k] * f
                w[k] = 0.0 if v < 0.0 else (wcap[k] if v > wcap[k] else v)


@njit(cache=True)
def _kernel(n_steps, V, Ie, Ii, ref, tau, ref_t, inhib, is_input, rates_in, ev_drive, ptr, post, w, kind, plastic,
            enabled, pl_ptr, pl_idx, pre, xpre, ypost, counts, v_rest, v_th, v_reset, tau_e, tau_i, noise_mv, dt,
            plastic_on, a_plus, a_minus, tau_plus, tau_minus, wcap, ev_plast, seed, rec, ca3_0, w_ev_in, layer, lbin,
            steps_1s, hits, lastb, bin_steps, n_bins):
    np.random.seed(seed)
    N = V.shape[0]
    de, di = np.exp(-dt / tau_e), np.exp(-dt / tau_i)
    dp, dm = np.exp(-dt / tau_plus), np.exp(-dt / tau_minus)
    sq = np.sqrt(dt)
    spk = np.zeros(N, np.bool_)
    for step in range(n_steps):
        for i in range(N):
            spk[i] = False
            if is_input[i]:
                if np.random.random() < rates_in[i] * dt * 1e-3:
                    spk[i] = True
                continue
            if ev_drive[i] > 0.0 and np.random.random() < ev_drive[i] * dt * 1e-3:
                Ie[i] += w_ev_in                         # external drive of event cells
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
            if n_bins > 0 and i >= ca3_0 and i - ca3_0 < hits.shape[0]:   # D4b: once per (CA3 cell, whole bin)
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
                if plastic_on and plastic[k] > 0:          # pre spike: depression by the post trace
                    g = ev_plast if plastic[k] == 2 else 1.0
                    v = w[k] - g * a_minus * wcap[k] * ypost[post[k]]
                    w[k] = 0.0 if v < 0.0 else v
            if plastic_on:                                 # post spike: potentiation by each pre trace
                for q in range(pl_ptr[i], pl_ptr[i + 1]):
                    k = pl_idx[q]
                    if not enabled[k]:
                        continue
                    g = ev_plast if plastic[k] == 2 else 1.0
                    v = w[k] + g * a_plus * wcap[k] * xpre[pre[k]]
                    w[k] = wcap[k] if v > wcap[k] else v
        for i in range(N):
            if spk[i]:
                xpre[i] += 1.0
                ypost[i] += 1.0
