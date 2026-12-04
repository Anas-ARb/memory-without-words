"""Item 59 (a) (reviewer 18 Nov 23:30): the Item 49 route diagnostic (a0/g2_cause49.py, unchanged) on w1170 s117 with the
Item 58 se + hb run added as an arm, beside L1 (ref) and se. Saved files only, 0 EUR.
    python -m a0.g2_cause59 <out json>
"""
from __future__ import annotations

import sys
from pathlib import Path

OUT = sys.argv[1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import g2_cause49 as C  # noqa: E402

HB = ROOT / "results" / "hb_58_pc" / "se_hb_117"
_arm_dirs = C.arm_dirs


def arm_dirs(wid, s):
    out, ild, iltag = _arm_dirs(wid, s)
    out = {k: v for k, v in out.items() if k in ("ref", "se")}
    out["se_hb"] = HB
    return out, ild, iltag


C.CASES = [(1170, 117)]
C.arm_dirs = arm_dirs

if __name__ == "__main__":
    C.main(OUT)
