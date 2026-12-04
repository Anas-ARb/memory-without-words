"""Item 47a scorer (declared in audits/2026-11-12_item47a_declared.md). Which gate condition blocks the missed cells' A->B raises.
    python -m a0.score47a <out json> <wave dir>     (wave dir holds ref_L1_<s>/ and log_<s>/dgtlog_s<s>.npz)
"""
from __future__ import annotations

import glob
import json
import math
import sys
from pathlib import Path

import numpy as np

SEEDS = (119, 125, 126)
REF45 = "results/ca3sel_45c_cloud/results/ca3sel_45c"
COND = ("c1", "c2", "c3")


def ms(x):
    x = [v for v in x if v is not None and np.isfinite(v)]
    if not x:
        return None
    return [round(float(np.mean(x)), 4), round(float(np.std(x, ddof=1) / math.sqrt(len(x))), 4) if len(x) > 1 else float("nan"), len(x)]


def shares(fail):
    """fail: (n, 3) bool, a condition failed. Any-failure and sole-failure shares among blocked checks."""
    n = len(fail)
    if n == 0:
        return None
    sole = fail & (fail.sum(1, keepdims=True) == 1)
    return {"n_blocked": int(n), **{f"any_{c}": float(fail[:, i].mean()) for i, c in enumerate(COND)},
            **{f"sole_{c}": float(sole[:, i].mean()) for i, c in enumerate(COND)}}


def seed(W, s):
    kn = glob.glob(f"{W}/ref_L1_{s}/*_keep.npz")[0]
    z = np.load(kn)
    k = json.load(open(kn[:-4] + ".json"))
    same = None
    old = glob.glob(f"{REF45}/ref_L1_{s}/*_keep.npz")
    if old:
        o = np.load(old[0])
        same = all(np.array_equal(z[q], o[q]) for q in z.files) and set(z.files) == set(o.files)
    L = np.load(f"{W}/log_{s}/dgtlog_s{s}.npz")
    a3 = int(L["ca3_start"])
    pre, post = L["pre"].astype(np.int64) - a3, L["post"].astype(np.int64) - a3
    g, P, ok = L["g"].astype(np.int64), L["P"].astype(np.int64), L["ok"]
    fail = ~np.column_stack([L["c1"], L["c2"], L["c3"]])
    blk = ~ok
    out = {"keep_identical_to_45c_ref": same, "n_checks_hit": int(len(ok)), "all_blocked": shares(fail[blk])}
    miss_f, rec_f = [], []
    for i, x in enumerate(k["meta"]):
        if x["f"] != 0.5 or x["drive"] != 0.75:
            continue
        y, base = z[f"c{i}_y"].astype(np.int64), z[f"c{i}_base"].astype(np.int64)
        A, B = z[f"c{i}_A"].astype(np.int64), z[f"c{i}_B"].astype(np.int64)
        isA = np.zeros(8000, bool); isA[A] = True
        miss = np.zeros(8000, bool); miss[B[y[B] <= base[B]]] = True
        rec = np.zeros(8000, bool); rec[B[y[B] > base[B]]] = True
        inA = (pre >= 0) & (pre < 8000)
        inB = (post >= 0) & (post < 8000)
        m0 = blk & inA & inB & (g == int(x["g"])) & (P == int(x["P"]))
        m0[m0] = isA[pre[m0]]
        mm, mr = m0.copy(), m0.copy()
        mm[mm] = miss[post[mm]]
        mr[mr] = rec[post[mr]]
        miss_f.append(fail[mm]); rec_f.append(fail[mr])
    out["missed"] = shares(np.vstack(miss_f)) if miss_f else None
    out["recalled"] = shares(np.vstack(rec_f)) if rec_f else None
    return out


def main(o, W):
    per, err = {}, {}
    for s in SEEDS:
        try:
            per[str(s)] = seed(W, s)
        except Exception as e:  # reported, never hidden
            err[str(s)] = repr(e)
    summ = {}
    for grp in ("missed", "recalled", "all_blocked"):
        summ[grp] = {q: ms([p[grp][q] for p in per.values() if p.get(grp)]) for q in
                     [f"any_{c}" for c in COND] + [f"sole_{c}" for c in COND] + ["n_blocked"]}
    elig = [c for c in COND if summ["missed"][f"any_{c}"] and summ["missed"][f"any_{c}"][0] - 2 * summ["missed"][f"any_{c}"][1] > 0.5]
    named = max(elig, key=lambda c: summ["missed"][f"sole_{c}"][0]) if elig else None
    res = {"per_seed": per, "errors": err, "summary": summ, "eligible": elig, "named": named,
           "names": {"c1": "top-5% DG tag", "c2": "group argmax K6", "c3": "engram tag (1 day)"}}
    Path(o).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({"summary": summ, "eligible": elig, "named": named, "errors": err,
                      "identical": {s: p.get("keep_identical_to_45c_ref") for s, p in per.items()}}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
