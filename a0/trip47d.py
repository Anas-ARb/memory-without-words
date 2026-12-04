"""Item 47d early stop (reviewer 47d (3), declared in audits/2026-11-13_item47d_declared.md), run on the server during the wave.
    python -m a0.trip47d g2 <job dir> <seed> <IL dir> <IL tag>
Prints the job's G2 (core off-place / IL) per test memory on world 1001 (as a0.score47c.g12). Exit 0 if danger <= 1.4, 2 if danger > 1.4.
The wave stops only when BOTH w1001 s119 and s128 exit 2 (then 15 of 18 cannot be reached in practice: 47c failed 6 with these two).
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
    d, s, ild, iltag = Path(argv[1]), int(argv[2]), Path(argv[3]), argv[4]
    # safe: the project's own PC-built world file (results/worlds, sha256 in its manifest)
    w = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    mem = {n: sorted({m.place for m in vis if n in m.events}) for n in TE.TEST}
    st = Path(glob.glob(str(d / f"*_s{s}_run.json"))[0]).name[: -len("_run.json")]
    tag = st[len("r6a_q10_q5_q6_a36_"):-len(f"_s{s}")]
    ref = TE.offplace(*TE.load(ild, iltag, s), mem)
    m = TE.offplace(*TE.load(d, tag, s), mem)
    g2 = {q: round(m[q]["core_offplace_hz"] / ref[q]["core_offplace_hz"], 3) for q in TE.TEST}
    print(json.dumps({"check": "g2", "dir": str(d), "seed": s, "G2": g2, "danger_over": g2["danger"] > LIMIT}))
    return 2 if g2["danger"] > LIMIT else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
