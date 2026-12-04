"""What drives model CA3 at a place (owner 2026-11-03, report only, no run beyond building the circuit). A36 base, seed 115:
build the circuit, count per CA3 cell its EC inputs active at a place (the encoder's 60 active cells at 40 Hz) and its DG
inputs active in that place's day-1 guard probe (DG cell with at least 1 spike), and relate them to whether the CA3 cell
fired in that probe (at least 1 spike in the 300 ms read). Also in-degree by source and the probe's DG and CA3i activity.

    python -I a0/ca3_drive.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def main():
    from a0 import world_ship
    world_ship.install()
    from a0 import d36 as D36, d47 as P
    from cpm import world as W, encoder as E
    from cpm.circuit_d36 import D36Circuit
    D36.RT.RouteCircuit = D36Circuit
    p, _ = D36.R.load_cand()
    p = dict(p, d37_set1_pstdp_off=True, q10_set4_static=True, **P.Q56, **P.d36a_fields())
    r = D36.D36Runner(W.build(1), p, 115)
    c = r.c
    sl = {k: slice(*c.sl[k]) for k in ("ec", "dg", "ca3", "ca3i")}
    n3 = sl["ca3"].stop - sl["ca3"].start
    post3 = (c.post >= sl["ca3"].start) & (c.post < sl["ca3"].stop)
    indeg = {}
    for k in ("ec", "dg", "ca3", "ca3i", "ev", "eli"):
        if k not in c.sl:
            continue
        s = slice(*c.sl[k])
        m = post3 & (c.pre >= s.start) & (c.pre < s.stop) & c.enabled
        cnt = np.bincount(c.post[m] - sl["ca3"].start, minlength=n3)
        w = c.w[m]
        indeg[k] = {"mean": float(cnt.mean()), "sd": float(cnt.std()), "w_mean_mV": float(w.mean()) if len(w) else None}
    run = json.loads((ROOT / "results" / "a36_cloud" / "full" / "a36" / "r6a_q10_q5_q6_a36_s115_run.json").read_text(encoding="utf-8"))
    probes = [q for q in run["probes"] if q["tag"] == "guard_place" and q["day"] == 1]
    mec = post3 & (c.pre >= sl["ec"].start) & (c.pre < sl["ec"].stop)
    mdg = post3 & (c.pre >= sl["dg"].start) & (c.pre < sl["dg"].stop)
    rows = []
    for q in probes:
        R = r.R[q["place"]]
        act_ec = np.nonzero(R > E.REST_HZ)[0] + sl["ec"].start
        ec_in = np.bincount(c.post[mec & np.isin(c.pre, act_ec)] - sl["ca3"].start, minlength=n3)
        dgc = np.asarray(q["dg"])
        act_dg = np.nonzero(dgc >= 1)[0] + sl["dg"].start
        dg_in = np.bincount(c.post[mdg & np.isin(c.pre, act_dg)] - sl["ca3"].start, minlength=n3)
        fired = np.asarray(q["ca3"]) >= 1
        rows.append({"place": q["place"], "ca3_active": float(fired.mean()), "dg_active": float((dgc >= 1).mean()),
                     "ec_active_cells": int(len(act_ec)), "ec_in_mean": float(ec_in.mean()),
                     "p_fire_by_ec_in": {str(k): [float(fired[ec_in == k].mean()) if np.any(ec_in == k) else None, int(np.sum(ec_in == k))] for k in range(0, 21, 2)},
                     "p_fire_dg_in_0": float(fired[dg_in == 0].mean()), "p_fire_dg_in_ge1": float(fired[dg_in >= 1].mean()) if np.any(dg_in >= 1) else None,
                     "share_dg_in_ge1": float(np.mean(dg_in >= 1)), "ca3i_hz": q["lay"]["ca3i"], "dg_hz": q["lay"]["dg"]})
    agg = {"ca3_active_mean": float(np.mean([x["ca3_active"] for x in rows])), "dg_active_mean": float(np.mean([x["dg_active"] for x in rows])),
           "share_ca3_with_active_dg_input": float(np.mean([x["share_dg_in_ge1"] for x in rows])),
           "p_fire_no_dg_input": float(np.mean([x["p_fire_dg_in_0"] for x in rows])),
           "p_fire_with_dg_input": float(np.nanmean([x["p_fire_dg_in_ge1"] if x["p_fire_dg_in_ge1"] is not None else np.nan for x in rows])),
           "ec_in_mean": float(np.mean([x["ec_in_mean"] for x in rows]))}
    fire_by_ec = {}
    for k in range(0, 21, 2):
        v = [x["p_fire_by_ec_in"][str(k)] for x in rows if x["p_fire_by_ec_in"][str(k)][0] is not None]
        if v:
            fire_by_ec[str(k)] = [float(np.average([a for a, _ in v], weights=[n for _, n in v])), int(sum(n for _, n in v))]
    out = {"indegree_onto_ca3": indeg, "summary": agg, "p_fire_by_active_ec_inputs": fire_by_ec, "per_place": rows,
           "pop": {k: int(c.sl[k][1] - c.sl[k][0]) for k in ("ec", "dg", "dgi", "ca3", "ca3i")}}
    (ROOT / "results" / "ca3_drive.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "per_place"}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
