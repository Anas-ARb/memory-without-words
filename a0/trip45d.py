"""Item 45d CA3-collapse tripwires (declared in audits/ca3_lateral_inhibition_design_note.md), run on the server during the wave.
  python -m a0.trip45d day3 <on job log> <ref job log>   exit 0 ok (CA3 day-3 rate on/ref >= 0.60), 2 tripped, 3 not yet available
  python -m a0.trip45d rec <job dir> <world id> <seed>   exit 0 ok (recruited >= 0.40), 1 tripped
Prints one json line either way.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path


def day_rate(log, day=3):
    for line in Path(log).read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith('{"day": %d,' % day):
            try:
                return float(json.loads(line)["ca3"])
            except Exception:
                return None
    return None


def main(argv):
    if argv[0] == "day3":
        a, b = day_rate(argv[1]), day_rate(argv[2])
        if a is None or b is None or b <= 0:
            print(json.dumps({"check": "day3", "on": a, "ref": b, "state": "not yet"}))
            return 3
        r = a / b
        print(json.dumps({"check": "day3", "on": a, "ref": b, "ratio": r, "tripped": r < 0.60}))
        return 2 if r < 0.60 else 0
    if argv[0] == "rec":
        d, wid, s = Path(argv[1]), int(argv[2]), int(argv[3])
        sys.argv = ["k44", "/dev/null", str(d.parent)]
        from a0 import k44
        o = k44.one(d, wid, s, k44.world(wid))
        print(json.dumps({"check": "rec", "dir": str(d), "recruited": o["recruited"], "strict": o["strict"], "tripped": o["recruited"] < 0.40}))
        return 1 if o["recruited"] < 0.40 else 0
    raise SystemExit("usage: day3 <on log> <ref log> | rec <dir> <world> <seed>")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
