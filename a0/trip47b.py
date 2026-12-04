"""Item 47b tripwires (declared in audits/2026-11-12_item47b_declared.md), run on the server during the wave.
  python -m a0.trip47b day3 <on job log> <ref job log>   exit 0 ok (CA3 day-3 rate on/ref >= 0.60), 2 tripped, 3 not yet available
  python -m a0.trip47b rec <job dir> <world id> <seed>   exit 0 ok (recruited >= 0.40 and strict >= 0.88), 1 tripped
Prints one json line either way.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from a0.trip45d import main as day3_main


def main(argv):
    if argv[0] == "day3":
        return day3_main(argv)
    if argv[0] == "rec":
        d, wid, s = Path(argv[1]), int(argv[2]), int(argv[3])
        sys.argv = ["k44", "/dev/null", str(d.parent)]
        from a0 import k44
        o = k44.one(d, wid, s, k44.world(wid))
        trip = o["recruited"] < 0.40 or o["strict"] < 0.88
        print(json.dumps({"check": "rec", "dir": str(d), "recruited": o["recruited"], "strict": o["strict"], "tripped": trip}))
        return 1 if trip else 0
    raise SystemExit("usage: day3 <on log> <ref log> | rec <dir> <world> <seed>")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
