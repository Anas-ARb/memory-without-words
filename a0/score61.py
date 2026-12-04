"""Item 61 scorer (audits/2026-11-18_item61_declared.md; Item 60 lines unchanged). Written and committed BEFORE any round-1 result.
    python -m a0.score61 <out json> <round dir: l_117, se_117, sehb_117 [, sd50_117, ii_117]>
Operational details fixed here before results (Item 60's line text left them open):
- Identity gate: each new run's arrays equal its saved run (a0.arm_cmp: L1 vs 45c ref_L1w_117, se vs 47c se_L1w_117, se + hb vs
  results/hb_58_pc/se_hb_117); bite and danger G2 recomputed from the new runs equal the saved ones. Any difference: no scoring.
- Seeds: as a0/g2_cause49.py (core cells with rate >= 1 Hz in the L1 reference run's real visits to Q). Strong synapse: w > 1.5 x w_start.
- Curve A: the arm's saved cue trials at the reference drive 0.75 (12 points; x = active cued cells / core, y = recruited).
- Curve B: one point per (memory, wrong place Q): x = Q seed cells with >= 1 spike in the arm's f = 0 probe at Q / core size;
  y = share of non-seed core cells whose count at Q exceeds T, T = 95th percentile of the L1 core counts at the memory's own
  places in the L1 f = 0 probe [MODEL-ASSUMPTION, Item 60].
- SHARED CURVE per arm: a logistic fitted to Curve A; 90% band = 5th to 95th percentile of the fitted curve over 1000 bootstrap
  resamples of the A points; the arm counts as shared if >= 90% of its B points lie inside the band. Line: >= 3 of 4 G2-failing arms
  (round 1 has 2: se and se + hb; reported as k of 2, undecided by the 3-of-4 rule unless round 2 runs).
- GAP per arm: median x of the A points minus median x of the B points; bootstrap 90% CI (1000 resamples of both sets).
  Line: >= 0.15 and CI lower bound > 0.
- BRIDGE confirmed (danger, se + hb): (1) share of the total excess E = sum over wrong Q and core cells of (arm - L1) counts that
  sits in non-seed core cells >= 0.60; (2) cell level, pairs (non-seed core cell r, wrong Q): partial Spearman between r's excess
  at Q and the added strong weight (sum of w / w_start over synapses with w > 1.5 w_start, arm minus L1) r receives from Q's seed
  cells, controlling for the number of Q seed cells and their mean L1 in-place rate at Q; >= 0.30 with shuffle p < 0.01 (1000
  permutations of the place labels of the weight column, the same permutation for all cells).
- BRIDGE general: the same cell-level test, same sign and p < 0.05, in at least 2 of the other failing arm-memories available.
- Prediction 5 (bite reversal explained by seed count): yes if, for bite se + hb, the raw cell-level Spearman is < 0 and the
  partial one (seed count controlled) is >= 0.
"""
from __future__ import annotations

import glob
import json
import pickle
import subprocess
import sys
from pathlib import Path

import numpy as np

OUT, RD = sys.argv[1], Path(sys.argv[2])
GATE_RULED = "--gate-ruled" in sys.argv   # reviewer ruling 19 Nov (OWNER_QUEUE "Reviewer ruling on Item 61 gate"): gate passed
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score47c", "/dev/null", str(ROOT / "results" / "c2se_47c_cloud" / "results" / "c2se_47c")]  # score47c reads argv at import
from a0 import score47c as S7, tc_eval as TE  # noqa: E402
from a0.g2_cause49 import durations  # noqa: E402
from cpm import world as W  # noqa: E402

RES = ROOT / "results"
WID, S = 1170, 117
GI = {n: i for i, n in enumerate(W.GROUPS)}
RNG = np.random.default_rng(61)
NEW = {"L1": "l_117", "se": "se_117", "se_hb": "sehb_117", "sd50": "sd50_117", "ii6.25": "ii_117"}
G2_FAIL = {"se": ["danger"], "se_hb": ["danger"], "sd50": ["danger"], "ii6.25": ["danger"]}   # saved G2 > 1.25 on w1170 s117


def saved_dirs():
    dse, dref, _, _ = S7.RUNS[(WID, S)]
    return {"L1": dref, "se": dse, "se_hb": RES / "hb_58_pc" / "se_hb_117",
            "sd50": RES / "c2sd_47d_cloud" / "results" / "c2sd_47d" / "sd_L1w_117", "ii6.25": RES / "ii48_s1_cloud" / "results" / "ii48_s1" / "ii_L1w_117"}


def load(d):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    return np.load(b + "_keep.npz"), json.loads(Path(b + "_keep.json").read_text(encoding="utf-8")), \
        json.loads(Path(b + ".json").read_text(encoding="utf-8"))


def ranks(x):
    o = np.argsort(x, kind="mergesort")
    r = np.empty(len(x))
    r[o] = np.arange(len(x), dtype=float)
    for v in np.unique(x):
        m = x == v
        r[m] = r[m].mean()
    return r


def partial_spearman(a, b, covs):
    ra, rb = ranks(np.asarray(a, float)), ranks(np.asarray(b, float))
    if covs:
        X = np.column_stack([np.ones(len(ra))] + [ranks(np.asarray(c, float)) for c in covs])
        ra = ra - X @ np.linalg.lstsq(X, ra, rcond=None)[0]
        rb = rb - X @ np.linalg.lstsq(X, rb, rcond=None)[0]
    if ra.std() == 0 or rb.std() == 0:
        return float("nan")
    return float(np.corrcoef(ra, rb)[0, 1])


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


def main():
    sv = saved_dirs()
    arms = [a for a in NEW if (RD / NEW[a]).is_dir() and glob.glob(str(RD / NEW[a] / "*_keep.npz"))]
    # identity gate
    py = sys.executable
    ident = {}
    for a in arms:
        out = subprocess.run([py, "-m", "a0.arm_cmp", str(sv[a]), str(RD / NEW[a])], capture_output=True, text=True, cwd=ROOT)
        try:
            ident[a] = json.loads(out.stdout)["identical"]
        except Exception:                                    # reported, never hidden
            ident[a] = f"arm_cmp failed: {out.stdout[-200:]} {out.stderr[-200:]}"
    _, _, il, iltag = S7.RUNS[(WID, S)]
    vis, mem = S7.vis_mem(WID)
    g2 = {a: {"saved": S7.g12(sv[a], S, mem, il, iltag)[1], "new": S7.g12(RD / NEW[a], S, mem, il, iltag)[1]} for a in arms}
    gate = all(ident[a] is True for a in arms) and all(g2[a]["saved"] == g2[a]["new"] for a in arms)
    res = {"arms": arms, "identity_arrays": ident, "G2": g2, "gate_pass": bool(gate)}
    if not gate and GATE_RULED:
        res["gate_ruling"] = ("reviewer 19 Nov: gate PASSED. Declared rule: 'any difference: stop and report, no scoring'. The only "
                              "difference was run.json d13 per_cell set4_mean_per_post, <= 2.7e-15 (relative 6.7e-16), PC vs cloud; "
                              "all arrays and G2 identical; the PC flag-on vs flag-off pair identical in everything.")
        gate = True
    if not gate:
        res["note"] = "identity gate failed: no scoring (Item 61 step 2)"
        Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
        print(json.dumps(res, indent=1, default=float))
        return
    # data
    w = pickle.loads((RES / "worlds" / f"w{WID}.pkl").read_bytes())   # the project's own PC-built world (sha256 in its manifest)
    mom = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    data = {a: load(RD / NEW[a]) for a in arms}
    zr, kr, jr = data["L1"]
    places = np.array([v["place"] for v in kr["visits"]])
    ms = durations(kr["visits"], mom)
    vcr = zr["visit_counts"].astype(float)
    pcr = jr["pc1"]["probecells"]
    res.update({"curves": {}, "bridge": {}})
    for a in arms:
        z, k, j = data[a]
        pts = []
        for i, m in enumerate(k["meta"]):
            if m["drive"] != 0.75:
                continue
            A, B, core = z[f"c{i}_A"].astype(np.int64), z[f"c{i}_B"].astype(np.int64), z[f"c{i}_core"]
            y, base = z[f"c{i}_y"].astype(np.int64), z[f"c{i}_base"].astype(np.int64)
            pts.append(((y[A] > base[A]).sum() / len(core), (y[B] > base[B]).mean()))
        ax, ay = np.array([p[0] for p in pts]), np.array([p[1] for p in pts])
        bpts, cells = [], {}
        for name in TE.TEST:
            pr, pa = pcr[name], j["pc1"]["probecells"][name]
            # each run's pc1 core is its own (about 80 to 85% shared with L1's); Curve B uses the arm's own core, T uses L1's core.
            # The per-cell arm-minus-L1 excess (steps 3a, 3b) is ambiguous for non-shared cells and is NOT scored (reviewer ruling 19 Nov).
            c0 = int(jr["q6b"]["ca3_0"])                  # pc1 saves global ids; visit counts and weights are CA3-local
            core = np.asarray(pa["core"], np.int64) - c0
            assert core.min() >= 0 and core.max() < vcr.shape[1]
            memq = set(pr["mem_places"])
            T = float(np.percentile(np.concatenate([np.asarray(pr["f0"][str(q)]) for q in memq]), 95))
            for q in range(len(pr["f0"])):
                if q in memq:
                    continue
                m = places == q
                seedm = (vcr[m][:, core].sum(0) / max(ms[m].sum() / 1000.0, 1e-9)) >= 1.0 if m.any() else np.zeros(len(core), bool)
                ca = np.asarray(pa["f0"][str(q)], float)
                x = float(((ca > 0) & seedm).sum() / len(core))
                y = float((ca[~seedm] > T).mean()) if (~seedm).any() else float("nan")
                bpts.append((name, q, x, y))
        x50, kk = fit(ax, ay)
        boots = []
        for _ in range(1000):
            ii = RNG.integers(0, len(ax), len(ax))
            boots.append(fit(ax[ii], ay[ii]))
        bx = np.array([p[2] for p in bpts])
        by = np.array([p[3] for p in bpts])
        pred = np.array([logistic(bx, b0, b1) for b0, b1 in boots])
        lo, hi = np.percentile(pred, 5, axis=0), np.percentile(pred, 95, axis=0)
        ok = np.isfinite(by)
        inside = float(((by >= lo) & (by <= hi))[ok].mean())
        gaps = []
        for _ in range(1000):
            gaps.append(float(np.median(ax[RNG.integers(0, len(ax), len(ax))]) - np.median(bx[RNG.integers(0, len(bx), len(bx))])))
        gap = float(np.median(ax) - np.median(bx))
        res["curves"][a] = {"A_fit": {"x50": x50, "k": kk}, "A_points": pts, "B_points": bpts, "B_inside_band_frac": round(inside, 3),
                            "shared": inside >= 0.90, "gap": round(gap, 3), "gap_ci90": [round(float(np.percentile(gaps, 5)), 3), round(float(np.percentile(gaps, 95)), 3)],
                            "gap_line": bool(gap >= 0.15 and np.percentile(gaps, 5) > 0)}
        # steps 3a and 3b (bridge): NOT scored, ambiguous (per-run cores differ; reviewer ruling 19 Nov: report, do not redefine)
    fail = [(a, m) for a in arms if a != "L1" for m in G2_FAIL.get(a, [])]
    sh = [res["curves"][a]["shared"] for a, _ in fail]
    b = res["bridge"].get("danger_se_hb", {})
    res["lines"] = {
        "SHARED_CURVE": f"{sum(sh)} of {len(sh)} failing arms shared (line: >= 3 of 4)",
        "SHARED_CURVE_pass": (sum(sh) >= 3) if len(sh) >= 4 else None,
        "GAP": {a: res["curves"][a]["gap_line"] for a in arms},
        "BRIDGE_confirmed": "AMBIGUOUS, not scored (per-run pc1 cores differ; arm-minus-L1 per cell undefined for non-shared cells)",
        "BRIDGE_general": "AMBIGUOUS, not scored (same reason)",
        "pred5_bite_reversal_seedcount": "not scored (depends on the bridge test)",
    }
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k_: res[k_] for k_ in ("identity_arrays", "G2", "gate_pass", "lines", "bridge")}, indent=1, default=float))
    for a in arms:
        c = res["curves"][a]
        print(a, "A x50", round(c["A_fit"]["x50"], 3), "k", round(c["A_fit"]["k"], 2), "| B inside", c["B_inside_band_frac"], "| gap", c["gap"], c["gap_ci90"])


if __name__ == "__main__":
    main()
