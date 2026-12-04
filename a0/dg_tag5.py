"""Item 24 (owner queue 2026-11-09 12:50, audits/2026-11-09_item24_declared.md): leak sources of the no-oracle DG-tag gate (24a) and the
label-free group-argmax gate (24b), log-only. Raises and 14a groups as a0/dg_tag3. The granule -> event group map is rebuilt from the
circuit's own draw (cpm/circuit_d36.py _add_ev_dg: rng [seed, 38], k = 1). [MODEL-ASSUMPTION: LEC-like event input; mossy drive selects
the plateau cells]
    python -m a0.dg_tag5 <folder under results> <file stem> <seed> [gated]
gated: the run had the 23b DG-tag gate (top 5%), so its wrong raises are leaks; the argmax rule is then scored on top of that tag.
"""
from __future__ import annotations

import json
import sys

import numpy as np

from a0 import dg_tag3 as T3
from a0 import wrong_raises as WR

N = 8000
TAU_P = 86400.0
TOP_P = 5.0


def group_map(seed, G, n_gc):
    rk = np.random.default_rng([int(seed), 38])
    own = np.zeros((G, n_gc), bool)
    for jj in range(n_gc):
        own[rk.choice(G, 1, replace=False), jj] = True
    return np.argmax(own, axis=0)


def main(argv):
    D = WR.RES / argv[0]
    stem, seed = argv[1], int(argv[2])
    gated = len(argv) > 3 and argv[3] == "gated"
    L = T3.load(D, stem)
    k = json.loads((D / f"{stem}_keep.json").read_text(encoding="utf-8"))
    vis = k["visits"]
    z = np.load(D / f"{stem}_keep.npz")
    vdg = z["visit_counts_dg"]
    mpre, mpost = z["mf_pre"].astype(np.int64), z["mf_post"].astype(np.int64)
    G = 1 + max(int(g) for v in vis for g in v["groups"]) if any(v["groups"] for v in vis) else 1
    G = max(G, 9)
    grp_of = group_map(seed, G, vdg.shape[1])
    # per visit, per group of the visit: drive (N,)
    drive = {}
    for i, v in enumerate(vis):
        act = vdg[i] > 0
        for g in v["groups"]:
            sel = act[mpre] & (grp_of[mpre] == int(g))
            drive[(i, int(g))] = np.bincount(mpost[sel], minlength=N)[:N]
    # check: the logged DG cores sit at the top of their own group's drive
    log = json.loads((D / f"{stem}_run.json").read_text(encoding="utf-8"))["d36a"]["log"]
    plast = L["ev_vis"]
    ranks = []
    for n, rec in enumerate(log):
        i = plast[n]
        for grp in rec["groups"]:
            cells = np.asarray(grp.get("dg_cells", []), np.int64) - L["c0"]
            if len(cells) == 0 or (i, int(grp["g"])) not in drive:
                continue
            d = drive[(i, int(grp["g"]))]
            pct = (d[:, None] > d[cells][None, :]).sum(axis=0) / N      # share of cells with more drive
            ranks += pct.tolist()
    check = {"median_top_share": round(float(np.median(ranks)), 4), "frac_in_top10": round(float(np.mean(np.array(ranks) <= 0.10)), 3)}
    print("group-map check", check)
    # per visit: total drive top 5% (the 23b DG tag) and the argmax group per cell
    tv, t_win, mem_vis, any_win = L["tv"], L["t_win"], L["mem_vis"], L["any_win"]
    jit = np.random.default_rng([115, 18])
    top5, best_g, best_d, second_d = {}, {}, {}, {}
    for i, v in enumerate(vis):
        gs = [int(g) for g in v["groups"]]
        if not gs:
            continue
        M = np.stack([drive[(i, g)] for g in gs])                     # (len(gs), N)
        tot = np.bincount(mpost[(vdg[i] > 0)[mpre]], minlength=N)[:N] + jit.random(N) * 0.5
        top5[i] = tot >= np.quantile(tot, 1 - TOP_P / 100.0)
        o = np.argsort(-M, axis=0)
        best_g[i] = np.asarray(gs)[o[0]]
        best_d[i] = M[o[0], np.arange(N)]
        second_d[i] = M[o[1], np.arange(N)] if len(gs) > 1 else np.zeros(N)
    ever_top = np.zeros(N, bool)
    for i in top5:
        for g in vis[i]["groups"]:
            d = drive[(i, int(g))]
            ever_top |= d >= np.quantile(d, 1 - TOP_P / 100.0) if d.max() > 0 else False

    def eng(q, n):
        return any(0.0 <= t_win[n] - t_win[m] <= TAU_P for m in any_win.get(q, ()))

    def dgtag(q, n, g, P):
        return any(0.0 <= t_win[n] - tv[i] and top5.get(i, np.zeros(N, bool))[q] for i in mem_vis.get((g, P), ()))

    def argmax_ok(q, n, g, P, K):
        for i in mem_vis.get((g, P), ()):
            if tv[i] > t_win[n] or i not in best_g:
                continue
            if best_g[i][q] == g and best_d[i][q] >= K and best_d[i][q] > second_d[i][q]:
                return True
        return False

    # 24a: classify wrong raises
    cls = {"other_group_same_window": 0, "shared": 0, "never_driven": 0, "other": 0}
    n_mp = np.zeros(N, int)
    for kk, cells in k["ref"].items():
        n_mp[np.asarray(cells, np.int64)] += 1
    for q, evs, is_right, grp in L["raised"]:
        if is_right:
            continue
        c = "other"
        for n, g, P in evs:
            i = plast[n]
            if i in best_g and best_g[i][q] != g and best_d[i][q] > drive.get((i, g), np.zeros(N))[q]:
                c = "other_group_same_window"
                break
        if c == "other":
            if n_mp[q] >= 2:
                c = "shared"
            elif not ever_top[q]:
                c = "never_driven"
        cls[c] += 1
    wrong_total = sum(cls.values())
    res = {"run": f"{argv[0]}/{stem}", "gated": gated, "check": check,
           "wrong_raises": wrong_total, "right_raises": sum(1 for x in L["raised"] if x[2]),
           "leak_classes": {c: [v, round(v / max(wrong_total, 1), 3)] for c, v in cls.items()}, "argmax": {}}
    print("24a", res["leak_classes"], "wrong", wrong_total, "right", res["right_raises"])
    # 24b: argmax gate (+ engram), alone or on top of the 23b DG tag
    import os
    ks = tuple(int(x) for x in os.environ.get("DG5_K", "1,2,3,4").split(","))   # declared K 1 to 4; DG5_K sets exploratory values
    for K in ks:
        right = kept = 0
        gs = {g: [0, 0] for g in WR.GROUPS}
        for q, evs, is_right, grp in L["raised"]:
            ok = False
            for n, g, P in evs:
                if argmax_ok(q, n, g, P, K) and eng(q, n) and (not gated or dgtag(q, n, g, P)):
                    ok = True
                    break
            if is_right:
                right += 1
                kept += ok
            else:
                gs[grp][0] += 1
                gs[grp][1] += not ok
        wrong = sum(v[0] for v in gs.values())
        r = {"block": round(sum(v[1] for v in gs.values()) / max(wrong, 1), 3), "kept": round(kept / max(right, 1), 3),
             "per_group_block": {g: round(v[1] / v[0], 3) if v[0] else None for g, v in gs.items()}}
        res["argmax"][K] = r
        print("24b K", K, r["block"], r["kept"], "PASS" if r["block"] >= (0.8 if gated else 0.9) and r["kept"] >= 0.9 else "")
    (D / ("dg_tag5.json" if "DG5_K" not in os.environ else "dg_tag5_explore.json")).write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
