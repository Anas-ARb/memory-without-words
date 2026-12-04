"""FC post-hoc tables (not in the declared rule; exploratory, one seed). Who the false cells are: cores by co-occurrence with the cued memory in world 1001,
and how far EC drive at the memory's place would separate true from false if it were present (the probe has place off).
    python -m a0.fcheck_post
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
from a0 import fcheck_eval as F  # noqa: E402


def main():
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    res = {"groups": list(W.GROUPS), "cues": {}}
    for cf in ("g66", "g1"):
        z, m = F.load(cf)
        out = []
        for i, x in enumerate(m["meta"]):
            if x["drive"] != 0.75:
                continue
            c, g, P = F.cue(z, i), x["g"], x["P"]
            gr = F.groups(c)
            name = W.GROUPS[g]
            with_mem = [q for q in vis if name in q.events]
            A, core = set(c["A"].tolist()), set(c["core"].tolist())
            fired = np.nonzero(gr["false"])[0]
            rows, cooc_cells, other_cells = [], set(), set()
            for k, v in m["ref"].items():
                kg, kp = (int(q) for q in k.split("_"))
                if kg == g and kp == P:
                    continue
                s = set(v) - core
                same_moment = sum(W.GROUPS[kg] in q.events and q.place == kp for q in with_mem)        # the core's own group and place, in a moment with the cued memory
                same_group = kg == g
                same_place = kp == P
                (cooc_cells if same_moment else other_cells).update(s)
                rows.append({"core": f"{W.GROUPS[kg]}@{kp}", "n_noncore": len(s), "fired": int(gr["false"][list(s)].sum()) if s else 0, "cued_in_it": len(A & set(v)), "shared_with_test_core": len(core & set(v)),
                             "together_visits": same_moment, "same_group": same_group, "same_place": same_place})
            rows.sort(key=lambda r: -r["fired"])
            only_other = other_cells - cooc_cells
            f = set(fired.tolist())
            t = np.arange(len(c["y"]))
            sep = {}
            mask_nc = np.ones(len(t), bool)
            mask_nc[c["core"]] = False
            tab = F.table(z, c, P)
            B = c["B"]
            zd, ze = tab["dose"] / max(tab["dose"][B].std(), 1e-9), tab["ec_here"] / max(tab["ec_here"][B].std(), 1e-9)
            for a in (0.0, 0.25, 0.5, 0.75, 1.0):
                s = a * zd + (1 - a) * ze
                th = np.sort(s[B])[len(B) // 2]
                sep[str(a)] = int(((s >= th) & mask_nc).sum())
            out.append({"memory": x["memory"], "rep": x["rep"], "n_core": len(core), "false": len(f), "cooc_noncore_cells": len(cooc_cells), "cooc_fired": len(f & cooc_cells), "other_core_cells": len(only_other), "other_fired": len(f & only_other),
                        "cued_in_any_other_core": len(A & set().union(*[set(v) for k, v in m["ref"].items() if k != f"{g}_{P}"])), "n_cued": len(A), "top": rows[:8], "noncore_over_if_dose_weight_a": sep})
        res["cues"][cf] = out
    (F.D / "post_fc.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(res["groups"])
    for cf in res["cues"]:
        for r in res["cues"][cf]:
            print(cf, r["memory"], r["rep"], "core", r["n_core"], "false", r["false"], "cooc", r["cooc_fired"], "of", r["cooc_noncore_cells"], "other", r["other_fired"], "of", r["other_core_cells"], "cued in other core", r["cued_in_any_other_core"], "of", r["n_cued"], "sep", r["noncore_over_if_dose_weight_a"])
    for r in res["cues"]["g66"][::2]:
        print(r["memory"])
        for q in r["top"]:
            print("  ", q)
    return 0


if __name__ == "__main__":
    sys.exit(main())
