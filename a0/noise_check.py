"""Noise as the live kernel uses it (DEVIATIONS NZ, bands stated before the run): per-step fills of all update cells, seeded per
kernel call as a0/lean.py does, kept for 2,000 cells over 200,000 steps (50 simulated s), across 40 calls.
Bands: per-cell z scores of mean, variance and lags 1 to 10 have SD in 0.9 to 1.1 and none beyond 4.5; 2,000 random cell pairs: mean
|r| within 10% of the expected value; averaged periodogram peak under 5 x its median. No table, so no table period.
    python -m a0.noise_check
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import fast_normal as FN  # noqa: E402

CELLS, UPD, STEPS, CALLS = 2000, 13628, 200000, 40


def main():
    rng = np.random.default_rng(20261106)
    pick = np.sort(rng.choice(UPD, CELLS, replace=False))
    X = np.zeros((STEPS, CELLS), np.float64)
    zx, zr = np.asarray(FN.ZX), np.asarray(FN.ZR)
    z = np.zeros(UPD)
    per = STEPS // CALLS
    for t in range(STEPS):
        if t % per == 0:
            s = FN.seed_state(int(rng.integers(1, 2**62)))
        FN.zig_fill(z, UPD, s, zx, zr)
        X[t] = z[pick]
    n = STEPS
    m = X.mean(0) * math.sqrt(n)
    v = (X.var(0) - 1.0) / math.sqrt(2.0 / n)
    res = {"mean_z": [round(float(m.std()), 3), round(float(np.abs(m).max()), 2)], "var_z": [round(float(v.std()), 3), round(float(np.abs(v).max()), 2)], "lags": {}}
    Xc = X - X.mean(0)
    den = (Xc ** 2).sum(0)
    for lag in range(1, 11):
        r = (Xc[lag:] * Xc[:-lag]).sum(0) / den * math.sqrt(n)
        res["lags"][lag] = [round(float(r.std()), 3), round(float(np.abs(r).max()), 2)]
    a, b = rng.integers(0, CELLS, 2000), rng.integers(0, CELLS, 2000)
    keep = a != b
    r = (Xc[:, a[keep]] * Xc[:, b[keep]]).sum(0) / np.sqrt(den[a[keep]] * den[b[keep]])
    res["pairs_mean_abs_r"] = float(np.abs(r).mean())
    res["pairs_expected"] = math.sqrt(2.0 / math.pi / n)
    res["pairs_ratio"] = round(res["pairs_mean_abs_r"] / res["pairs_expected"], 3)
    P = (np.abs(np.fft.rfft(X[:, :200], axis=0)) ** 2).mean(1)[1:]
    res["periodogram_peak_over_median"] = round(float(P.max() / np.median(P)), 2)
    res["pass"] = bool(all(0.9 <= res[k][0] <= 1.1 and res[k][1] < 4.5 for k in ("mean_z", "var_z")) and all(0.9 <= v[0] <= 1.1 and v[1] < 4.5 for v in res["lags"].values())
                       and abs(res["pairs_ratio"] - 1) <= 0.10 and res["periodogram_peak_over_median"] < 5.0)
    (ROOT / "results" / "noise_check.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
