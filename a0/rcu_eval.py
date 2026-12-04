"""Item 13 line 8 evaluation (audits/2026-11-08_line8_update_declared.md): options A and C against D50 arm a, same seeds and cues.
Per job (seed, mode, cued memory): the cued memory's recruited and strict precision (x 0.75, f = 0.5, rep 0, rep 1 and their mean), the
other test memory's, G2 (core off-place rate vs IL, both test memories, seeds 115 to 118), the line-7 split by visit for the cued memory,
and the RCU raise counts.
    python -m a0.rcu_eval [folder under results, default rcu_cloud/full/rcu]
"""
from __future__ import annotations

import json
import sys

import numpy as np

ARGV = sys.argv[1:]
sys.argv = sys.argv[:1]
from a0 import mg12_eval as M, tc_eval as TE, gates as G, add_split as AS  # noqa: E402

RCU = M.ROOT / "results" / (ARGV[0] if ARGV else "rcu_cloud/full/rcu")
D50 = M.ROOT / "results" / "d5012_cloud" / "full" / "d50"
M.TAG = "w1001_d5_pc1_rp_il_tcs3"
SUF0 = "_c30_cap12_mm"
SEEDS = range(115, 123)
JOBS = [(m, x) for m in ("A", "C", "P", "I") for x in ("bite", "danger")]    # P and I: line 8b (audits/2026-11-08_line8b_declared.md)
OTHER = {"bite": "danger", "danger": "bite"}


def rows(folder, suf, seed, vis):
    M.D = folder
    return [r for r in M.scores("cfg66d50", seed, vis, suf) if r["drive"] == 0.75]


def pick(rr, mem, rep=None):
    x = [r for r in rr if r["memory"] == mem and (rep is None or r["rep"] == rep)]
    return {k: round(float(np.mean([r[k] for r in x])), 4) for k in ("recruited", "precision_strict", "precision_adjusted", "false_strict")}


def visit_split(folder, suf, seed):
    """Recruited by first-tag visit for each test memory (as a0/add_split.py, on this job's keep files)."""
    k, first = AS.first_tag(seed)                       # schedule log and cores are D50's (the state is D50's day 5)
    b = folder / f"{M.PRE}cfg66d50_{M.TAG}{suf}_s{seed}"
    z = np.load(f"{b}_keep.npz")
    kk = json.loads((folder / f"{M.PRE}cfg66d50_{M.TAG}{suf}_s{seed}_keep.json").read_text(encoding="utf-8"))
    out = {}
    for i, x in enumerate(kk["meta"]):
        if x["f"] != 0.5 or x["drive"] != 0.75:
            continue
        ft = first[(x["g"], x["P"])]
        Bc = z[f"c{i}_B"]
        rec = z[f"c{i}_y"][Bc] > z[f"c{i}_base"][Bc]
        vis = np.array([ft[int(c)] for c in Bc])
        for v in range(4):
            if (vis == v).any():
                out.setdefault(x["memory"], {}).setdefault(v, []).append(float(rec[vis == v].mean()))
    return {m: [round(float(np.mean(d[v])), 3) if v in d else None for v in range(4)] for m, d in out.items()}


def main():
    vis = M.world_vis()
    mem = TE.mem_places_1001()
    ref = {s: TE.offplace(*TE.load(M.IL, "cfg66_w1001_d5_pc1_rp_il", s), mem) for s in M.BASE}
    res = {"jobs": [], "groups": {}}
    for s in SEEDS:
        d50 = rows(D50, SUF0, s, vis)
        d50_split = visit_split(D50, SUF0, s)
        for mode, cm in JOBS:
            suf = f"{SUF0}_rcu{mode}{cm}"
            if not (RCU / f"{M.PRE}cfg66d50_{M.TAG}{suf}_s{s}_keep.npz").exists():
                continue
            rr = rows(RCU, suf, s, vis)
            j, r = TE.load(RCU, f"cfg66d50_{M.TAG}{suf}", s)
            g2 = None
            if s in M.BASE:
                m = TE.offplace(j, r, mem)
                g2 = {k: round(m[k]["core_offplace_hz"] / ref[s][k]["core_offplace_hz"], 3) for k in TE.TEST}
            run = json.loads((RCU / f"{M.PRE}cfg66d50_{M.TAG}{suf}_s{s}_run.json").read_text(encoding="utf-8"))
            rc = {k: v for k, v in run["rcu"].items() if k != "R_cells"}
            res["jobs"].append({"seed": s, "mode": mode, "cued": cm,
                                "cued_after": pick(rr, cm), "cued_before": pick(d50, cm),
                                "cued_after_rep0": pick(rr, cm, 0), "cued_before_rep0": pick(d50, cm, 0),
                                "cued_after_rep1": pick(rr, cm, 1), "cued_before_rep1": pick(d50, cm, 1),
                                "other_after": pick(rr, OTHER[cm]), "other_before": pick(d50, OTHER[cm]),
                                "g2_ratio": g2, "split_after": visit_split(RCU, suf, s).get(cm), "split_before": d50_split.get(cm), "rcu": rc})
    for mode in ("A", "C", "P", "I"):
        for grp, S in (("115_118", M.BASE), ("119_122", M.EXTRA)):
            J = [x for x in res["jobs"] if x["mode"] == mode and x["seed"] in S]
            if not J:
                continue
            avg = lambda key, q: round(float(np.mean([x[key][q] for x in J])), 4)  # noqa: E731
            g = {"n_jobs": len(J)}
            for key in ("cued_after", "cued_before", "cued_after_rep0", "cued_before_rep0", "cued_after_rep1", "cued_before_rep1", "other_after", "other_before"):
                g[key] = {q: avg(key, q) for q in ("recruited", "precision_strict", "precision_adjusted", "false_strict")}
            g2s = [v for x in J if x["g2_ratio"] for v in x["g2_ratio"].values()]
            g["g2"] = G.count_range(g2s, G.G2_MAX, key="g2_ratio", above=False)["text"] if g2s else None
            for key in ("split_after", "split_before"):
                g[key] = [round(float(np.mean([x[key][v] for x in J if x[key] and x[key][v] is not None])), 3) for v in range(4)]
            g["raised"] = int(sum(x["rcu"]["raised"] for x in J))
            g["raised_by"] = {q: int(sum(x["rcu"]["raised_by"][q] for x in J)) for q in J[0]["rcu"]["raised_by"]}
            g["lowered"] = int(sum(x["rcu"]["lowered"] for x in J))
            g["kernel_changed_s3"] = int(sum(x["rcu"]["kernel_changed_s3"] for x in J))
            g["recruited_cells_mean"] = round(float(np.mean([x["rcu"]["recruited_cells"] for x in J])), 1)
            g["plateau_cells_mean"] = round(float(np.mean([x["rcu"].get("plateau_cells", x["rcu"]["recruited_cells"] if mode == "A" else 0) for x in J])), 1)
            g["iltd_ratio_mean"] = round(float(np.mean([x["rcu"]["iltd_ratio_mean"] for x in J if x["rcu"].get("iltd_ratio_mean") is not None])), 4) if any(x["rcu"].get("iltd_ratio_mean") is not None for x in J) else None
            g["g2_cued"] = [x["g2_ratio"][x["cued"]] for x in J if x["g2_ratio"]]
            res["groups"][f"{mode}_{grp}"] = g
    (RCU / "evaluate_rcu.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for k, g in res["groups"].items():
        print(k, "cued", g["cued_before"]["recruited"], "->", g["cued_after"]["recruited"], "strict", g["cued_before"]["precision_strict"], "->", g["cued_after"]["precision_strict"],
              "| rep0", g["cued_before_rep0"]["recruited"], "->", g["cued_after_rep0"]["recruited"], "rep1", g["cued_before_rep1"]["recruited"], "->", g["cued_after_rep1"]["recruited"],
              "| other", g["other_before"]["recruited"], "->", g["other_after"]["recruited"], g["other_before"]["precision_strict"], "->", g["other_after"]["precision_strict"],
              "| G2", g["g2"], "| split", g["split_before"], "->", g["split_after"], "| raised", g["raised"], g["raised_by"], "kernel", g["kernel_changed_s3"], "| R", g["recruited_cells_mean"], "plateau", g["plateau_cells_mean"], "iltd", g["iltd_ratio_mean"], "| G2 cued", g["g2_cued"])


if __name__ == "__main__":
    main()
