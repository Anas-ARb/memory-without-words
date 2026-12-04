"""FO evaluation (DEVIATIONS FO): origin of strong inputs from cued cells onto false and true fired cells, and strict vs association-adjusted scores.
Classes in order: bridge (cued cell in another core); another plateau (not a bridge, raises only in visits without the cued memory at its place); other (the rest).
    python -m a0.fcheck2_eval [seed]        # seed 115 reads FC for per-cell data and g1; other seeds read their own FO file, g66 only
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
from a0 import fcheck_eval as F, r34_eval as E  # noqa: E402

SEED = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 115
D = ROOT / "results" / ("fcheck2" if SEED == 115 else f"fcheck2_s{SEED}")


def cores(m):
    return {tuple(int(q) for q in k.split("_")): set(v) for k, v in m["ref"].items()}


def together(ref, g, P, vis):
    """Cores of the same memory at another place, or of a memory in one visit with the cued one."""
    name = W.GROUPS[g]
    out = set()
    with_mem = [q for q in vis if name in q.events]
    for (kg, kp), v in ref.items():
        if (kg, kp) != (g, P) and any(W.GROUPS[kg] in q.events and q.place == kp for q in with_mem):
            out.add((kg, kp))
    return out


def origin(z, ev, ref, g, P, cue, mask):
    """Strong synapses from cued cells onto cells in mask, by class."""
    pre, post, syn = z["st_pre"], z["st_post"], z["st_syn"]
    A = set(cue["A"].tolist())
    in_a = np.isin(pre, cue["A"])
    idx = np.nonzero(in_a & mask[post])[0]
    others = set().union(*[v for k, v in ref.items() if k != (g, P)])
    by_syn = {}
    for s, e in zip(z["log_syn"].tolist(), z["log_ev"].tolist()):
        by_syn.setdefault(s, []).append(e)
    t = dict.fromkeys(("bridge", "another_plateau", "other"), 0)
    cross = {}
    for i in idx.tolist():
        p, s = int(pre[i]), int(syn[i])
        es = by_syn.get(s, [])
        own = any(ev[e]["place"] == P and g in ev[e]["groups"] for e in es)
        nov = any(ev[e]["place"] is None for e in es)
        kind = "none_logged" if not es else "own_visit" if own else "no_visit" if nov else "other_visit"
        b = p in others
        cross[("bridge" if b else "core_only", kind)] = cross.get(("bridge" if b else "core_only", kind), 0) + 1
        t["bridge" if b else "another_plateau" if kind == "other_visit" else "other"] += 1
    n = len(idx)
    assert p in A if n else True
    return {"synapses": n, "cells": int(mask.sum()), "per_cell": round(n / max(1, int(mask.sum())), 2), "share": {k: round(v / max(1, n), 3) for k, v in t.items()}, "count": t, "cross": {f"{a}|{b}": v for (a, b), v in sorted(cross.items())}}


def scores(c, core_cells, excl):
    n = len(c["y"])
    core = np.zeros(n, bool)
    core[c["core"]] = True
    cue = np.zeros(n, bool)
    cue[c["A"]] = True
    y = c["y"] > 0
    false = ~core & y
    inside = int((core & (y | cue)).sum())
    ex = np.zeros(n, bool)
    ex[list(excl)] = True
    fs, fa = int(false.sum()), int((false & ~ex).sum())
    return {"recruited": round(float((c["y"][c["B"]] > c["base"][c["B"]]).mean()), 3), "inside": inside, "false_strict": fs, "false_adjusted": fa, "precision_strict": round(inside / max(1, inside + fs), 3), "precision_adjusted": round(inside / max(1, inside + fa), 3), "allowed_at_0.9": round(inside / 9.0, 1)}


def main():
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    z = np.load(D / "fo_g66.npz")
    fo = json.loads((D / "fo_g66.json").read_text(encoding="utf-8"))
    ev = fo["events"]
    tag = f"cfg66_{E.TAG}_c30_cap8_s{SEED}"
    a = json.loads((D / f"r6a_q10_q5_q6_a36_{tag}.json").read_text(encoding="utf-8"))
    b = json.loads((E.D / f"r6a_q10_q5_q6_a36_{tag}.json").read_text(encoding="utf-8"))
    res = {"identity_rows": sum(x == y for x, y in zip(a["cue30"]["rows"], b["cue30"]["rows"])), "raises_log_vs_tc": [int(len(z["log_syn"])), a["tc"]["drawn3"]], "cues": [], "scores": {}}
    if SEED == 115:
        fz, fm = F.load("g66")
        getc = lambda i, q=fz: F.cue(q, i)  # noqa: E731
        res["identity_spikes"] = [bool(np.array_equal(z["y"][k], fz[f"c{i}_y"])) for k, i in enumerate(q for q, x in enumerate(fm["meta"]) if x["drive"] == 0.75)]
    else:
        fz, fm = z, fo
        getc = lambda i, q=z: {k: q[f"c{i}_{k}"] for k in ("y", "base", "A", "B", "core")}  # noqa: E731
    ref = cores(fm)
    keep = [i for i, x in enumerate(fm["meta"]) if x["drive"] == 0.75]
    for i in keep:
        x, c = fm["meta"][i], getc(i)
        gr = F.groups(c)
        res["cues"].append({"memory": x["memory"], "rep": x["rep"], "false": origin(z, ev, ref, x["g"], x["P"], c, gr["false"]), "true_fired": origin(z, ev, ref, x["g"], x["P"], c, gr["true_fired"])})
    for cf in ("g66", "g1") if SEED == 115 else ("g66",):
        gz, gm = F.load(cf) if SEED == 115 else (z, fo)
        rows = []
        for i, x in enumerate(gm["meta"]):
            c = getc(i, gz)
            tk = together(ref, x["g"], x["P"], vis)
            excl = set().union(*[ref[k] for k in tk]) if tk else set()
            rows.append({"memory": x["memory"], "rep": x["rep"], "drive": x["drive"], **scores(c, ref, excl)})
        res["scores"][cf] = rows
    (D / "evaluate_fo.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({k: res.get(k) for k in ("identity_rows", "raises_log_vs_tc", "identity_spikes")}))
    for r in res["cues"]:
        print(r["memory"], r["rep"], "FALSE", r["false"]["per_cell"], r["false"]["share"], r["false"]["cross"])
        print("   TRUE", r["true_fired"]["per_cell"], r["true_fired"]["share"], r["true_fired"]["cross"])
    for cf, rows in res["scores"].items():
        for r in rows:
            print(cf, r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
