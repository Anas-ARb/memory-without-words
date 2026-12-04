"""Item 13 line 9 evaluation (audits/2026-11-08_line9_world_declared.md): arm g66d50 with the memory-level gate on world 1170, scored as D50
(a0/mg12_eval.py rules). g1 quiet from this wave's own g1 controls (cfg1 --ref-arm g66d50), gates G1 to G3 against this wave's own IL (cfg66,
world 1170), seeds 115 to 118. Also danger@1 core size (band 240 to 400) and the line-7 split by visit.
    python -m a0.w2_eval [folder under results, default w2_cloud/results/w2]
"""
from __future__ import annotations

import json
import pickle
import sys

import numpy as np

ARGV = sys.argv[1:]
sys.argv = sys.argv[:1]
from a0 import mg12_eval as M, tc_eval as TE, gates as G, fcheck2_eval as F2  # noqa: E402
from cpm import world as W  # noqa: E402

FOLD = M.ROOT / "results" / (ARGV[0] if ARGV else "w2_cloud/results/w2")
M.TAG = "w1170_d5_pc1_rp_il_tcs3"
SUF = "_c30_cap12_mm"


def world():
    # safe: w1170.pkl is the project's own PC-built world (a0/world_repeat2.py), sha256 in results/worlds/manifest.json
    return pickle.loads((M.ROOT / "results" / "worlds" / "w1170.pkl").read_bytes())


def split(seed):
    """Recruited by first-tag visit (as a0/add_split.py) for this world's files."""
    b = FOLD / f"{M.PRE}cfg66d50_{M.TAG}{SUF}_s{seed}"
    k = json.loads((FOLD / f"{M.PRE}cfg66d50_{M.TAG}{SUF}_s{seed}_keep.json").read_text(encoding="utf-8"))
    log = json.loads((FOLD / f"{M.PRE}cfg66d50_{M.TAG}{SUF}_s{seed}_run.json").read_text(encoding="utf-8"))["d36a"]["log"]
    ens = {int(g): np.asarray(v) for g, v in (k["ens"].items() if isinstance(k["ens"], dict) else enumerate(k["ens"]))}
    first, order = {}, {}
    for n, rec in enumerate(log):
        P = int(rec["place"])
        for grp in rec["groups"]:
            g = int(grp["g"])
            cells = ens[g][np.asarray(grp["hit"], bool)]
            d = first.setdefault((g, P), {})
            o = order.setdefault((g, P), [])
            if len(cells):
                o.append(n)
            for c in cells.tolist():
                d.setdefault(c, len(o) - 1)
    z = np.load(f"{b}_keep.npz")
    out = {}
    for i, x in enumerate(k["meta"]):
        if x["f"] != 0.5 or x["drive"] != 0.75:
            continue
        ft = first[(x["g"], x["P"])]
        Bc = z[f"c{i}_B"]
        rec = z[f"c{i}_y"][Bc] > z[f"c{i}_base"][Bc]
        vis = np.array([ft.get(int(c), -1) for c in Bc])
        for v in range(4):
            if (vis == v).any():
                out.setdefault(v, []).append(float(rec[vis == v].mean()))
    return [round(float(np.mean(out[v])), 3) if v in out else None for v in range(4)]


def main():
    w = world()
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    mem = {n: sorted({m.place for m in vis if n in m.events}) for n in TE.TEST}
    M.D = FOLD
    have = lambda cf, s, suf: (FOLD / f"{M.PRE}{cf}_{M.TAG}{suf}_s{s}_keep.npz").exists()  # noqa: E731
    b_seeds = [s for s in M.BASE if have("cfg66d50", s, SUF)]
    x_seeds = [s for s in M.EXTRA if have("cfg66d50", s, SUF)]
    g66b = [r for s in b_seeds for r in M.scores("cfg66d50", s, vis, SUF)]
    g66x = [r for s in x_seeds for r in M.scores("cfg66d50", s, vis, SUF)]
    g1 = [r for s in M.BASE if have("cfg1", s, SUF + "_refg66d50") for r in M.scores("cfg1", s, vis, SUF + "_refg66d50")]
    ref = {s: TE.offplace(*TE.load(FOLD, "cfg66_w1170_d5_pc1_rp_il", s), mem) for s in b_seeds}
    days, g1r, g2r, core = {}, [], [], []
    for s in b_seeds:
        j, r = TE.load(FOLD, f"cfg66d50_{M.TAG}{SUF}", s)
        days[s] = [{k: x[k] for k in ("ca3", "ca3i", "ca1r")} for x in j["rates"]]
        m = TE.offplace(j, r, mem)
        for k in TE.TEST:
            g1r.append(m[k]["ca1r_offplace_hz"] / ref[s][k]["ca1r_offplace_hz"])
            g2r.append(m[k]["core_offplace_hz"] / ref[s][k]["core_offplace_hz"])
        kk = json.loads((FOLD / f"{M.PRE}cfg66d50_{M.TAG}{SUF}_s{s}_keep.json").read_text(encoding="utf-8"))
        core.append(len(F2.cores(kk).get((W.GROUPS.index("danger"), 1), ())))
    c1 = G.count_range(g1r, G.G1_MAX, key="g1_ratio", above=False)
    c2 = G.count_range(g2r, G.G2_MAX, key="g2_ratio", above=False)
    g3 = G.g3(days)
    gates_ok = bool(c1["n"] == 8 and c2["n"] == 8 and g3["pass_provisional"])
    out = {"seeds_base": b_seeds, "seeds_extra": x_seeds, "danger1_core_115_118": core, "danger1_core_mean": round(float(np.mean(core)), 1) if core else None,
           "core_band_ok": bool(core and 240 <= np.mean(core) <= 400), "gates": {"g1": c1["text"], "g2": c2["text"], "g3_pass_provisional": g3["pass_provisional"], "ok": gates_ok},
           "g1_ratios": [round(x, 3) for x in g1r], "g2_ratios": [round(x, 3) for x in g2r], "split_by_visit": {s: split(s) for s in b_seeds + x_seeds}, "drives": {}}
    for dr in M.ALL:
        b = M.group(g66b, dr)
        x = M.group(g66x, dr) if g66x else None
        q = M.group(g1, dr) if g1 else None
        quiet = bool(q and q["recruited"] <= 0.10 and q["false_strict"] <= 20)
        grp = [b] + ([x] if x else [])
        s_ok = all(v["recruited"] >= 0.5 and v["precision_strict"] >= 0.9 for v in grp) and quiet
        a_ok = all(v["recruited"] >= 0.5 and v["precision_adjusted"] >= 0.9 for v in grp) and quiet and gates_ok
        pm = {}
        for mm in sorted({r["memory"] for r in g66b}):
            rr = [r for r in g66b + g66x if r["memory"] == mm and r["drive"] == dr]
            pm[mm] = {"recruited": round(float(np.mean([r["recruited"] for r in rr])), 3), "precision_strict": round(float(np.mean([r["precision_strict"] for r in rr])), 3)}
        out["drives"][str(dr)] = {"seeds_115_118": b, "seeds_119_122": x, "g1_control": q, "g1_quiet": quiet, "per_memory_all_seeds": pm, "pass_strict": bool(s_ok), "pass_adjusted": bool(a_ok)}
    (FOLD / "evaluate_w2.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    d = out["drives"]["0.75"]
    print(json.dumps({k: out[k] for k in ("danger1_core_115_118", "danger1_core_mean", "core_band_ok", "gates")}, indent=0))
    for k in ("seeds_115_118", "seeds_119_122"):
        v = d[k]
        print(k, v and {q: v[q] for q in ("recruited", "precision_strict", "precision_adjusted", "false_strict", "rec_ge", "both_strict", "n")})
    print("g1 control", d["g1_control"] and {q: d["g1_control"][q] for q in ("recruited", "false_strict")}, "quiet", d["g1_quiet"], "| per memory", d["per_memory_all_seeds"])
    print("PASS strict", d["pass_strict"], "adjusted", d["pass_adjusted"])
    sp = [v for v in out["split_by_visit"].values() if all(q is not None for q in v)]
    print("split mean by visit", [round(float(np.mean([v[i] for v in sp])), 3) for i in range(4)] if sp else None)


if __name__ == "__main__":
    main()
