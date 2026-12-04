"""Where the loud CA3 tail comes from (owner 2026-11-03, report only). A36 seeds 115 to 118 (full run files):
1. visit templates (rate per cell at each place on its last visited day): the cells at or above 7 Hz (and 3 Hz) at a
   place, and the share of them that are that place's D36a plateau cells (any event group at that place, any day up to
   the template day), against the plateau cells' share of all cells;
2. by day: the guard probes (every place, end of each day, 300 ms, no event): the share of CA3 cells with at least 3
   spikes in the read (at least 10 Hz) and with at least 1 spike, days 1 to 4; and the visit-template shares grouped by
   the template's day.

    python -I a0/tail_vs_plateau.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "results" / "a36_cloud" / "full" / "a36"
SEEDS = (115, 116, 117, 118)


def world_days(n):
    sys.path.insert(0, str(ROOT))
    from a0 import world_ship
    world_ship.install()
    from cpm import world as W
    w = W.build(1)
    gi = set(W.GROUPS)
    days = [m.day for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and any(e in gi for e in m.events)
            and not ("sleep" in m.events and m.place == w["home"])]
    return days[:n]


def main():
    out = {}
    for s in SEEDS:
        r = json.loads((D / f"r6a_q10_q5_q6_a36_s{s}_run.json").read_text(encoding="utf-8"))
        ens = [np.asarray(e) for e in r["ev_ensembles"]]
        log = r["d36a"]["log"]
        days = world_days(len(log))
        plat = {}                                             # place -> {cell: first day}
        for rec, d in zip(log, days):
            for g in rec["groups"]:
                hit = np.asarray(g["hit"], bool)
                for cell in ens[g["g"]][hit].tolist():
                    plat.setdefault(rec["place"], {}).setdefault(cell, d)
        rows, byday = [], {}
        n_cells = len(next(iter(r["templates_ca3"].values()))["v"])
        for k, v in r["templates_ca3"].items():
            P, td = int(k), v["day"]
            rate = np.asarray(v["v"], float) / 5.8
            pc = np.array(sorted(c for c, d0 in plat.get(P, {}).items() if d0 <= td), dtype=int)
            is_p = np.zeros(n_cells, bool)
            if len(pc):
                is_p[pc] = True
            for thr in (3, 7):
                hi = rate >= thr
                rows.append({"place": P, "day": td, "thr": thr, "n_hi": int(hi.sum()), "n_hi_plateau": int((hi & is_p).sum()),
                             "n_plateau": int(is_p.sum())})
            b = byday.setdefault(str(td), {"ge3": [], "ge7": []})
            b["ge3"].append(float(np.mean(rate >= 3)))
            b["ge7"].append(float(np.mean(rate >= 7)))
        gp = {}
        for q in r["probes"]:
            if q["tag"] == "guard_place":
                c = np.asarray(q["ca3"])
                gp.setdefault(str(q["day"]), []).append((float(np.mean(c >= 3)), float(np.mean(c >= 1))))
        def share(thr):
            rr = [x for x in rows if x["thr"] == thr]
            return {"plateau_share_of_hi": sum(x["n_hi_plateau"] for x in rr) / max(sum(x["n_hi"] for x in rr), 1),
                    "plateau_share_of_all_cells": float(np.mean([x["n_plateau"] / n_cells for x in rr])),
                    "n_hi": sum(x["n_hi"] for x in rr)}
        out[str(s)] = {"ge7": share(7), "ge3": share(3),
                       "templates_by_day": {d: {"ge3": float(np.mean(v["ge3"])), "ge7": float(np.mean(v["ge7"])), "n_places": len(v["ge3"])} for d, v in sorted(byday.items())},
                       "guard_by_day": {d: {"share_ge3_spikes_300ms": float(np.mean([a for a, _ in v])), "share_active": float(np.mean([b for _, b in v]))} for d, v in sorted(gp.items())}}
    (ROOT / "results" / "tail_vs_plateau.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for s, v in out.items():
        print(s, "ge7:", {k: round(x, 4) if isinstance(x, float) else x for k, x in v["ge7"].items()},
              "ge3:", {k: round(x, 4) if isinstance(x, float) else x for k, x in v["ge3"].items()})
        print("   templates by day", {d: (round(x["ge3"], 4), round(x["ge7"], 4), x["n_places"]) for d, x in v["templates_by_day"].items()})
        print("   guard by day (>=3 spikes, active)", {d: (round(x["share_ge3_spikes_300ms"], 4), round(x["share_active"], 3)) for d, x in v["guard_by_day"].items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
