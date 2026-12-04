"""Item 14a (owner queue 2026-11-08, audits/2026-11-08_item14a_wrong_raises_declared.md): where the wrong-memory raises come from. Log-only, saved files.
    python -m a0.wrong_raises
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from cpm import world as W  # noqa: E402

RES = ROOT / "results"
PRE = "r6a_q10_q5_q6_a36_"
SETS = {
    "eps0": (RES / "leak_cloud/full/leak", "cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_mm_lk0", (115, 116, 117, 118)),
    "eps0.25": (RES / "leak_cloud/full/leak", "cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_mm_lk0.25", (115, 116, 117, 118)),
    "eps0.5": (RES / "leak_cloud/full/leak", "cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_mm_lk0.5", (115, 116, 117, 118)),
    "nogate_cfg66": (RES / "w1c", "cfg66_w1001_d5_pc1_rp_il_tcs3_nzig_c30_cap12", (115, 116, 117)),
}
GROUPS = ("same_window", "same_memory_later", "near_in_time", "shared_cell", "other_memory_far", "never_tagged")
NEAR_S = 6 * 3600.0
BIG = 10 ** 9


def visit_times():
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((RES / "worlds" / "w1001.pkl").read_bytes())
    return [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]


def one(D, tag, seed, mom):
    b = D / f"{PRE}{tag}_s{seed}"
    k = json.loads(Path(f"{b}_keep.json").read_text(encoding="utf-8"))
    log = json.loads(Path(f"{b}_run.json").read_text(encoding="utf-8"))["d36a"]["log"]
    z = np.load(f"{b}_keep.npz")
    ens = {int(g): np.asarray(v) for g, v in (k["ens"].items() if isinstance(k["ens"], dict) else enumerate(k["ens"]))}
    vis = k["visits"]
    tv, j = [], 0                                 # visit start times: walk the moments in order as a0/g2_split.durations does (sleep moments are not visits)
    for v in vis:
        while not (mom[j].place == v["place"] and mom[j].day == v["day"]):
            j += 1
        tv.append(mom[j].t)                       # absolute seconds from the start of day 1
        j += 1
    plast = [i for i, v in enumerate(vis) if v["groups"]]
    assert len(plast) == len(log) and all(vis[i]["place"] == rec["place"] for i, rec in zip(plast, log)), "log windows do not match visits"
    t_win = np.array([tv[i] for i in plast], float)
    N = 8000
    first = {}                                    # (g, P) -> first window index each cell was tagged
    post_ev = {}                                  # cell -> list of (n, g, P)
    win_cells = []                                # per window: set of cells that plateaued (any memory)
    any_win = {}                                  # cell -> windows with a plateau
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
    cnt = {g: 0 for g in GROUPS}
    cnt.update(right=0, post_no_plateau=0)
    for q, p in zip(pre.tolist(), post.tolist()):
        ev = post_ev.get(p)
        if not ev:
            cnt["post_no_plateau"] += 1
            continue
        if any(first[(g, P)][q] <= n for n, g, P in ev):
            cnt["right"] += 1
            continue
        qw = any_win.get(q, [])
        if any(q in win_cells[n] for n, _, _ in ev):
            grp = "same_window"
        elif any(first[(g, P)][q] < BIG for _, g, P in ev):
            grp = "same_memory_later"
        elif qw and any(abs(t_win[m] - t_win[n]) <= NEAR_S for n, _, _ in ev for m in qw):
            grp = "near_in_time"
        elif n_mp[q] >= 2:
            grp = "shared_cell"
        elif n_mp[q] == 1:
            grp = "other_memory_far"
        else:
            grp = "never_tagged"
        cnt[grp] += 1
    return cnt


def main():
    mom = visit_times()
    res = {}
    for name, (D, tag, seeds) in SETS.items():
        per = [one(D, tag, s, mom) for s in seeds if (D / f"{PRE}{tag}_s{s}_keep.npz").exists()]
        tot = {k: int(sum(c[k] for c in per)) for k in per[0]}
        wrong = sum(tot[g] for g in GROUPS)
        q6 = wrong + tot["right"]
        res[name] = {"n_seeds": len(per), "counts": tot, "wrong_share_of_q6b_raised": round(wrong / q6, 4) if q6 else None,
                     "shares_of_wrong": {g: round(tot[g] / wrong, 3) if wrong else None for g in GROUPS},
                     "time_overlap_share": round((tot["same_window"] + tot["near_in_time"]) / wrong, 3) if wrong else None}
        print(name, json.dumps(res[name]))
    (RES / "wrong_raises.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
