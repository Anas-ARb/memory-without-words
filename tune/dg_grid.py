"""Tuning (world seed 1 only): grid over the DG weights; for each, DG active fraction (cells above 1 Hz over 1 s) for
place A and the DG and CA3 overlaps of A and its similar place A'. Prints one line per setting."""
import itertools
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cpm import circuit as C, encoder as E, world as W  # noqa: E402

base = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}
w = W.build(1)
enc = E.Encoder(W.KINDS, W.N_ENC)
R = enc.for_places(w["places"])
a, b = w["pairs"][0]
cos = lambda x, y: float(x @ y / (np.linalg.norm(x) * np.linalg.norm(y) + 1e-12))  # noqa: E731
for wd, wf, wi in itertools.product((4.0, 5.0, 6.0), (0.5, 1.0, 1.5, 2.5), (8.0, 15.0, 25.0)):
    p = C.default_params()
    p.update(base)
    p.update({"w_ec_dg": wd, "w_ec_dgi": wf, "w_dgi_dg": wi})
    c = C.Circuit(enc.n, len(W.GROUPS), p, seed=1)
    c.set_events([])
    out = []
    for pid in (a, b):
        c.set_place(R[pid])
        c.run(300, plastic=False)
        out.append(c.run(1000, plastic=False))
    d, s3 = slice(*c.sl["dg"]), slice(*c.sl["ca3"])
    act = float(np.mean(out[0][d] >= 2))
    print(json.dumps({"w_ec_dg": wd, "w_ec_dgi": wf, "w_dgi_dg": wi, "dg_active": round(act, 3),
                      "dg_ov": round(cos(out[0][d], out[1][d]), 2), "ca3_active": round(float(np.mean(out[0][s3] >= 2)), 3),
                      "ca3_ov": round(cos(out[0][s3], out[1][s3]), 2)}), flush=True)
