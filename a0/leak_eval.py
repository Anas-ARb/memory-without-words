"""Item 10 evaluation (audits/2026-11-08_gate_leak_declared.md): the mg12_eval scoring per leak arm eps, seeds 115 to 118 (and 119 to 122 where the
files exist). g1 quiet from D50's g1 controls (--ref-arm g66d50), valid only if the reference cores equal D50's (checked per seed and reported).
    python -m a0.leak_eval [folder under results, default leak_cloud/full/leak]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ARGV = sys.argv[1:]
sys.argv = sys.argv[:1]
from a0 import mg12_eval as M, tc_eval as TE, gates as G, fcheck2_eval as F2  # noqa: E402

LEAK = M.ROOT / "results" / (ARGV[0] if ARGV else "leak_cloud/full/leak")
D50 = M.ROOT / "results" / "d5012_cloud" / "full" / "d50"
M.TAG, M.CF66 = "w1001_d5_pc1_rp_il_tcs3", "cfg66d50"
EPS = (0.0, 0.1, 0.25, 0.5)


def have(cf, s, suf, d):
    return (d / f"{M.PRE}{cf}_{M.TAG}{suf}_s{s}_keep.npz").exists()


def cores_equal(s, suf):
    a = json.loads((D50 / f"{M.PRE}cfg66d50_{M.TAG}_c30_cap12_mm_s{s}_keep.json").read_text(encoding="utf-8"))
    b = json.loads((LEAK / f"{M.PRE}cfg66d50_{M.TAG}{suf}_s{s}_keep.json").read_text(encoding="utf-8"))
    ra, rb = F2.cores(a), F2.cores(b)
    return set(ra) == set(rb) and all(set(ra[k]) == set(rb[k]) for k in ra)


def one(eps, vis, mem, ref):
    suf = f"_c30_cap12_mm_lk{eps:g}"
    M.D = LEAK
    b_seeds = [s for s in M.BASE if have("cfg66d50", s, suf, LEAK)]
    x_seeds = [s for s in M.EXTRA if have("cfg66d50", s, suf, LEAK)]
    g66b = [r for s in b_seeds for r in M.scores("cfg66d50", s, vis, suf)]
    g66x = [r for s in x_seeds for r in M.scores("cfg66d50", s, vis, suf)]
    out = {"eps": eps, "seeds_base": b_seeds, "seeds_extra": x_seeds, "cores_equal_d50": {s: cores_equal(s, suf) for s in b_seeds}}
    days, g1r, g2r = {}, [], []
    for s in b_seeds:
        j, r = TE.load(LEAK, f"cfg66d50_{M.TAG}{suf}", s)
        days[s] = [{k: x[k] for k in ("ca3", "ca3i", "ca1r")} for x in j["rates"]]
        m = TE.offplace(j, r, mem)
        for k in TE.TEST:
            g1r.append(m[k]["ca1r_offplace_hz"] / ref[s][k]["ca1r_offplace_hz"])
            g2r.append(m[k]["core_offplace_hz"] / ref[s][k]["core_offplace_hz"])
    c1, c2 = G.count_range(g1r, G.G1_MAX, key="g1_ratio", above=False), G.count_range(g2r, G.G2_MAX, key="g2_ratio", above=False)
    g3 = G.g3(days)
    gates_ok = bool(c1["n"] == 8 and c2["n"] == 8 and g3["pass_provisional"])
    out["gates"] = {"g1": c1["text"], "g2": c2["text"], "g3_pass_provisional": g3["pass_provisional"], "ok": gates_ok}
    M.D = D50
    g1 = [r for s in M.BASE for r in M.scores("cfg1", s, vis, "_c30_cap12_mm_refg66d50")]
    M.D = LEAK
    out["drives"] = {}
    for dr in M.ALL:
        b = M.group(g66b, dr)
        x = M.group(g66x, dr) if g66x else None
        q = M.group(g1, dr)
        quiet = q["recruited"] <= 0.10 and q["false_strict"] <= 20 and all(out["cores_equal_d50"].values())
        grp = [b] + ([x] if x else [])
        s_ok = all(v["recruited"] >= 0.5 and v["precision_strict"] >= 0.9 for v in grp) and quiet
        a_ok = all(v["recruited"] >= 0.5 and v["precision_adjusted"] >= 0.9 for v in grp) and quiet and gates_ok
        pm = {}
        for mm in sorted({r["memory"] for r in g66b}):
            rr = [r for r in g66b if r["memory"] == mm and r["drive"] == dr]
            pm[mm] = {"recruited": round(float(np.mean([r["recruited"] for r in rr])), 3), "precision_strict": round(float(np.mean([r["precision_strict"] for r in rr])), 3)}
        out["drives"][str(dr)] = {"seeds_115_118": b, "seeds_119_122": x, "per_memory_115_118": pm, "g1_quiet": bool(quiet), "pass_strict": bool(s_ok), "pass_adjusted": bool(a_ok),
                                  "scope": "both seed groups" if x else "seeds 115 to 118 only"}
    return out


def main():
    vis = M.world_vis()
    mem = TE.mem_places_1001()
    ref = {s: TE.offplace(*TE.load(M.IL, "cfg66_w1001_d5_pc1_rp_il", s), mem) for s in M.BASE}
    res = [one(e, vis, mem, ref) for e in EPS if any(have("cfg66d50", s, f"_c30_cap12_mm_lk{e:g}", LEAK) for s in M.BASE)]
    (LEAK / "evaluate_leak.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for r in res:
        d = r["drives"]["0.75"]
        b = d["seeds_115_118"]
        print(f"eps {r['eps']}: rec {b['recruited']} strict {b['precision_strict']} adj {b['precision_adjusted']} false {b['false_strict']} | g1 quiet {d['g1_quiet']} gates {r['gates']['ok']} | strict {d['pass_strict']} adj {d['pass_adjusted']} ({d['scope']}) cores_eq {r['cores_equal_d50']}")


if __name__ == "__main__":
    main()
