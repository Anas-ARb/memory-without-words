"""Item 28a (owner queue 2026-11-09 17:35 / 18:30, audits/2026-11-09_item28a_declared.md): the mixed-K group-argmax rule, log-only. A raise
q -> p for p's plateau of group g at window n needs the group argmax of q to be g with at least K_p inputs, K_p = 5 if p's first plateau
ever is in window n (young), 6 otherwise (old); plus the DG tag (top 5%) and the engram tag (1 day), as a0/dg_tag5. Right raises are
split by the class of p in its memory (first-visit cell or later-visit cell). Rules compared: K5, K6, mixed. [MODEL-ASSUMPTION]
    python -m a0.dg_tag6 <folder under results> <file stem> <seed> [gated]
"""
from __future__ import annotations

import json
import sys

import numpy as np

from a0 import dg_tag3 as T3
from a0 import dg_tag5 as T5
from a0 import wrong_raises as WR

N = 8000
TAU_P = 86400.0
TOP_P = 5.0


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
    G = max(9, 1 + max((int(g) for v in vis for g in v["groups"]), default=0))
    grp_of = T5.group_map(seed, G, vdg.shape[1])
    log = json.loads((D / f"{stem}_run.json").read_text(encoding="utf-8"))["d36a"]["log"]
    c0, plast = L["c0"], L["ev_vis"]
    tv, t_win, mem_vis, any_win = L["tv"], L["t_win"], L["mem_vis"], L["any_win"]
    # per window: DG cells by (g, P), first window of each cell (any memory), visit rank of each cell in each memory
    first_any, first_mem, post_ev = {}, {}, {}
    for n, rec in enumerate(log):
        P = int(rec["place"])
        for grp in rec["groups"]:
            g = int(grp["g"])
            for c in (np.asarray(grp.get("dg_cells", []), np.int64) - c0).tolist():
                first_any.setdefault(c, n)
                first_mem.setdefault((g, P), {}).setdefault(c, n)
                post_ev.setdefault(c, []).append((n, g, P))
    first_win_of_mem = {key: min(d.values()) for key, d in first_mem.items()}
    # per visit: total-drive top 5% (DG tag), group argmax best / second
    jit = np.random.default_rng([115, 18])
    top5, best_g, best_d, second_d, drive = {}, {}, {}, {}, {}
    for i, v in enumerate(vis):
        gs = [int(g) for g in v["groups"]]
        if not gs:
            continue
        act = vdg[i] > 0
        M = np.stack([np.bincount(mpost[act[mpre] & (grp_of[mpre] == g)], minlength=N)[:N] for g in gs])
        tot = np.bincount(mpost[act[mpre]], minlength=N)[:N] + jit.random(N) * 0.5
        top5[i] = tot >= np.quantile(tot, 1 - TOP_P / 100.0)
        o = np.argsort(-M, axis=0)
        best_g[i], best_d[i] = np.asarray(gs)[o[0]], M[o[0], np.arange(N)]
        second_d[i] = M[o[1], np.arange(N)] if len(gs) > 1 else np.zeros(N)
    strong = np.nonzero(z["w_s3"] > 1.5 * z["w_start"])[0]
    pairs = list(zip(z["s3_pre"][strong].astype(np.int64).tolist(), z["s3_post"][strong].astype(np.int64).tolist()))

    def ok(q, n, g, P, K):
        if not any(0.0 <= t_win[n] - t_win[m] <= TAU_P for m in any_win.get(q, ())):
            return False
        for i in mem_vis.get((g, P), ()):
            if tv[i] > t_win[n] or i not in best_g:
                continue
            if gated and not top5[i][q]:
                continue
            if best_g[i][q] == g and best_d[i][q] >= K and best_d[i][q] > second_d[i][q]:
                return True
        return False

    rules = {"K5": lambda p, n: 5, "K6": lambda p, n: 6, "mixed": lambda p, n: 5 if first_any.get(p) == n else 6}
    res = {"run": f"{argv[0]}/{stem}", "gated": gated, "rules": {}}
    for name, kf in rules.items():
        kept = {"first": [0, 0], "later": [0, 0]}
        wrong = [0, 0]
        for q, p in pairs:
            ev = post_ev.get(p)
            if not ev:
                continue
            right_ev = [(n, g, P) for n, g, P in ev if first_mem[(g, P)].get(q, 10**9) <= n]
            if right_ev:
                n0, g0, P0 = right_ev[0]
                cls = "first" if first_mem[(g0, P0)][p] == first_win_of_mem[(g0, P0)] else "later"
                kept[cls][0] += 1
                kept[cls][1] += any(ok(q, n, g, P, kf(p, n)) for n, g, P in right_ev)
            else:
                wrong[0] += 1
                wrong[1] += not any(ok(q, n, g, P, kf(p, n)) for n, g, P in ev)
        r = {"kept_first": round(kept["first"][1] / max(kept["first"][0], 1), 3), "kept_later": round(kept["later"][1] / max(kept["later"][0], 1), 3),
             "n_first": kept["first"][0], "n_later": kept["later"][0], "block": round(wrong[1] / max(wrong[0], 1), 3), "n_wrong": wrong[0]}
        res["rules"][name] = r
        print(name, r)
    (D / "dg_tag6.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
