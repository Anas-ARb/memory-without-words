"""Item 53 S1 scorer (declared in audits/2026-11-13_item53_declared.md, written before any S1 result).
    python -m a0.score53 <out json> <pilot dir>
w1170 s117: IL + dend, L1 + dend, se + dend (pilot dir: ilw_117, ref_L1w_117, se_L1w_117) against the old L1 (45c) and se (47c).
P1: L1 + dend G2 <= 1.25 on bite and danger (vs IL + dend). P2: se + dend danger G2 <= 1.25 (vs IL + dend).
P3: se + dend recruited >= L1 + dend recruited + 0.05 and se + dend strict >= 0.90. P4: CA3 day-5 rate of L1 + dend and se + dend within
0.5 to 2 x the old L1. G2 against the old IL is reported beside.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

OUT, PD = sys.argv[1], Path(sys.argv[2])
ROOT = Path(__file__).resolve().parents[1]
sys.argv = ["score47c", "/dev/null", str(ROOT / "results" / "c2se_47c_cloud" / "results" / "c2se_47c")]  # score47c reads argv at import
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import score47c as S7, k44, gates as G  # noqa: E402

WID, S = 1170, 117


def main():
    vis, mem = S7.vis_mem(WID)
    dse_old, dref_old, il_old, iltag_old = S7.RUNS[(WID, S)]
    il_dd, iltag_dd = PD / "ilw_117", "cfg66_w1170_d5_pc1_rp_il_dd"
    arms = {"L1_old": dref_old, "se_old": dse_old, "L1_dd": PD / "ref_L1w_117", "se_dd": PD / "se_L1w_117"}
    m = {k: k44.one(d, WID, S, vis) for k, d in arms.items()}
    g2 = {}
    for k, d in arms.items():
        _, g_old = S7.g12(d, S, mem, il_old, iltag_old)
        g2[k] = {"vs_IL_old": g_old}
        if k.endswith("_dd"):
            _, g_dd = S7.g12(d, S, mem, il_dd, iltag_dd)
            g2[k]["vs_IL_dd"] = g_dd
    ca3_rel = {k: m[k]["ca3_d5"] / m["L1_old"]["ca3_d5"] for k in ("L1_dd", "se_dd")}
    P1 = all(v <= G.G2_MAX for v in g2["L1_dd"]["vs_IL_dd"].values())
    P2 = g2["se_dd"]["vs_IL_dd"]["danger"] <= G.G2_MAX
    P3 = m["se_dd"]["recruited"] >= m["L1_dd"]["recruited"] + 0.05 and m["se_dd"]["strict"] >= 0.90
    P4 = all(0.5 <= v <= 2.0 for v in ca3_rel.values())
    res = {"measures": m, "G2": g2, "ca3_d5_over_L1_old": ca3_rel, "lines": {"P1": P1, "P2": P2, "P3": P3, "P4": P4},
           "all_pass": bool(P1 and P2 and P3 and P4)}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
