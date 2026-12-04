"""MG12 evaluation (DEVIATIONS MG12, owner 2026-11-07). Header of audits/2026-11-07_mg12_result.md holds the declared lines; both are reported beside each other.
Strict (no-forgetting store): recruited >= 0.5, precision >= 0.9, g1 quiet. Adjusted (character brain), a separate gate: a false cell is excused if it belongs to a core of the cued memory at another place,
or of a memory in the same visit as the cued one; same recruited and precision lines, plus G1, G2 (all 8 memories) and provisional G3 against IL, with g1 quiet.
An arm passes on the mean over seeds 115 to 118 AND the mean over seeds 119 to 122. Gates exist for seeds 115 to 118 only (IL has no other seeds).
    python -m a0.mg12_eval [folder under results, default mg12_cloud/full/mg12] [tag, default the live-noise tag]
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

ARGV = sys.argv[1:]
sys.argv = sys.argv[:1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from cpm import world as W  # noqa: E402
from a0 import fcheck2_eval as F2, gates as G, tc_eval as TE  # noqa: E402

D = ROOT / "results" / (ARGV[0] if ARGV else "mg12_cloud/full/mg12")
PRE = "r6a_q10_q5_q6_a36_"
TAG = ARGV[1] if len(ARGV) > 1 else "w1001_d5_pc1_rp_il_tcs3_nzig"
SUF = ARGV[2] if len(ARGV) > 2 else "_mg"            # "_mm" for the memory-level gate (MM)
CF66 = ARGV[3] if len(ARGV) > 3 else "cfg66"          # "cfg66d34" for the combined wave
G1X = ARGV[4] if len(ARGV) > 4 else ""                # "_refg66d34" for its g1 controls
IL = ROOT / "results" / "il_cloud" / "full" / "il"
BASE, EXTRA = (115, 116, 117, 118), (119, 120, 121, 122)
DECLARED = (1.0, 0.75)
ALL = (1.5, 1.0, 0.75, 0.5)
KEYS = ("y", "base", "A", "B", "core")


def world_vis():
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    return [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]


def scores(cf, seed, vis, suf=None):
    suf = suf or f"_c30_cap12{SUF}"
    b = D / f"{PRE}{cf}_{TAG}{suf}_s{seed}"
    z = np.load(f"{b}_keep.npz")
    k = json.loads(Path(f"{b}_keep.json").read_text(encoding="utf-8"))
    ref = F2.cores(k)
    rows = []
    for i, x in enumerate(k["meta"]):
        if x["f"] != 0.5:
            continue
        c = {q: z[f"c{i}_{q}"].astype(np.int64) for q in KEYS}
        tk = F2.together(ref, x["g"], x["P"], vis)
        excl = set().union(*[ref[q] for q in tk]) if tk else set()
        rows.append({"seed": seed, "memory": x["memory"], "rep": x["rep"], "drive": x["drive"], **F2.scores(c, ref, excl)})
    return rows


def group(rows, dr):
    keys = sorted({(r["seed"], r["memory"]) for r in rows})
    per = {q: [] for q in ("recruited", "precision_strict", "precision_adjusted", "false_strict", "false_adjusted", "allowed_at_0.9")}
    for k in keys:
        x = [r for r in rows if (r["seed"], r["memory"]) == k and r["drive"] == dr]
        for q in per:
            per[q].append(float(np.mean([r[q] for r in x])))
    a = {q: np.array(v) for q, v in per.items()}
    both_s = (a["recruited"] >= 0.5) & (a["precision_strict"] >= 0.9)
    both_a = (a["recruited"] >= 0.5) & (a["precision_adjusted"] >= 0.9)
    out = {q: round(float(v.mean()), 3) for q, v in a.items()}
    for q in ("recruited", "precision_strict", "precision_adjusted"):
        out[q + "_range"] = [round(float(a[q].min()), 2), round(float(a[q].max()), 2)]
    out.update({"n": len(keys), "rec_ge": int((a["recruited"] >= 0.5).sum()), "strict_ge": int((a["precision_strict"] >= 0.9).sum()), "adj_ge": int((a["precision_adjusted"] >= 0.9).sum()), "both_strict": int(both_s.sum()), "both_adj": int(both_a.sum())})
    return out


def noise_sd(vis):
    res = {}
    for k in ("recruited", "precision_strict", "precision_adjusted", "false_strict", "false_adjusted"):
        d = []
        for s in (115, 116):
            a = scores(CF66, s, vis, f"_ns1_c30_cap12{SUF}")
            b = scores(CF66, s, vis, f"_ns2_c30_cap12{SUF}")
            for m in TE.TEST:
                for dr in ALL:
                    p = lambda rs: np.mean([r[k] for r in rs if r["memory"] == m and r["drive"] == dr])  # noqa: B023,E731
                    d.append(p(a) - p(b))
        res[k] = round(float(np.sqrt(np.mean(np.square(d)) / 2)), 4)
    return res


def main():
    vis = world_vis()
    res = {"tag": TAG, "folder": str(D)}
    try:
        res["noise_sd_per_memory"] = noise_sd(vis)
    except FileNotFoundError:
        res["noise_sd_per_memory"] = None
    sd = res["noise_sd_per_memory"] or {"recruited": 0.02, "precision_strict": 0.007, "precision_adjusted": 0.007}
    g66b = [r for s in BASE for r in scores(CF66, s, vis)]
    g66x = [r for s in EXTRA for r in scores(CF66, s, vis)]
    g1 = [r for s in BASE for r in scores("cfg1", s, vis, f"_c30_cap12{SUF}{G1X}")]
    mem = TE.mem_places_1001()
    ref = {s: TE.offplace(*TE.load(IL, "cfg66_w1001_d5_pc1_rp_il", s), mem) for s in BASE}
    days, g1r, g2r = {}, [], []
    for s in BASE:
        j, r = TE.load(D, f"{CF66}_{TAG}_c30_cap12{SUF}", s)
        days[s] = [{k: x[k] for k in ("ca3", "ca3i", "ca1r")} for x in j["rates"]]
        m = TE.offplace(j, r, mem)
        for k in TE.TEST:
            g1r.append(m[k]["ca1r_offplace_hz"] / ref[s][k]["ca1r_offplace_hz"])
            res.setdefault("g2_by_memory", {}).setdefault(k, []).append(round(m[k]["core_offplace_hz"] / ref[s][k]["core_offplace_hz"], 2))
            g2r.append(m[k]["core_offplace_hz"] / ref[s][k]["core_offplace_hz"])
    c1, c2 = G.count_range(g1r, G.G1_MAX, key="g1_ratio", above=False), G.count_range(g2r, G.G2_MAX, key="g2_ratio", above=False)
    g3 = G.g3(days)
    res["gates"] = {"g1": c1["text"], "g2": c2["text"], "g1_ratio": round(float(np.mean(g1r)), 2), "g2_ratio": round(float(np.mean(g2r)), 2), "g3": g3}
    gates_ok = bool(c1["n"] == 8 and c2["n"] == 8 and g3["pass_provisional"])
    res["gates_ok"] = gates_ok
    res["drives"] = {}
    for dr in ALL:
        b, x, q = group(g66b, dr), group(g66x, dr), group(g1, dr)
        quiet = q["recruited"] <= 0.10 and q["false_strict"] <= 20
        pass_s = all(v["recruited"] >= 0.5 and v["precision_strict"] >= 0.9 for v in (b, x)) and quiet
        pass_a = all(v["recruited"] >= 0.5 and v["precision_adjusted"] >= 0.9 for v in (b, x)) and quiet and gates_ok
        res["drives"][str(dr)] = {"declared": dr in DECLARED, "seeds_115_118": b, "seeds_119_122": x, "g1": {k: q[k] for k in ("recruited", "false_strict")}, "g1_quiet": bool(quiet), "pass_strict": bool(pass_s), "pass_adjusted": bool(pass_a)}
    res["confirm_on_exact"] = [dr for dr in DECLARED if res["drives"][str(dr)]["pass_strict"] or res["drives"][str(dr)]["pass_adjusted"]]
    (D / f"evaluate{SUF}12_{CF66}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
