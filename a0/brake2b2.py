"""Step 2B-2 (owner 5 Dec: option 1): a CCK "brake" with TORO cells in the REST copy, after Musset and Fukai 2026
(bioRxiv 10.64898/2026.01.18.700234; facts F1874 to F1882). Re-implemented from the paper's equations and tables;
no code was copied. Default: not attached (rest copy unchanged).

The 160 CCK basket cells and 50 TORO cells are simulated here at 0.25 ms beside the circuit and coupled to the CA3
pyramidal cells once per 1 ms chunk (1 ms delay, inside the paper's 0.9 to 2.0 ms synaptic delays):
  PC -> CCK (p 0.10, 0.7 nS), PC -> TORO (p 0.25, 3.93 nS)          from the CA3 spikes of the previous chunk
  CCK -> PC (p 0.20, 1.74 nS), TORO -> PC (p 0.05, 0.27 nS)          added to the circuit's inhibitory current c.Ii
  TORO -> CCK (p 0.20, 9.86 nS, short-term depression), CCK -> CCK (p 0.05, 0.54 nS)
  background excitation to CCK (the paper's dentate GC -> CCK input, 15.32 nS) as Poisson input whose rate is set so
  that CCK fires about 20 Hz with no pyramidal input (the paper's Table 2 baseline target)
Short-term depression (Tsodyks-Markram, depression only; Eq. 7-8): per TORO cell, at each TORO spike the efficacy is
w U x, then x <- x - U x; between spikes x recovers to 1 with tau_rec. Modes: "weak" (U 0.09, 700 ms), "tight"
(0.02, 4400 ms), "nostd" (x stays 1; same U).
MODEL-ASSUMPTIONS (stated in the design note): CCK and TORO are leaky integrate-and-fire with the paper's Cm, gL, EL,
VT (as threshold), Vreset, tref and AdEx adaptation (a, b, tau_w) converted to mV by gL; synapses are currents whose
single-synapse PSP equals that of the paper's conductance synapse (peak conductance = weight, biexponential rise and
decay, driving force at the target's mid rest-to-threshold voltage); PV basket cell links (PVBC <-> CCK) are left
out, because the rest copy does not record the circuit's interneuron spikes.
"""
from __future__ import annotations

import numpy as np

DT = 0.25
# Table 1 (Cm pF, gL nS, EL mV, VT mV, Vreset mV, tref ms, tau_w ms, a nS, b pA)
CELL = {"PC": (180.13, 4.31, -75.19, -24.42, -29.74, 5.96, 84.93, -0.27, 206.84),
        "CCK": (73.63, 3.84, -64.27, -44.95, -52.10, 2.00, 152.10, 0.81, 25.90),
        "TORO": (120.88, 9.17, -65.0, -33.97, -40.01, 1.10, 12.05, 1.87, 58.42)}
E_EXC, E_INH = 0.0, -70.0
# Table 3 (p, w nS, rise ms, decay ms)
SYN = {("PC", "CCK"): (0.10, 0.7, 1.0, 4.1), ("PC", "TORO"): (0.25, 3.93, 1.0, 4.1),
       ("CCK", "PC"): (0.20, 1.74, 0.9, 7.3), ("TORO", "PC"): (0.05, 0.27, 0.85, 4.6),
       ("TORO", "CCK"): (0.20, 9.86, 0.85, 4.6), ("CCK", "CCK"): (0.05, 0.54, 0.95, 4.49),
       ("GC", "CCK"): (None, 15.32, 1.0, 4.1)}
STD = {"weak": (0.09, 700.0), "tight": (0.02, 4400.0), "nostd": (0.09, None)}
N_CCK, N_TORO, CCK_TARGET_HZ = 160, 50, 20.0


def _vmid(cell):
    Cm, gL, EL, VT = CELL[cell][:4]
    return 0.5 * (EL + VT)


def psp_paper(w_nS, E_rev, tr, td, target):
    """Peak PSP (mV, signed) of one conductance synapse in the paper's target cell (passive membrane, driving force
    fixed at the target's mid rest-to-threshold voltage, biexponential conductance with peak = w)."""
    Cm, gL = CELL[target][:2]
    t = np.arange(0.0, 200.0, 0.01)
    tp = tr * td / (td - tr) * np.log(td / tr)
    norm = np.exp(-tp / td) - np.exp(-tp / tr)
    g = w_nS * (np.exp(-t / td) - np.exp(-t / tr)) / norm
    i = g * (E_rev - _vmid(target))                       # pA
    v, vmax = 0.0, 0.0
    for k in range(len(t)):
        v += 0.01 * (-gL * v + i[k]) / Cm
        vmax = max(vmax, abs(v))
    return float(np.sign(E_rev - _vmid(target)) * vmax)


def psp_unit_current(tau_m, tau_s, dt=DT):
    """Peak PSP (mV) of a unit kick into a current that decays with tau_s, in V += dt(-V + I)/tau_m (the circuit's form)."""
    v, i, vmax = 0.0, 1.0, 0.0
    for _ in range(int(400 / dt)):
        v += dt * (-v + i) / tau_m
        i *= np.exp(-dt / tau_s)
        vmax = max(vmax, v)
    return vmax


class Brake:
    def __init__(self, n_pc, mode, seed, tau_pyr, tau_i_circuit, record=True, bg_hz=None):
        if mode not in STD:
            raise ValueError(f"brake mode {mode!r}")
        self.mode, self.n_pc = mode, n_pc
        self.rng = np.random.default_rng([int(seed), 2026, 2])
        r = self.rng
        self.C_pc_cck = r.random((n_pc, N_CCK)) < SYN[("PC", "CCK")][0]
        self.C_pc_toro = r.random((n_pc, N_TORO)) < SYN[("PC", "TORO")][0]
        self.C_cck_pc = r.random((N_CCK, n_pc)) < SYN[("CCK", "PC")][0]
        self.C_toro_pc = r.random((N_TORO, n_pc)) < SYN[("TORO", "PC")][0]
        self.C_toro_cck = r.random((N_TORO, N_CCK)) < SYN[("TORO", "CCK")][0]
        self.C_cck_cck = (r.random((N_CCK, N_CCK)) < SYN[("CCK", "CCK")][0]) & ~np.eye(N_CCK, dtype=bool)
        # PSP-matched kicks (mV of drive) for the mini-net targets, and circuit-unit kicks for the PC targets
        self.kick = {}
        for (src, tgt), (p, w, tr, td) in SYN.items():
            if tgt == "PC":
                continue
            E = E_EXC if src in ("PC", "GC") else E_INH
            tau_m = CELL[tgt][0] / CELL[tgt][1]
            self.kick[(src, tgt)] = psp_paper(w, E, tr, td, tgt) / psp_unit_current(tau_m, td)
        unit_pc = psp_unit_current(tau_pyr, tau_i_circuit)
        self.kick_pc = {src: -psp_paper(SYN[(src, "PC")][1], E_INH, SYN[(src, "PC")][2], SYN[(src, "PC")][3], "PC") / unit_pc
                        for src in ("CCK", "TORO")}             # positive amounts added to c.Ii (inhibition)
        self.U, self.tau_rec = STD[mode]
        self.std_on = self.tau_rec is not None
        self.x = np.ones(N_TORO)
        self.pop = {}
        for name, n in (("CCK", N_CCK), ("TORO", N_TORO)):
            Cm, gL, EL, VT, Vr, tref, tw, a, b = CELL[name]
            self.pop[name] = {"n": n, "V": np.full(n, EL), "Ie": np.zeros(n), "Ii": np.zeros(n), "w": np.zeros(n),
                              "ref": np.zeros(n), "tau_m": Cm / gL, "EL": EL, "VT": VT, "Vr": Vr, "tref": tref,
                              "tw": tw, "a": a / gL, "b": b / gL, "spk": 0}
        self.td_exc, self.td_inh = 4.1, 4.6
        if bg_hz is None:
            self.bg_hz = self._calibrate_bg()
        else:                                                   # reuse an earlier calibration (same constants)
            self.bg_hz, self.bg_rate_at_cal = float(bg_hz[0]), float(bg_hz[1])
        self.spk_pc_prev = np.zeros(n_pc)
        self.trace = [] if record else None
        self.t_ms = 0

    def _step_pop(self, name, exc_kick, inh_kick):
        P = self.pop[name]
        P["Ie"] += exc_kick
        P["Ii"] += inh_kick
        act = P["ref"] <= 0.0
        V = P["V"]
        V[act] += DT * (P["EL"] - V[act] + P["Ie"][act] - P["Ii"][act] - P["w"][act]) / P["tau_m"]
        P["ref"][~act] -= DT
        fired = act & (V >= P["VT"])
        V[fired] = P["Vr"]
        P["ref"][fired] = P["tref"]
        P["w"] += DT * (P["a"] * (V - P["EL"]) - P["w"]) / P["tw"]
        P["w"][fired] += P["b"]
        P["Ie"] *= np.exp(-DT / self.td_exc)
        P["Ii"] *= np.exp(-DT / self.td_inh)
        return fired

    def _calibrate_bg(self):
        """Background Poisson rate to CCK (GC weight) giving about 20 Hz with no PC or TORO input (bisection, 2 s)."""
        lo, hi, k = 0.0, 20000.0, self.kick[("GC", "CCK")]
        state = {k2: (v.copy() if isinstance(v, np.ndarray) else v) for k2, v in self.pop["CCK"].items()}
        rate = 0.0
        for _ in range(18):
            mid = 0.5 * (lo + hi)
            for k2, v in state.items():
                self.pop["CCK"][k2] = v.copy() if isinstance(v, np.ndarray) else v
            n = 0
            for _ in range(int(2000 / DT)):
                ex = k * self.rng.poisson(mid * DT * 1e-3, N_CCK)
                n += int(self._step_pop("CCK", ex, 0.0).sum())
            rate = n / (N_CCK * 2.0)
            if rate < CCK_TARGET_HZ:
                lo = mid
            else:
                hi = mid
        for k2, v in state.items():
            self.pop["CCK"][k2] = v.copy() if isinstance(v, np.ndarray) else v
        self.bg_rate_at_cal = rate
        return 0.5 * (lo + hi)

    def chunk(self, pc_spk, chunk_ms=1.0):
        """Advance the brake by one chunk. pc_spk: CA3-local spike counts of the chunk just simulated (delivered now,
        a 1 ms delay). Returns the inhibitory current (circuit units) to add to the CA3 cells' c.Ii for the next chunk."""
        fired_pc = np.flatnonzero(pc_spk)                       # sparse: sum only the rows of the cells that fired
        cnt = pc_spk[fired_pc].astype(float)
        exc_cck = self.kick[("PC", "CCK")] * (cnt @ self.C_pc_cck[fired_pc]) if len(fired_pc) else 0.0
        exc_toro = self.kick[("PC", "TORO")] * (cnt @ self.C_pc_toro[fired_pc]) if len(fired_pc) else 0.0
        out = np.zeros(self.n_pc)
        n_sub = int(round(chunk_ms / DT))
        k_bg = self.kick[("GC", "CCK")]
        for s in range(n_sub):
            ex_c = (exc_cck if s == 0 else 0.0) + k_bg * self.rng.poisson(self.bg_hz * DT * 1e-3, N_CCK)
            ex_t = exc_toro if s == 0 else 0.0
            f_t = self._step_pop("TORO", ex_t, 0.0)
            ff = f_t.astype(float)
            # Eq. 8: effective weight w U x at each TORO spike; Eq. 7: x drops by U x, then recovers to 1 with tau_rec
            if self.std_on:
                eff = self.U * self.x * ff
                self.x -= self.U * self.x * ff
                self.x += (1.0 - self.x) * (1.0 - np.exp(-DT / self.tau_rec))
            else:
                eff = self.U * ff                               # "nostd": x stays 1, efficacy w U
            inh_c = self.kick[("TORO", "CCK")] * (eff @ self.C_toro_cck)
            # CCK step (CCK -> CCK inhibition from the previous sub-step's CCK spikes)
            prev = getattr(self, "_f_c_prev", np.zeros(N_CCK, bool))
            f_c = self._step_pop("CCK", ex_c, inh_c + self.kick[("CCK", "CCK")] * (prev.astype(float) @ self.C_cck_cck))
            self._f_c_prev = f_c
            self.pop["CCK"]["spk"] += int(f_c.sum())
            self.pop["TORO"]["spk"] += int(f_t.sum())
            ic, it = np.flatnonzero(f_c), np.flatnonzero(f_t)
            if len(ic):
                out += self.kick_pc["CCK"] * self.C_cck_pc[ic].sum(0)
            if len(it):
                out += self.kick_pc["TORO"] * self.C_toro_pc[it].sum(0)
        self.t_ms += chunk_ms
        if self.trace is not None and int(self.t_ms) % 100 == 0:
            self.trace.append((int(self.t_ms), self.pop["CCK"]["spk"], self.pop["TORO"]["spk"], round(float(self.x.mean()), 4)))
        return out

    def summary(self):
        s = max(1e-9, self.t_ms / 1000.0)
        return {"mode": self.mode, "U": self.U, "tau_rec": self.tau_rec, "bg_hz": round(self.bg_hz, 2),
                "cck_rate_at_calibration": round(self.bg_rate_at_cal, 2),
                "cck_hz": round(self.pop["CCK"]["spk"] / (N_CCK * s), 3), "toro_hz": round(self.pop["TORO"]["spk"] / (N_TORO * s), 3),
                "x_mean_end": round(float(self.x.mean()), 4),
                "kicks_mV": {f"{a}->{b}": round(v, 4) for (a, b), v in self.kick.items()},
                "kicks_to_PC_circuit_units": {k: round(v, 4) for k, v in self.kick_pc.items()},
                "trace_100ms": self.trace[-600:] if self.trace else None}
