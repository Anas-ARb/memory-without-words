"""Item 48 value pick (declared rule, before any Item 48 run). 0 EUR, existing results only.
    python -m a0.pick48 <out json>
Slope of CA3 day-5 rate on --w-ca3i-ca3, from same-seed pairs K6 (4.5) vs L1 (6.0) of Item 31 (4 unseen seeds, 2 worlds)
and Item 30b where a K6 dir exists. Rule: log-linear in w, ln(ca3) = a + b w; se raises ca3_d5 by factor (1 + rise)
(47c K watch, 9 seeds); pick w48 = 6.0 + ln(1 / (1 + rise)) / b, rounded to 0.25.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
_ARGV = list(sys.argv)
sys.argv = ["k44", "/dev/null", str(ROOT)]                   # a0.k44 reads its arguments at import; only its helpers are used
import numpy as np  # noqa: E402
from a0 import k44  # noqa: E402

I31 = ROOT / "results" / "i31_cloud" / "results" / "i31"
PAIRS = [(1001, 127, I31 / "k6_127", I31 / "L1_127"), (1001, 128, I31 / "k6_128", I31 / "L1_128"),
         (1170, 119, I31 / "k6w_119", I31 / "L1w_119"), (1170, 120, I31 / "k6w_120", I31 / "L1w_120")]


def main(out):
    vis = {wid: k44.world(wid) for wid in (1001, 1170)}
    rows = []
    for wid, s, dk, dl in PAIRS:
        vw = vis[wid][0] if isinstance(vis[wid], tuple) else vis[wid]
        a, b = k44.one(dk, wid, s, vw), k44.one(dl, wid, s, vw)
        rows.append({"world": wid, "seed": s, "k6_ca3_d5": a["ca3_d5"], "l1_ca3_d5": b["ca3_d5"],
                     "k6_recruited": a["recruited"], "l1_recruited": b["recruited"],
                     "ln_ratio_per_unit_w": math.log(b["ca3_d5"] / a["ca3_d5"]) / 1.5})
    bs = np.array([r["ln_ratio_per_unit_w"] for r in rows])
    b = float(bs.mean())
    se_b = float(bs.std(ddof=1) / math.sqrt(len(bs)))
    rise = 0.023                                                  # 47c K watch: CA3 d5 se/ref - 1 = +2.3% +- 0.8% (9 seeds)
    w = 6.0 + math.log(1 / (1 + rise)) / b
    res = {"pairs": rows, "b_per_unit_w": b, "b_se": se_b, "se_rise": rise, "w_exact": w, "w48": round(w * 4) / 4}
    Path(out).write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(_ARGV[1])
