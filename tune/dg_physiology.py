"""Final DG tuning round (owner 2026-10-29, rule 1): physiology only. World seed 1. For each setting, rates and active
fractions of every layer for three place cues; no overlap or separation number is computed or printed.

Selection rule, fixed before the run: keep settings where, averaged over the three cues, DG active fraction is 2 to 10%
and DG mean rate 0.02 to 2 Hz, CA3 active 5 to 30%, every excitatory layer 0.05 to 20 Hz, every interneuron layer 1 to
60 Hz; among those pick DG active fraction nearest 3%; ties by the smaller w_ec_dg.
"""
import itertools
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cpm import circuit as C, encoder as E, world as W  # noqa: E402

base = json.loads(sys.argv[1])
w = W.build(1)
enc = E.Encoder(W.KINDS, W.N_ENC)
R = enc.for_places(w["places"])
cues = [w["home"], 5, 20]
rows = []
for wd, wf, wi in itertools.product((3.5, 4.0, 4.5), (1.5, 2.5, 3.5), (6.0, 8.0, 12.0)):
    p = C.default_params()
    p.update(base)
    p.update({"w_ec_dg": wd, "w_ec_dgi": wf, "w_dgi_dg": wi})
    c = C.Circuit(enc.n, len(W.GROUPS), p, seed=1)
    c.set_events([])
    acc = {}
    for pid in cues:
        c.set_place(R[pid])
        c.run(300, plastic=False)
        cnt = c.run(1000, plastic=False)
        for k in ("dg", "dgi", "ca3", "ca3i", "ca1", "ca1i"):
            s = slice(*c.sl[k])
            acc.setdefault(k + "_hz", []).append(float(cnt[s].mean()))
            acc.setdefault(k + "_act", []).append(float(np.mean(cnt[s] >= 2)))
    m = {k: round(float(np.mean(v)), 4) for k, v in acc.items()}
    ok = (0.02 <= m["dg_act"] <= 0.10 and 0.02 <= m["dg_hz"] <= 2.0 and 0.05 <= m["ca3_act"] <= 0.30
          and all(0.05 <= m[k + "_hz"] <= 20 for k in ("dg", "ca3", "ca1"))
          and all(1.0 <= m[k + "_hz"] <= 60 for k in ("dgi", "ca3i", "ca1i")))
    rows.append({"w_ec_dg": wd, "w_ec_dgi": wf, "w_dgi_dg": wi, "ok": ok, **m})
    print(json.dumps(rows[-1]), flush=True)
good = [r for r in rows if r["ok"]]
pick = min(good, key=lambda r: (abs(r["dg_act"] - 0.03), r["w_ec_dg"])) if good else None
print("PICK", json.dumps(pick))
