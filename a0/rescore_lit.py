"""Rank 1 (owner 2026-11-06): re-score stored completion runs with the literature's criterion. No run.

Kopsick 2024 reconstruction accuracy = 100 x (corr_out - corr_in) / (1 - corr_in), Pearson correlation with the stored pattern,
pass above 0, on 10 ms bins per cell (F1518 onward). Stored runs keep only group means for the upper cue, so this is a DERIVED
proxy, not his measure: pattern = the core; input = half A active; output = A active plus a share q of B active, with non-core cells
silent (place off, B_silent 0). q = 1 - exp(-rise) (Poisson spikes per B cell, MINE). Reported with g1 on the same core, because
any positive rise passes his line: the informative number is g66 above g1. N = 8,000 CA3 cells.
    python -m a0.rescore_lit
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
N = 8000
S = (115, 116, 117, 118)
RUNS = {"RP": ("rp_cloud/full/rp", "w1001_d5_rp"), "NR": ("nr_cloud/full/nr", "w1001_d5_s3n0_pc1_rp"), "IL i": ("il_cloud/full/il", "w1001_d5_pc1_rp_il"), "IL ii": ("il_cloud/full/il", "w1001_d5_s3n0_pc1_rp_il"),
        "CX i": ("cx_cloud/full/cx", "w1001_d5_pc1_rp_il_cx"), "CX ii": ("cx_cloud/full/cx", "w1001_d5_s3n0_pc1_rp_il_cx"), "TC i s3": ("tc_merged/tc", "w1001_d5_pc1_rp_il_tcs3"), "TC i s34": ("tc_merged/tc", "w1001_d5_pc1_rp_il_tcs34"),
        "TC ii s3": ("tc_merged/tc", "w1001_d5_s3n0_pc1_rp_il_tcs3"), "TC ii s34": ("tc_merged/tc", "w1001_d5_s3n0_pc1_rp_il_tcs34")}


def pearson_subset(K, m):
    """Binary vectors on N cells, the second a subset (m cells) of the first (K cells)."""
    a, b = K / N, m / N
    return (b - a * b) / math.sqrt(a * (1 - a) * b * (1 - b))


def accuracy(nA, nB, rise):
    K = nA + nB
    q = 1.0 - math.exp(-max(rise, 0.0))
    ci, co = pearson_subset(K, nA), pearson_subset(K, nA + q * nB)
    return 100.0 * (co - ci) / (1.0 - ci), ci, co


def rows(d, tag, cf):
    out = []
    for s in S:
        f = ROOT / "results" / d / f"r6a_q10_q5_q6_a36_{cf}_{tag}_s{s}.json"
        if not f.exists():
            continue
        x = json.loads(f.read_text(encoding="utf-8")).get("xd") or {}
        for r in x.get("rows", []):
            c = r["conds"]["asis"]
            for cue in ("upper", "steady"):
                rise = c[f"B_{cue}"] - c["B_silent"]
                acc, ci, co = accuracy(r["nA"], r["nB"], rise)
                out.append({"seed": s, "memory": r["group"], "cue": cue, "rise": rise, "acc": acc})
    return out


def main():
    res = {}
    print(f"{'run':10s}{'cue':8s}{'n':>3s}{'g66 acc %':>16s}{'g1 acc %':>16s}{'g66 > g1':>10s}{'CP2 pass':>9s}")
    for name, (d, tag) in RUNS.items():
        a, b = rows(d, tag, "cfg66"), rows(d, tag, "cfg1")
        if not a:
            res[name] = "no files"
            print(name, "no files")
            continue
        for cue in ("upper", "steady"):
            x = {(r["seed"], r["memory"]): r for r in a if r["cue"] == cue}
            y = {(r["seed"], r["memory"]): r for r in b if r["cue"] == cue}
            ga = [v["acc"] for v in x.values()]
            gb = [v["acc"] for v in y.values()]
            more = sum(x[k]["acc"] > y[k]["acc"] for k in x if k in y)
            cp2 = sum(v["rise"] >= 1.0 for v in x.values())
            res[f"{name}|{cue}"] = {"g66_acc": [round(min(ga), 1), round(float(np.mean(ga)), 1), round(max(ga), 1)], "g1_acc": [round(min(gb), 1), round(float(np.mean(gb)), 1), round(max(gb), 1)] if gb else None, "g66_above_g1": more, "n": len(x), "rise_ge_1": cp2}
            r = res[f"{name}|{cue}"]
            print(f"{name:10s}{cue:8s}{len(x):3d}{r['g66_acc'][0]:6.1f}{r['g66_acc'][1]:6.1f}{r['g66_acc'][2]:6.1f} {(r['g1_acc'] or [0, 0, 0])[0]:5.1f}{(r['g1_acc'] or [0, 0, 0])[1]:5.1f}{(r['g1_acc'] or [0, 0, 0])[2]:5.1f}{more:8d}/{len(x)}{cp2:7d}")
    (ROOT / "results" / "rescore_lit.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
