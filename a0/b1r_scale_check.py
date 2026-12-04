"""Before declaring B1R's ET scale (owner 2026-11-03; standing rule: compute the expected weight change on the new pathway's
own rates before a build). Report only, no model run.

1. dW per plateau for one set-5 synapse whose CA3 input fires as a Poisson train at rate r over a 5.8 s visit window (the
   median A36 window) with the plateau at its middle, integrated exactly as a0/ca1btsp.py does (1 ms steps, ET and IS from
   0, btsp_dw, W in [0, 2.5]), for ET full-scale 40 Hz (B1R as run) and 12.4 Hz (Mizuseki 2012 linear-track CA3 peak,
   F0036). Mean over 200 draws per rate.
2. Model CA3 rates during visit windows at a place (A36 templates_ca3: mean count per visit window / 5.8 s) and the
   overlap of the potentiated set between places: for each place P, the cells whose visit rate there gives W above 1.1
   after one plateau; the share of that set that is also above the potentiation rate at each other place.
3. Expected CA1r(G) drive per 20 ms at the memory's place and elsewhere after one plateau (800 CA3 inputs at p 0.10, 0.9 mV
   per spike, the cue rates of the guard probes), against the 15 mV to threshold.

    python -I a0/b1r_scale_check.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from cpm.circuit_d18 import btsp_dw  # noqa: E402

P = {"kp": 2.27, "km": 0.33, "ap": 0.24, "bp": 30.3, "am": 0.09, "bm": 2261.0, "tau_et": 864.0, "tau_is": 543.0, "plat": 300.0}
LAM_IS = 1.0 / (1.0 - np.exp(-300.0 / 543.0))
WIN_MS, WMAX = 5800, 2.5


def dW(rate_hz, full_hz, rng, n=200):
    out = []
    on = WIN_MS // 2
    for _ in range(n):
        s = rng.random(WIN_MS) < rate_hz / 1000.0
        et, isg, w = 0.0, 0.0, 1.0
        for t in range(WIN_MS):
            et += (1.0 / P["tau_et"]) * ((1.0 / full_hz) * s[t] * 1000.0 - et)
            drive = LAM_IS if on <= t < on + P["plat"] else 0.0
            isg += (1.0 / P["tau_is"]) * (drive - isg)
            w = w + btsp_dw(w, 1.0, et * isg, 0.001, WMAX, P["kp"], P["km"], P["ap"], P["bp"], P["am"], P["bm"])
            w = min(max(w, 0.0), WMAX)
        out.append(w)
    return float(np.mean(out)), float(np.percentile(out, 10)), float(np.percentile(out, 90))


def main():
    rng = np.random.default_rng(7)
    rates = [0.4, 1.0, 2.0, 3.0, 4.5, 7.0, 10.0, 12.4, 20.0]
    table = {}
    for full in (40.0, 12.4):
        table[str(full)] = {str(r): dW(r, full, rng) for r in rates}
    # model visit rates per place (A36, seed 115) and overlap of the potentiated set
    run = json.loads((ROOT / "results" / "a36_cloud" / "full" / "a36" / "r6a_q10_q5_q6_a36_s115_run.json").read_text(encoding="utf-8"))
    T = {int(k): np.asarray(v["v"], float) / (WIN_MS / 1000.0) for k, v in run["templates_ca3"].items()}
    allr = np.concatenate(list(T.values()))
    dist = {"share_above_hz": {str(h): float(np.mean(allr >= h)) for h in (1, 2, 3, 4.5, 7, 10)},
            "median_hz": float(np.median(allr)), "mean_hz": float(allr.mean())}
    res = {"dW_table_mean_p10_p90": table, "model_visit_rate_distribution": dist}
    # threshold rate for W > 1.1 at full 12.4 (from the table)
    thr = next((r for r in rates if table["12.4"][str(r)][0] > 1.1), None)
    res["rate_for_W_above_1.1_at_full_12.4"] = thr
    if thr is not None:
        ov = []
        places = sorted(T)
        for a in places:
            sa = T[a] >= thr
            if sa.sum() == 0:
                continue
            for b in places:
                if b != a:
                    ov.append(float(np.mean(T[b][sa] >= thr)))
        res["overlap_share_of_potentiated_set_active_elsewhere"] = {"mean": float(np.mean(ov)), "p90": float(np.percentile(ov, 90)),
                                                                     "max": float(np.max(ov))}
        res["potentiated_set_size_share"] = float(np.mean([np.mean(T[a] >= thr) for a in T]))
    # CA1r drive per 20 ms at the guard-probe cue rates (12.4% active, 1.36 spikes in 300 ms), 800 inputs, 0.9 mV
    n_in, w0 = 800, 0.9
    act_share, spk = 0.124, 1.36
    base = n_in * act_share * spk * w0 * 20.0 / 300.0
    wpot = table["12.4"][str(4.5)][0]
    pot_share = res.get("potentiated_set_size_share", 0.0)
    own = n_in * act_share * spk * 20.0 / 300.0 * w0 * (1 + (wpot - 1) * min(1.0, pot_share / act_share if act_share else 0))
    other = n_in * act_share * spk * 20.0 / 300.0 * w0 * (1 + (wpot - 1) * res.get("overlap_share_of_potentiated_set_active_elsewhere", {}).get("mean", 0.0) * pot_share / act_share)
    res["ca1r_drive_mV_per_20ms"] = {"now_any_place": base, "after_one_plateau_own_place": own, "after_one_plateau_other_place": other,
                                     "threshold_mV": 15.0, "W_at_4.5Hz_full_12.4": wpot}
    out = ROOT / "results" / "b1r" / "scale_check.json"
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
