"""Item 55 S0 cap check (scratch, not a model change): 1% run with every set-3 weight x12 (the learned maximum under --rp)
right after attach, so the cap binds. Prints the branch-spike totals (lean's atexit line). Run with and without --dend-cap."""
import sys
sys.path.insert(0, "D:/PP/cell-place-memory-a0")
from a0 import lean as LN  # noqa: E402

_att = LN.attach


def attach(r):
    out = _att(r)
    c = r.c
    import numpy as np
    m = c.plastic == 3
    c._dend["inv_ws"] = 1.0 / float(np.median(c.w[m]))   # w_start before the x12, as lean reads it in a real run
    idx = np.flatnonzero(m)
    pick = np.random.default_rng(55).choice(idx, size=max(1, int(0.0005 * idx.size)), replace=False)
    c.w[pick] *= 12.0                                   # 0.05% of set 3 at the learned maximum (Item 53: 664 of 3.65M)
    print("probe: set-3 weights x12, n", int(pick.size), "of", int(idx.size), flush=True)
    return out


LN.attach = attach
from a0 import d47  # noqa: E402

sys.argv = ["d47", "job", *sys.argv[1:]]
d47.main()
