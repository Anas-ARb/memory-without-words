"""Do A36's plateau cells respond at their place? (owner 2026-11-03), report only. From the full A36 run files: each D36a
hit gives (cell, event group, place); out["templates_ca3"][place]["v"] is the mean CA3 spike count per visit window at
that place on its last visited day (cpm/run.py: visit windows only). Per plateau cell: its count at its plateau place,
against (a) its mean at the other templated places and (b) the non-plateau cells of the same ensemble at that place.
Caveat: templates are the last visit of each place, so a place whose last visit came before the plateau measures the
cell before learning; those pairs are reported separately.

    python -m a0.a36_cells
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "results" / "a36_cloud" / "full" / "a36"
SEEDS = (115, 116, 117, 118)


def main():
    res = {}
    for s in SEEDS:
        r = json.loads((D / f"r6a_q10_q5_q6_a36_s{s}_run.json").read_text(encoding="utf-8"))
        T = {int(k): np.asarray(v["v"], float) for k, v in r["templates_ca3"].items()}
        tday = {int(k): v["day"] for k, v in r["templates_ca3"].items()}
        ens = [np.asarray(e) for e in r["ev_ensembles"]]
        L = r["d36a"]["log"]
        rows = []
        for k, rec in enumerate(L):
            P = rec["place"]
            if P not in T:
                continue
            for g in rec["groups"]:
                e = ens[g["g"]]
                hit = np.asarray(g["hit"], bool)
                if not hit.any():
                    continue
                others = [p for p in T if p != P]
                for cell in e[hit]:
                    own = T[P][cell]
                    elsewhere = float(np.mean([T[p][cell] for p in others])) if others else np.nan
                    non = float(np.mean(T[P][e[~hit]]))
                    rows.append({"cell": int(cell), "g": g["g"], "place": P, "rec": k, "own": float(own),
                                 "elsewhere": elsewhere, "nonplateau_ens_at_place": non, "template_day": tday[P]})
        own = np.array([x["own"] for x in rows])
        els = np.array([x["elsewhere"] for x in rows])
        non = np.array([x["nonplateau_ens_at_place"] for x in rows])
        res[str(s)] = {"n_plateau_cells": len(rows), "own_mean": float(own.mean()), "elsewhere_mean": float(np.nanmean(els)),
                       "nonplateau_ens_at_place_mean": float(non.mean()),
                       "share_own_gt_elsewhere": float(np.mean(own > els)), "share_own_gt_nonplateau": float(np.mean(own > non)),
                       "median_own_over_nonplateau": float(np.median((own + 0.01) / (non + 0.01))), "rows": rows}
    (ROOT / "results" / "a36_cells.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for s, v in res.items():
        print(s, {k: round(x, 3) if isinstance(x, float) else x for k, x in v.items() if k != "rows"})
    return 0


if __name__ == "__main__":
    sys.exit(main())
