"""D46 step 4 addendum (owner 2026-11-02): report-only set-4 margin sweep at S10c on the Q5 base, seed 101, plasticity
off on the measured day. Same build, nursery and S1 as D46 step 4 (a0/d46_step4.py params); then one measured day per
arm with every CA3 cell's set 4 scaled by (1 - cut). Arms -2.5, -5, -7.5% (owner) and 0% (control for the baseline
peak). Per arm: CA3 peak 1-s rate over the day, runaway flag (D27r stop), sim time of the stop. Outputs
results/d46/margin/sweep.json, saved after every arm.

    python -m a0.d46_margin [--scale 0.01]
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d27r as D27, d43 as Z, d46_step4 as S4, pkg as K, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402

OUT = ROOT / "results" / "d46" / "margin"
CUTS = (0.0, 0.025, 0.05, 0.075)
SEED = 101
# Q16 (owner 2026-11-03): --seed 105 --q6 --cuts 0,0.0487706,0.06,0.075,0.0951626 --out results/q16 (-4.9% and -9.5% are
# the exact step-4 factors 1 - exp(-0.05) and 1 - exp(-0.1); 0 is the control)


def sweep(scale=1.0):
    OUT.mkdir(parents=True, exist_ok=True)
    fp = OUT / ("sweep" + ("_smoke" if scale != 1.0 else "") + ".json")
    out = json.loads(fp.read_text(encoding="utf-8")) if fp.exists() else {"seed": SEED, "arms": {}, "version": K.version(),
                                                                         "q6": bool(S4.EXTRA.get("q6_set3_pstdp_off", False))}
    if out.get("seed") != SEED or bool(out.get("q6", False)) != bool(S4.EXTRA.get("q6_set3_pstdp_off", False)):
        raise SystemExit("saved sweep has another seed or base: refusing to resume")
    t0 = time.perf_counter()
    ns, _ = K.nursery_seed()
    r = Z.new_runner(W.build(1), S4.params(scale), SEED)
    r.enter_nursery(ns)
    r._live_day(1, r.day_moments)
    print(json.dumps({"day": 1, "wall_s": round(time.perf_counter() - t0, 1), "unit": "S1"}), flush=True)
    m4 = np.zeros(len(r.c.w), bool)
    m4[r.i4] = True
    for cut in CUTS:
        key = f"{-100 * cut:.3g}%"
        if key in out["arms"]:
            continue
        q = copy.deepcopy(r)
        cq = q.c
        cq.rng = np.random.default_rng([SEED, 35, 0])
        q.rng = np.random.default_rng([SEED, 35, 0])
        cq.w[m4] *= (1.0 - cut)
        q.plastic = False
        q._sleep = lambda day: None
        peak = {"ca3": 0.0}
        run0 = q._run

        def spy(ms, **kw):
            try:
                return run0(ms, **kw)
            finally:
                peak["ca3"] = max(peak["ca3"], float(cq.max1s[1]))
        q._run = spy
        row = {"cut": cut, "runaway": False, "stop": None}
        try:
            q._live_day(2, q.day_moments)
        except D27.RunawayStop as e:
            row.update(runaway=True, stop=e.args[0])
        row["ca3_peak_1s_hz"] = peak["ca3"]
        row["sim_s"] = float(q.sim_s)
        out["arms"][key] = row
        fp.write_text(json.dumps(out, indent=1), encoding="utf-8")
        print(json.dumps({"arm": key, "wall_s": round(time.perf_counter() - t0, 1), **row}), flush=True)
        del q, cq
    out["label"] = "D46 margin sweep, report-only"
    fp.write_text(json.dumps(out, indent=1), encoding="utf-8")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--seed", type=int, default=101)
    ap.add_argument("--q6", action="store_true")
    ap.add_argument("--cuts", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    global SEED, CUTS, OUT
    SEED = a.seed
    if a.q6:
        S4.EXTRA["q6_set3_pstdp_off"] = True
    if a.cuts:
        CUTS = tuple(float(x) for x in a.cuts.split(","))
    if a.out:
        OUT = Path(a.out)
    A.below_normal()
    sweep(a.scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
