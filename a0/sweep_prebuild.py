"""Pre-build estimate for the P1 / H sweep (owner 2026-11-03, standing rule; report only).
From the A36 seed-115 circuit and its day-1 visit templates: per (CA3 cell, place) the number n of active EC inputs at
that place and the visit rate there. Rate as a function of drive is taken from the model itself: mean rate per n
(interpolated). Lever H: a per-cell threshold spread of SD s mV acts as n_eff = n + d_i / 0.9 (one active EC input adds
about 4.5 mV x 40 Hz x 5 ms = 0.9 mV of mean drive); d_i ~ N(0, s) plus a common offset chosen so the layer mean stays at
the control's. Reported: share at or above 3 and 7 Hz at a place, layer mean, and the whole-session log10 SD over cells.
Lever P1 is argued in the record (DG drive is weak and not targeted), not modelled here.

    python -I a0/sweep_prebuild.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def main():
    from a0 import world_ship
    world_ship.install()
    from a0 import d36 as D36, d47 as P
    from cpm import world as W, encoder as E
    from cpm.circuit_d36 import D36Circuit
    D36.RT.RouteCircuit = D36Circuit
    p, _ = D36.R.load_cand()
    p = dict(p, d37_set1_pstdp_off=True, q10_set4_static=True, **P.Q56, **P.d36a_fields())
    r = D36.D36Runner(W.build(1), p, 115)
    c = r.c
    s3, se = slice(*c.sl["ca3"]), slice(*c.sl["ec"])
    n3 = s3.stop - s3.start
    run = json.loads((ROOT / "results" / "a36_cloud" / "full" / "a36" / "r6a_q10_q5_q6_a36_s115_run.json").read_text(encoding="utf-8"))
    T = {int(k): np.asarray(v["v"], float) / 5.8 for k, v in run["templates_ca3"].items()}
    mec = (c.post >= s3.start) & (c.post < s3.stop) & (c.pre >= se.start) & (c.pre < se.stop)
    N, Rt = [], []
    for P_, rate in T.items():
        act = np.nonzero(r.R[P_] > E.REST_HZ)[0] + se.start
        n = np.bincount(c.post[mec & np.isin(c.pre, act)] - s3.start, minlength=n3)
        N.append(n)
        Rt.append(rate)
    N, Rt = np.array(N, float), np.array(Rt)
    ks = np.arange(0, int(N.max()) + 1)
    f = np.array([Rt[N == k].mean() if np.any(N == k) else np.nan for k in ks])
    ok = ~np.isnan(f)
    fr = lambda x: np.interp(x, ks[ok], f[ok], left=0.0, right=f[ok][-1])  # noqa: E731
    base_mean = float(Rt.mean())
    rng = np.random.default_rng(1)
    out = {"control_measured": {"mean_hz": base_mean, "ge3": float(np.mean(Rt >= 3)), "ge7": float(np.mean(Rt >= 7))},
           "rate_by_active_ec_inputs": {int(k): (float(v) if not np.isnan(v) else None) for k, v in zip(ks, f)}}

    def at(sd_mv):
        d = rng.normal(0, sd_mv, n3) if sd_mv > 0 else np.zeros(n3)
        lo, hi = -10.0, 10.0
        for _ in range(40):                      # common offset that keeps the layer mean
            off = (lo + hi) / 2
            m = fr(N + (d + off) / 0.9).mean()
            lo, hi = (off, hi) if m < base_mean else (lo, off)
        R2 = fr(N + (d + off) / 0.9)
        whole = R2.mean(0)
        pos = whole[whole > 0]
        return {"sd_mv": sd_mv, "offset_mv": off, "mean_hz": float(R2.mean()), "ge3": float(np.mean(R2 >= 3)),
                "ge7": float(np.mean(R2 >= 7)), "whole_session_log10_sd": float(np.log10(pos).std()) if len(pos) else None}
    out["H"] = [at(s) for s in (0.0, 0.5, 1.0, 1.5, 2.0, 3.0)]
    (ROOT / "results" / "sweep_prebuild.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out["control_measured"]))
    print("rate by n:", {k: round(v, 2) for k, v in out["rate_by_active_ec_inputs"].items() if v is not None})
    for h in out["H"]:
        print({k: round(v, 4) if isinstance(v, float) else v for k, v in h.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
