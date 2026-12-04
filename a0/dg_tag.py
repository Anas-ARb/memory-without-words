"""Item 18b (owner queue 2026-11-09, audits/2026-11-09_item18_declared.md): the DG-made tag, scored log-only as Item 14c.
CA3 cell q is tagged in visit v if >= 2 different granule cells that reach it (mossy wiring) fired >= 1 spike in v. A plateau of p for (g, P) at
window n may raise q -> p only if q was tagged in a visit v at place P whose events include g, with 0 <= t_n - t_v <= tau_t.
Raised inputs, right/wrong and the 14a groups as a0/wrong_raises.py. [MODEL-ASSUMPTION: LEC-like event input]
    python -m a0.dg_tag [folder under results] [file stem]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from a0 import wrong_raises as WR

TAUS = {"30min": 1800.0, "1h": 3600.0, "2h": 7200.0, "6h": 21600.0, "1d": 86400.0, "unlimited": 1e12}


def main(argv):
    D = WR.RES / (argv[0] if argv else "i18/j2")
    stem = argv[1] if len(argv) > 1 else "r6a_q10_q5_q6_a36_cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_dge3_s115"
    mom = WR.visit_times()
    k = json.loads((D / f"{stem}_keep.json").read_text(encoding="utf-8"))
    log = json.loads((D / f"{stem}_run.json").read_text(encoding="utf-8"))["d36a"]["log"]
    z = np.load(D / f"{stem}_keep.npz")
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
    assert len(plast) == len(log)
    t_win = tv[plast]
    N, BIG = 8000, WR.BIG
    # DG tag per visit
    vdg = z["visit_counts_dg"]
    mpre, mpost = z["mf_pre"].astype(np.int64), z["mf_post"].astype(np.int64)
    tagged = np.zeros((len(vis), N), bool)
    n_in = np.zeros((len(vis), N), np.int32)
    for i in range(len(vis)):
        act = vdg[i] > 0
        n_in[i] = np.bincount(mpost[act[mpre]], minlength=N)[:N]
        tagged[i] = n_in[i] >= 2
    # oracle tags and post plateau events (as 14a)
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
    vis_gp = [(int(v["place"]), set(int(g) for g in v["groups"])) for v in vis]

    def passes(q, n, g, P, tau):
        t = t_win[n]
        for i, (pl, gs) in enumerate(vis_gp):
            if pl == P and g in gs and 0.0 <= t - tv[i] <= tau and tagged[i, q]:
                return True
        return False

    strong = np.nonzero(z["w_s3"] > 1.5 * z["w_start"])[0]
    pre, post = z["s3_pre"][strong].astype(np.int64), z["s3_post"][strong].astype(np.int64)
    cnt = {tau: {"right": 0, "kept": 0, **{gname: [0, 0] for gname in WR.GROUPS}} for tau in TAUS}
    right_pre_tagged_ever, right_n = 0, 0
    for q, p in zip(pre.tolist(), post.tolist()):
        ev = post_ev.get(p)
        if not ev:
            continue
        right_ev = [(n, g, P) for n, g, P in ev if first[(g, P)][q] <= n]
        if right_ev:
            right_n += 1
            right_pre_tagged_ever += int(tagged[:, q].any())
            for tau, T in TAUS.items():
                cnt[tau]["right"] += 1
                cnt[tau]["kept"] += int(any(passes(q, n, g, P, T) for n, g, P in right_ev))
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
        for tau, T in TAUS.items():
            cnt[tau][grp][0] += 1
            cnt[tau][grp][1] += int(not any(passes(q, n, g, P, T) for n, g, P in ev))
    ev_vis = [i for i, v in enumerate(vis) if v["groups"]]
    res = {"dg_inputs_per_ca3_per_event_visit_mean": round(float(n_in[ev_vis].mean()), 3),
           "tagged_share_per_event_visit": round(float(tagged[ev_vis].mean()), 4),
           "right_raises": right_n, "right_pre_tagged_in_any_visit": round(right_pre_tagged_ever / max(right_n, 1), 3), "taus": {}}
    for tau in TAUS:
        gs = {g: cnt[tau][g] for g in WR.GROUPS}
        wrong = sum(v[0] for v in gs.values())
        blocked = sum(v[1] for v in gs.values())
        res["taus"][tau] = {"block": round(blocked / wrong, 3) if wrong else None, "kept": round(cnt[tau]["kept"] / cnt[tau]["right"], 3) if cnt[tau]["right"] else None,
                            "wrong": wrong, "per_group_block": {g: round(v[1] / v[0], 3) if v[0] else None for g, v in gs.items()}}
        print(tau, res["taus"][tau])
    print({x: res[x] for x in res if x != "taus"})
    (D / "dg_tag.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
