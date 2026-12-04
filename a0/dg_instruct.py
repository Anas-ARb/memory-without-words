"""Item 19a (owner queue 2026-11-09 01:40, audits/2026-11-09_item19a_declared.md): DG-instructed plateau choice, log-only on the 18b run.
Per plastic window and event group g: the top N CA3 cells by drive from the active granule cells of group g (N = D36a's count), against the
D36a-schedule cores of the same run. [MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells]
    python -m a0.dg_instruct
"""
from __future__ import annotations

import itertools
import json

import numpy as np

from a0 import dg_tag2 as T
from cpm import world as W

N = 8000
WITHIN = False
FACTOR = 1.0


def own_groups(n_gc, seed, G):
    rk = np.random.default_rng([seed, 38])                 # cpm/circuit_d36._add_ev_dg, k = 1
    return np.array([int(np.nonzero(np.isin(np.arange(G), rk.choice(G, 1, replace=False)))[0][0]) for _ in range(n_gc)])


def jac(a, b):
    u = len(a | b)
    return len(a & b) / u if u else np.nan


def main(argv=()):
    global WITHIN
    WITHIN = "within" in argv
    global FACTOR
    FACTOR = float(next((a.split("=")[1] for a in argv if a.startswith("F=")), 1.0))
    k = json.loads((T.D / f"{T.STEM}_keep.json").read_text(encoding="utf-8"))
    run = json.loads((T.D / f"{T.STEM}_run.json").read_text(encoding="utf-8"))
    log = run["d36a"]["log"]
    z = np.load(T.D / f"{T.STEM}_keep.npz")
    vis = k["visits"]
    vdg = z["visit_counts_dg"]
    G = len(W.GROUPS)
    grp_of = own_groups(vdg.shape[1], int(run["circuit_seed"]), G)
    # check: group-g granule cells more active in visits with event g
    ratios = []
    for g in range(G):
        cells = grp_of == g
        on = [i for i, v in enumerate(vis) if g in v["groups"]]
        off = [i for i, v in enumerate(vis) if g not in v["groups"]]
        if on and off:
            ratios.append(float(vdg[on][:, cells].mean() / max(vdg[off][:, cells].mean(), 1e-9)))
    check = {"min_ratio": round(min(ratios), 2), "mean_ratio": round(float(np.mean(ratios)), 2), "pass": bool(min(ratios) > 2)}
    print("group rebuild check", check)
    if not check["pass"]:
        return
    mpre, mpost = z["mf_pre"].astype(np.int64), z["mf_post"].astype(np.int64)
    ens = {int(g): np.asarray(v) for g, v in (k["ens"].items() if isinstance(k["ens"], dict) else enumerate(k["ens"]))}
    plast = [i for i, v in enumerate(vis) if v["groups"]]
    jit = np.random.default_rng([115, 19]).random((len(log), G, N)) * 0.5
    d36_sets, dg_sets = [], []                             # per (window, g): (key, set)
    for n, rec in enumerate(log):
        i = plast[n]
        P = int(rec["place"])
        act = vdg[i] > 0
        for grp in rec["groups"]:
            g = int(grp["g"])
            hit = ens[g][np.asarray(grp["hit"], bool)]
            nn = int(round(FACTOR * len(hit)))           # Item 19b core-matched factor (1.0 = dose-matched, as 19a)
            if nn == 0:
                continue
            sel = act[mpre] & (grp_of[mpre] == g)
            drive = np.bincount(mpost[sel], minlength=N)[:N] + jit[n, g]
            if WITHIN:                                     # 19b form: choose within the group's event ensemble (keeps the harness's hit masks valid)
                top = ens[g][np.argsort(-drive[ens[g]])[:nn]]
            else:
                top = np.argsort(-drive)[:nn]
            d36_sets.append(((g, P), n, set(hit.tolist())))
            dg_sets.append(((g, P), n, set(top.tolist())))
    out = {"check": check}
    for name, S in (("d36a", d36_sets), ("dg", dg_sets)):
        cores = {}
        for key, n, s in S:
            cores.setdefault(key, set()).update(s)
        keys = sorted(cores)
        mix = [jac(cores[a], cores[b]) for a, b in itertools.combinations(keys, 2)]
        cnt = np.zeros(N, int)
        for s in cores.values():
            cnt[list(s)] += 1
        same = [jac(a[2], b[2]) for a, b in itertools.combinations(S, 2) if a[0] == b[0]]
        diff = [jac(a[2], b[2]) for a, b in itertools.combinations(S, 2) if a[0] != b[0]]
        growth = {}
        for mem, P in (("bite", 4), ("danger", 1)):
            key = (W.GROUPS.index(mem), P)
            acc, steps = set(), []
            for kk, n, s in S:
                if kk == key:
                    new = len(s - acc)
                    acc |= s
                    steps.append(new)
            growth[mem] = steps
        out[name] = {"core_bite4": len(cores.get((W.GROUPS.index("bite"), 4), ())), "core_danger1": len(cores.get((W.GROUPS.index("danger"), 1), ())),
                     "n_cores": len(keys), "mix_jaccard_mean": round(float(np.nanmean(mix)), 4), "share_in_2plus": round(float((cnt >= 2).mean()), 4),
                     "share_in_any": round(float((cnt >= 1).mean()), 4), "visit_jac_same": round(float(np.nanmean(same)), 4) if same else None,
                     "visit_jac_diff": round(float(np.nanmean(diff)), 4) if diff else None, "new_cells_per_visit": growth}
        print(name, out[name])
    a, b = out["d36a"], out["dg"]
    out["lines"] = {"A1": all(0.5 * a[x] <= b[x] <= 2 * a[x] for x in ("core_bite4", "core_danger1")),
                    "A2": b["mix_jaccard_mean"] <= a["mix_jaccard_mean"] + 0.05, "A3": b["share_in_2plus"] <= 1.5 * a["share_in_2plus"],
                    "A4": b["visit_jac_same"] >= 2 * b["visit_jac_diff"]}
    print("lines", out["lines"])
    (T.D / (("dg_instruct_within" if WITHIN else "dg_instruct") + (f"_F{FACTOR:g}" if FACTOR != 1.0 else "") + ".json")).write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")


if __name__ == "__main__":
    import sys
    main(sys.argv[1:])
