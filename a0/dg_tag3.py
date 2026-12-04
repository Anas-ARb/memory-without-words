"""Item 19c (owner queue 2026-11-09 03:05, audits/2026-11-09_item19c_declared.md): the DG-made tag, log-only, on the 19b gate-OFF runs, where the
plateau cells are DG-chosen (a0/dgi.py, grp["dg_cells"]). Same tag rules as 18d (a0/dg_tag2.py): count (>= k active granule inputs in the visit)
and competition (top p% of CA3 cells by active granule input count in the visit), the same scoring as 18b (a0/dg_tag.py): a plateau of p for
(g, P) at window n may raise q -> p only if q was tagged in a visit v at place P whose events include g, with 0 <= t_n - t_v <= tau.
Right and wrong raises and the 14a source groups as a0/wrong_raises.py. [MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells]
    python -m a0.dg_tag3 <folder under results> <file stem>
"""
from __future__ import annotations

import json
import sys

import numpy as np

from a0 import wrong_raises as WR

TAUS = {"30min": 1800.0, "1h": 3600.0, "6h": 21600.0, "1d": 86400.0, "unlimited": 1e12}
N = 8000


def load(D, stem):
    mom = WR.visit_times()
    k = json.loads((D / f"{stem}_keep.json").read_text(encoding="utf-8"))
    log = json.loads((D / f"{stem}_run.json").read_text(encoding="utf-8"))["d36a"]["log"]
    z = np.load(D / f"{stem}_keep.npz")
    vis = k["visits"]
    # CA3 offset: keep stores local ids (ref = DG cores minus c0), the log stores global ids
    glob, loc = {}, {kk: set(v) for kk, v in k["ref"].items()}
    for rec in log:
        for grp in rec["groups"]:
            glob.setdefault(f"{grp['g']}_{rec['place']}", set()).update(int(x) for x in grp.get("dg_cells", []))
    key = next(kk for kk in loc if loc[kk] and glob.get(kk))
    c0 = min(glob[key]) - min(loc[key])
    assert all({x - c0 for x in glob[kk]} == loc[kk] for kk in loc if glob.get(kk)), "DG cores in the log do not match keep's reference cores"
    tv, j = [], 0
    for v in vis:
        while not (mom[j].place == v["place"] and mom[j].day == v["day"]):
            j += 1
        tv.append(mom[j].t)
        j += 1
    tv = np.array(tv, float)
    plast = [i for i, v in enumerate(vis) if v["groups"]]
    assert len(plast) == len(log)
    vdg = z["visit_counts_dg"]
    mpre, mpost = z["mf_pre"].astype(np.int64), z["mf_post"].astype(np.int64)
    n_in = np.stack([np.bincount(mpost[(vdg[i] > 0)[mpre]], minlength=N)[:N] for i in range(len(vis))])
    first, post_ev, win_cells, any_win = {}, {}, [], {}
    BIG = WR.BIG
    for n, rec in enumerate(log):
        P = int(rec["place"])
        cur = set()
        for grp in rec["groups"]:
            g = int(grp["g"])
            cells = np.asarray(grp.get("dg_cells", []), np.int64) - c0
            f = first.setdefault((g, P), np.full(N, BIG, np.int64))
            f[cells] = np.minimum(f[cells], n)
            for c in cells.tolist():
                post_ev.setdefault(c, []).append((n, g, P))
                cur.add(c)
        win_cells.append(cur)
        for c in cur:
            any_win.setdefault(c, []).append(n)
    n_mp = np.zeros(N, int)
    for f in first.values():
        n_mp += f < BIG
    t_win = tv[plast]
    strong = np.nonzero(z["w_s3"] > 1.5 * z["w_start"])[0]
    raised = []                                          # (q, events, is_right, group)
    for q, p in zip(z["s3_pre"][strong].astype(np.int64).tolist(), z["s3_post"][strong].astype(np.int64).tolist()):
        ev = post_ev.get(p)
        if not ev:
            continue
        right_ev = [(n, g, P) for n, g, P in ev if first[(g, P)][q] <= n]
        if right_ev:
            raised.append((q, right_ev, True, "right"))
            continue
        qw = any_win.get(q, [])
        if any(q in win_cells[n] for n, _, _ in ev):
            grp = "same_window"
        elif any(first[(g, P)][q] < BIG for _, g, P in ev):
            grp = "same_memory_later"
        elif qw and any(abs(t_win[m] - t_win[n]) <= WR.NEAR_S for n, _, _ in ev for m in qw):
            grp = "near_in_time"
        elif n_mp[q] >= 2:
            grp = "shared_cell"
        elif n_mp[q] == 1:
            grp = "other_memory_far"
        else:
            grp = "never_tagged"
        raised.append((q, ev, False, grp))
    vis_gp = [(int(v["place"]), set(int(g) for g in v["groups"])) for v in vis]
    mem_vis = {}
    for i, (pl, gs) in enumerate(vis_gp):
        for g in gs:
            mem_vis.setdefault((g, pl), []).append(i)
    return {"tv": tv, "t_win": t_win, "n_in": n_in, "raised": raised, "mem_vis": mem_vis, "ev_vis": plast, "c0": int(c0), "any_win": any_win}


def score(L, tagged):
    tv, t_win, mem_vis = L["tv"], L["t_win"], L["mem_vis"]
    out = {}
    for tau, T in TAUS.items():
        right = kept = 0
        gs = {g: [0, 0] for g in WR.GROUPS}
        for q, evs, is_right, grp in L["raised"]:
            ok = any(0.0 <= t_win[n] - tv[i] <= T and tagged[i, q] for n, g, P in evs for i in mem_vis.get((g, P), ()))
            if is_right:
                right += 1
                kept += ok
            else:
                gs[grp][0] += 1
                gs[grp][1] += not ok
        wrong = sum(v[0] for v in gs.values())
        out[tau] = {"block": round(sum(v[1] for v in gs.values()) / max(wrong, 1), 3), "kept": round(kept / max(right, 1), 3),
                    "per_group_block": {g: round(v[1] / v[0], 3) if v[0] else None for g, v in gs.items()}}
    return out


def main(argv):
    D = WR.RES / argv[0]
    stem = argv[1]
    L = load(D, stem)
    n_in, ev = L["n_in"], L["ev_vis"]
    wrong_n = {g: sum(1 for x in L["raised"] if x[3] == g) for g in WR.GROUPS}
    res = {"run": f"{argv[0]}/{stem}", "c0": L["c0"], "right_raises": sum(1 for x in L["raised"] if x[2]), "wrong_raises": wrong_n,
           "dg_inputs_per_ca3_per_event_visit_mean": round(float(n_in[ev].mean()), 3), "count": {}, "top": {}}
    print({x: res[x] for x in ("run", "right_raises", "wrong_raises", "dg_inputs_per_ca3_per_event_visit_mean")})
    for k in (2, 4, 6, 8, 12):
        t = n_in >= k
        res["count"][k] = {"tagged_frac": round(float(t[ev].mean()), 4), **score(L, t)}
        print("count k", k, res["count"][k]["tagged_frac"], {tau: (v["block"], v["kept"]) for tau, v in res["count"][k].items() if tau != "tagged_frac"})
    jit = np.random.default_rng([115, 18]).random(n_in.shape) * 0.5
    for p in (2, 5, 10):
        t = np.zeros_like(n_in, bool)
        for i in range(n_in.shape[0]):
            x = n_in[i] + jit[i]
            t[i] = x >= np.quantile(x, 1 - p / 100.0)
        res["top"][p] = {"tagged_frac": round(float(t[ev].mean()), 4), **score(L, t)}
        print("top p", p, res["top"][p]["tagged_frac"], {tau: (v["block"], v["kept"]) for tau, v in res["top"][p].items() if tau != "tagged_frac"})
    best = max(((kind, kk, tau, v) for kind in ("count", "top") for kk, d in res[kind].items() for tau, v in d.items() if tau != "tagged_frac"),
               key=lambda x: (x[3]["kept"] >= 0.9, x[3]["block"]))
    res["best_with_kept_ge_0.9"] = {"rule": f"{best[0]} {best[1]}", "tau": best[2], **best[3]}
    res["line_pass"] = any(v["block"] >= 0.90 and v["kept"] >= 0.9 for kind in ("count", "top") for d in res[kind].values() for tau, v in d.items() if tau != "tagged_frac")
    print("best", res["best_with_kept_ge_0.9"], "pass", res["line_pass"])
    (D / "dg_tag3.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
