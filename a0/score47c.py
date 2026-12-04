"""Item 47c scorer (declared in audits/2026-11-13_item47c_declared.md, written before any 47c result).
    python -m a0.score47c <out json> <47c wave dir> [<47b wave dir>]
The se gate (--dg-gate hard:p5:g6:se) on 9 seeds, each paired with its L1 reference (bit-identical across 45c, 47a, 47b):
  world 1001 s119, 125, 126: se from 47b, reference from 47a;
  world 1001 s127, 128 and world 1170 s116, 117, 119, 120: se from 47c, reference from 45c.
Lines C1 to C3 and the K watch line; reported beside: per-world means, false_strict, G1, and 47b's 3-seed values.
"""
from __future__ import annotations

import glob
import json
import math
import pickle
import sys
from pathlib import Path

OUT, WAVE = sys.argv[1], Path(sys.argv[2])
ROOT = Path(__file__).resolve().parents[1]
W47B = Path(sys.argv[3]) if len(sys.argv) > 3 else ROOT / "results" / "c2se_47b_cloud" / "results" / "c2se_47b"
sys.argv = ["k44", "/dev/null", str(WAVE)]               # a0.k44 reads two arguments at import (as in a0.score47b)
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import numpy as np  # noqa: E402
from a0 import k44, tc_eval as TE, gates as G  # noqa: E402
from cpm import world as W  # noqa: E402

R47A = ROOT / "results" / "dgtlog_47a_cloud" / "results" / "dgtlog_47a"
R45C = ROOT / "results" / "ca3sel_45c_cloud" / "results" / "ca3sel_45c"
I31 = ROOT / "results" / "i31_cloud" / "results" / "i31"
W2 = ROOT / "results" / "w2_cloud" / "results" / "w2"
IL1001 = "cfg66_w1001_d5_pc1_rp_il"
IL1170 = "cfg66_w1170_d5_pc1_rp_il"
# (world, seed): (se dir, ref dir, IL dir, IL tag)
RUNS = {
    (1001, 119): (W47B / "se_L1_119", R47A / "ref_L1_119", ROOT / "results" / "i27_cloud" / "results" / "i27" / "il", IL1001),
    (1001, 125): (W47B / "se_L1_125", R47A / "ref_L1_125", ROOT / "results" / "i30b_cloud" / "results" / "i30b" / "il_125", IL1001),
    (1001, 126): (W47B / "se_L1_126", R47A / "ref_L1_126", ROOT / "results" / "i30b_cloud" / "results" / "i30b" / "il_126", IL1001),
    (1001, 127): (WAVE / "se_L1_127", R45C / "ref_L1_127", I31 / "il_127", IL1001),
    (1001, 128): (WAVE / "se_L1_128", R45C / "ref_L1_128", I31 / "il_128", IL1001),
    (1170, 116): (WAVE / "se_L1w_116", R45C / "ref_L1w_116", W2, IL1170),
    (1170, 117): (WAVE / "se_L1w_117", R45C / "ref_L1w_117", W2, IL1170),
    (1170, 119): (WAVE / "se_L1w_119", R45C / "ref_L1w_119", I31 / "ilw_119", IL1170),
    (1170, 120): (WAVE / "se_L1w_120", R45C / "ref_L1w_120", I31 / "ilw_120", IL1170),
}
KM = ("ca3_d5", "dg_d5", "ca3_bin_d5")
Q = ("recruited", "strict", "false_strict") + KM
K_WATCH = 0.05                                         # reviewer 13 Nov: CA3 day-5 rate se/ref up to +5% (mean over 9 seeds)
CA3I_BAND = (0.5, 2.0)                                 # reviewer 13 Nov: CA3i day-5 rate ratio se/ref in [0.5, 2] on every seed
G2_NEED = 15                                           # reviewer 13 Nov: G2 <= 1.25 on >= 15 of 18


def ca3i_d5(d, s):
    r = json.load(open(glob.glob(str(d / f"*_s{s}_run.json"))[0]))
    return {x["day"]: x for x in r["rates"]}[5]["ca3i"]


def g1_control(d, s):
    """g1 control (se args, --cf g1 --ref-arm g66d50) on world 1001, scored as in a0.score47b."""
    from a0 import mg12_eval as M
    vis, _ = vis_mem(1001)
    tag = "w1001_d5_pc1_rp_il_tcs3"
    st = Path(glob.glob(str(d / f"*_s{s}_run.json"))[0]).name[: -len("_run.json")]
    M.TAG, M.D = tag, d
    suf = st.split(f"cfg1_{tag}")[1].split(f"_s{s}")[0]
    gg = M.group(M.scores("cfg1", s, vis, suf), 0.75)
    return {"recruited": gg["recruited"], "false_strict": gg["false_strict"], "quiet": bool(gg["recruited"] <= 0.10 and gg["false_strict"] <= 20)}


def ms(x):
    x = [v for v in x if v is not None and np.isfinite(v)]
    if not x:
        return None
    return [round(float(np.mean(x)), 5), round(float(np.std(x, ddof=1) / math.sqrt(len(x))), 5) if len(x) > 1 else float("nan"), len(x)]


def vis_mem(wid):
    # safe: the project's own PC-built world files (results/worlds, sha256 in its manifest)
    w = pickle.loads((ROOT / "results" / "worlds" / f"w{wid}.pkl").read_bytes())
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    return vis, {n: sorted({m.place for m in vis if n in m.events}) for n in TE.TEST}


def g12(d, s, mem, ild, iltag):
    st = Path(glob.glob(str(d / f"*_s{s}_run.json"))[0]).name[: -len("_run.json")]
    tag = st[len("r6a_q10_q5_q6_a36_"):-len(f"_s{s}")]
    ref = TE.offplace(*TE.load(ild, iltag, s), mem)
    m = TE.offplace(*TE.load(d, tag, s), mem)
    return ({q: round(m[q]["ca1r_offplace_hz"] / ref[q]["ca1r_offplace_hz"], 3) for q in TE.TEST},
            {q: round(m[q]["core_offplace_hz"] / ref[q]["core_offplace_hz"], 3) for q in TE.TEST})


def main():
    wm = {wid: vis_mem(wid) for wid in (1001, 1170)}
    per, err = {}, {}
    for (wid, s), (dse, dref, ild, iltag) in RUNS.items():
        key = f"w{wid}_s{s}"
        try:
            vis, mem = wm[wid]
            a, b = k44.one(dref, wid, s, vis), k44.one(dse, wid, s, vis)
            g1a, g2a = g12(dref, s, mem, ild, iltag)
            g1b, g2b = g12(dse, s, mem, ild, iltag)
            per[key] = {"world": wid, "seed": s, "ref": a, "se": b,
                        "diff": {q: b[q] - a[q] for q in Q if a[q] is not None and b[q] is not None},
                        "G1_ref": g1a, "G2_ref": g2a, "G1_se": g1b, "G2_se": g2b}
        except Exception as e:  # reported, never hidden
            err[key] = repr(e)

    def summ(rows):
        return {q: {"ref": ms([p["ref"][q] for p in rows]), "se": ms([p["se"][q] for p in rows]),
                    "diff": ms([p["diff"].get(q) for p in rows])} for q in Q}
    allp = list(per.values())
    S = summ(allp)
    by_world = {str(wid): summ([p for p in allp if p["world"] == wid]) for wid in (1001, 1170)}
    g2se = [v for p in allp for v in p["G2_se"].values()]
    g2ref = [v for p in allp for v in p["G2_ref"].values()]
    g1se = [v for p in allp for v in p["G1_se"].values()]
    n_up = sum(p["diff"].get("recruited", 0) > 0 for p in allp)
    n_in = sum(v <= G.G2_MAX for v in g2se)
    d = S["recruited"]["diff"]
    C1 = bool(d and len(allp) == 9 and d[0] > 2 * d[1] and n_up >= 7)
    C2 = bool(S["strict"]["se"] and len(allp) == 9 and S["strict"]["se"][0] >= 0.90)
    C3 = bool(len(g2se) == 18 and n_in >= G2_NEED)
    above = {f"{k}:{q}": v for k, p in per.items() for q, v in p["G2_se"].items() if v > G.G2_MAX}
    rel = [p["se"]["ca3_d5"] / p["ref"]["ca3_d5"] - 1 for p in allp]
    ci = {}
    for (wid, s), (dse, dref, _, _) in RUNS.items():
        try:
            ci[f"w{wid}_s{s}"] = round(ca3i_d5(dse, s) / ca3i_d5(dref, s), 4)
        except Exception as e:  # reported, never hidden
            err[f"ca3i_w{wid}_s{s}"] = repr(e)
    KW = bool(len(rel) == 9 and abs(float(np.mean(rel))) <= K_WATCH and len(ci) == 9 and all(CA3I_BAND[0] <= v <= CA3I_BAND[1] for v in ci.values()))
    gq = None
    try:
        gq = g1_control(WAVE / "g1se_127", 127)
    except Exception as e:  # reported, never hidden
        err["g1"] = repr(e)
    C4 = bool(gq and gq["quiet"])
    res = {"per_seed": per, "errors": err, "summary_9": S, "by_world": by_world,
           "recruited_up_seeds": f"{n_up} of {len(allp)}",
           "G2_se_in": f"{n_in} of {len(g2se)}", "G2_se_max": max(g2se) if g2se else None,
           "G2_ref_in": f"{sum(v <= G.G2_MAX for v in g2ref)} of {len(g2ref)}",
           "G1_se_in": f"{sum(v <= G.G1_MAX for v in g1se)} of {len(g1se)}",
           "G2_se_above_line": above, "ca3_d5_rel_mean": ms(rel), "ca3i_d5_ratio": ci, "g1_control": gq,
           "w1170_recruited_se": by_world["1170"]["recruited"]["se"],
           "lines": {"C1": C1, "C2": C2, "C3": C3, "C4_g1_quiet": C4, "K_watch": KW},
           "pass_C1_C2_C3_C4": bool(C1 and C2 and C3 and C4)}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "per_seed"}, indent=1, default=float))


if __name__ == "__main__":
    main()
