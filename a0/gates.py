"""Gate rules and noise scale (owner 2026-11-07). Every results table uses these.

G3 is PROVISIONAL: the slope over all lived days (relative per day, least squares) on CA1r at most 0.075 and CA3i at most 0.05, on the mean
over seeds; CA3 reported only. In the next two waves the old G3 (CA3 day 5 / day 2 at most 1.15, CA1r at most 1.25, per seed) is reported
beside it, and the new rule is judged only on those runs, never on the runs it was fitted to.

NOISE_SD: noise-only SD per run, CX base ii, about 8 degrees of freedom (audits/2026-11-07_noise_spread.md). A working scale, not a constant:
replace it when a state has its own estimate.
Near-line rule: an arm whose verdict is within 2 SD of a gate line gets 2 extra exact-stream noise seeds before it is declared.
"""
from __future__ import annotations

import numpy as np

G1_MAX, G2_MAX = 1.25, 1.25
G3_OLD_CA3, G3_OLD_CA1R = 1.15, 1.25
G3_CA1R_SLOPE, G3_CA3I_SLOPE = 0.075, 0.05
UPPER_LINE, RR_RATIO_LINE = 1.0, 2.0
NOISE_SD = {"upper_rise": 0.074, "steady_rise": 0.072, "g1_ratio": 0.122, "g2_ratio": 0.196, "rr_ratio": 0.213, "rr_rise_hz": 1.053, "false_recall_pct_per_seed": 1.863,
            "g3_ca3_d5_d2": 0.177, "g3_ca1r_d5_d2": 0.106, "slope_ca1r": 0.017, "slope_ca3i": 0.004, "slope_ca3": 0.033}


def slope(v):
    v = np.asarray(v, float)
    t = np.arange(len(v)) - (len(v) - 1) / 2.0
    return float((t * v).sum() / (t * t).sum() / v.mean())


def g3(days_by_seed):
    """days_by_seed: {seed: [{'ca3':, 'ca1r':, 'ca3i':}, ...]}. Provisional rule on seed means, and the old rule beside it."""
    s = {k: [slope([d[k] for d in v]) for v in days_by_seed.values()] for k in ("ca1r", "ca3i", "ca3")}
    m = {k: float(np.mean(v)) for k, v in s.items()}
    n = len(days_by_seed)
    near = abs(m["ca1r"] - G3_CA1R_SLOPE) <= 2 * NOISE_SD["slope_ca1r"] / np.sqrt(n) or abs(m["ca3i"] - G3_CA3I_SLOPE) <= 2 * NOISE_SD["slope_ca3i"] / np.sqrt(n)
    old = {str(k): bool(v[4]["ca3"] / v[1]["ca3"] <= G3_OLD_CA3 and v[4]["ca1r"] / v[1]["ca1r"] <= G3_OLD_CA1R) for k, v in days_by_seed.items()}
    return {"slope_ca1r": round(m["ca1r"], 3), "slope_ca3i": round(m["ca3i"], 3), "slope_ca3_reported": round(m["ca3"], 3), "pass_provisional": bool(m["ca1r"] <= G3_CA1R_SLOPE and m["ca3i"] <= G3_CA3I_SLOPE),
            "near_line": bool(near), "old_rule_by_seed": old, "old_rule_passed": sum(old.values())}


def count_range(values, line, sd=None, key="upper_rise", above=True):
    """'N of M' with its noise range: values within 2 SD of the line can go either way."""
    sd = NOISE_SD[key] if sd is None else sd
    v = np.asarray(values, float)
    sure = int(np.sum(v > line + 2 * sd)) if above else int(np.sum(v < line - 2 * sd))
    near = int(np.sum(np.abs(v - line) <= 2 * sd))
    n = int(np.sum(v >= line)) if above else int(np.sum(v <= line))
    return {"n": n, "of": len(v), "low": sure, "high": sure + near, "text": f"{n} of {len(v)}, range {sure} to {sure + near}"}


def near_line(value, line, key, n=1):
    return bool(abs(value - line) <= 2 * NOISE_SD[key] / np.sqrt(n))


def extra_jobs(arms_near, seeds=4):
    """Near-line rule: 2 extra exact-stream noise seeds per near-line arm, per seed, g66 and g1."""
    return 2 * arms_near * seeds * 2
