"""Denormal check (owner 2026-11-06). One long idle read in 2 s slices, lean kernel: if synaptic currents decay into the denormal
float range, the time per slice jumps after a few seconds of silence. Reports wall per slice, spikes per slice, the share of
cells with a denormal Ie or Ii (0 < |x| < 2.2e-308), and the same run with Ie and Ii under 1e-30 set to 0 between slices.
    python -m a0.speed_idle
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
SLICES, SLICE_MS = 8, 2000.0
TINY = 2.2250738585072014e-308


def main():
    import os
    os.environ.setdefault("NEURA_WORLD_DIR", str(ROOT / "results" / "worlds"))
    from a0.cx_pair_timing import build
    from a0 import lean as LN, rp as RPM, q6b as QB, iltd as IL
    r = build(115)
    RPM.install(r)
    QB.attach(r)
    r.q6b["binary"] = True
    IL.attach(r)
    c = r.c
    c.run = lambda *x, **k: LN.run(c, *x, **k)
    c.set_place(None)
    res = {}
    c.run(20.0, plastic=False)
    snap = c.snapshot()
    state = c.rng.bit_generator.state
    for arm in ("plain", "flush"):
        c.restore(snap)
        c.rng.bit_generator.state = state
        rows = []
        for i in range(SLICES):
            t0 = time.perf_counter()
            cnt = c.run(SLICE_MS, plastic=False)
            dt = time.perf_counter() - t0
            den = float(np.mean(((np.abs(c.Ie) < TINY) & (c.Ie != 0)) | ((np.abs(c.Ii) < TINY) & (c.Ii != 0))))
            rows.append({"t_s": (i + 1) * 2, "x_slower": round(dt / (SLICE_MS / 1000.0), 2), "spikes": int(cnt.sum()), "denormal_share": round(den, 3)})
            print(arm, rows[-1], flush=True)
            if arm == "flush":
                c.Ie[np.abs(c.Ie) < 1e-30] = 0.0
                c.Ii[np.abs(c.Ii) < 1e-30] = 0.0
        res[arm] = rows
    (ROOT / "results" / "speed_idle.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
