"""Does the sleep phase change weights? (owner 2026-11-07). Harness only: the lean TC job, 2 lived days, with weights compared around the
whole _sleep call and around each kernel call inside it, per plastic set, on base i or ii.
    python -m a0.sleep_weights i
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    base = sys.argv[1]
    os.environ.setdefault("NEURA_WORLD_DIR", str(ROOT / "results" / "worlds"))
    from a0 import d36 as D36, d47
    rows = []

    class Probe(D36.D36Runner):
        def _sleep(self, day):
            c = self.c
            w0, n0 = c.w.copy(), c.counts.copy()
            res = super()._sleep(day)
            row = {"day": day, "sets": {}}
            for code in (1, 2, 3):
                m = c.plastic == code
                d = c.w[m] - w0[m]
                row["sets"][str(code)] = {"n": int(m.sum()), "changed": int((d != 0).sum()), "max_rel": float(np.max(np.abs(d) / np.maximum(w0[m], 1e-12))), "mean_rel": float(np.mean(d / np.maximum(w0[m], 1e-12)))}
            i4 = np.nonzero(c.inh4)[0]
            row["sets"]["4"] = {"changed": int((c.w[i4] != w0[i4]).sum())}
            row["spikes_ca3"] = int((c.counts - n0)[slice(*c.sl["ca3"])].sum())
            rows.append(row)
            return res
    D36.D36Runner = Probe
    out = ROOT / "results" / f"sleep_weights_{base}"
    d47.job("r6a", 115, 1.0, out, trigger="d36a", cf="g66", world=1001, days=2, pc1=False, rp=True, iltd=True, tc="s3", s3norm_off=base == "ii", noise="zig")
    (ROOT / "results" / f"sleep_weights_{base}.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    print(json.dumps(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
