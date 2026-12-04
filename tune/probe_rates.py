"""Tuning helper (world seed 1 only): layer rates and active fractions for one place cue, a similar-place cue and an
event cue, for a parameter override given as JSON on the command line.

    python tune/probe_rates.py '{"w_ec_dg": 6.0}'
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cpm import circuit as C, encoder as E, world as W  # noqa: E402

over = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}
w = W.build(1)
enc = E.Encoder(W.KINDS, W.N_ENC)
R = enc.for_places(w["places"])
p = C.default_params()
p.update(over)
c = C.Circuit(enc.n, len(W.GROUPS), p, seed=1)
a, b = w["pairs"][0]


def show(tag, cnt, sec):
    out = []
    for k in ("dg", "dgi", "ca3", "ca3i", "ca1", "ca1i", "ev"):
        s0, s1 = c.sl[k]
        r = cnt[s0:s1] / sec
        out.append(f"{k} {r.mean():.2f}Hz/{np.mean(r > 1.0) * 100:.0f}%")
    print(tag, " ".join(out))


c.set_events([])
c.set_place(R[a])
c.run(300, plastic=False)
t = time.perf_counter()
ca = c.run(1000, plastic=False)
el = time.perf_counter() - t
show("place A ", ca, 1.0)
c.set_place(R[b])
c.run(300, plastic=False)
cb = c.run(1000, plastic=False)
show("place A'", cb, 1.0)
s3 = slice(*c.sl["ca3"])
d0 = slice(*c.sl["dg"])
cos = lambda x, y: float(x @ y / (np.linalg.norm(x) * np.linalg.norm(y) + 1e-12))  # noqa: E731
print(f"input overlap {E.cosine(R[a], R[b]):.2f}  DG overlap {cos(ca[d0], cb[d0]):.2f}  CA3 overlap {cos(ca[s3], cb[s3]):.2f}")
c.set_place(None)
c.set_events([0])
c.run(300, plastic=False)
show("event 0 ", c.run(1000, plastic=False), 1.0)
print(f"speed {1.0 / el:.2f}x")
