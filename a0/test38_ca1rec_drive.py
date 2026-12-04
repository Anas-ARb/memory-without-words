"""Synthetic check of a0/ca1rec.core_drive (Item 38): runs, units, and a hand computation for one cell."""
import os
import sys
import types

sys.path.insert(0, "D:/PP/cell-place-memory-a0")
import numpy as np  # noqa: E402

os.environ["NEURA_CA1L_DRIVE"] = "1"
from a0 import ca1rec as CR, cue30 as C30  # noqa: E402
from cpm import run as Rn  # noqa: E402

rng = np.random.default_rng(1)
n_ec, n3, n1 = 20, 100, 30
sl = {"ec": (0, n_ec), "ca3": (n_ec, n_ec + n3), "ca1": (n_ec + n3, n_ec + n3 + n1), "ca1i": (n_ec + n3 + n1, n_ec + n3 + n1 + 5)}
N = sl["ca1i"][1]
pre, post = [], []
for j in range(n1):
    for i in range(n3):
        if rng.random() < 0.2:
            pre.append(sl["ca3"][0] + i); post.append(sl["ca1"][0] + j)
    for e in range(n_ec):
        if rng.random() < 0.3:
            pre.append(e); post.append(sl["ca1"][0] + j)
pre, post = np.array(pre), np.array(post)
w = np.where(pre < n_ec, 4.5, 2.85).astype(float)
s6 = np.nonzero(pre >= n_ec)[0]
w0 = w[s6].copy()
w[s6] *= 1.5
c = types.SimpleNamespace(p={"tau_e": 5.0, "v_th": -50.0}, sl=sl, pre=pre, post=post, w=w, N=N, v_rest0=np.full(N, -65.0))
r = types.SimpleNamespace(c=c, R={0: rng.random(n_ec) * 10, 2: rng.random(n_ec) * 10},
                          ca1l={"s6": s6, "w0": w0, "formed": {(3, 0): np.arange(n1) < 10}})
C30.HOOK = None
CR.attach(r, None)
hook = C30.HOOK
core_drive = [cl.cell_contents for cl in hook.__closure__ if getattr(cl.cell_contents, "__name__", "") == "core_drive"][0]
core = sl["ca3"][0] + np.arange(40)
x2 = np.zeros(N, np.int64)
x2[core] = 3
d = core_drive(r, 3, 0, 2, core, x2)
print(d)
# hand check for CA1 cell 0
j = sl["ca1"][0]
rate = 3 / (Rn.READ_MS / 1000.0)
m = (post == j) & np.isin(pre, core)
vc = (w[m] * rate).sum() * 0.005
me = (post == j) & (pre < n_ec)
vq = (w[me] * r.R[2][pre[me]]).sum() * 0.005
print("hand cell0 core mV", round(vc, 3), "ecQ mV", round(vq, 3), "READ_MS", Rn.READ_MS)
