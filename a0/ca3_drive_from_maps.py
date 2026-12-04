"""Expected set-5 learning and CA1r drive from actual CA3 rate distributions (owner 2026-11-03, standing rule; report only).
Rate matrix Rate[cell, place]: model = A36 seed 115 visit templates (8,000 cells x 24 places, mean count per visit window
/ 5.8 s); real = hc-3 ec013.978 CA3 rate maps (50 cells x 50 positions, max over the two directions; places at least 5
bins apart count as 'other'). One plateau at place P sets each input's W = W(Rate[i, P]) (set-5 ET scale 12.4 Hz, the
B1R integration, results/b1r/scale_check.json). CA1r drive per 20 ms at place q = 800 inputs x mean_i(Rate[i, q] x W_i)
x 0.02 s x 0.9 mV (inputs drawn at random from the population). Rough: no inhibition, no EC input to CA1r.

    python -I a0/ca3_drive_from_maps.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
K = 800 * 0.02 * 0.9


def load_W():
    tab = json.loads((ROOT / "results" / "b1r" / "scale_check.json").read_text(encoding="utf-8"))["dW_table_mean_p10_p90"]["12.4"]
    rr = np.array(sorted(float(k) for k in tab))
    ww = np.array([tab[k][0] for k in sorted(tab, key=float)])
    return lambda r: np.interp(r, rr, ww)


def evaluate(R, W, min_sep=0):
    n_p = R.shape[1]
    own, other, before = [], [], []
    for P in range(n_p):
        w = W(R[:, P])
        own.append(K * np.mean(R[:, P] * w))
        before.append(K * np.mean(R[:, P]))
        qs = [q for q in range(n_p) if abs(q - P) >= min_sep and q != P]
        other.extend(K * np.mean(R[:, q] * w) for q in qs)
    own, other, before = np.array(own), np.array(other), np.array(before)
    return {"drive_before_mean_mV": float(before.mean()), "drive_own_after_mean_mV": float(own.mean()),
            "drive_own_after_p10_p90": np.percentile(own, [10, 90]).tolist(), "drive_other_after_mean_mV": float(other.mean()),
            "drive_other_after_p90": float(np.percentile(other, 90)), "own_gain_mV": float(own.mean() - before.mean()),
            "own_minus_other_mV": float(own.mean() - other.mean()), "mean_rate_hz": float(R.mean()),
            "share_cells_ge_3hz_at_a_place": float(np.mean(R >= 3)), "share_cells_ge_7hz_at_a_place": float(np.mean(R >= 7))}


def main():
    W = load_W()
    run = json.loads((ROOT / "results" / "a36_cloud" / "full" / "a36" / "r6a_q10_q5_q6_a36_s115_run.json").read_text(encoding="utf-8"))
    Rm = np.array([np.asarray(v["v"], float) / 5.8 for _, v in sorted(run["templates_ca3"].items(), key=lambda kv: int(kv[0]))]).T
    real = json.loads((ROOT / "results" / "hc3" / "ca3_fields_ec013.978.json").read_text(encoding="utf-8"))["rate_maps_both_dirs_max"]
    Rr = np.array([np.nan_to_num(np.asarray(v, float)) for v in real.values()])
    out = {"model_A36_s115": evaluate(Rm, W), "real_hc3_ec013.978": evaluate(Rr, W, min_sep=5), "threshold_mV": 15.0}
    (ROOT / "results" / "ca3_drive_from_maps.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
