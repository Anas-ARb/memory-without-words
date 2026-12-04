"""Item 48 early look (reviewer Item 48 (2), declared in audits/2026-11-13_item48_declared.md), run on the server during Stage 1.
    python -m a0.trip48 g2 <job dir> <seed> <world> <IL dir> <IL tag>
Prints the job's G2 (core off-place / IL) per test memory (as a0.trip47d, any world). Exit 0 if danger <= 1.4, 2 if danger > 1.4.
The wave stops when ANY of w1170 s117, w1170 s119, w1001 s128 exits 2 (reviewer's wording).
"""
from __future__ import annotations

import glob
import json
import pickle
import sys
from pathlib import Path

from a0 import tc_eval as TE
from cpm import world as W

ROOT = Path(__file__).resolve().parents[1]
LIMIT = 1.4


def main(argv):
    d, s, wid, ild, iltag = Path(argv[1]), int(argv[2]), int(argv[3]), Path(argv[4]), argv[5]
    # safe: the project's own PC-built world file (results/worlds, sha256 in its manifest)
    w = pickle.loads((ROOT / "results" / "worlds" / f"w{wid}.pkl").read_bytes())
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    mem = {n: sorted({m.place for m in vis if n in m.events}) for n in TE.TEST}
    st = Path(glob.glob(str(d / f"*_s{s}_run.json"))[0]).name[: -len("_run.json")]
    tag = st[len("r6a_q10_q5_q6_a36_"):-len(f"_s{s}")]
    ref = TE.offplace(*TE.load(ild, iltag, s), mem)
    m = TE.offplace(*TE.load(d, tag, s), mem)
    g2 = {q: round(m[q]["core_offplace_hz"] / ref[q]["core_offplace_hz"], 3) for q in TE.TEST}
    print(json.dumps({"check": "g2", "dir": str(d), "world": wid, "seed": s, "G2": g2, "danger_over": g2["danger"] > LIMIT}))
    return 2 if g2["danger"] > LIMIT else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
