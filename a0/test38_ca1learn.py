"""Synthetic unit checks for the Item 38 sub-flags in a0/ca1learn.py (no circuit run)."""
import math
import os
import sys
import types

sys.path.insert(0, "D:/PP/cell-place-memory-a0")
import numpy as np  # noqa: E402

os.environ["NEURA_CA1LEARN"] = "1"
os.environ["NEURA_CA1L_GATE"] = "mem:0.5"
os.environ["NEURA_CA1L_CAP"] = "6.7"
os.environ["NEURA_CA1L_CONS"] = "1"
from a0 import ca1learn as L  # noqa: E402

rng = np.random.default_rng(0)
n_ec, n3, n1 = 20, 200, 40
sl = {"ec": (0, n_ec), "ca3": (n_ec, n_ec + n3), "ca1": (n_ec + n3, n_ec + n3 + n1)}
pre, post = [], []
for j in range(n1):
    for i in range(n3):
        if rng.random() < 0.3:
            pre.append(sl["ca3"][0] + i); post.append(sl["ca1"][0] + j)
    for e in range(n_ec):
        if rng.random() < 0.3:
            pre.append(e); post.append(sl["ca1"][0] + j)
pre, post = np.array(pre), np.array(post)
w = np.where(pre < n_ec, 4.5, 2.85).astype(float)
p = {"btsp_t_ref_ms": 5947.375, "btsp_h_window": 0.5, "btsp_plateau_ms": 300.0, "btsp_tau_et_s": 0.864, "btsp_tau_is_s": 0.543,
     "btsp_kp": 2.27, "btsp_km": 0.33, "btsp_ap": 0.24, "btsp_bp": 30.3, "btsp_am": 0.09, "btsp_bm": 2261.0, "tau_e": 5.0}
c = types.SimpleNamespace(p=p, sl=sl, pre=pre, post=post, w=w, kind=np.zeros(len(w), int), plastic=np.zeros(len(w), int), lam_is=1.0 / (1.0 - math.exp(-300.0 / 543.0)),
                          run=lambda ms, *a, **k: None)
r = types.SimpleNamespace(c=c, seed=5, R={1: rng.random(n_ec) * 20})
st = L.attach(r)
g1, g2 = st and None, None
m_a = None
# gate checks
from a0.ca1learn import attach  # noqa: E402,F401
gm = {}
# reach the inner gate_mem through the closure of run: call it via the same code path the run uses
fn = c.run
gate_mem = [cell.cell_contents for cell in fn.__closure__ if callable(cell.cell_contents) and getattr(cell.cell_contents, "__name__", "") == "gate_mem"]
assert gate_mem, "gate_mem not found"
gate_mem = gate_mem[0]
A, A2, B = gate_mem(3, 1), gate_mem(3, 1), gate_mem(4, 1)
k = round(0.2 * n1)
print("gate sizes", A.sum(), B.sum(), "expected", k, "| same key same mask", bool((A == A2).all()), "| overlap g3/g4", int((A & B).sum()))
print("place gate overlap", int((A & st["gate"][1]).sum()), "of", k)
# update checks: one plateau cell, strong CA3 drive so the cap binds
cell = sl["ca1"][0] + 2
syn_by_post = {cell: np.nonzero((post == cell) & (pre >= sl["ca3"][0]) & (pre < sl["ca3"][1]))[0]}
st["s6"] = np.sort(syn_by_post[cell])
st["w0"] = c.w[st["s6"]].copy()
n = 4000 * 4
rec = np.zeros((4000, n3), bool)
act = rng.choice(n3, 60, replace=False)
for i in act:
    rec[rng.random(4000) < 0.012, i] = True
before = c.w[syn_by_post[cell]].copy()
L._update(c, st, syn_by_post, {cell: 0}, rec, n, sl["ca3"][0])
after = c.w[syn_by_post[cell]]
cols = c.pre[syn_by_post[cell]] - sl["ca3"][0]
rate = rec[:, cols].sum(0) / 4.0
dv = 5.0 / 1000 * ((after - before) * rate).sum()
print("dV after cap+cons (mV)", round(dv, 3), "cap 6.7 | cap scaled", st["cap_n"], "| dv seen", [round(x, 2) for x in st["cap_dv"]])
print("sum before", round(before.sum(), 3), "after", round(after.sum(), 3), "| silent inputs scaled", st["cons_n"], st["cons_frac"])
print("max W/w0", round(float((after / before).max()), 3), "min", round(float((after / before).min()), 3))
