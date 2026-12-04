"""Item 48 Stage 1 scorer (declared in audits/2026-11-13_item48_declared.md, written before any Item 48 result).
    python -m a0.score48 <out json> <Stage 1 wave dir>
se + --w-ca3i-ca3 6.25 on 7 seeds, each paired with its L1 reference and IL reference (as a0.score47c / a0.score47d).
Stage 2 gate: G2 in range (bite and danger <= 1.25) on >= 6 of the 7 seeds AND recruited above the reference by > 2 SE (paired).
Reported beside: CA3 d5 arm/ref - 1, CA3i ratio, strict, G1, false_strict, and se / sd50 on the same seeds.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

OUT, WAVE = sys.argv[1], Path(sys.argv[2])
ROOT = Path(__file__).resolve().parents[1]
W47C = ROOT / "results" / "c2se_47c_cloud" / "results" / "c2se_47c"
W47D = ROOT / "results" / "c2sd_47d_cloud" / "results" / "c2sd_47d"
P47D = ROOT / "results" / "c2sd_47d_pc" / "sd_L1w_120"
sys.argv = ["score47c", "/dev/null", str(W47C)]           # a0.score47c reads its arguments at import; only its helpers are used
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import numpy as np  # noqa: E402
from a0 import score47c as S7, k44, gates as G  # noqa: E402

SEEDS = [(1001, 119), (1001, 127), (1001, 128), (1170, 116), (1170, 117), (1170, 119), (1170, 120)]


def ii_dir(wid, s):
    return WAVE / (f"ii_L1_{s}" if wid == 1001 else f"ii_L1w_{s}")


def sd_dir(wid, s):
    if (wid, s) == (1170, 120):
        return P47D
    return W47D / (f"sd_L1_{s}" if wid == 1001 else f"sd_L1w_{s}")


def main():
    wm = {wid: S7.vis_mem(wid) for wid in (1001, 1170)}
    per, err = {}, {}
    for wid, s in SEEDS:
        key = f"w{wid}_s{s}"
        try:
            dse, dref, ild, iltag = S7.RUNS[(wid, s)]
            vis, mem = wm[wid]
            di = ii_dir(wid, s)
            a, b = k44.one(dref, wid, s, vis), k44.one(di, wid, s, vis)
            _, g2se = S7.g12(dse, s, mem, ild, iltag)
            _, g2sd = S7.g12(sd_dir(wid, s), s, mem, ild, iltag)
            g1b, g2b = S7.g12(di, s, mem, ild, iltag)
            per[key] = {"world": wid, "seed": s, "ref": a, "ii": b,
                        "diff": {q: b[q] - a[q] for q in S7.Q if a[q] is not None and b[q] is not None},
                        "G1_ii": g1b, "G2_ii": g2b, "G2_se": g2se, "G2_sd50": g2sd,
                        "seed_in_range": all(v <= G.G2_MAX for v in g2b.values()),
                        "ca3_d5_rel": b["ca3_d5"] / a["ca3_d5"] - 1,
                        "ca3i_ratio": S7.ca3i_d5(di, s) / S7.ca3i_d5(dref, s)}
        except Exception as ex:  # reported, never hidden
            err[key] = repr(ex)
    allp = list(per.values())
    d = S7.ms([p["diff"].get("recruited") for p in allp])
    n_seed_in = sum(p["seed_in_range"] for p in allp)
    g2 = [v for p in allp for v in p["G2_ii"].values()]
    g2se = [v for p in allp for v in p["G2_se"].values()]
    g2sd = [v for p in allp for v in p["G2_sd50"].values()]
    rec_up = bool(d and len(allp) == 7 and d[0] > 2 * d[1])
    g2_gate = bool(len(allp) == 7 and n_seed_in >= 6)
    res = {"per_seed": per, "errors": err,
           "recruited": {"ref": S7.ms([p["ref"]["recruited"] for p in allp]), "ii": S7.ms([p["ii"]["recruited"] for p in allp]), "diff": d,
                         "up_seeds": sum(p["diff"].get("recruited", 0) > 0 for p in allp)},
           "strict_ii": S7.ms([p["ii"]["strict"] for p in allp]), "false_strict_ii": S7.ms([p["ii"]["false_strict"] for p in allp]),
           "G2_mean": {"ii": float(np.mean(g2)) if g2 else None, "se": float(np.mean(g2se)) if g2se else None, "sd50": float(np.mean(g2sd)) if g2sd else None},
           "G2_memory_in": {"ii": f"{sum(v <= G.G2_MAX for v in g2)} of {len(g2)}", "se": f"{sum(v <= G.G2_MAX for v in g2se)} of {len(g2se)}",
                            "sd50": f"{sum(v <= G.G2_MAX for v in g2sd)} of {len(g2sd)}"},
           "G2_ii_above_line": {f"{k}:{q}": v for k, p in per.items() for q, v in p["G2_ii"].items() if v > G.G2_MAX},
           "seeds_in_range": f"{n_seed_in} of {len(allp)}",
           "ca3_d5_rel": S7.ms([p["ca3_d5_rel"] for p in allp]), "ca3i_ratio": {k: round(p["ca3i_ratio"], 4) for k, p in per.items()},
           "lines": {"recruited_up_2SE": rec_up, "G2_6_of_7_seeds": g2_gate}, "stage2_go": bool(rec_up and g2_gate)}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "per_seed"}, indent=1, default=float))


if __name__ == "__main__":
    main()
