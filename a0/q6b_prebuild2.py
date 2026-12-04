"""Q6b pre-build addendum (owner 2026-11-03 declaration; report only, no model run).

Adds to a0/q6b_prebuild.py what the declared form and the kernel do after an update:
- the declared presynaptic activity threshold: an input potentiates only if its ET peak in the near window (plateau
  onset - 2 s to plateau end + 2 s) is at least 0.25 (ET 1 = a steady 12.4 Hz); depotentiation (graded form of Li's
  binary term) W <- W (1 - q+(a_far)) for inputs below threshold near but at or above it 2 to 4 s away;
- the kernel's per-cell, per-set sum normalisation (cpm/circuit.py homeostasis, scale_rate 0.5, after every plastic
  window, fixed targets): a plateau cell's set-3 inputs are pulled back to their start sum geometrically (half the gap per
  window); shown fully converged (it converges within a handful of visit windows);
- the kernel's per-synapse cap (wcap = w_max_factor 2 x start, clipped inside the normalisation): W at most 0.5 unless
  Q6b raises set 3's cap to 4 x start (W 1).
Per-input draws (each input its own Poisson train at its template rate); plateau cell = random 800 CA3 inputs; every place
of seed 115's A36 templates as the plateau place in turn, 20 cells each.

    python -I a0/q6b_prebuild2.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
TAU, FULL, WIN, PLAT, W0, THR = 670.0, 12.4, 5800, 300, 0.25, 0.25
NEAR, FAR = 2000, 4000


def qplus(x):
    s = lambda v: 1.0 / (1.0 + np.exp(-(v - 0.25) / 0.1))  # noqa: E731
    return np.clip((s(x) - s(0.0)) / (s(1.0) - s(0.0)), 0.0, 1.0)


def update(rates, rng, thr):
    n = len(rates)
    on = WIN // 2
    et = np.zeros(n)
    pt = 0.0
    pt_peak = 1.0 - np.exp(-PLAT / TAU)
    best = np.zeros(n)
    near = np.zeros(n)
    far = np.zeros(n)
    for t in range(WIN):
        s = rng.random(n) < rates / 1000.0
        et += (1.0 / TAU) * (s * 1000.0 / FULL - et)
        pt += (1.0 / TAU) * ((1.0 if on <= t < on + PLAT else 0.0) - pt)
        best = np.maximum(best, et * pt / pt_peak)
        d = (on - t) if t < on else max(t - (on + PLAT), 0)
        if d <= NEAR:
            near = np.maximum(near, et)
        elif d <= FAR:
            far = np.maximum(far, et)
    W = np.full(n, W0)
    if not thr:
        return W + (1.0 - W) * qplus(best)
    pot = near >= THR
    dep = (~pot) & (far >= THR)
    W[pot] += (1.0 - W[pot]) * qplus(best[pot])
    W[dep] *= 1.0 - qplus(far[dep])
    return W


def main():
    rng = np.random.default_rng(5)
    run = json.loads((ROOT / "results" / "a36_cloud" / "full" / "a36" / "r6a_q10_q5_q6_a36_s115_run.json").read_text(encoding="utf-8"))
    Rm = np.array([np.asarray(v["v"], float) / 5.8 for _, v in sorted(run["templates_ca3"].items(), key=lambda kv: int(kv[0]))]).T
    n_cells, n_pl = Rm.shape
    arms = {k: {"own": [], "other": [], "n_pot": [], "n_dep": [], "sum_ratio": []} for k in
            ("A_draft_no_thr_cap1_no_norm", "B_thr_cap1_no_norm", "C_thr_cap1_norm", "D_thr_kernelcap2x_norm", "E_no_thr_cap1_norm")}
    for P in range(n_pl):
        for _ in range(20):
            pre = rng.choice(n_cells, 800, replace=False)
            R = Rm[pre]
            Wn = update(R[:, P], rng, False)
            Wt = update(R[:, P], rng, True)
            for k, W, cap, norm in (("A_draft_no_thr_cap1_no_norm", Wn, 1.0, False), ("B_thr_cap1_no_norm", Wt, 1.0, False),
                                    ("C_thr_cap1_norm", Wt, 1.0, True), ("D_thr_kernelcap2x_norm", Wt, 0.5, True),
                                    ("E_no_thr_cap1_norm", Wn, 1.0, True)):
                w = np.minimum(W, cap) / W0                      # model weight in units of the start weight
                arms[k]["sum_ratio"].append(float(w.sum() / 800))
                if norm:
                    for _ in range(40):                          # the kernel's normalisation, one call per window
                        f = 1.0 + 0.5 * (800.0 / w.sum() - 1.0)
                        w = np.minimum(w * f, cap / W0)
                drive = (R * w[:, None]).sum(0) / (R.sum(0))     # drive at each place over the start drive
                arms[k]["own"].append(float(drive[P]))
                arms[k]["other"].append(float(np.mean(np.delete(drive, P))))
                arms[k]["n_pot"].append(int(np.sum(W > W0 + 1e-9)))
                arms[k]["n_dep"].append(int(np.sum(W < W0 - 1e-9)))
    out = {k: {m: float(np.mean(v[m])) for m in v} | {"own_p10_p90": np.percentile(v["own"], [10, 90]).tolist()} for k, v in arms.items()}
    out["note"] = ("drive = recurrent drive onto one plateau cell at a place over its start value (1 = unchanged); 'own' = the "
                   "plateau place, 'other' = mean over the other places; sum_ratio = set-3 sum over its start before the "
                   "normalisation; 800 random CA3 inputs, seed 115 A36 templates, every place x 20 cells")
    (ROOT / "results" / "q6b_prebuild2.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k, v in out.items():
        if k != "note":
            print(k, {m: (round(x, 3) if isinstance(x, float) else [round(y, 3) for y in x]) for m, x in v.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
