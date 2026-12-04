"""Our CA3 settings for the working-example comparison (owner rule 2026-11-05). Builds seed 115's S10c circuit with the
CF g66 + Q6c parameters (no simulation) and prints the live parameters and measured wiring.  python -m a0.our_ca3_settings
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    from a0.cx_pair_timing import build
    r = build(115)
    c, p = r.c, r.c.p
    out = {"params": {k: p[k] for k in sorted(p) if isinstance(p[k], (int, float, str, bool)) and any(
        s in k for s in ("ca3", "tau", "v_", "t_ref", "delay", "w_", "p_", "ens", "theta", "btsp", "q6b", "rate", "dt", "cm", "g_"))}}
    sl = {k: (int(a), int(b)) for k, (a, b) in c.sl.items()}
    out["slices"] = sl
    c0, c1 = sl["ca3"]
    i0, i1 = sl["ca3i"]
    pre, post, w = c.pre, c.post, c.w
    def pop(a, b):
        m = (pre >= a[0]) & (pre < a[1]) & (post >= b[0]) & (post < b[1]) & c.enabled
        n_post = b[1] - b[0]
        return {"n_syn": int(m.sum()), "in_degree_mean": float(m.sum() / n_post),
                "w_p5_p50_p95": np.percentile(w[m], [5, 50, 95]).tolist() if m.any() else None}
    out["wiring"] = {"CA3->CA3": pop(sl["ca3"], sl["ca3"]), "CA3->CA3i": pop(sl["ca3"], sl["ca3i"]),
                     "CA3i->CA3": pop(sl["ca3i"], sl["ca3"]), "CA3i->CA3i": pop(sl["ca3i"], sl["ca3i"])}
    for k in ("ec", "dg"):
        if k in sl:
            out["wiring"][f"{k.upper()}->CA3"] = pop(sl[k], sl["ca3"])
    (ROOT / "results" / "our_ca3_settings.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    print(json.dumps(out, indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
