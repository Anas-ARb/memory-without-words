"""Item 14c approved form (owner queue 2026-11-08 21:10, audits/2026-11-08_item14c_taup_declared.md): own-plateau priming tag, log-only.
A raise q -> p at p's plateau window n passes only if q had a plateau (any memory) in a window m with 0 <= t_n - t_m <= tau_p.
Raised inputs, right/wrong and the 14a groups as in a0/wrong_raises.py.
    python -m a0.taup_sweep
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from a0 import wrong_raises as WR

TAUS = {"30min": 1800.0, "1h": 3600.0, "2h": 7200.0, "6h": 21600.0, "1d": 86400.0}


def one(D, tag, seed, mom):
    b = D / f"{WR.PRE}{tag}_s{seed}"
    k = json.loads(Path(f"{b}_keep.json").read_text(encoding="utf-8"))
    log = json.loads(Path(f"{b}_run.json").read_text(encoding="utf-8"))["d36a"]["log"]
    z = np.load(f"{b}_keep.npz")
    ens = {int(g): np.asarray(v) for g, v in (k["ens"].items() if isinstance(k["ens"], dict) else enumerate(k["ens"]))}
    vis = k["visits"]
    tv, j = [], 0
    for v in vis:
        while not (mom[j].place == v["place"] and mom[j].day == v["day"]):
            j += 1
        tv.append(mom[j].t)
        j += 1
    plast = [i for i, v in enumerate(vis) if v["groups"]]
    assert len(plast) == len(log)
    t_win = np.array([tv[i] for i in plast], float)
    N, BIG = 8000, WR.BIG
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
    pre, post = z["s3_pre"][strong].astype(np.int64), z["s3_post"][strong].astype(np.int64)
    cnt = {tau: {"right": 0, "right_kept": 0, **{g: [0, 0] for g in WR.GROUPS}} for tau in TAUS}

    def primed(q, n, tau):
        return any(0.0 <= t_win[n] - t_win[m] <= tau for m in any_win.get(q, ()))

    for q, p in zip(pre.tolist(), post.tolist()):
        ev = post_ev.get(p)
        if not ev:
            continue
        right_ev = [(n, g, P) for n, g, P in ev if first[(g, P)][q] <= n]
        if right_ev:
            for tau, T in TAUS.items():
                cnt[tau]["right"] += 1
                cnt[tau]["right_kept"] += int(any(primed(q, n, T) for n, _, _ in right_ev))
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
            cnt[tau][grp][1] += int(not any(primed(q, n, T) for n, _, _ in ev))   # blocked
    return cnt


def main():
    mom = WR.visit_times()
    res = {}
    for name, (D, tag, seeds) in WR.SETS.items():
        if name == "eps0":
            continue
        per = [one(D, tag, s, mom) for s in seeds if (D / f"{WR.PRE}{tag}_s{s}_keep.npz").exists()]
        res[name] = {}
        for tau in TAUS:
            right = sum(c[tau]["right"] for c in per)
            kept = sum(c[tau]["right_kept"] for c in per)
            gs = {g: [sum(c[tau][g][0] for c in per), sum(c[tau][g][1] for c in per)] for g in WR.GROUPS}
            wrong = sum(v[0] for v in gs.values())
            blocked = sum(v[1] for v in gs.values())
            res[name][tau] = {"block": round(blocked / wrong, 3) if wrong else None, "kept": round(kept / right, 3) if right else None,
                              "per_group_block": {g: round(v[1] / v[0], 3) if v[0] else None for g, v in gs.items()}, "wrong": wrong, "right": right}
            print(name, tau, "block", res[name][tau]["block"], "kept", res[name][tau]["kept"], res[name][tau]["per_group_block"])
    (WR.RES / "taup_sweep.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
