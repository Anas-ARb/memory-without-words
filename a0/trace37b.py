"""Item 37b: does changing only CA3 -> CA1 weights change CA3 spikes in the base kernel? (shared noise stream test)
Two identical circuits; in B the CA3 -> CA1 weights are x1.6 after a warm-up. Then compare CA3 rasters (rec is CA3 only) and CA1 counts.
Control: the same change with noise_mv 0 (noise draws still made, but scaled by 0) and with the change below CA1 threshold effect."""
import copy
import sys

sys.path.insert(0, "D:/PP/cell-place-memory-a0")
import numpy as np  # noqa: E402
from cpm import circuit as C  # noqa: E402


def make():
    c = C.Circuit(100, 2, C.default_params(), 7)
    e0, e1 = c.sl["ec"]
    c.set_place(np.where(np.arange(e1 - e0) < 40, 60.0, 5.0))
    c.set_events([0])
    return c


for noise in (None, 0.0):
    a = make()
    a.run(500, plastic=False, noise_mv=noise)
    b = copy.deepcopy(a)
    s6 = np.nonzero((b.pre >= b.sl["ca3"][0]) & (b.pre < b.sl["ca3"][1]) & (b.post >= b.sl["ca1"][0]) & (b.post < b.sl["ca1"][1]))[0]
    b.w[s6] *= 1.6
    ca, ra = a.run(2000, plastic=False, record=True, noise_mv=noise)
    cb, rb = b.run(2000, plastic=False, record=True, noise_mv=noise)
    c1 = slice(*a.sl["ca1"])
    dif3 = np.nonzero((ra != rb).any(1))[0]
    print({"noise": "default" if noise is None else noise, "set6": len(s6),
           "ca1_spikes_a_b": [int(ca[c1].sum()), int(cb[c1].sum())],
           "ca3_spikes_a_b": [int(ra.sum()), int(rb.sum())],
           "ca3_rows_differ": int(len(dif3)), "first_step_ca3_differs": int(dif3[0]) if len(dif3) else None})
