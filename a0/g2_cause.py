"""Item 14d (owner queue 2026-11-08, audits/2026-11-08_item14d_g2_cause_declared.md): why the danger@1 core fails G2. Log-only, saved files.
Cases: D50 arm a (world 1001), line 9 (world 1170), line 8 option A danger recalled (world 1001), seeds 115 to 118.
    python -m a0.g2_cause
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from cpm import world as W  # noqa: E402
from a0 import g2_split as GS, tc_eval as TE  # noqa: E402

PRE = "r6a_q10_q5_q6_a36_"
RES = ROOT / "results"
SEEDS = (115, 116, 117, 118)
SETS = {
    "W1001": (RES / "d5012_cloud/full/d50", "cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_mm", RES / "il_cloud/full/il", "cfg66_w1001_d5_pc1_rp_il", 1001),
    "W1170": (RES / "w2_cloud/results/w2", "cfg66d50_w1170_d5_pc1_rp_il_tcs3_c30_cap12_mm", RES / "w2_cloud/results/w2", "cfg66_w1170_d5_pc1_rp_il", 1170),
    "R8": (RES / "rcu_cloud/results/rcu", "cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_mm_rcuAdanger", RES / "il_cloud/full/il", "cfg66_w1001_d5_pc1_rp_il", 1001),
}
GAIN = {6.6: (RES / "mm12_cloud/full/mm", "cfg66_w1001_d5_pc1_rp_il_tcs3_nzig_c30_cap12_mm"),
        3.4: (RES / "mmc12_cloud/full/mmc", "cfg66d34_w1001_d5_pc1_rp_il_tcs3_nzig_c30_cap12_mm"),
        5.0: (RES / "d5012_cloud/full/d50", "cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_mm")}
GI = {n: i for i, n in enumerate(W.GROUPS)}


def world(wid):
    # safe: the project's own PC-built worlds (a0/world_repeat.py, a0/world_repeat2.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((RES / "worlds" / f"w{wid}.pkl").read_bytes())
    mom = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    return mom, {n: sorted({m.place for m in mom if n in m.events}) for n in TE.TEST}


def rows(path):
    j = json.loads(Path(path).read_text(encoding="utf-8"))
    return {(x["group"], x["f"]): x for x in j["pc1"]["rows"]}


def spearman(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if len(a) < 3 or a.std() == 0 or b.std() == 0:
        return None
    ra, rb = np.argsort(np.argsort(a)), np.argsort(np.argsort(b))
    return round(float(np.corrcoef(ra, rb)[0, 1]), 3)


def case(name, seed, mem):
    D, tag, ILD, iltag, wid = SETS[name]
    mom, mem_places = world(wid)
    P = TE.TEST[mem]
    g = GI[mem]
    pa, pi = rows(D / f"{PRE}{tag}_s{seed}.json"), rows(ILD / f"{PRE}{iltag}_s{seed}.json")
    qa = {int(k): v for k, v in pa[(mem, 0.0)]["core_Q"].items()}
    qi = {int(k): v for k, v in pi[(mem, 0.0)]["core_Q"].items()}
    g2 = float(np.median(list(qa.values())) / np.median(list(qi.values())))
    b = D / f"{PRE}{tag}_s{seed}"
    k = json.loads(Path(f"{b}_keep.json").read_text(encoding="utf-8"))
    z = np.load(f"{b}_keep.npz")
    ref = {tuple(int(q) for q in kk.split("_")): set(v) for kk, v in k["ref"].items()}
    core = np.asarray(sorted(ref[(g, P)]), np.int64)
    cs = set(core.tolist())
    # 1. places
    ex = {Q: qa[Q] - qi[Q] for Q in qa}
    pos = {Q: v for Q, v in ex.items() if v > 0}
    tot = sum(pos.values())
    top = sorted(pos, key=pos.get, reverse=True)[:3]
    shared_at = {Q: len(cs & set().union(*[v for (kg, kp), v in ref.items() if kp == Q and kg != g] or [set()])) for Q in qa}
    top_info = [{"Q": Q, "excess": round(pos[Q], 3), "share": round(pos[Q] / tot, 3) if tot else None,
                 "cores_at_Q": sorted(W.GROUPS[kg] for (kg, kp) in ref if kp == Q and kg != g), "danger_cells_shared_with_cores_at_Q": shared_at[Q],
                 "same_memory_core_at_Q": (g, Q) in ref} for Q in top]
    out = {"set": name, "seed": seed, "memory": mem, "g2": round(g2, 3), "high": g2 > 1.25, "core": int(len(core)),
           "places": {"n": len(ex), "n_positive": len(pos), "top3_share": round(sum(pos[Q] for Q in top) / tot, 3) if tot else None, "top3": top_info,
                      "spearman_excess_vs_shared": spearman([ex[Q] for Q in qa], [shared_at[Q] for Q in qa]),
                      "excess_median_q_with_shared": round(float(np.median([ex[Q] for Q in qa if shared_at[Q] > 0])), 3) if any(shared_at[Q] > 0 for Q in qa) else None,
                      "excess_median_q_without": round(float(np.median([ex[Q] for Q in qa if shared_at[Q] == 0])), 3) if any(shared_at[Q] == 0 for Q in qa) else None}}
    # 2. cells (proxy: real-visit rate at non-memory places, day 5 against day 1; for R8 these are D50's visits, before the recall update)
    vc = z["visit_counts"].astype(float)
    ms = GS.durations(k["visits"], mom)
    places = np.array([v["place"] for v in k["visits"]])
    days = np.array([v["day"] for v in k["visits"]])
    off = ~np.isin(places, mem_places[mem])
    d1, d5 = off & (days == 1), off & (days == 5)
    r1 = vc[d1].sum(0) / max(ms[d1].sum() / 1000.0, 1e-9)
    r5 = vc[d5].sum(0) / max(ms[d5].sum() / 1000.0, 1e-9)
    exc = (r5 - r1)[core]
    other = set().union(*[v for (kg, kp), v in ref.items() if (kg, kp) != (g, P)])
    shared = np.array([c in other for c in core.tolist()])
    post, w3, w0 = z["s3_post"].astype(np.int64), z["w_s3"].astype(float), z["w_start"].astype(float)
    gain = np.bincount(post, weights=w3, minlength=8000)[core] / np.maximum(np.bincount(post, weights=w0, minlength=8000)[core], 1e-12)
    top3rd = gain >= np.quantile(gain, 2 / 3)
    strong = w3 > 1.5 * w0
    in_other = np.zeros(8000, bool)
    in_other[list(other)] = True
    from_other = np.bincount(post[strong & in_other[z["s3_pre"].astype(np.int64)]], minlength=8000)[core]
    pe = np.clip(exc, 0, None)
    T = pe.sum()
    out["cells"] = {"proxy_ratio_d5_d1": round(float(r5[core].mean() / max(r1[core].mean(), 1e-9)), 3), "excess_hz_per_cell": round(float(exc.mean()), 3),
                    "shared_share_of_core": round(float(shared.mean()), 3), "shared_share_of_excess": round(float(pe[shared].sum() / T), 3) if T else None,
                    "set3_top3rd_share_of_excess": round(float(pe[top3rd].sum() / T), 3) if T else None,
                    "set3_gain_median": round(float(np.median(gain)), 3),
                    "strong_from_other_cores_per_cell_shared": round(float(from_other[shared].mean()), 2) if shared.any() else None,
                    "strong_from_other_cores_per_cell_not": round(float(from_other[~shared].mean()), 2) if (~shared).any() else None}
    # 3. place-input overlap proxy: CA3 cells >= 1 Hz at P and at Q in the IL run's real visits
    il_keep = ILD / f"{PRE}{iltag}_s{seed}_keep.npz"
    if il_keep.exists() and (ILD / f"{PRE}{iltag}_s{seed}_keep.json").exists():
        ki = json.loads((ILD / f"{PRE}{iltag}_s{seed}_keep.json").read_text(encoding="utf-8"))
        zi = np.load(il_keep)
        vci = zi["visit_counts"].astype(float)
        msi = GS.durations(ki["visits"], mom)
        pli = np.array([v["place"] for v in ki["visits"]])
        rate = {Q: vci[pli == Q].sum(0) / max(msi[pli == Q].sum() / 1000.0, 1e-9) for Q in set(pli.tolist())}
        act = {Q: set(np.nonzero(v[:8000] >= 1.0)[0].tolist()) for Q, v in rate.items()}
        ov = {Q: len(act.get(P, set()) & act[Q]) / max(len(act.get(P, set())), 1) for Q in qa if Q in act}
        out["overlap"] = {"spearman_excess_vs_overlap": spearman([ex[Q] for Q in ov], [ov[Q] for Q in ov]), "top3_overlap": [round(ov.get(Q, float("nan")), 3) for Q in top],
                          "median_overlap": round(float(np.median(list(ov.values()))), 3) if ov else None}
    else:
        out["overlap"] = None
    return out


def gain_table():
    out = {}
    for gval, (D, tag) in GAIN.items():
        v = []
        for s in SEEDS:
            f = D / f"{PRE}{tag}_s{s}.json"
            if not f.exists():
                continue
            pa, pi = rows(f), rows(RES / "il_cloud/full/il" / f"{PRE}cfg66_w1001_d5_pc1_rp_il_s{s}.json")
            if ("danger", 0.0) not in pa:
                continue
            v.append(round(float(np.median(list(pa[("danger", 0.0)]["core_Q"].values())) / np.median(list(pi[("danger", 0.0)]["core_Q"].values()))), 3))
        out[str(gval)] = v
    return out


def main():
    res = {"cases": [case(n, s, m) for n in SETS for s in SEEDS for m in (("danger",) if n == "R8" else ("danger", "bite"))], "gain": gain_table()}
    for side in (True, False):
        J = [c for c in res["cases"] if c["memory"] == "danger" and c["high"] == side]
        key = "high" if side else "low"
        mean = lambda f: round(float(np.mean([x for x in map(f, J) if x is not None])), 3) if any(f(c) is not None for c in J) else None  # noqa: E731
        res[key] = {"n": len(J), "cases": [f"{c['set']}:{c['seed']}" for c in J],
                    "top3_share": mean(lambda c: c["places"]["top3_share"]),
                    "top3_places_with_shared_cells": mean(lambda c: float(np.mean([t["danger_cells_shared_with_cores_at_Q"] > 0 for t in c["places"]["top3"]]))),
                    "spearman_excess_vs_shared": mean(lambda c: c["places"]["spearman_excess_vs_shared"]),
                    "shared_share_of_excess": mean(lambda c: c["cells"]["shared_share_of_excess"]),
                    "shared_share_of_core": mean(lambda c: c["cells"]["shared_share_of_core"]),
                    "set3_top3rd_share_of_excess": mean(lambda c: c["cells"]["set3_top3rd_share_of_excess"]),
                    "spearman_excess_vs_overlap": mean(lambda c: c["overlap"]["spearman_excess_vs_overlap"] if c["overlap"] else None)}
    (RES / "g2_cause.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    for c in res["cases"]:
        print(c["set"], c["seed"], c["memory"], "G2", c["g2"], "core", c["core"], "| top3", c["places"]["top3_share"], [(t["Q"], t["share"], t["cores_at_Q"], t["danger_cells_shared_with_cores_at_Q"]) for t in c["places"]["top3"]],
              "rho_shared", c["places"]["spearman_excess_vs_shared"], "| cells", c["cells"], "| ov", c["overlap"])
    print("HIGH", res["high"])
    print("LOW", res["low"])
    print("GAIN danger G2", res["gain"])


if __name__ == "__main__":
    main()
