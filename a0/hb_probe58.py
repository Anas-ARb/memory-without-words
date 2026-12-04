"""Item 58 S0 check (scratch): run a d47 job and print the --hb hook counters (calls, cells above target, floor hits),
plus how many set-3 weights rose over the run. Optional 'raise' first arg: set 0.05% of set 3 to 10 x w_start right after
attach (a stand-in for learned raises), so the hook must act differently from the old rule."""
import sys
sys.path.insert(0, "D:/PP/cell-place-memory-a0")
import numpy as np  # noqa: E402
from a0 import hb as HB  # noqa: E402

RAISE = sys.argv[1] == "raise"
args = sys.argv[2:]
seen = []
_att = HB.attach


def attach(r):
    st = _att(r)
    c = r.c
    if RAISE:
        idx = np.flatnonzero(c.plastic == 3)
        pick = np.random.default_rng(58).choice(idx, size=int(0.0005 * idx.size), replace=False)
        c.w[pick] = 10.0 * float(np.median(c.w[idx]))
    seen.append((r, st, c.w[c.plastic == 3].copy()))
    return st


HB.attach = attach
from a0 import d47  # noqa: E402

sys.argv = ["d47", "job", *args]
try:
    d47.main()
except SystemExit:
    pass
for r, st, w_start in seen:
    c = r.c
    w = c.w[c.plastic == 3]
    print({"calls": st["calls"], "cells_above_target_calls": int(st["stats"][0]), "floor_hits": int(st["stats"][1]),
           "raise": RAISE, "w_s3_changed": int((w != w_start).sum())})
