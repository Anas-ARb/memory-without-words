"""Pre-build check for IL (owner 2026-11-04): core-cell net mean drive under recruited CA3i, with and without the iLTD,
for the upper-bound, steady and 50% partial cues, bases (i) RP with set-3 normalisation on and (ii) off. DERIVED, rough
(current-based mean drive = sum of rate x weight x tau over inputs; no timing, no fluctuations), checked against the
measured B rises of RP, NR and XD to give a calibration line. Report only.

S10c values: CA3i -> CA3 p 0.12 x 1,000 = 120 inputs at 3 mV, tau_i 8 ms -> 2.88 mV per Hz of CA3i; CA3 -> CA3 own-core
inputs from half A: bite about 6.5, danger about 10 (measured own-core 12.7 to 20.6 per core cell, half from A); set-3 weight
2.98 mV x W / 0.25, tau_e 5 ms. Upper-bound cue: A at about 18 Hz during the read (2.3 spikes per burst x 8 Hz, BS0/XD);
steady: A at about 5 Hz (CP2 targets). iLTD factor on inhibition onto core cells: 0.68 (one window), 0.5 (floor).

    python -I a0/il_prebuild.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
I_PER_HZ = 120 * 3.0 * 0.008


def exc(k, rate, W):
    return k * rate * (2.98 * W / 0.25) * 0.005


def main():
    out = {"calibration_measured": [], "predicted": {}}
    # calibration points (measured B rise, g66, upper-bound cue): base W, CA3i Hz
    for name, W, ca3i, rise in (("XD as is (W 0.55)", 0.55, 9.7, (0.01, 0.05)), ("RP (W about 0.74)", 0.74, 9.6, (0.04, 0.12)),
                                ("NR (W about 0.85)", 0.85, 10.7, (0.07, 0.41)), ("XD W 1.0 override", 1.0, 12.0, (0.93, 1.52))):
        e = [exc(k, 18.0, W) for k in (6.5, 10.0)]
        out["calibration_measured"].append({"case": name, "E_mV_bite_danger": [round(x, 1) for x in e], "I_mV": round(I_PER_HZ * ca3i, 1),
                                            "net_mV_bite_danger": [round(x - I_PER_HZ * ca3i, 1) for x in e], "B_rise_measured": rise})
    for base, W in (("i: RP norm on", 0.74), ("ii: RP norm off", 0.85)):
        rows = {}
        for cue, rate, ca3i in (("upper", 18.0, (8.0, 13.0)), ("steady", 5.0, (0.3, 3.4))):
            for f in (1.0, 0.68, 0.5):
                e = [exc(k, rate, W) for k in (6.5, 10.0)]
                i = [I_PER_HZ * c * f for c in ca3i]
                rows[f"{cue}|iLTD x{f}"] = {"E_mV_bite_danger": [round(x, 1) for x in e], "I_mV_range": [round(x, 1) for x in i],
                                            "net_mV_best_worst": [round(max(e) - min(i), 1), round(min(e) - max(i), 1)]}
        # partial cue (place drive on): CA3i tonic about 19 Hz (T1-S), inhibition onto core vs non-core cells
        for f in (1.0, 0.68, 0.5):
            rows[f"partial50|iLTD x{f}"] = {"I_onto_core_mV": round(I_PER_HZ * 19.0 * f, 1), "I_onto_noncore_mV": round(I_PER_HZ * 19.0, 1),
                                            "core_advantage_mV": round(I_PER_HZ * 19.0 * (1 - f), 1)}
        out["predicted"][base] = rows
    out["reading"] = ("Calibration: the mean-drive net is negative in every measured case, including XD W 1.0 where B reached the line, "
                      "so B fires on fluctuations and timing (the CA3i recruitment lag), not on the mean. What the line separates: "
                      "the measured rise climbs from 0.05 to 1.5 as E rises by about 3 to 4 mV (W 0.55 to 1.0) at the same I. "
                      "The iLTD removes 32 to 50% of I onto core cells: 7 to 19 mV with the upper-bound cue, several times the E "
                      "difference between RP and XD W 1.0, so by this proxy the upper-bound cue should reach or pass the line in both "
                      "bases. The steady cue recruits little CA3i (0.3 to 3.4 Hz), so the iLTD has little to remove (0.3 to 5 mV) and "
                      "E stays 2 to 4 mV: not expected to pass. Partial cue: with place drive on, CA3i is tonic (about 19 Hz) and core "
                      "cells would get 18 to 27 mV less inhibition than non-core cells, which favours retention (condition 3) but also "
                      "raises the core's firing at other places (false recall) and the runaway risk.")
    (ROOT / "results" / "il_prebuild.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
