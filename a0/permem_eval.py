"""Per-memory recruited and strict precision at one drive, per seed group, for one or more exact draws (owner 2026-11-07, D50X summary).
    python -m a0.permem_eval <folder under results> <cf, e.g. cfg66d50> <tag[,tag...]> [drive, default 0.75]
Each tag is one exact draw (e.g. w1001_d5_pc1_rp_il_tcs3 or w1001_d5_pc1_rp_il_tcs3_ns1); the mean over the draws is reported beside each draw.
"""
from __future__ import annotations

import json
import sys

import numpy as np

A = sys.argv[1:]
FOLDER, CF, TAGS = A[0], A[1], A[2].split(",")
DR = float(A[3]) if len(A) > 3 else 0.75
sys.argv = [sys.argv[0], FOLDER, TAGS[0], "_mm", CF]
from a0 import mg12_eval as M  # noqa: E402

vis = M.world_vis()
out = {"folder": FOLDER, "cf": CF, "drive": DR, "draws": {}}
for tag in TAGS:
    M.TAG = tag
    res = {}
    for gname, seeds in (("115_118", M.BASE), ("119_122", M.EXTRA)):
        rows = [r for s in seeds for r in M.scores(CF, s, vis) if r["drive"] == DR]
        res[gname] = {}
        for mem in sorted({r["memory"] for r in rows}):
            per_seed = [float(np.mean([r["recruited"] for r in rows if r["memory"] == mem and r["seed"] == s])) for s in seeds]
            prec = [float(np.mean([r["precision_strict"] for r in rows if r["memory"] == mem and r["seed"] == s])) for s in seeds]
            res[gname][mem] = {"recruited": round(float(np.mean(per_seed)), 3), "recruited_by_seed": [round(v, 2) for v in per_seed],
                               "precision_strict": round(float(np.mean(prec)), 3)}
    out["draws"][tag] = res
if len(TAGS) > 1:
    mean = {}
    for g in out["draws"][TAGS[0]]:
        mean[g] = {m: {q: round(float(np.mean([out["draws"][t][g][m][q] for t in TAGS])), 3) for q in ("recruited", "precision_strict")} for m in out["draws"][TAGS[0]][g]}
    out["mean_of_draws"] = mean
p = M.D / f"permem_{CF}.json"
p.write_text(json.dumps(out, indent=1), encoding="utf-8")
print(json.dumps(out.get("mean_of_draws") or out["draws"][TAGS[0]], indent=1))
