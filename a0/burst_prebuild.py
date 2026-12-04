"""Pre-build check for the CA3 completion proposal (owner 2026-11-04; report only, no model run).

Model CA3 cell (LIF without threshold: tau_m 20 ms, current-based synapse tau_e 5 ms, weight = mV current jump), own-core
inputs at Q6b W (median 0.55 to 0.6 measured in CP2: weight 2.98 x W / 0.25 mV). Each input fires a burst of 6 spikes at
4.9 ms intervals (Kowalski 2016 in vivo: 6.4 APs, ISI 4.9 ms; F1324). Burst onsets of m inputs jittered uniformly within
J ms. Reported: peak depolarisation for m = 1..10 and the smallest m reaching 15 mV (rest to threshold); then, for a B
cell with k own-core inputs from A (6 to 10 measured), each A cell bursting at 0.8 bursts/s (about 5 Hz mean, F1324):
(i) theta-locked: bursts only in one phase window per 8 Hz cycle, each A cell bursting in a cycle with p = 0.8 / 8;
(ii) not locked: bursts uniform in time, coincidence within a J ms window. Output: B bursts per second and B spikes per
300 ms read (6 spikes per triggered burst), against the CP2 rule's 1 spike per cell per read.

    python -I a0/burst_prebuild.py
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
TAU_M, TAU_E, DT, GAP = 20.0, 5.0, 0.05, 15.0
N_SP, ISI, BURST_HZ, THETA_HZ = 6, 4.9, 0.8, 8.0


def peak(m, w, jitter, rng, reps=200):
    best = []
    T = 120.0
    t = np.arange(0, T, DT)
    for _ in range(reps):
        on = rng.uniform(0, jitter, m) if jitter > 0 else np.zeros(m)
        spikes = np.sort(np.concatenate([o + 10.0 + ISI * np.arange(N_SP) for o in on]))
        I = np.zeros_like(t)
        V = np.zeros_like(t)
        k = 0
        cur = 0.0
        v = 0.0
        for i, ti in enumerate(t):
            while k < len(spikes) and spikes[k] <= ti:
                cur += w
                k += 1
            cur -= DT * cur / TAU_E
            v += DT * (cur - v) / TAU_M
            V[i] = v
        best.append(V.max())
    return float(np.mean(best))


def binom_ge(n, p, k):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def main():
    rng = np.random.default_rng(3)
    out = {"single_epsp_peak_per_mV_weight": None, "rows": {}}
    for W in (0.55, 0.60, 1.00):
        w = 2.98 * W / 0.25
        r = {"weight_mV": w}
        for J in (0.0, 10.0, 20.0):
            pk = {m: peak(m, w, J, rng, reps=60) for m in range(1, 11)}
            mstar = next((m for m in range(1, 11) if pk[m] >= GAP), None)
            r[f"jitter_{int(J)}ms"] = {"peak_mV_by_m": {m: round(v, 2) for m, v in pk.items()}, "m_needed_for_15mV": mstar}
        out["rows"][str(W)] = r
    p = BURST_HZ / THETA_HZ
    rates = {}
    for W in ("0.55", "0.6"):
        for J in (10, 20):
            m = out["rows"][W][f"jitter_{J}ms"]["m_needed_for_15mV"]
            for k in (6, 8, 10):
                locked = binom_ge(k, p, m) * THETA_HZ if m else 0.0
                lam = k * BURST_HZ * J / 1000.0
                unlocked = (1 - sum(math.exp(-lam) * lam ** i / math.factorial(i) for i in range(m))) * (1000.0 / J) if m else 0.0
                rates[f"W{W}_J{J}_k{k}"] = {"m_needed": m, "theta_locked_bursts_per_s": round(locked, 3), "theta_locked_spikes_per_read": round(locked * N_SP * 0.3, 2),
                                            "unlocked_bursts_per_s": round(unlocked, 4), "unlocked_spikes_per_read": round(unlocked * N_SP * 0.3, 3)}
    out["B_response"] = rates
    out["note"] = "first-pass rates: B's own bursts are not fed back (no recruitment of further core cells), no inhibition"
    (ROOT / "results" / "burst_prebuild.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for W, r in out["rows"].items():
        print("W", W, "w %.2f mV" % r["weight_mV"], {J: (v["m_needed_for_15mV"], v["peak_mV_by_m"][1], v["peak_mV_by_m"][3]) for J, v in r.items() if J.startswith("jitter")})
    for k, v in rates.items():
        print(k, v)
    return 0


if __name__ == "__main__":
    sys.exit(main())
