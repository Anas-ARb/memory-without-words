"""MMCX evaluation (owner 2026-11-07, near-line rule): combined arm (memory-level gate + danger gain 3.4, arm g66d34), cap 12, exact stream, noise seeds 1 and 2 on seeds 115 to 122.
Uses the mg12_eval scoring per noise seed and on the mean of the two. No g1 jobs in this wave: g1 quiet is taken from MMC (live noise, --ref-arm g66d34).
Also used for MMXN (g66 arm, seeds 115 to 118 only): python -m a0.mmcx_eval mmxn12_cloud/full/mmxn cfg66 base
    python -m a0.mmcx_eval [folder] [cf] [base|all]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ARGV = sys.argv[1:]
sys.argv = sys.argv[:1]
from a0 import mg12_eval as M, tc_eval as TE, gates as G  # noqa: E402

D = M.ROOT / "results" / (ARGV[0] if ARGV else "mmcx12_cloud/full/mmcx")
CF = ARGV[1] if len(ARGV) > 1 else "cfg66d34"
GROUPS = (M.BASE,) if (len(ARGV) > 2 and ARGV[2] == "base") else (M.BASE, M.EXTRA)
M.D, M.SUF, M.CF66 = D, "_mm", CF


def main():
    vis = M.world_vis()
    mem = TE.mem_places_1001()
    ref = {s: TE.offplace(*TE.load(M.IL, "cfg66_w1001_d5_pc1_rp_il", s), mem) for s in M.BASE}
    res = {"folder": str(D), "cf": CF, "by_noise": {}}
    rows_all = {}
    for ns in ("ns1", "ns2"):
        M.TAG = f"w1001_d5_pc1_rp_il_tcs3_{ns}"
        rows = {gi: [r for s in grp for r in M.scores(CF, s, vis)] for gi, grp in enumerate(GROUPS)}
        rows_all[ns] = rows
        g1r, g2r, g2m, days = [], [], {}, {}
        for s in M.BASE:
            j, r = TE.load(D, f"{CF}_{M.TAG}_c30_cap12_mm", s)
            days[s] = [{k: x[k] for k in ("ca3", "ca3i", "ca1r")} for x in j["rates"]]
            m = TE.offplace(j, r, mem)
            for k in TE.TEST:
                g1r.append(m[k]["ca1r_offplace_hz"] / ref[s][k]["ca1r_offplace_hz"])
                g2r.append(m[k]["core_offplace_hz"] / ref[s][k]["core_offplace_hz"])
                g2m.setdefault(k, []).append(round(g2r[-1], 2))
        c1, c2 = G.count_range(g1r, G.G1_MAX, key="g1_ratio", above=False), G.count_range(g2r, G.G2_MAX, key="g2_ratio", above=False)
        g3 = G.g3(days)
        out = {"gates": {"g1": c1["text"], "g2": c2["text"], "g1_n": c1["n"], "g2_n": c2["n"], "g1_ratio": round(float(np.mean(g1r)), 2), "g2_ratio": round(float(np.mean(g2r)), 2), "g3_provisional": g3["pass_provisional"], "g2_by_memory": g2m}, "drives": {}}
        for dr in M.ALL:
            out["drives"][str(dr)] = {f"group{gi}": M.group(rows[gi], dr) for gi in rows}
        res["by_noise"][ns] = out
    res["mean_of_noise"] = {}
    for dr in M.ALL:
        e = {}
        for gi in range(len(GROUPS)):
            a, b = res["by_noise"]["ns1"]["drives"][str(dr)][f"group{gi}"], res["by_noise"]["ns2"]["drives"][str(dr)][f"group{gi}"]
            e[f"group{gi}"] = {q: round((a[q] + b[q]) / 2, 3) for q in ("recruited", "precision_strict", "precision_adjusted", "false_strict", "false_adjusted")}
            e[f"group{gi}"]["pass_strict_lines"] = e[f"group{gi}"]["recruited"] >= 0.5 and e[f"group{gi}"]["precision_strict"] >= 0.9
            e[f"group{gi}"]["pass_adjusted_lines"] = e[f"group{gi}"]["recruited"] >= 0.5 and e[f"group{gi}"]["precision_adjusted"] >= 0.9
        res["mean_of_noise"][str(dr)] = e
    (D / f"evaluate_mmcx_{CF}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for dr in ("1.0", "0.75"):
        for ns in ("ns1", "ns2"):
            for gi in range(len(GROUPS)):
                g = res["by_noise"][ns]["drives"][dr][f"group{gi}"]
                print(dr, ns, ("115-118", "119-122")[gi], "rec", g["recruited"], g["rec_ge"], g["recruited_range"], "strict", g["precision_strict"], g["strict_ge"], "adj", g["precision_adjusted"], "false", g["false_strict"], g["false_adjusted"])
        print(dr, "mean", res["mean_of_noise"][dr])
    for ns in ("ns1", "ns2"):
        print(ns, res["by_noise"][ns]["gates"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
