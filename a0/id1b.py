"""Identity test 1b proxy (owner 2026-11-07, audits/2026-11-07_id1b_result.md): AUC of plateau-centred firing measures, own-memory pre against same-visit
other-memory pre, on the per-raise dump of a0/local_est.py (w1a, seed 115). Read-only.
    python -m a0.id1b [folder, default w1a]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FOLDER = sys.argv[1] if len(sys.argv) > 1 else "w1a"


def auc(pos, neg):
    x = np.concatenate([pos, neg]).astype(float)
    order = np.argsort(x, kind="mergesort")
    rk = np.empty(len(x))
    xs = x[order]
    i = 0
    while i < len(xs):                                   # average ranks for ties
        j = i
        while j + 1 < len(xs) and xs[j + 1] == xs[i]:
            j += 1
        rk[order[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    n1, n0 = len(pos), len(neg)
    return float((rk[:n1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)) if n1 and n0 else float("nan")


def main():
    d = np.load(ROOT / "results" / FOLDER / "local_est_raises_s115.npz")
    cat, day = d["cat"], d["day"]
    meas = {"w50": d["w50"].astype(float), "w142": d["w142"].astype(float), "near": d["near"].astype(float),
            "conc_w50_over_w1000": d["w50"] / np.maximum(d["w1000"], 1).astype(float)}
    out = {"folder": FOLDER, "n": {}, "auc": {}}
    for lab, sel in (("all_days", np.ones(len(cat), bool)), ("days_2_5", day >= 2)):
        own, oth = sel & (cat == "same_memory_core"), sel & (cat == "same_visit_memory")
        out["n"][lab] = {"own": int(own.sum()), "same_visit_other": int(oth.sum())}
        out["auc"][lab] = {k: round(auc(v[own], v[oth]), 3) for k, v in meas.items()}
        out.setdefault("medians", {})[lab] = {k: [float(np.median(v[own])), float(np.median(v[oth]))] for k, v in meas.items()}
    best = max(out["auc"]["all_days"].values())
    out["best_auc_all_days"] = best
    out["proxy_killed"] = bool(all(a < 0.6 for lab in out["auc"] for a in out["auc"][lab].values()))
    (ROOT / "results" / FOLDER / "id1b.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
