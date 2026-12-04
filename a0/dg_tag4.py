"""Item 19d (owner queue 2026-11-09 03:35, audits/2026-11-09_item19d_declared.md): the DG tag (top p%) combined with the engram tag (14c: q plateaued
within tau_p before) and the 14a epoch bound (blocks every wrong raise in the time-overlap groups, never a right one; an optimistic bound, not a
label-free rule). Log-only on the 19b gate-OFF runs; raises and groups as a0/dg_tag3.
    python -m a0.dg_tag4 <folder under results> <file stem>
"""
from __future__ import annotations

import json
import sys

import numpy as np

from a0 import dg_tag3 as T3
from a0 import wrong_raises as WR

TAU_DG = {"1d": 86400.0, "unlimited": 1e12}
TAU_P = 86400.0
EPOCH = {"same_window", "near_in_time"}


def run(L, tagged, T_dg, use_engram, use_epoch):
    tv, t_win, mem_vis, any_win = L["tv"], L["t_win"], L["mem_vis"], L["any_win"]
    right = kept = 0
    gs = {g: [0, 0] for g in WR.GROUPS}
    for q, evs, is_right, grp in L["raised"]:
        ok = False
        for n, g, P in evs:
            dg = any(0.0 <= t_win[n] - tv[i] <= T_dg and tagged[i, q] for i in mem_vis.get((g, P), ()))
            en = (not use_engram) or any(0.0 <= t_win[n] - t_win[m] <= TAU_P for m in any_win.get(q, ()))
            if dg and en:
                ok = True
                break
        if use_epoch and not is_right and grp in EPOCH:
            ok = False
        if is_right:
            right += 1
            kept += ok
        else:
            gs[grp][0] += 1
            gs[grp][1] += not ok
    wrong = sum(v[0] for v in gs.values())
    return {"block": round(sum(v[1] for v in gs.values()) / max(wrong, 1), 3), "kept": round(kept / max(right, 1), 3),
            "per_group_block": {g: round(v[1] / v[0], 3) if v[0] else None for g, v in gs.items()}}


def main(argv):
    D = WR.RES / argv[0]
    L = T3.load(D, argv[1])
    n_in = L["n_in"]
    jit = np.random.default_rng([115, 18]).random(n_in.shape) * 0.5
    arms = {"1_dg": (False, False), "2_dg_epoch": (False, True), "3_dg_engram": (True, False), "4_all": (True, True)}
    res = {"run": f"{argv[0]}/{argv[1]}", "arms": {}}
    for p in (3, 5, 8):
        t = np.zeros_like(n_in, bool)
        for i in range(n_in.shape[0]):
            x = n_in[i] + jit[i]
            t[i] = x >= np.quantile(x, 1 - p / 100.0)
        for a, (en, ep) in arms.items():
            for tn, T in TAU_DG.items():
                r = run(L, t, T, en, ep)
                res["arms"].setdefault(a, {})[f"top{p}_{tn}"] = r
                print(a, p, tn, r["block"], r["kept"], "PASS" if r["block"] >= 0.9 and r["kept"] >= 0.9 else "")
    res["pass"] = {a: [k for k, v in d.items() if v["block"] >= 0.9 and v["kept"] >= 0.9] for a, d in res["arms"].items()}
    print("pass", res["pass"])
    (D / "dg_tag4.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
