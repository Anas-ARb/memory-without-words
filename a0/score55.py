"""Item 55 S1 scorer (declared in audits/2026-11-13_item55_declared.md, written before any S1 result).
    python -m a0.score55 <out json> <pilot dir> [--no-se]
w1170 s117: IL + ddc, L1 + ddc, se + ddc (pilot dir: ilw_117, ref_L1w_117, se_L1w_117) against the old L1 (45c) and se (47c).
PASS needs all four on L1 + ddc: R1 recruited >= 0.40; R2 CA3 day-5 / old L1 within 1/1.5 to 1.5; R3 danger G2 (vs IL + ddc)
<= 1.4; G guard G2 <= 1.25 on bite and danger (vs IL + ddc). se + ddc (R1 to R3), the Item 53 lines P1 to P4 and G2 against
the old IL are reported beside.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

OUT, PD = sys.argv[1], Path(sys.argv[2])
NO_SE = "--no-se" in sys.argv
ROOT = Path(__file__).resolve().parents[1]
sys.argv = ["score47c", "/dev/null", str(ROOT / "results" / "c2se_47c_cloud" / "results" / "c2se_47c")]  # score47c reads argv at import
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import score47c as S7, k44, gates as G  # noqa: E402

WID, S = 1170, 117


def main():
    vis, mem = S7.vis_mem(WID)
    dse_old, dref_old, il_old, iltag_old = S7.RUNS[(WID, S)]
    il_c, iltag_c = PD / "ilw_117", "cfg66_w1170_d5_pc1_rp_il_ddc"
    arms = {"L1_old": dref_old, "se_old": dse_old, "L1_ddc": PD / "ref_L1w_117"}
    if not NO_SE:
        arms["se_ddc"] = PD / "se_L1w_117"
    m = {k: k44.one(d, WID, S, vis) for k, d in arms.items()}
    g2 = {}
    for k, d in arms.items():
        _, g_old = S7.g12(d, S, mem, il_old, iltag_old)
        g2[k] = {"vs_IL_old": g_old}
        if k.endswith("_ddc"):
            _, g_c = S7.g12(d, S, mem, il_c, iltag_c)
            g2[k]["vs_IL_ddc"] = g_c
    new = [k for k in arms if k.endswith("_ddc")]
    rel = {k: m[k]["ca3_d5"] / m["L1_old"]["ca3_d5"] for k in new}

    def r123(k):
        return {"R1": m[k]["recruited"] >= 0.40, "R2": 1 / 1.5 <= rel[k] <= 1.5, "R3": g2[k]["vs_IL_ddc"]["danger"] <= 1.4}
    lines = r123("L1_ddc")
    lines["G"] = all(v <= G.G2_MAX for v in g2["L1_ddc"]["vs_IL_ddc"].values())
    beside = {"se_ddc_R": r123("se_ddc") if "se_ddc" in m else None}
    if "se_ddc" in m:
        beside["item53_P1"] = lines["G"]
        beside["item53_P2"] = g2["se_ddc"]["vs_IL_ddc"]["danger"] <= G.G2_MAX
        beside["item53_P3"] = m["se_ddc"]["recruited"] >= m["L1_ddc"]["recruited"] + 0.05 and m["se_ddc"]["strict"] >= 0.90
        beside["item53_P4"] = all(0.5 <= v <= 2.0 for v in rel.values())
    res = {"measures": m, "G2": g2, "ca3_d5_over_L1_old": rel, "lines_L1_ddc": lines, "pass": bool(all(lines.values())),
           "beside": beside, "pred3_recruited_ge_0.554": m["L1_ddc"]["recruited"] >= m["L1_old"]["recruited"] + 0.05}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
