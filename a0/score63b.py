"""Item 63b scorer (audits/2026-11-19_item63b_declared.md; written before any number). Saved outputs of w1170 s117 only, 0 EUR.
    python -m a0.score63b <out json> <round dir results/pcl_61_pc>
1 dose-response of the per-pair rise on the L1 real-visit drive proxy (4 equal-count bins, ties broken by default_rng(63)),
  added rise (arm minus L1 on shared cells) per bin; 2 Item 62 c recomputed with the far-places baseline.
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
from a0.g2_cause49 import durations  # noqa: E402
from cpm import world as W  # noqa: E402

RES = ROOT / "results"
NEW = {"L1": "l_117", "se": "se_117", "se_hb": "sehb_117", "sd50": "sd50_117", "ii6.25": "ii_117"}
FAILING = ["se", "se_hb", "sd50", "ii6.25"]
I62_C = {"L1": 0.1634, "se": 0.2105, "se_hb": 0.2445, "sd50": 0.2467, "ii6.25": 0.2326}
MEM = "danger"


def load(d):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    return np.load(b + "_keep.npz"), json.loads(Path(b + "_keep.json").read_text(encoding="utf-8")), \
        json.loads(Path(b + ".json").read_text(encoding="utf-8"))


def base_d1(z, k):
    return [z[f"c{i}_base"].astype(np.int64) for i, m in enumerate(k["meta"]) if m["drive"] == 1.0][0]


def bins_of(drive):
    o = np.random.default_rng(63).permutation(len(drive))
    order = o[np.argsort(drive[o], kind="mergesort")]          # rank by drive, ties in a fixed random order
    lab = np.empty(len(drive), np.int64)
    for b, idx in enumerate(np.array_split(order, 4)):
        lab[idx] = b
    return lab


def main():
    wd = pickle.loads((RES / "worlds" / "w1170.pkl").read_bytes())   # the project's own PC-built world (sha256 in its manifest)
    mom = [m for m in wd["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    xy = {p.pid: np.asarray(p.xy, float) for p in wd["places"]}
    data = {a: load(RD / d) for a, d in NEW.items()}
    zr, kr, jr = data["L1"]
    c0 = int(jr["q6b"]["ca3_0"])
    places = np.array([v["place"] for v in kr["visits"]])
    ms = durations(kr["visits"], mom)
    vcr = zr["visit_counts"].astype(float)
    pl = jr["pc1"]["probecells"][MEM]
    memq = sorted(pl["mem_places"])
    wrong = [q for q in range(len(pl["f0"])) if q not in memq]
    dist = {q: min(float(np.linalg.norm(xy[q] - xy[p])) for p in memq) for q in wrong}
    nfar = max(4, int(round(0.25 * len(wrong))))
    far = sorted(wrong, key=lambda q: -dist[q])[:nfar]

    def rate(cells, q):
        m = places == q
        return vcr[m][:, cells].sum(0) / max(ms[m].sum() / 1000.0, 1e-9) if m.any() else np.zeros(len(cells))

    def pairs(a):
        z, k, j = data[a]
        p = j["pc1"]["probecells"][MEM]
        gcore = np.asarray(p["core"], np.int64)
        core = gcore - c0
        base = base_d1(z, k)[core].astype(float)
        cnt = {q: np.asarray(p["f0"][str(q)], float) for q in range(len(p["f0"]))}
        inplace = np.mean([cnt[q] for q in memq], axis=0) - base
        rows = []                                        # (global cell id, q, drive, ratio)
        for q in wrong:
            r = rate(core, q)
            ok = (r < 1.0) & (inplace > 0)
            for i in np.flatnonzero(ok):
                rows.append((int(gcore[i]), q, float(r[i]), float((cnt[q][i] - base[i]) / inplace[i])))
        # far-places baseline (item 2)
        fb = np.mean([cnt[q] for q in far], axis=0)
        inp2 = np.mean([cnt[q] for q in memq], axis=0) - fb
        s2, n2 = np.zeros(len(core)), np.zeros(len(core))
        for q in wrong:
            if q in far:
                continue
            r = rate(core, q)
            ok = (r < 1.0) & (inp2 > 0)
            s2[ok] += (cnt[q][ok] - fb[ok]) / inp2[ok]
            n2[ok] += 1
        c = n2 > 0
        return rows, (float(np.median(s2[c] / n2[c])) if c.any() else None)

    P = {a: pairs(a) for a in data}
    res = {"far_places": far, "far_dist_min": round(min(dist[q] for q in far), 1), "dose": {}, "added": {}, "baseline_alt": {}}
    for a in data:
        rows, alt = P[a]
        d = np.array([r[2] for r in rows])
        y = np.array([r[3] for r in rows])
        lab = bins_of(d)
        res["dose"][a] = {"bins": [{"drive_range_hz": [round(float(d[lab == b].min()), 3), round(float(d[lab == b].max()), 3)],
                                    "mean_rise": round(float(y[lab == b].mean()), 4), "pairs": int((lab == b).sum())} for b in range(4)]}
        lo, hi = res["dose"][a]["bins"][0]["mean_rise"], res["dose"][a]["bins"][3]["mean_rise"]
        res["dose"][a]["top_ge_2x_bottom"] = bool(hi >= 2 * lo) if lo > 0 else bool(hi > 0)
        res["baseline_alt"][a] = {"median_ratio_far_baseline": None if alt is None else round(alt, 4), "item62c": I62_C[a],
                                  "moved_gt_0.05": None if alt is None else abs(alt - I62_C[a]) > 0.05}
        if a == "L1":
            continue
        lmap = {(r[0], r[1]): r[3] for r in P["L1"][0]}
        sh = [(r[2], r[3] - lmap[(r[0], r[1])]) for r in rows if (r[0], r[1]) in lmap]
        if sh:
            ds = np.array([x[0] for x in sh])
            ad = np.array([x[1] for x in sh])
            lb = bins_of(ds)
            tot = float(ad.sum())
            res["added"][a] = {"bins": [{"mean_added": round(float(ad[lb == b].mean()), 4), "share_of_sum": round(float(ad[lb == b].sum()) / tot, 3) if tot != 0 else None}
                                        for b in range(4)],
                               "high_bins_share": round(float(ad[lb >= 2].sum()) / tot, 3) if tot != 0 else None, "pairs": len(sh)}
    n_dose = sum(res["dose"][a]["top_ge_2x_bottom"] for a in FAILING)
    res["line"] = {"arms_meeting_2x": n_dose, "verdict": "DOSE-RESPONSE" if n_dose >= 3 else "FLAT"}
    res["predictions"] = {"P1_dose_response": n_dose >= 3,
                          "P2_se_added_mostly_high": (res["added"]["se"]["high_bins_share"] or 0) > 0.5,
                          "P3_ratio_moves_lt_0.05_all_arms": all(v["moved_gt_0.05"] is False for v in res["baseline_alt"].values())}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
