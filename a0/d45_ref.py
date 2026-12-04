"""D45 C1 reference (DEVIATIONS.md D45 item 4): the base at 800 cells (D42 switch-off composition: D36a + D37, package
switches off, set 4 Vogels from day 3), seed 101, world 1, 4 lived days; per-day state hash, V hash, spike count and
set-4 weight hash. Run once at the pre-switch commit, then by a0/d45.py with q10_set4_static false.

    python -m a0.d45_ref --out results/d45/c1_ref.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d42 as X, pkg as K  # noqa: E402
from cpm import world as W  # noqa: E402


def lived4(params, seed=101, days=4, cls=None, per_call=None):
    world = W.build(1)
    from a0 import d36 as D36
    from cpm.circuit_d36 import D36Circuit
    D36.RT.RouteCircuit = D36Circuit
    r = (cls or X.D42Runner)(world, params, seed)
    if per_call is not None:
        per_call(r)
    hs = []
    i4 = np.nonzero(r.c.inh4)[0]
    for day in range(1, days + 1):
        if day > 1:
            r.boundary(day - 1)
        r._live_day(day, K.by_day_of(world))
        c = r.c
        hs.append({"day": day, "state": r.state_hash(), "V": hashlib.sha256(np.ascontiguousarray(c.V).tobytes()).hexdigest(),
                   "n_spikes": int(c.counts.sum()),
                   "set4": hashlib.sha256(np.ascontiguousarray(c.w[i4]).tobytes()).hexdigest(),
                   "alpha": hashlib.sha256(np.ascontiguousarray(c.alpha).tobytes()).hexdigest(),
                   "set4_mean": float(c.w[i4].mean())})
    return r, hs


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    import subprocess
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    _, hs = lived4(X.raw(**X.OFF))
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"label": "D45 C1 reference, pre-switch code", "commit": commit, "days": hs}, indent=1),
                   encoding="utf-8")
    print(json.dumps(hs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
