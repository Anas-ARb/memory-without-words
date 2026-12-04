"""Python time between kernel calls (owner 2026-11-06). cProfile around the lean TC job, 2 lived days, PC, 0 EUR. Kernel time is
the sum for kernel_lean; everything else is Python. Output results/prof_job.json: top functions by own time and cumulative time.
    python -m a0.prof_job
"""
from __future__ import annotations

import cProfile
import json
import os
import pstats
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    os.environ.setdefault("NEURA_WORLD_DIR", str(ROOT / "results" / "worlds"))
    from a0 import d47
    pr = cProfile.Profile()
    t0 = time.perf_counter()
    pr.enable()
    d47.job("r6a", 115, 1.0, ROOT / "results" / "prof_job", trigger="d36a", cf="g66", world=1001, days=2, pc1=True, rp=True, iltd=True, tc="s3")
    pr.disable()
    wall = time.perf_counter() - t0
    st = pstats.Stats(pr)
    rows = []
    for (fn, line, name), (cc, nc, tt, ct, _) in st.stats.items():
        rows.append({"fn": f"{Path(fn).name}:{line}:{name}", "calls": nc, "own_s": round(tt, 2), "cum_s": round(ct, 2)})
    own = sorted(rows, key=lambda x: -x["own_s"])[:30]
    cum = sorted(rows, key=lambda x: -x["cum_s"])[:40]
    (ROOT / "results" / "prof_job.json").write_text(json.dumps({"wall_s": round(wall), "own": own, "cum": cum}, indent=1), encoding="utf-8")
    print(json.dumps({"wall_s": round(wall), "own": own[:12]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
