"""Physiology check of one parameter set (seed 1): every layer's rate and active fraction over three place cues,
against the stability limits of TESTS_DECLARED.md test 7. No overlap numbers."""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cpm import circuit as C, encoder as E, world as W
over = json.loads(sys.argv[1]); w = W.build(1); enc = E.Encoder(W.KINDS, W.N_ENC); R = enc.for_places(w["places"])
p = C.default_params(); p.update(over); c = C.Circuit(enc.n, len(W.GROUPS), p, seed=1); c.set_events([])
acc = {}
for pid in (w["home"], 5, 20):
    c.set_place(R[pid]); c.run(300, plastic=False); cnt = c.run(1000, plastic=False)
    for k in ("dg", "dgi", "ca3", "ca3i", "ca1", "ca1i", "ev"):
        s_ = slice(*c.sl[k]); acc.setdefault(k, []).append((cnt[s_].mean(), np.mean(cnt[s_] >= 2)))
for k, v in acc.items():
    print(f"{k:5s} {np.mean([a for a, _ in v]):6.2f} Hz  {np.mean([b for _, b in v]) * 100:5.1f}% active")
