"""Item 63 part 1 scorer (audits/2026-11-19_item63_declared.md; written before any Item 63 number). Saved outputs only, 0 EUR.
    python -m a0.score63p1 <out json> <round dir results/pcl_61_pc>
i weak-field split of the non-seed excess; ii top-10% concentration; iii shared-core cells; iv Item 62 a and c on the fixed cell set
(cells in the memory's core in all five runs); v median ratio without small denominators plus the pooled ratio; the decision line.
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
NEW = {"L1": "l_117", "se": "se_117", "se_hb": "sehb_117", "sd50": "sd50_117", "ii6.25": "ii_117"}
FAILING = ["se", "se_hb", "sd50", "ii6.25"]
I62_C_DANGER = {"L1": 0.1634, "se": 0.2105, "se_hb": 0.2445, "sd50": 0.2467, "ii6.25": 0.2326}   # Item 62 c (score62.json)


def load(d):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    return np.load(b + "_keep.npz"), json.loads(Path(b + "_keep.json").read_text(encoding="utf-8")), \
        json.loads(Path(b + ".json").read_text(encoding="utf-8"))


def base_d1(z, k):
    return [z[f"c{i}_base"].astype(np.int64) for i, m in enumerate(k["meta"]) if m["drive"] == 1.0][0]


def main():
    w = pickle.loads((RES / "worlds" / f"w{WID}.pkl").read_bytes())   # the project's own PC-built world (sha256 in its manifest)
    mom = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    data = {a: load(RD / d) for a, d in NEW.items()}
    zr, kr, jr = data["L1"]
    c0 = int(jr["q6b"]["ca3_0"])
    places = np.array([v["place"] for v in kr["visits"]])
    ms = durations(kr["visits"], mom)
    vcr = zr["visit_counts"].astype(float)
    other = {}                                            # other memories' cores (L1 ref): (group, place) -> set of CA3-local cells
    for kk, v in kr["ref"].items():
        g, P = (int(x) for x in kk.split("_"))
        other[(g, P)] = set(int(x) for x in v)
    gi = {n: i for i, n in enumerate(W.GROUPS)}

    def rate_at(cells, q):
        m = places == q
        return vcr[m][:, cells].sum(0) / max(ms[m].sum() / 1000.0, 1e-9) if m.any() else np.zeros(len(cells))

    res = {"i": {}, "ii": {}, "iii": {}, "iv": {}, "v": {}, "decision": {}}
    for name in TE.TEST:
        g = gi[name]
        cores = {a: np.asarray(d[2]["pc1"]["probecells"][name]["core"], np.int64) - c0 for a, d in data.items()}
        fixed = set(cores["L1"].tolist())
        for a in data:
            fixed &= set(cores[a].tolist())
        memq = set(jr["pc1"]["probecells"][name]["mem_places"])
        nq = len(jr["pc1"]["probecells"][name]["f0"])
        wrong = [q for q in range(nq) if q not in memq]
        shared_at = {q: set().union(*[s for (gg, P), s in other.items() if gg != g and P == q] or [set()]) for q in wrong}
        any_other = set().union(*[s for (gg, P), s in other.items() if gg != g] or [set()])
        res["iii"][f"{name}_overlap"] = {"core_cells_in_any_other_core": len(set(cores["L1"].tolist()) & any_other), "core_size": int(len(cores["L1"]))}
        for a in data:
            pa = data[a][2]["pc1"]["probecells"][name]
            pl = jr["pc1"]["probecells"][name]
            core = cores[a]
            lmap = {int(x) - c0: i for i, x in enumerate(pl["core"])}
            sh = np.array([i for i, x in enumerate(core) if int(x) in lmap], np.int64)
            li = np.array([lmap[int(core[i])] for i in sh], np.int64)
            cells = core[sh]
            base = base_d1(data[a][0], data[a][1])[cells].astype(float)
            inplace = np.mean([np.asarray(pa["f0"][str(q)], float)[sh] for q in memq], axis=0) - base
            ex_cell = np.zeros(len(cells))
            tot = {"all": 0.0, "seed": 0.0, "weak": 0.0, "none": 0.0, "shared": 0.0, "dir_or_shared": 0.0}
            rr_sum, rr_n = np.zeros(len(cells)), np.zeros(len(cells))
            fx = np.array([c in fixed for c in cells])
            fx_tot = {"all": 0.0, "seed": 0.0}
            for q in wrong:
                ca = np.asarray(pa["f0"][str(q)], float)[sh]
                cl = np.asarray(pl["f0"][str(q)], float)[li]
                ex = ca - cl
                r = rate_at(cells, q)
                seed, weak = r >= 1.0, (r > 0) & (r < 1.0)
                none = ~seed & ~weak
                shq = np.array([c in shared_at[q] for c in cells])
                if a != "L1" and ex.sum() > 0:
                    tot["all"] += ex.sum()
                    tot["seed"] += ex[seed].sum()
                    tot["weak"] += ex[weak].sum()
                    tot["none"] += ex[none].sum()
                    tot["shared"] += ex[shq].sum()
                    tot["dir_or_shared"] += ex[seed | weak | shq].sum()
                if a != "L1" and ex[fx].sum() > 0:
                    fx_tot["all"] += ex[fx].sum()
                    fx_tot["seed"] += ex[fx & seed].sum()
                ex_cell += ex
                ok = ~seed & (inplace > 0)
                rr_sum[ok] += (ca[ok] - base[ok]) / inplace[ok]
                rr_n[ok] += 1
            key = f"{name}_{a}"
            if a != "L1":
                ns = tot["weak"] + tot["none"]
                res["i"][key] = {"nonseed_excess": round(ns, 1), "weak_field_share_of_nonseed": round(tot["weak"] / ns, 3) if ns > 0 else None}
                srt = np.sort(ex_cell)[::-1]
                ntop = max(1, int(round(0.1 * len(cells))))
                net = float(ex_cell.sum())
                res["ii"][key] = {"top10_share": round(float(srt[:ntop].sum()) / net, 3) if net > 0 else None, "net_excess": round(net, 1),
                                  "broad": (float(srt[:ntop].sum()) / net < 0.40) if net > 0 else None, "cells": int(len(cells))}
                res["iii"][key] = {"shared_at_Q_share": round(tot["shared"] / tot["all"], 3) if tot["all"] > 0 else None}
                res["decision"][key] = {"direct_or_shared_share": round(tot["dir_or_shared"] / tot["all"], 3) if tot["all"] > 0 else None,
                                        "seed_share": round(tot["seed"] / tot["all"], 3) if tot["all"] > 0 else None}
                res["iv"][key] = {"fixed_cells": int(fx.sum()), "seed_share_pooled_fixed": round(fx_tot["seed"] / fx_tot["all"], 3) if fx_tot["all"] > 0 else None}
            # c recomputed: iv fixed set, v small denominators dropped, pooled ratio
            cel = rr_n > 0
            ratio = np.where(cel, rr_sum / np.maximum(rr_n, 1), np.nan)
            med_in = float(np.median(inplace[inplace > 0])) if (inplace > 0).any() else 0.0
            big = cel & (inplace >= 0.2 * med_in)
            mean_rise = np.where(cel, rr_sum / np.maximum(rr_n, 1) * inplace, 0.0)          # mean wrong-place rise per cell
            res["iv"].setdefault(key, {})["median_ratio_fixed"] = round(float(np.nanmedian(ratio[cel & fx])), 4) if (cel & fx).any() else None
            res["v"][key] = {"median_ratio_dropped_small": round(float(np.nanmedian(ratio[big])), 4) if big.any() else None,
                             "dropped": int((cel & ~big).sum()),
                             "pooled_ratio": round(float(mean_rise[cel].sum() / inplace[cel].sum()), 4) if inplace[cel].sum() > 0 else None}
    dec = [res["decision"][f"danger_{a}"]["direct_or_shared_share"] for a in FAILING]
    n_dir = sum(1 for v in dec if v is not None and v >= 0.50)
    res["decision_line"] = {"danger_direct_or_shared_share": dict(zip(FAILING, dec)), "arms_ge_0.50": n_dir,
                            "verdict": "MAINLY DIRECT OR SHARED: name it, stop" if n_dir >= 3 else "BROAD READING HOLDS: Item 64 follows"}
    surv = all(res["iv"][f"danger_{a}"]["median_ratio_fixed"] is not None and abs(res["iv"][f"danger_{a}"]["median_ratio_fixed"] - I62_C_DANGER[a]) <= 0.05
               and res["v"][f"danger_{a}"]["median_ratio_dropped_small"] is not None and abs(res["v"][f"danger_{a}"]["median_ratio_dropped_small"] - I62_C_DANGER[a]) <= 0.05
               for a in NEW)
    res["predictions"] = {"P1_direct_or_shared": n_dir >= 3, "P2_broad_sehb_danger": res["ii"]["danger_se_hb"]["broad"], "P3_ratio_survives": surv}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
