"""Recall readout on existing files (owner 2026-11-03), report only. Guard probes (out["probes"], tag guard_place) cue every
place at the end of every lived day with no event on, and store per-cell CA3 counts and each event group's reader rate
(ev_hz: the event cells, driven by CA3 through w_ca3_ev). A memory is an (event group, place) pair met in a visit.

A36 (core = the memory's D36a plateau cells, from the scheduler log): on the probe days at or after the plateau, at the
memory's place, the core's mean CA3 count against (a) the same core at other places that day, (b) the memory's non-core
ensemble cells at that place. Readers: ev_hz[g] at the memory's place against ev_hz[g] at the other places that day (both
arms; in ON-C the memories come from the world schedule).

    python -m a0.a36_recall
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "results" / "a36_cloud" / "full" / "a36"
SEEDS = (115, 116, 117, 118)


def world_memories():
    sys.path.insert(0, str(ROOT))
    from a0 import world_ship
    world_ship.install()
    from cpm import world as W
    w = W.build(1)
    gi = {g: i for i, g in enumerate(W.GROUPS)}
    mem = {}
    for m in w["moments"]:
        if m.dwell_min >= W.MIN_VISIT_MIN:
            for e in m.events:
                if e in gi:
                    mem.setdefault((gi[e], m.place), m.day)       # first day the memory is met
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and any(e in gi for e in m.events)
           and not ("sleep" in m.events and m.place == w["home"])]
    return mem, [m.day for m in vis]


def probes_by_day(r):
    out = {}
    for p in r["probes"]:
        if p["tag"] == "guard_place":
            out.setdefault(p["day"], {})[p["place"]] = p
    return out


def reader_rows(r, mem):
    G = probes_by_day(r)
    rows = []
    for (g, P), d0 in mem.items():
        for d in range(d0, 5):
            if d not in G or P not in G[d]:
                continue
            here = G[d][P]["ev_hz"][g]
            others = [G[d][q]["ev_hz"][g] for q in G[d] if q != P]
            rows.append({"g": g, "place": P, "day": d, "first_day": d0, "reader_here": here, "reader_elsewhere": float(np.mean(others))})
    return rows


def main():
    mem, vis_days = world_memories()
    res = {"memories": len(mem), "A36": {}, "ON-C": {}}
    for s in SEEDS:
        r = json.loads((D / f"r6a_q10_q5_q6_a36_s{s}_run.json").read_text(encoding="utf-8"))
        G = probes_by_day(r)
        ens = [np.asarray(e) for e in r["ev_ensembles"]]
        core = {}
        for rec, d in zip(r["d36a"]["log"], vis_days):
            for g in rec["groups"]:
                hit = np.asarray(g["hit"], bool)
                if hit.any():
                    k = (g["g"], rec["place"])
                    core.setdefault(k, {"cells": set(), "day": d})
                    core[k]["cells"] |= set(ens[g["g"]][hit].tolist())
        crow = []
        for (g, P), v in core.items():
            cells = np.array(sorted(v["cells"]))
            non = np.setdiff1d(ens[g], cells)
            for d in range(v["day"], 5):
                if d not in G or P not in G[d]:
                    continue
                ca3 = {q: np.asarray(G[d][q]["ca3"], float) for q in G[d]}
                crow.append({"g": g, "place": P, "day": d, "n_core": len(cells), "core_here": float(ca3[P][cells].mean()),
                             "core_elsewhere": float(np.mean([ca3[q][cells].mean() for q in ca3 if q != P])),
                             "noncore_here": float(ca3[P][non].mean())})
        rr = reader_rows(r, mem)
        res["A36"][str(s)] = {"core_rows": crow, "reader_rows": rr}
        rc = json.loads((D / f"r6a_q10_q5_q6_s{s}_run.json").read_text(encoding="utf-8"))
        res["ON-C"][str(s)] = {"reader_rows": reader_rows(rc, mem)}
    (ROOT / "results" / "a36_recall.json").write_text(json.dumps(res, indent=1), encoding="utf-8")

    def summ(rows, a, b):
        x = np.array([q[a] for q in rows])
        y = np.array([q[b] for q in rows])
        return {"n": len(rows), a: float(x.mean()), b: float(y.mean()), "share_a_gt_b": float(np.mean(x > y))}
    print("memories met in the world schedule (all days):", len(mem))
    for s in SEEDS:
        A = res["A36"][str(s)]
        print(s, "A36 core vs elsewhere", summ(A["core_rows"], "core_here", "core_elsewhere"),
              "core vs noncore", summ(A["core_rows"], "core_here", "noncore_here"))
        print(s, "A36 readers", summ(A["reader_rows"], "reader_here", "reader_elsewhere"),
              "| ON-C readers", summ(res["ON-C"][str(s)]["reader_rows"], "reader_here", "reader_elsewhere"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
