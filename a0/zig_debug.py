"""Why zig differed in the 1% CX smoke (owner 2026-11-06). Same start, exact against zig, 6 noise seeds, through a0/lean.py:
A one read, default noise; B the same time in 3 ms slices (many kernel calls); C sleep noise, place off; D event drive on.
    python -m a0.zig_debug
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
SEEDS = 6


def main():
    import os
    os.environ.setdefault("NEURA_WORLD_DIR", str(ROOT / "results" / "worlds"))
    from a0.cx_pair_timing import build
    from a0 import rp as RPM, q6b as QB, iltd as IL, lean as LN
    r = build(115)
    RPM.install(r)
    QB.attach(r)
    r.q6b["binary"] = True
    IL.attach(r)
    c = r.c
    LN._patch_readers()
    c.run = lambda *x, **k: LN.run(c, *x, **k)
    place = np.asarray(r.R[4], float)
    c.set_place(place)
    c.run(300.0, plastic=False)
    snap = c.snapshot()
    ev0 = c.ev_drive.copy()
    noise = float(c.p["sleep_noise_mv"])
    layers = {k: slice(*c.sl[k]) for k in ("dg", "ca3", "ca3i", "ca1", "ca1r", "eci")}
    print("default noise_mv", c.p["noise_mv"], "sleep", noise, "nf range", float(c.nf.min()), float(c.nf.max()), "ev_drive nonzero", int((ev0 > 0).sum()), flush=True)

    def case(name):
        tot = np.zeros(c.N)
        if name == "A one read":
            c.set_place(place)
            tot += c.run(1000.0, plastic=False)
        elif name == "B 3 ms slices":
            c.set_place(place)
            for _ in range(334):
                tot += c.run(3.0, plastic=False)
        elif name == "C sleep noise":
            c.set_place(None)
            tot += c.run(1000.0, plastic=False, noise_mv=noise)
        else:
            c.set_place(place)
            c.ev_drive[slice(*c.sl["ca3"])] = 0.0
            c.ev_drive[np.asarray(c.ev_ca3[0])] = 40.0
            tot += c.run(1000.0, plastic=False)
            c.ev_drive[:] = ev0
        return tot
    res = {}
    for name in ("A one read", "B 3 ms slices", "C sleep noise", "D event drive"):
        row = {}
        for arm in ("exact", "zig"):
            c.p.pop("noise", None)
            if arm == "zig":
                c.p["noise"] = "zig"
            xs = []
            for s in range(SEEDS):
                c.restore(snap)
                c.rng = np.random.default_rng([777, s, 5])
                t = case(name)
                xs.append({k: int(t[v].sum()) for k, v in layers.items()})
            row[arm] = {k: round(float(np.mean([x[k] for x in xs])), 1) for k in layers}
        c.p.pop("noise", None)
        row["ratio"] = {k: round(row["zig"][k] / row["exact"][k], 3) if row["exact"][k] else None for k in layers}
        res[name] = row
        print(name, row["exact"], "\n   zig", row["zig"], "\n   ratio", row["ratio"], flush=True)
    (ROOT / "results" / "zig_debug.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
