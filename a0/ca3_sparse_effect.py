"""Pre-build effect of a sparser, stronger CA3 on set-5 learning and CA1r drive (owner 2026-11-03, standing rule; report
only). For each CA3 pattern at a place (share of CA3 cells active a, their rate r during the visit; other cells at the
background rate b), with set 5's ET scale 12.4 Hz (declared, not built): the W of a set-5 synapse after one plateau,
interpolated from results/b1r/scale_check.json (Poisson, B1R integration); the CA1r drive per 20 ms from its 800 CA3 inputs
(0.9 mV) at the memory's place, and at another place where a share o of the potentiated set is active again (o 0.07,
measured on the model; for sparser patterns o is taken as a, random overlap). Rough: no inhibition, no EC input to CA1r.

    python -I a0/ca3_sparse_effect.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
N_IN, W0, WIN = 800, 0.9, 0.02


def main():
    tab = json.loads((ROOT / "results" / "b1r" / "scale_check.json").read_text(encoding="utf-8"))["dW_table_mean_p10_p90"]["12.4"]
    rr = np.array(sorted(float(k) for k in tab))
    ww = np.array([tab[f"{x:g}" if f"{x:g}" in tab else str(x)][0] for x in rr])
    W = lambda r: float(np.interp(r, rr, ww))  # noqa: E731
    b = 0.4
    scen = {"model now (guard probes)": (0.124, 4.5, 0.07), "intermediate": (0.06, 7.0, 0.06),
            "real-like (hc-3 ec013.978)": (0.034, 8.7, 0.034), "real-like, Mizuseki in-field 7.1 Hz": (0.034, 7.1, 0.034)}
    out = {}
    for k, (a, r, o) in scen.items():
        act = N_IN * a * r * WIN * W0
        bg = N_IN * (1 - a) * b * WIN * W0
        w = W(r)
        own = act * w + bg * W(b)
        other = (act * o) * w + act * (1 - o) + bg * W(b)       # another place: its own active set, a share o potentiated
        out[k] = {"a": a, "rate_hz": r, "W_after_one_plateau": w, "drive_now_mV": act + bg,
                  "drive_own_place_mV": own, "drive_other_place_mV": other, "own_minus_other_mV": own - other, "threshold_mV": 15.0,
                  "mean_layer_rate_hz": a * r + (1 - a) * b}
    (ROOT / "results" / "ca3_sparse_effect.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k, v in out.items():
        print(k, {x: round(y, 3) if isinstance(y, float) else y for x, y in v.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
