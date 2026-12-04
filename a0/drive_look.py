"""Post-hoc look (0 EUR, existing keep files, labelled post-hoc): recall scores at each probe CA3->CA3i drive on the 9 L1 reference seeds.
The recall test already repeats every cue at drive x1.5, 1.0, 0.75, 0.5 (a0/cue30.py). Prepares lever L-B (recall side); no line is scored here.
    python -m a0.drive_look <out json>
"""
from __future__ import annotations

import glob
import json
import math
import pickle
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from cpm import world as W  # noqa: E402
from a0 import fcheck2_eval as F2  # noqa: E402

REF = "results/ca3sel_45c_cloud/results/ca3sel_45c"
JOBS = [(f"ref_L1_{s}", 1001) for s in (119, 125, 126, 127, 128)] + [(f"ref_L1w_{s}", 1170) for s in (116, 117, 119, 120)]
KEYS = ("y", "base", "A", "B", "core")
Q = ("recruited", "precision_strict", "false_strict")


def vis(world):
    # safe: the project's own PC-built worlds (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((ROOT / "results" / "worlds" / f"w{world}.pkl").read_bytes())
    return [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]


def ms(x):
    return [round(float(np.mean(x)), 4), round(float(np.std(x, ddof=1) / math.sqrt(len(x))), 4), len(x)]


def main(out):
    per = {}
    for name, world in JOBS:
        kn = glob.glob(f"{REF}/{name}/*_keep.npz")[0]
        z = np.load(kn)
        k = json.load(open(kn[:-4] + ".json"))
        ref = F2.cores(k)
        V = vis(world)
        rows = {}
        for i, x in enumerate(k["meta"]):
            if x["f"] != 0.5:
                continue
            c = {q: z[f"c{i}_{q}"].astype(np.int64) for q in KEYS}
            tk = F2.together(ref, x["g"], x["P"], V)
            excl = set().union(*[ref[q] for q in tk]) if tk else set()
            s = F2.scores(c, ref, excl)
            rows.setdefault(str(x["drive"]), []).append(s)
        per[name] = {d: {q: float(np.mean([r[q] for r in v])) for q in Q} for d, v in rows.items()}
    drives = sorted({d for p in per.values() for d in p}, key=float)
    summ = {d: {q: ms([p[d][q] for p in per.values() if d in p]) for q in Q} for d in drives}
    diff = {d: {q: ms([p[d][q] - p["0.75"][q] for p in per.values() if d in p]) for q in Q} for d in drives if d != "0.75"}
    Path(out).write_text(json.dumps({"per_job": per, "summary": summ, "minus_0.75": diff}, indent=1), encoding="utf-8")
    print(json.dumps({"summary": summ, "minus_0.75": diff}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
