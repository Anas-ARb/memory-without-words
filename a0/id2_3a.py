"""Identity tests 2 (slow cell tag) and 3a (random dendritic branches), owner 2026-11-07, audits/2026-11-07_id2_3a_result.md. Read-only on the w1a logs.
    python -m a0.id2_3a [folder, default w1a]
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
from a0.id1b import auc  # noqa: E402

FOLDER = sys.argv[1] if len(sys.argv) > 1 else "w1a"
TAG = "r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_tcs3_nzig_c30_cap12_s115"
TAU_H, NB, BSEED = 3.0, 8, 20261107


def event_hours(k, world=1001):
    # safe: w<world>.pkl is the project's own PC-built world (a0/world_ship.py, a0/world_repeat.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((ROOT / "results" / "worlds" / f"w{int(world)}.pkl").read_bytes())
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    j, out = 0, []
    for e in k["events"]:
        while not (vis[j].place == e["place"] and vis[j].day == e["day"] and any(x in W.GROUPS for x in vis[j].events)):
            j += 1
        out.append(vis[j].t / 3600.0)
        j += 1
    return np.array(out)


def main():
    base = ROOT / "results" / FOLDER
    d = np.load(base / "local_est_raises_s115.npz")
    k = json.loads((base / f"{TAG}_keep.json").read_text(encoding="utf-8"))
    run = json.loads((base / f"{TAG}_run.json").read_text(encoding="utf-8"))
    z = np.load(base / f"{TAG}_keep.npz")
    ens = [np.asarray(e) for e in k["ens"]]
    log = run["d36a"]["log"]
    th = event_hours(k)
    assert len(th) == len(log)
    plat = [set().union(*[set(ens[int(g["g"])][np.asarray(g["hit"], bool)].tolist()) for g in rec["groups"]]) for rec in log]
    cat, ev, pre, post = d["cat"], d["ev"].astype(np.int64), d["pre"].astype(np.int64), d["post"].astype(np.int64)
    own = cat == "same_memory_core"
    negs = {"within_visit": cat == "same_visit_memory", "across_visits": (cat == "own_other_place") | (cat == "other_core")}
    res = {"folder": FOLDER, "n": {"own": int(own.sum()), **{q: int(v.sum()) for q, v in negs.items()}}, "event_hours": [round(float(x), 2) for x in th]}

    # test 2: per-cell plateau times
    times = {}
    for e, cells in enumerate(plat):
        for c in cells:
            times.setdefault(c, []).append((e, th[e]))
    T_incl, T_prior = np.zeros(len(ev)), np.zeros(len(ev))
    for i, (e, p) in enumerate(zip(ev.tolist(), pre.tolist())):
        for (j, tj) in times.get(p, ()):
            if j <= e:
                wgt = np.exp(-(th[e] - tj) / TAU_H)
                T_incl[i] += wgt
                if j < e:
                    T_prior[i] += wgt
    res["test2"] = {"auc": {q: {"incl_now": round(auc(T_incl[own], T_incl[m]), 3), "prior_only": round(auc(T_prior[own], T_prior[m]), 3)} for q, m in negs.items()},
                    "share_nonzero": {q: {"own": round(float((T_incl[own] > 0).mean()), 3), "neg": round(float((T_incl[m] > 0).mean()), 3)} for q, m in negs.items()}}
    res["test2"]["killed"] = bool(max(res["test2"]["auc"]["across_visits"].values()) < 0.6)

    # test 3a: random branch per set-3 synapse id
    syn = z["syn"].astype(np.int64)
    rng = np.random.default_rng(BSEED)
    sid = z["s3_id"].astype(np.int64)
    br_all = rng.integers(0, NB, len(sid))
    br = br_all[np.searchsorted(sid, syn)]
    key_pb = (ev * 100000 + post) * NB + br
    key_p = ev * 100000 + post
    _, inv_pb, cnt_pb = np.unique(key_pb, return_inverse=True, return_counts=True)
    _, inv_p, cnt_p = np.unique(key_p, return_inverse=True, return_counts=True)
    n_co = cnt_pb[inv_pb].astype(float)
    n_norm = n_co / (cnt_p[inv_p] / NB)
    res["test3a"] = {"auc": {q: {"n_co": round(auc(n_co[own], n_co[m]), 3), "n_co_normalised": round(auc(n_norm[own], n_norm[m]), 3)} for q, m in negs.items()}}
    # busiest branch per (event, post): own share there against own share overall
    diffs = []
    order = np.argsort(inv_p, kind="stable")
    bounds = np.r_[0, np.cumsum(np.bincount(inv_p))]
    for a, b in zip(bounds[:-1], bounds[1:]):
        ix = order[a:b]
        if len(ix) < NB:
            continue
        cnts = np.bincount(br[ix], minlength=NB)
        top = ix[br[ix] == int(np.argmax(cnts))]
        diffs.append(float(own[top].mean() - own[ix].mean()))
    res["test3a"]["busiest_branch_own_share_minus_overall"] = {"mean": round(float(np.mean(diffs)), 4), "n_post_events": len(diffs)}
    res["test3a"]["killed"] = bool(max(v for q in res["test3a"]["auc"].values() for v in q.values()) < 0.6)
    (base / "id2_3a.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({q: v for q, v in res.items() if q != "event_hours"}, indent=1))


if __name__ == "__main__":
    main()
