"""Item 58 S1 scorer (declared in audits/2026-11-18_item58_declared.md, written before the S1 result).
    python -m a0.score58s1 <out json> <se + hb job dir>
w1170 s117: se + hb against the old IL (the IL se and L1 were scored against), beside the old L1 (45c) and old se (47c).
Stop lines (reviewer): recruited >= 0.40, strict >= 0.88, danger G2 <= 1.4. PASS = all three.
Predictions scored here: P3 danger G2 > old se's (same IL); P4 median raised set-3 weight (w >= 5 x w_start) > old se's.
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

import numpy as np

OUT, D = sys.argv[1], Path(sys.argv[2])
ROOT = Path(__file__).resolve().parents[1]
sys.argv = ["score47c", "/dev/null", str(ROOT / "results" / "c2se_47c_cloud" / "results" / "c2se_47c")]  # score47c reads argv at import
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import score47c as S7, k44  # noqa: E402

WID, S, WS = 1170, 117, 2.9825


def raised(d):
    z = np.load(glob.glob(str(d / "*_keep.npz"))[0])
    u = z["w_s3"] / WS
    big = u >= 5
    return {"n": int(big.sum()), "median_u": float(np.median(u[big])) if big.any() else None, "at_cap": int((u >= 11.99).sum())}


def main():
    vis, mem = S7.vis_mem(WID)
    dse, dref, il, iltag = S7.RUNS[(WID, S)]
    arms = {"L1_old": dref, "se_old": dse, "se_hb": D}
    m = {k: k44.one(d, WID, S, vis) for k, d in arms.items()}
    g2 = {k: S7.g12(d, S, mem, il, iltag)[1] for k, d in arms.items()}
    ra = {k: raised(d) for k, d in arms.items()}
    lines = {"recruited_ge_0.40": m["se_hb"]["recruited"] >= 0.40, "strict_ge_0.88": m["se_hb"]["strict"] >= 0.88,
             "danger_le_1.4": g2["se_hb"]["danger"] <= 1.4}
    res = {"measures": m, "G2_vs_IL_old": g2, "raised": ra, "lines": lines, "pass": bool(all(lines.values())),
           "P3_danger_above_se": g2["se_hb"]["danger"] > g2["se_old"]["danger"],
           "P4_median_raised_above_se": (ra["se_hb"]["median_u"] or 0) > (ra["se_old"]["median_u"] or 0)}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
