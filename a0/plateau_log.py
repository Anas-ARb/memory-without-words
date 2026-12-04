"""Plateau proxy from existing files (owner 2026-11-03), report only. Per-cell plateau counts were not saved before the
2026-11-03 counter (a0/d45.py HN1 "ca3_plateaus"). In this base the plateau trigger is D18's threshold
(cpm/circuit_d18.py line 141, thr at line 177): only CA3 cells with set-2 (event-cell) inputs can plateau, and those are the
event-ensemble cells (out["ev_ensembles"] in the full run files; the 1% smoke confirmed 255 of 255 plateau cells in an
ensemble). One plateau per cell per visit window (line 218), whenever its event inputs reach the threshold.

From option A (ON) seeds 115 to 118 and the B, F, N arms: per day, the share of the top 1% (whole-session HN1 rate) that
are ensemble cells; the median rate percentile of ensemble cells; and, from the world schedule, how many of each day's
event groups were already met on day 1 (their ensembles were plateau-capable on day 1).

    python -m a0.plateau_log
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
ARMS = {"ON": ("d47a", "r6a_q10_q5_q6"), "B": ("frz", "r6a_q10_q5_q6_frzbtsp"), "F": ("frz", "r6a_q10_q5_q6_frzall"),
        "N": ("frzn", "r6a_q10_q5_q6_frznorm")}
SEEDS = (115, 116, 117, 118)


def main():
    from a0 import world_ship
    world_ship.install()
    from cpm import world as W
    w = W.build(1)
    gi = {g: i for i, g in enumerate(W.GROUPS)}
    groups_by_day = {}
    for m in w["moments"]:
        if m.dwell_min >= W.MIN_VISIT_MIN:
            groups_by_day.setdefault(m.day, set()).update(gi[e] for e in m.events if e in gi)
    sched = {str(d): {"groups": sorted(groups_by_day.get(d, set())),
                      "already_met_day1": len(groups_by_day.get(d, set()) & groups_by_day.get(1, set())),
                      "n_groups": len(groups_by_day.get(d, set()))} for d in (1, 2, 3, 4)}
    res = {"schedule": sched, "arms": {}}
    for arm, (folder, pre) in ARMS.items():
        res["arms"][arm] = {}
        for s in SEEDS:
            full = ROOT / "results" / f"{folder}_cloud" / "full" / folder / f"{pre}_s{s}_run.json"
            hn = ROOT / "results" / f"{folder}_cloud" / "results" / folder / f"{pre}_s{s}_percell.npz"
            ens = set(c for e in json.loads(full.read_text(encoding="utf-8"))["ev_ensembles"] for c in e)
            z = np.load(hn)
            n = z["ca3_wake"].shape[1]
            is_ens = np.zeros(n, bool)
            is_ens[list(ens)] = True
            rows = {}
            for i, d in enumerate(z["days"].tolist()):
                c = z["ca3_wake"][i] + z["ca3_sleep"][i] + z["ca3_probe"][i]
                top = np.argsort(c)[::-1][: n // 100]
                pct = np.argsort(np.argsort(c)) / (n - 1)
                rows[str(d)] = {"top1_share_ensemble": float(is_ens[top].mean()),
                                "ensemble_median_rate_percentile": float(np.median(pct[is_ens])),
                                "ensemble_share_of_spikes": float(c[is_ens].sum() / c.sum())}
            res["arms"][arm][str(s)] = {"n_ensemble_cells": int(is_ens.sum()), "days": rows}
    (ROOT / "results" / "plateau_proxy.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(sched))
    for arm in res["arms"]:
        for k in ("top1_share_ensemble", "ensemble_median_rate_percentile", "ensemble_share_of_spikes"):
            v = [[round(res["arms"][arm][s]["days"][d][k], 3) for d in ("1", "2", "3", "4")] for s in res["arms"][arm]]
            print(arm, k, v)
    print("ensemble cells", {s: res["arms"]["ON"][s]["n_ensemble_cells"] for s in res["arms"]["ON"]})
    return 0


if __name__ == "__main__":
    sys.exit(main())
