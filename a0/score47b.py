"""Item 47b scorer (declared in audits/2026-11-12_item47b_declared.md, written before any wave result).
    python -m a0.score47b <out json> <47b wave dir>
Paired se minus reference (47a reference jobs, bit-identical to 45c), world 1001 seeds 119, 125, 126. Lines B1 to B4 and K; reported beside:
G1, false_strict, gate counts, the s119 reference-rerun identity, and hit windows per missed / recalled B cell (condition 5).
"""
from __future__ import annotations

import glob
import json
import math
import pickle
import sys
from pathlib import Path

OUT, WAVE = sys.argv[1], Path(sys.argv[2])
sys.argv = ["k44", "/dev/null", str(WAVE)]               # a0.k44 reads two arguments at import (as a0.trip45d does); it then clears them
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import numpy as np  # noqa: E402
from a0 import k44, mg12_eval as M, tc_eval as TE, gates as G  # noqa: E402
from cpm import world as W  # noqa: E402

SEEDS = (119, 125, 126)
REF = ROOT / "results" / "dgtlog_47a_cloud" / "results" / "dgtlog_47a"
IL = {119: (ROOT / "results" / "i27_cloud" / "results" / "i27" / "il"), 125: (ROOT / "results" / "i30b_cloud" / "results" / "i30b" / "il_125"),
      126: (ROOT / "results" / "i30b_cloud" / "results" / "i30b" / "il_126")}
ILTAG = "cfg66_w1001_d5_pc1_rp_il"
TAG = "w1001_d5_pc1_rp_il_tcs3"
KM = ("ca3_d5", "dg_d5", "ca3_bin_d5")


def ms(x):
    x = [v for v in x if v is not None and np.isfinite(v)]
    if not x:
        return None
    return [round(float(np.mean(x)), 5), round(float(np.std(x, ddof=1) / math.sqrt(len(x))), 5) if len(x) > 1 else float("nan"), len(x)]


def vis_mem():
    # safe: the project's own PC-built world file (results/worlds, sha256 in its manifest)
    w = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    return vis, {n: sorted({m.place for m in vis if n in m.events}) for n in TE.TEST}


def stem(d, s):
    return Path(glob.glob(str(d / f"*_s{s}_run.json"))[0]).name[: -len("_run.json")]


def g12(d, s, mem, cf="cfg66d50"):
    st = stem(d, s)
    tag = st[len("r6a_q10_q5_q6_a36_"):-len(f"_s{s}")]
    ref = TE.offplace(*TE.load(IL[s], ILTAG, s), mem)
    m = TE.offplace(*TE.load(d, tag, s), mem)
    return ({q: round(m[q]["ca1r_offplace_hz"] / ref[q]["ca1r_offplace_hz"], 3) for q in TE.TEST},
            {q: round(m[q]["core_offplace_hz"] / ref[q]["core_offplace_hz"], 3) for q in TE.TEST})


def hits(d, logf, s):
    """Hit windows per B cell (distinct windows in which the cell plateaued for the tested memory's group at its place, among logged checks)."""
    kn = glob.glob(str(d / "*_keep.npz"))[0]
    z = np.load(kn)
    k = json.load(open(kn[:-4] + ".json"))
    L = np.load(logf)
    a3 = int(L["ca3_start"])
    post, wi, g, P = L["post"].astype(np.int64) - a3, L["wi"].astype(np.int64), L["g"].astype(np.int64), L["P"].astype(np.int64)
    mi, re = [], []
    for i, x in enumerate(k["meta"]):
        if x["f"] != 0.5 or x["drive"] != 0.75:
            continue
        y, base, B = z[f"c{i}_y"].astype(np.int64), z[f"c{i}_base"].astype(np.int64), z[f"c{i}_B"].astype(np.int64)
        m = (g == int(x["g"])) & (P == int(x["P"]))
        pairs = np.unique(np.stack([post[m], wi[m]]), axis=1)
        cnt = np.bincount(pairs[0][(pairs[0] >= 0) & (pairs[0] < 8000)], minlength=8000)
        r = y[B] > base[B]
        mi.append(cnt[B[~r]]); re.append(cnt[B[r]])
    mi, re = np.concatenate(mi), np.concatenate(re)
    return {"missed": float(mi.mean()) if len(mi) else None, "recalled": float(re.mean()) if len(re) else None}


def main():
    vis, mem = vis_mem()
    per, err = {}, {}
    for s in SEEDS:
        try:
            dr, do = REF / f"ref_L1_{s}", WAVE / f"se_L1_{s}"
            a, b = k44.one(dr, 1001, s, vis), k44.one(do, 1001, s, vis)
            g1a, g2a = g12(dr, s, mem)
            g1b, g2b = g12(do, s, mem)
            ra, rb = (json.load(open(glob.glob(str(x / "*_run.json"))[0]))["dgt"] for x in (dr, do))
            per[str(s)] = {"ref": a, "se": b, "diff": {q: b[q] - a[q] for q in ("recruited", "strict", "false_strict") + KM if a[q] is not None and b[q] is not None},
                           "G1_ref": g1a, "G2_ref": g2a, "G1_se": g1b, "G2_se": g2b,
                           "gate_ref": {q: ra[q] for q in ("checked", "passed")}, "gate_se": {q: rb[q] for q in ("checked", "passed")},
                           "hits_ref": hits(dr, REF / f"log_{s}" / f"dgtlog_s{s}.npz", s), "hits_se": hits(do, WAVE / f"log_{s}" / f"dgtlog_s{s}.npz", s)}
        except Exception as e:  # reported, never hidden
            err[str(s)] = repr(e)
    summ = {q: {"ref": ms([p["ref"][q] for p in per.values()]), "se": ms([p["se"][q] for p in per.values()]), "diff": ms([p["diff"].get(q) for p in per.values()])}
            for q in ("recruited", "strict", "false_strict") + KM}
    g2se = [v for p in per.values() for v in p["G2_se"].values()]
    g2ref = [v for p in per.values() for v in p["G2_ref"].values()]
    g1se = [v for p in per.values() for v in p["G1_se"].values()]
    hit = {grp: {arm: ms([p[f"hits_{arm}"][grp] for p in per.values()]) for arm in ("ref", "se")} for grp in ("missed", "recalled")}
    hit_diff = {grp: ms([p["hits_se"][grp] - p["hits_ref"][grp] for p in per.values()]) for grp in ("missed", "recalled")}
    # g1 control (se, --cf g1) on 119
    gq = None
    try:
        gd = WAVE / "g1se_119"
        st = stem(gd, 119)
        M.TAG, M.D = TAG, gd
        suf = st.split(f"cfg1_{TAG}")[1].split("_s119")[0]
        gg = M.group(M.scores("cfg1", 119, vis, suf), 0.75)
        gq = {"recruited": gg["recruited"], "false_strict": gg["false_strict"], "quiet": bool(gg["recruited"] <= 0.10 and gg["false_strict"] <= 20)}
    except Exception as e:  # reported, never hidden
        err["g1"] = repr(e)
    # full-scale flag-off identity: the reference rerun s119 against 47a's reference s119 (keep files)
    ident = None
    try:
        n0 = glob.glob(str(REF / "ref_L1_119" / "*_keep.npz"))[0]
        n1 = glob.glob(str(WAVE / "ref_L1_119" / "*_keep.npz"))[0]
        z0, z1 = np.load(n0), np.load(n1)
        ident = set(z0.files) == set(z1.files) and all(np.array_equal(z0[q], z1[q]) for q in z0.files)
    except Exception as e:  # reported, never hidden
        err["identity"] = repr(e)
    n_in = sum(v <= G.G2_MAX for v in g2se)
    B1 = bool(summ["recruited"]["diff"] and summ["recruited"]["diff"][0] > 2 * summ["recruited"]["diff"][1])
    B2 = bool(summ["strict"]["se"] and summ["strict"]["se"][0] >= 0.90)
    B3 = bool(len(g2se) == 6 and n_in >= 5)
    B4 = bool(gq and gq["quiet"])
    Kok = {q: bool(summ[q]["diff"] and abs(summ[q]["diff"][0]) <= 2 * summ[q]["diff"][1]) for q in KM}
    res = {"per_seed": per, "errors": err, "summary": summ, "G2_se_in": f"{n_in} of {len(g2se)}", "G2_se_max": max(g2se) if g2se else None,
           "G2_ref_in": f"{sum(v <= G.G2_MAX for v in g2ref)} of {len(g2ref)}", "G1_se_in": f"{sum(v <= G.G1_MAX for v in g1se)} of {len(g1se)}",
           "g1_control": gq, "ref_rerun_identical": ident, "hits_per_B_cell": hit, "hits_diff_se_minus_ref": hit_diff,
           "lines": {"B1": B1, "B2": B2, "B3": B3, "B4": B4, "K": all(Kok.values()), "K_measures": Kok},
           "step_pass_B1_B2_B3": bool(B1 and B2 and B3 and ident)}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "per_seed"}, indent=1, default=float))


if __name__ == "__main__":
    main()
