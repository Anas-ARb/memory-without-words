"""Item 62 scorer (audits/2026-11-19_item62_declared.md; written before any Item 62 number). Saved outputs only, 0 EUR.
    python -m a0.score62 <out json> <round dir results/pcl_61_pc>
a: seed vs rest-of-core split of the excess (arm core intersect L1 core); b: Curve B-matched (y = non-seed core cells above their own
drive-1.0 no-cue baseline) against Curve A's 90% band (as a0/score61.py); line SHARED if >= 50% of B points inside in >= 3 of 4
failing arms; c: sub-threshold rise of non-seed core cells as a fraction of their in-place rise; d: stated in the report from the code.
"""
from __future__ import annotations

import glob
import json
import pickle
import sys
from pathlib import Path

import numpy as np

OUT, RD = sys.argv[1], Path(sys.argv[2])
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score47c", "/dev/null", str(ROOT / "results" / "c2se_47c_cloud" / "results" / "c2se_47c")]  # score47c reads argv at import
from a0 import tc_eval as TE  # noqa: E402
from a0.g2_cause49 import durations  # noqa: E402
from cpm import world as W  # noqa: E402

RES = ROOT / "results"
WID = 1170
RNG = np.random.default_rng(61)
NEW = {"L1": "l_117", "se": "se_117", "se_hb": "sehb_117", "sd50": "sd50_117", "ii6.25": "ii_117"}
FAILING = ["se", "se_hb", "sd50", "ii6.25"]


def load(d):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    return np.load(b + "_keep.npz"), json.loads(Path(b + "_keep.json").read_text(encoding="utf-8")), \
        json.loads(Path(b + ".json").read_text(encoding="utf-8"))


def logistic(x, x50, k):
    return 1 / (1 + np.exp(-k * (np.asarray(x, float) - x50)))


def fit(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    best = None
    for x50 in np.linspace(-0.5, 1.5, 81):
        for k in np.geomspace(0.5, 80, 40):
            r = float(((logistic(x, x50, k) - y) ** 2).sum())
            if best is None or r < best[0]:
                best = (r, x50, k)
    return best[1], best[2]


def baseline_d1(z, k):
    bases = [z[f"c{i}_base"].astype(np.int64) for i, m in enumerate(k["meta"]) if m["drive"] == 1.0]
    same = all(np.array_equal(bases[0], b) for b in bases[1:])
    return bases[0], same


def main():
    w = pickle.loads((RES / "worlds" / f"w{WID}.pkl").read_bytes())   # the project's own PC-built world (sha256 in its manifest)
    mom = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    arms = [a for a in NEW if glob.glob(str(RD / NEW[a] / "*_keep.npz"))]
    data = {a: load(RD / NEW[a]) for a in arms}
    zr, kr, jr = data["L1"]
    c0 = int(jr["q6b"]["ca3_0"])
    places = np.array([v["place"] for v in kr["visits"]])
    ms = durations(kr["visits"], mom)
    vcr = zr["visit_counts"].astype(float)
    pr_all = jr["pc1"]["probecells"]
    res = {"arms": arms, "baseline_identical_across_d1_trials": {}, "a": {}, "b": {}, "c": {}}

    def seeds_of(core, q):
        m = places == q
        return (vcr[m][:, core].sum(0) / max(ms[m].sum() / 1000.0, 1e-9)) >= 1.0 if m.any() else np.zeros(len(core), bool)

    for a in arms:
        z, k, j = data[a]
        base, same = baseline_d1(z, k)
        res["baseline_identical_across_d1_trials"][a] = bool(same)
        # Curve A (as score61)
        pts = []
        for i, m in enumerate(k["meta"]):
            if m["drive"] != 0.75:
                continue
            A, B, core_c = z[f"c{i}_A"].astype(np.int64), z[f"c{i}_B"].astype(np.int64), z[f"c{i}_core"]
            y, b0 = z[f"c{i}_y"].astype(np.int64), z[f"c{i}_base"].astype(np.int64)
            pts.append(((y[A] > b0[A]).sum() / len(core_c), (y[B] > b0[B]).mean()))
        ax, ay = np.array([p[0] for p in pts]), np.array([p[1] for p in pts])
        bpts = []
        for name in TE.TEST:
            pa, pr = j["pc1"]["probecells"][name], pr_all[name]
            gcore = np.asarray(pa["core"], np.int64)
            core = gcore - c0
            memq = set(pa["mem_places"])
            bc = base[core].astype(float)
            inplace = np.mean([np.asarray(pa["f0"][str(q)], float) for q in memq], axis=0) - bc
            # c: sub-threshold rise
            fr_sum, fr_n = np.zeros(len(core)), np.zeros(len(core))
            # a: excess split (arm vs L1 on shared cells)
            lmap = {int(x): i for i, x in enumerate(pr["core"])}
            shared = np.array([i for i, x in enumerate(gcore) if int(x) in lmap], np.int64)
            lidx = np.array([lmap[int(gcore[i])] for i in shared], np.int64)
            shares, E_pos, S_pos = [], 0.0, 0.0
            for q in range(len(pa["f0"])):
                if q in memq:
                    continue
                sm = seeds_of(core, q)
                ca = np.asarray(pa["f0"][str(q)], float)
                # b
                x = float(((ca > 0) & sm).sum() / len(core))
                yb = float((ca[~sm] > bc[~sm]).mean()) if (~sm).any() else float("nan")
                bpts.append((name, q, x, yb))
                # c
                ok = (~sm) & (inplace > 0)
                fr_sum[ok] += (ca[ok] - bc[ok]) / inplace[ok]
                fr_n[ok] += 1
                # a
                if a != "L1" and len(shared):
                    cl = np.asarray(pr["f0"][str(q)], float)[lidx]
                    ex = ca[shared] - cl
                    E = float(ex.sum())
                    Sd = float(ex[sm[shared]].sum())
                    if E > 0:
                        shares.append(Sd / E)
                        E_pos += E
                        S_pos += Sd
            cells = fr_n > 0
            res["c"][f"{name}_{a}"] = {"median_fraction": round(float(np.median(fr_sum[cells] / fr_n[cells])), 4) if cells.any() else None,
                                       "cells": int(cells.sum()), "excluded_inplace_le_0": int((inplace <= 0).sum())}
            if a != "L1":
                res["a"][f"{name}_{a}"] = {"coverage": round(len(shared) / len(core), 3), "places_with_positive_excess": len(shares),
                                           "seed_share_median": round(float(np.median(shares)), 3) if shares else None,
                                           "seed_share_range": [round(float(min(shares)), 3), round(float(max(shares)), 3)] if shares else None,
                                           "seed_share_pooled": round(S_pos / E_pos, 3) if E_pos > 0 else None}
        # b: band and inside fraction
        boots = []
        for _ in range(1000):
            ii = RNG.integers(0, len(ax), len(ax))
            boots.append(fit(ax[ii], ay[ii]))
        bx, by = np.array([p[2] for p in bpts]), np.array([p[3] for p in bpts])
        pred = np.array([logistic(bx, b0_, b1_) for b0_, b1_ in boots])
        lo, hi = np.percentile(pred, 5, axis=0), np.percentile(pred, 95, axis=0)
        ok = np.isfinite(by)
        inside = float(((by >= lo) & (by <= hi))[ok].mean())
        res["b"][a] = {"inside_frac": round(inside, 3), "shared_arm": inside >= 0.50, "B_points": bpts,
                       "B_y_median": round(float(np.nanmedian(by)), 3), "B_x_median": round(float(np.median(bx)), 3),
                       "A_y_median": round(float(np.median(ay)), 3)}
    fa = [a for a in FAILING if a in res["b"]]
    n_sh = sum(res["b"][a]["shared_arm"] for a in fa)
    res["line_b"] = {"failing_arms_scored": fa, "shared_count": n_sh,
                     "verdict": ("SHARED" if n_sh >= 3 else "DIFFER") if len(fa) == 4 else f"{n_sh} of {len(fa)} (needs 4 arms)"}
    sh = res["a"].get("danger_se_hb", {})
    c3 = res["c"].get("danger_se_hb", {})
    res["predictions"] = {"P1_seed_share_ge_0.5_sehb_danger": (sh.get("seed_share_pooled") or 0) >= 0.5,
                          "P2_B_matched_SHARED": res["line_b"]["verdict"] == "SHARED",
                          "P3_median_subthreshold_lt_0.10_sehb_danger": (c3.get("median_fraction") is not None and c3["median_fraction"] < 0.10)}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k_: res[k_] for k_ in ("baseline_identical_across_d1_trials", "a", "c", "line_b", "predictions")}, indent=1, default=float))
    for a in arms:
        b = res["b"][a]
        print(a, "B-matched inside", b["inside_frac"], "| B x med", b["B_x_median"], "y med", b["B_y_median"], "| A y med", b["A_y_median"])


if __name__ == "__main__":
    main()
