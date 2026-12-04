"""CELLREC (owner 2026-11-04, CX option (c) follow-up): per-cell recording for one CX base ii g66 seed. Harness only;
no weight, state or random-number change (it reads the window raster Q6b already records and the PC1 per-cell counts).

- Per D36a plateau (post cell, window, onset): every CA3 cell's spike count within 2 s before the onset to 2 s after the
  plateau end (Q6b's near window), from the same raster Q6b uses.
- At the end: set-3 pre, post, W (Q6b scale) and the CX mark per synapse.
- PC1 (a0/pc1.py, cellrec flag): per-cell read counts of each test core at its place for f = 0, 0.5, 0.75.
Saved to <tag>_cellrec.npz next to the run files.
"""
from __future__ import annotations

import numpy as np

NEAR_MS, PLAT_MS = 2000.0, 300.0


def attach(r):
    from a0 import q6b as QB
    from cpm.circuit import DT
    c = r.c
    c0, c1 = c.sl["ca3"]
    st = {"post": [], "win": [], "onset_ms": [], "counts": []}
    upd0 = QB._update
    spd = int(round(1.0 / DT))

    def upd(cc, qst, by_post, hits, rec, n, cz):
        out = upd0(cc, qst, by_post, hits, rec, n, cz)
        if rec is not None:
            n_ms = n // spd
            sp = rec[: n_ms * spd].reshape(n_ms, spd, -1).sum(1, dtype=np.int16)
            for cell in sorted(hits):
                on = hits[cell] * DT
                a, b = max(0, int(on - NEAR_MS)), min(n_ms, int(on + PLAT_MS + NEAR_MS))
                st["post"].append(int(cell))
                st["win"].append(qst["windows"] + 1)
                st["onset_ms"].append(float(on))
                st["counts"].append(sp[a:b].sum(0).astype(np.int16))
        return out
    QB._update = upd
    r.cellrec = st
    return st


def save(r, path, pc1_cells=None):
    st, c = r.cellrec, r.c
    q = r.q6b
    s3 = q["s3"]
    arr = {"plat_post": np.asarray(st["post"], np.int32), "plat_win": np.asarray(st["win"], np.int32),
           "plat_onset_ms": np.asarray(st["onset_ms"], np.float32),
           "plat_counts": np.stack(st["counts"]) if st["counts"] else np.zeros((0, 0), np.int16),
           "s3_pre": c.pre[s3].astype(np.int32), "s3_post": c.post[s3].astype(np.int32),
           "s3_W": (0.25 * c.w[s3] / q["w_start"]).astype(np.float32),
           "s3_marked": (r.cx["m3"][s3] if hasattr(r, "cx") else np.zeros(len(s3), bool))}
    for k, v in (pc1_cells or {}).items():
        arr[k] = np.asarray(v)
    np.savez_compressed(path, **arr)
    return {"file": str(path).split("/")[-1].split("\\")[-1], "plateaus": len(st["post"])}
