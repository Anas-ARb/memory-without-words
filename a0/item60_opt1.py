"""Item 60 option 1 (reviewer 18 Nov): from saved logs only, 0 EUR. Definitions fixed here BEFORE the first run of this file.
    python -m a0.item60_opt1 <out json>
Arms on w1170 s117: L1 (45c), se (47c), sd50 (47d), ii6.25 (48), se_hb (58). Memories: bite, danger.

Curve A (descriptive only, no SHARED CURVE call): one point per saved cue trial (48 per run: cue fraction 0.3 / 0.5 / 0.7 x drive
0.5 / 0.75 / 1.0 / 1.5 x 2 memories x 2 repeats). x = cued cells that fired above their baseline / core size ("fraction of the core
directly driven by the cue"); y = recruited (the project's measure: share of the non-cued core cells B with count > baseline, as
a0/fcheck2_eval.scores). A logistic y = 1 / (1 + exp(-k (x - x50))) is fitted per arm (least squares on a grid), reported with x50
and k, all drives together and at the reference drive 0.75.

Step 3c (static drive from the day-5 weights; Item 49 definitions): seed cells at Q = core cells with rate >= 1 Hz in the reference
run's real visits to Q (days 1 to 5), as a0/g2_cause49.py. For each wrong place Q of each memory: D_Q = summed set-3 weight (in
units of w_start) from Q's seed cells onto the non-seed core cells, arm minus L1; e_Q = core_Q (pc1 f = 0 probe mean) arm minus L1.
Spearman rho over Q between e_Q and D_Q, and between e_Q and the number of seed cells (the confound).

Step 4 (PRIME pre-check, Item 60 line: PRIME closed if under 30% of missed cells were DG-driven): in the L1 reference, missed cells =
B cells with count <= baseline in the cue trials at f = 0.5, drive 0.75 (the reference cue), pooled over the trials of each memory
(a cell counts once per trial). DG-driven = the cell receives at least one mossy contact (mf_pre -> mf_post) from a granule cell
that spiked at least once in any of the memory's encoding visits (visits at the memory's place P whose groups contain the
memory). Mossy weights are not saved, so this is a contact count, not a weighted drive.
"""
from __future__ import annotations

import glob
import json
import pickle
import sys
from pathlib import Path

import numpy as np

OUT = sys.argv[1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score47c", "/dev/null", str(ROOT / "results" / "c2se_47c_cloud" / "results" / "c2se_47c")]  # score47c reads argv at import
from a0 import score47c as S7, tc_eval as TE  # noqa: E402
from a0.g2_cause49 import durations, spearmanr_np  # noqa: E402
from cpm import world as W  # noqa: E402

RES = ROOT / "results"
WID, S = 1170, 117
GI = {n: i for i, n in enumerate(W.GROUPS)}


def arms():
    dse, dref, _, _ = S7.RUNS[(WID, S)]
    return {"L1": dref, "se": dse, "sd50": RES / "c2sd_47d_cloud" / "results" / "c2sd_47d" / "sd_L1w_117",
            "ii6.25": RES / "ii48_s1_cloud" / "results" / "ii48_s1" / "ii_L1w_117", "se_hb": RES / "hb_58_pc" / "se_hb_117"}


def load(d):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    return np.load(b + "_keep.npz"), json.loads(Path(b + "_keep.json").read_text(encoding="utf-8")), \
        json.loads(Path(b + ".json").read_text(encoding="utf-8"))


def logistic_fit(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    best = None
    for x50 in np.linspace(-0.2, 1.2, 141):
        for k in np.geomspace(0.5, 80, 60):
            r = float(((1 / (1 + np.exp(-k * (x - x50))) - y) ** 2).sum())
            if best is None or r < best[0]:
                best = (r, x50, k)
    return {"x50": round(best[1], 3), "k": round(best[2], 2), "sse": round(best[0], 4), "n": int(len(x))}


def curve_a(z, k):
    pts = []
    for i, m in enumerate(k["meta"]):
        A, B, core = z[f"c{i}_A"].astype(np.int64), z[f"c{i}_B"].astype(np.int64), z[f"c{i}_core"].astype(np.int64)
        y, base = z[f"c{i}_y"].astype(np.int64), z[f"c{i}_base"].astype(np.int64)
        pts.append({"memory": m["memory"], "f": m["f"], "drive": m["drive"], "x": float((y[A] > base[A]).sum() / len(core)),
                    "y": float((y[B] > base[B]).mean())})
    return pts


def main():
    w = pickle.loads((RES / "worlds" / f"w{WID}.pkl").read_bytes())   # the project's own PC-built world (sha256 in its manifest)
    mom = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    memp = {n: sorted({m.place for m in mom if n in m.events}) for n in TE.TEST}
    A = arms()
    data = {a: load(d) for a, d in A.items()}
    zr, kr, jr = data["L1"]
    places = np.array([v["place"] for v in kr["visits"]])
    ms = durations(kr["visits"], mom)
    vcr = zr["visit_counts"].astype(float)
    ref_cores = {tuple(int(q) for q in kk.split("_")): set(v) for kk, v in kr["ref"].items()}
    res = {"curve_A": {}, "step3c": {}, "step4": {}}
    # Curve A
    for a, (z, k, _) in data.items():
        pts = curve_a(z, k)
        res["curve_A"][a] = {"all": logistic_fit([p["x"] for p in pts], [p["y"] for p in pts]),
                             "drive_0.75": logistic_fit([p["x"] for p in pts if p["drive"] == 0.75], [p["y"] for p in pts if p["drive"] == 0.75]),
                             "points": pts}
    # step 3c
    for mem, P in TE.TEST.items():
        g = GI[mem]
        core = np.array(sorted(ref_cores[(g, P)]), np.int64)
        inc = np.zeros(vcr.shape[1], bool)
        inc[core] = True
        prr = {(x["group"], x["f"]): x for x in jr["pc1"]["rows"]}
        refQ = {int(q): v for q, v in prr[(mem, 0.0)]["core_Q"].items()}
        qs = sorted(refQ)
        seed = {}
        for q in qs:
            m = places == q
            seed[q] = core[(vcr[m][:, core].sum(0) / max(ms[m].sum() / 1000.0, 1e-9)) >= 1.0] if m.any() else np.array([], np.int64)

        def drive(z, q):
            sq = np.zeros(vcr.shape[1], bool)
            sq[seed[q]] = True
            pre, post = z["s3_pre"].astype(np.int64), z["s3_post"].astype(np.int64)
            sel = sq[pre] & inc[post] & ~sq[post]
            return float((z["w_s3"][sel] / z["w_start"][sel]).sum())
        d_ref = {q: drive(zr, q) for q in qs}
        for a, (z, k, j) in data.items():
            if a == "L1":
                continue
            pa = {(x["group"], x["f"]): x for x in j["pc1"]["rows"]}
            aQ = {int(q): v for q, v in pa[(mem, 0.0)]["core_Q"].items()}
            e = [aQ[q] - refQ[q] for q in qs]
            D = [drive(z, q) - d_ref[q] for q in qs]
            ns = [len(seed[q]) for q in qs]
            res["step3c"][f"{mem}_{a}"] = {"rho_e_D": round(spearmanr_np(np.array(e), np.array(D)), 3),
                                           "rho_e_nseed": round(spearmanr_np(np.array(e), np.array(ns, float)), 3),
                                           "rho_D_nseed": round(spearmanr_np(np.array(D), np.array(ns, float)), 3),
                                           "D_sum": round(float(np.sum(D)), 1), "e_mean": round(float(np.mean(e)), 3), "n_places": len(qs)}
    # step 4
    vdg = zr["visit_counts_dg"]
    mf_pre, mf_post = zr["mf_pre"].astype(np.int64), zr["mf_post"].astype(np.int64)
    for mem, P in TE.TEST.items():
        g = GI[mem]
        enc = [i for i, v in enumerate(kr["visits"]) if v["place"] == P and g in v["groups"]]
        active_gc = np.flatnonzero(vdg[enc].sum(0) > 0) if enc else np.array([], np.int64)
        on = np.zeros(vdg.shape[1], bool)
        on[active_gc] = True
        driven = np.zeros(vcr.shape[1], bool)
        driven[np.unique(mf_post[on[mf_pre]])] = True
        missed, hit = [], []
        for i, m in enumerate(kr["meta"]):
            if m["memory"] != mem or m["f"] != 0.5 or m["drive"] != 0.75:
                continue
            B = zr[f"c{i}_B"].astype(np.int64)
            y, base = zr[f"c{i}_y"].astype(np.int64)[B], zr[f"c{i}_base"].astype(np.int64)[B]
            missed += B[y <= base].tolist()
            hit += B[y > base].tolist()
        fm = float(driven[missed].mean()) if missed else None
        fh = float(driven[hit].mean()) if hit else None
        res["step4"][mem] = {"encoding_visits": len(enc), "active_granules": int(len(active_gc)), "missed_n": len(missed),
                             "missed_dg_driven_frac": None if fm is None else round(fm, 3), "recruited_n": len(hit),
                             "recruited_dg_driven_frac": None if fh is None else round(fh, 3)}
    m_all = [res["step4"][m]["missed_dg_driven_frac"] for m in TE.TEST]
    res["PRIME_closed"] = bool(all(v is not None and v < 0.30 for v in m_all))
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({"curve_A": {a: {k2: v for k2, v in r.items() if k2 != "points"} for a, r in res["curve_A"].items()},
                      "step3c": res["step3c"], "step4": res["step4"], "PRIME_closed": res["PRIME_closed"]}, indent=1))


if __name__ == "__main__":
    main()
