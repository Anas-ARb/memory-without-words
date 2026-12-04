"""Item 18d (owner queue 2026-11-09 01:10, audits/2026-11-09_item18d_declared.md): selective DG-made tags, log-only, on the 18b run.
Count threshold (>= k active granule inputs) and competition (top p% of CA3 cells by active granule input count per visit), scored as a0/dg_tag.py.
    python -m a0.dg_tag2
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from a0 import wrong_raises as WR

D = WR.RES / "i18/j2"
STEM = "r6a_q10_q5_q6_a36_cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_dge3_s115"
TAUS = {"30min": 1800.0, "6h": 21600.0, "1d": 86400.0, "unlimited": 1e12}
N, BIG = 8000, WR.BIG


def load():
    mom = WR.visit_times()
    k = json.loads((D / f"{STEM}_keep.json").read_text(encoding="utf-8"))
    log = json.loads((D / f"{STEM}_run.json").read_text(encoding="utf-8"))["d36a"]["log"]
    z = np.load(D / f"{STEM}_keep.npz")
    ens = {int(g): np.asarray(v) for g, v in (k["ens"].items() if isinstance(k["ens"], dict) else enumerate(k["ens"]))}
    vis = k["visits"]
    tv, j = [], 0
    for v in vis:
        while not (mom[j].place == v["place"] and mom[j].day == v["day"]):
            j += 1
        tv.append(mom[j].t)
        j += 1
    tv = np.array(tv, float)
    plast = [i for i, v in enumerate(vis) if v["groups"]]
    vdg = z["visit_counts_dg"]
    mpre, mpost = z["mf_pre"].astype(np.int64), z["mf_post"].astype(np.int64)
    n_in = np.stack([np.bincount(mpost[(vdg[i] > 0)[mpre]], minlength=N)[:N] for i in range(len(vis))])
    first, post_ev, win_cells, any_win = {}, {}, [], {}
    for n, rec in enumerate(log):
        P = int(rec["place"])
        cur = set()
        for grp in rec["groups"]:
            g = int(grp["g"])
            cells = ens[g][np.asarray(grp["hit"], bool)]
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
    strong = np.nonzero(z["w_s3"] > 1.5 * z["w_start"])[0]
    raised = []                                         # (q, right events, all events, is_right)
    for q, p in zip(z["s3_pre"][strong].astype(np.int64).tolist(), z["s3_post"][strong].astype(np.int64).tolist()):
        ev = post_ev.get(p)
        if not ev:
            continue
        right_ev = [(n, g, P) for n, g, P in ev if first[(g, P)][q] <= n]
        raised.append((q, right_ev if right_ev else ev, bool(right_ev)))
    vis_gp = [(int(v["place"]), set(int(g) for g in v["groups"])) for v in vis]
    return {"tv": tv, "t_win": tv[plast], "n_in": n_in, "raised": raised, "vis_gp": vis_gp, "ev_vis": plast}


def score(L, tagged):
    tv, t_win, vis_gp = L["tv"], L["t_win"], L["vis_gp"]
    # for each (g, P): visit indices of that memory
    mem_vis = {}
    for i, (pl, gs) in enumerate(vis_gp):
        for g in gs:
            mem_vis.setdefault((g, pl), []).append(i)
    out = {}
    for tau, T in TAUS.items():
        right = kept = wrong = blocked = 0
        for q, evs, is_right in L["raised"]:
            ok = False
            for n, g, P in evs:
                for i in mem_vis.get((g, P), ()):
                    if 0.0 <= t_win[n] - tv[i] <= T and tagged[i, q]:
                        ok = True
                        break
                if ok:
                    break
            if is_right:
                right += 1
                kept += ok
            else:
                wrong += 1
                blocked += not ok
        out[tau] = {"block": round(blocked / max(wrong, 1), 3), "kept": round(kept / max(right, 1), 3)}
    return out


def jaccards(L, tagged):
    vis_gp, ev = L["vis_gp"], L["ev_vis"]
    same, diff = [], []
    for a in range(len(ev)):
        for b in range(a + 1, len(ev)):
            i, j = ev[a], ev[b]
            u = np.sum(tagged[i] | tagged[j])
            jac = float(np.sum(tagged[i] & tagged[j]) / u) if u else np.nan
            (pi, gi), (pj, gj) = vis_gp[i], vis_gp[j]
            if pi == pj and gi == gj:
                same.append(jac)
            elif not (gi & gj):
                diff.append(jac)
    return round(float(np.nanmean(same)), 3) if same else None, round(float(np.nanmean(diff)), 3) if diff else None, len(same), len(diff)


def main():
    L = load()
    n_in = L["n_in"]
    ev = L["ev_vis"]
    res = {"count": {}, "top": {}}
    for k in (2, 4, 6, 8, 12):
        t = n_in >= k
        res["count"][k] = {"tagged_frac": round(float(t[ev].mean()), 4), **score(L, t)}
        print("count k", k, res["count"][k])
    jit = np.random.default_rng([115, 18]).random(n_in.shape) * 0.5
    for p in (2, 5, 10):
        t = np.zeros_like(n_in, bool)
        for i in range(n_in.shape[0]):
            x = n_in[i] + jit[i]
            t[i] = x >= np.quantile(x, 1 - p / 100.0)
        res["top"][p] = {"tagged_frac": round(float(t[ev].mean()), 4), **score(L, t)}
        res["top"][p]["jac_same_memory"], res["top"][p]["jac_diff_event"], ns, nd = jaccards(L, t)
        print("top p", p, res["top"][p], "pairs", ns, nd)
    for k in (4, 8, 12):
        t = n_in >= k
        a, b, ns, nd = jaccards(L, t)
        res["count"][k]["jac_same_memory"], res["count"][k]["jac_diff_event"] = a, b
    (D / "dg_tag2.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
