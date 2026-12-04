"""Q6b pre-build check (owner 2026-11-03, standing rule; report only, no model run).

Li 2024 schematic BTSP (STAR Methods 'Schematic BTSP model', p. e3 to e4, VERIFIED): ET and PT are exponential filters,
tau 0.67 s each (same tau gives symmetry); weights 0 to 1; dW = (1 - w0) q+(ET x PT); q+ a sigmoid with slope 0.1 and
midpoint 0.25. Model choices (MINE, MODEL-ASSUMPTION): ET of a CA3 input from its spikes, scaled so a steady 12.4 Hz (CA3
in-field peak, Mizuseki 2012, F0036) gives ET = 1; PT from the D36a plateau (300 ms step) scaled to peak 1; the sigmoid
argument is the peak over the window of ET x PT; q+ shifted so q+(0) = 0 (Milstein-style), else silent inputs potentiate;
the plateau sits in the middle of a 5.8 s visit window (the median A36 window); w0 = 0.25 (Li's network model start).

Reported: dW and W after one plateau per input rate; then, at the model's rate distribution at a place (A36 visit
templates), the number of a plateau cell's 800 recurrent inputs that potentiate and the recurrent drive per 20 ms onto
that cell before and after, with W mapped to the model's set-3 weight as w = 1.7 mV x W / 0.25 (MODEL-ASSUMPTION).

    python -I a0/q6b_prebuild.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
TAU, FULL, WIN, PLAT, W0 = 670.0, 12.4, 5800, 300.0, 0.25


def qplus(x):
    s = lambda v: 1.0 / (1.0 + np.exp(-(v - 0.25) / 0.1))  # noqa: E731
    return (s(x) - s(0.0)) / (s(1.0) - s(0.0))


def peak_overlap(rate, rng):
    on = WIN // 2
    s = rng.random(WIN) < rate / 1000.0
    et = pt = 0.0
    lam_et = 1.0 / FULL                              # ET = 1 at a steady FULL Hz: et += dt/tau (lam * rate - et)
    best = 0.0
    pt_peak = 1.0 - np.exp(-PLAT / TAU)               # raw PT peak of a 300 ms unit step through tau 0.67 s
    for t in range(WIN):
        et += (1.0 / TAU) * (lam_et * s[t] * 1000.0 - et)
        drive = 1.0 if on <= t < on + PLAT else 0.0
        pt += (1.0 / TAU) * (drive - pt)
        best = max(best, max(et, 0.0) * pt / pt_peak)
    return best


def main():
    rng = np.random.default_rng(3)
    rates = [0.4, 1.0, 2.0, 3.0, 4.5, 7.0, 12.4]
    tab = {}
    for r in rates:
        ov = np.array([peak_overlap(r, rng) for _ in range(200)])
        dw = (1.0 - W0) * qplus(np.clip(ov, 0, None))
        tab[str(r)] = {"peak_overlap_mean": float(ov.mean()), "dW_mean": float(dw.mean()), "W_after_mean": float(W0 + dw.mean()),
                       "W_after_p10_p90": np.percentile(W0 + dw, [10, 90]).tolist()}
    run = json.loads((ROOT / "results" / "a36_cloud" / "full" / "a36" / "r6a_q10_q5_q6_a36_s115_run.json").read_text(encoding="utf-8"))
    Rm = np.array([np.asarray(v["v"], float) / 5.8 for _, v in sorted(run["templates_ca3"].items(), key=lambda kv: int(kv[0]))]).T
    rr = np.array(rates)
    Wm = np.array([tab[str(r)]["W_after_mean"] for r in rates])
    Wof = lambda x: np.interp(x, rr, Wm, left=Wm[0], right=Wm[-1])  # noqa: E731
    n_in = 800
    per_place = []
    for P in range(Rm.shape[1]):
        r = Rm[:, P]
        w_after = Wof(r)
        before = n_in * np.mean(r) * 0.02 * 1.7
        after = n_in * np.mean(r * 1.7 * w_after / W0) * 0.02
        per_place.append({"drive_before_mV": float(before), "drive_after_mV": float(after),
                          "inputs_W_ge_0.5": float(n_in * np.mean(w_after >= 0.5))})
    agg = {k: float(np.mean([x[k] for x in per_place])) for k in per_place[0]}
    out = {"dW_by_rate": tab, "plateau_cell_recurrent_drive_per_20ms": agg,
           "note": "drive onto one plateau cell from its 800 recurrent inputs at the place's rates; set-3 weight 1.7 mV x W / 0.25"}
    (ROOT / "results" / "q6b_prebuild.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for r, v in tab.items():
        print(r, "Hz:", {k: (round(x, 3) if isinstance(x, float) else [round(y, 3) for y in x]) for k, x in v.items()})
    print("plateau cell recurrent drive per 20 ms:", {k: round(v, 2) for k, v in agg.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
