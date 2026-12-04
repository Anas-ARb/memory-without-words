"""Exact against ziggurat noise across seeds, one state (owner 2026-11-06): spike totals per layer for a recall read. Is the rate
difference seen in a0/speed_live.py real or one sample? The exact stream is reseeded through c.rng; the ziggurat through its state.
    python -m a0.speed_live_seeds
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import fast_normal as FN, speed_live as SL  # noqa: E402

N_SEEDS, MS = 12, 3000.0


def main():
    import os
    os.environ.setdefault("NEURA_WORLD_DIR", str(ROOT / "results" / "worlds"))
    from a0.cx_pair_timing import build
    from a0 import lean as LN, rp as RPM, q6b as QB, iltd as IL
    import a0.kernel_lean as KL
    r = build(115)
    RPM.install(r)
    QB.attach(r)
    r.q6b["binary"] = True
    IL.attach(r)
    c = r.c
    c.run = lambda *x, **k: LN.run(c, *x, **k)
    base = KL.kernel_lean
    live = SL.build_kernel()
    zx, zr = np.asarray(FN.ZX), np.asarray(FN.ZR)
    c.set_place(np.asarray(r.R[4], float))
    c.run(300.0, plastic=False)
    snap = c.snapshot()
    layers = {k: slice(*c.sl[k]) for k in ("ec", "dg", "dgi", "ca3", "ca3i", "ca1", "ca1i", "ca1r", "ec5", "eci", "ev")}
    res = {}
    for name in ("exact", "ziggurat"):
        rows = []
        for s in range(N_SEEDS):
            c.restore(snap)
            c.rng = np.random.default_rng([777, s])
            if name == "exact":
                KL.kernel_lean = base
            else:
                zs = FN.seed_state(9000 + s)
                KL.kernel_lean = lambda *a, zs=zs: live(*a, zs, zx, zr)
            cnt = c.run(MS, plastic=False)
            rows.append({k: int(cnt[v].sum()) for k, v in layers.items()} | {"total": int(cnt.sum())})
        res[name] = rows
        tot = [x["total"] for x in rows]
        print(name, "total mean", round(float(np.mean(tot))), "sd", round(float(np.std(tot, ddof=1))), "min", min(tot), "max", max(tot), flush=True)
    KL.kernel_lean = base
    summ = {}
    for k in list(layers) + ["total"]:
        a, b = np.array([x[k] for x in res["exact"]], float), np.array([x[k] for x in res["ziggurat"]], float)
        se = float(np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)))
        summ[k] = {"exact": round(float(a.mean()), 1), "zig": round(float(b.mean()), 1), "ratio": round(float(b.mean() / a.mean()), 4) if a.mean() else None, "z": round(float((b.mean() - a.mean()) / se), 2) if se else None}
        print(k, summ[k], flush=True)
    (ROOT / "results" / "speed_live_seeds.json").write_text(json.dumps({"rows": res, "summary": summ}, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
