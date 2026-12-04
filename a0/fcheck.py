"""FC, false-cell check (owner 2026-11-07, DEVIATIONS FC). Harness only: reruns one R34 job (cap 8, seed 115, TC s3, base i, live noise, cue30) unchanged and,
at the 50% cue with CA3 -> CA3i drive x 0.75 and x 1.0, keeps per-cell data for all CA3 cells. Nothing is written to the model: the hook reads only, and the 48 cue30
rows must match the R34 rows of the same arm. Static per cell: strengthened in-degree, set-3 in-degree, set-4 weight (now and start), v_rest, theta, lifetime rate,
EC drive per place (sum of set-1 w x the place's EC rate), core and ensemble membership. Per cue: spikes, no-cue spikes, dose, weighted input from the cued cells,
synapse count from the cued cells, and excitation and inhibition received in the read (w x presynaptic spikes).
    python -m a0.fcheck g66|g1 [scale]
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
KEEP_DRIVES = (0.75, 1.0)


def main():
    cf = sys.argv[1]
    scale = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    os.environ.setdefault("NEURA_WORLD_DIR", str(ROOT / "results" / "worlds"))
    from a0 import cue30 as C30, d47
    out = ROOT / "results" / ("fcheck" if scale == 1.0 else "fcheck_smoke")
    st = {"static": None, "cues": [], "meta": []}

    def hook(r, name, g, P, f, rep, dr, A, B, core, cnt, base, ref):
        if f != 0.5 or dr not in KEEP_DRIVES:
            return
        c, q = r.c, r.q6b
        c0, c1 = c.sl["ca3"]
        i0, i1 = c.sl["ca3i"]
        s3 = q["s3"]
        pre, post, w = c.pre[s3], c.post[s3] - c0, c.w[s3]
        n = c1 - c0
        strong = w > 1.5 * q["w_start"]
        if st["static"] is None:
            i4 = np.nonzero(c.inh4)[0]
            pi4 = c.post[i4] - c0
            on_ca3 = (pi4 >= 0) & (pi4 < n)
            e0, e1 = c.sl["ec"]
            s1 = np.nonzero((c.plastic == 1) & (c.post >= c0) & (c.post < c1))[0]
            keys = sorted(r.R.keys()) if isinstance(r.R, dict) else list(range(len(r.R)))
            ec = np.stack([np.bincount(c.post[s1] - c0, weights=c.w[s1] * np.asarray(r.R[k], float)[c.pre[s1] - e0], minlength=n) for k in keys])
            st["static"] = {"strong_in": np.bincount(post[strong], minlength=n), "s3_in": np.bincount(post, minlength=n), "w4": np.bincount(pi4[on_ca3], weights=c.w[i4][on_ca3], minlength=n),
                            "w4_0": np.bincount(pi4[on_ca3], weights=c.w0[i4][on_ca3], minlength=n), "v_rest": c.v_rest[c0:c1].copy(), "theta": np.asarray(c.theta).copy(),
                            "life_spikes": c.counts[c0:c1].copy(), "sim_s": float(r.sim_s), "ec_drive": ec, "places": np.asarray(keys), "c0": c0}
            st["ref"] = {f"{k[0]}_{k[1]}": sorted(int(x) - c0 for x in v) for k, v in ref.items()}
            st["ens"] = [(np.asarray(x) - c0).tolist() for x in c.ev_ca3]
        m_a = np.isin(pre, A)
        sp = np.asarray(cnt, float)
        e3 = np.bincount(post, weights=w * sp[pre], minlength=n)
        i4 = np.nonzero(c.inh4)[0]
        pi4 = c.post[i4] - c0
        ok = (pi4 >= 0) & (pi4 < n)
        st["meta"].append({"memory": name, "g": int(g), "P": int(P), "rep": int(rep), "drive": float(dr)})
        st["cues"].append({"y": np.asarray(cnt[c0:c1], np.int16), "base": np.asarray(base[c0:c1], np.int16), "A": np.asarray(A - c0), "B": np.asarray(B - c0), "core": np.asarray(core - c0),
                           "dose": np.bincount(post[m_a & strong], minlength=n), "w_a": np.bincount(post[m_a], weights=w[m_a], minlength=n), "n_a": np.bincount(post[m_a], minlength=n),
                           "e_recv": e3, "i_recv": np.bincount(pi4[ok], weights=c.w[i4][ok] * sp[c.pre[i4][ok]], minlength=n), "ca3i_spikes": int(cnt[i0:i1].sum())})

    C30.HOOK = hook
    if scale < 1.0:             # smoke only: 1% cores are too small for cue30, so hand it fixed cells to exercise the hook
        from a0 import cp_probe as CP
        CP.reference_cores = lambda r, gains: {(C30.W.GROUPS.index(m), P): set(range(r.c.sl["ca3"][0] + 20 * i, r.c.sl["ca3"][0] + 20 * i + 20)) for i, (m, P) in enumerate(C30.TEST.items())}
    d47.job("r6a", 115, scale, out, trigger="d36a", cf=cf, world=1001, days=5, pc1=True, rp=True, iltd=True, tc="s3", noise="zig", cue30=True, cap=8)
    if st["static"] is None:
        print("hook never fired")
        return 1
    arr = {f"s_{k}": np.asarray(v) for k, v in st["static"].items()}
    for i, x in enumerate(st["cues"]):
        arr.update({f"c{i}_{k}": np.asarray(v) for k, v in x.items()})
    np.savez_compressed(out / f"fc_{cf}.npz", **arr)
    (out / f"fc_{cf}.json").write_text(json.dumps({"meta": st["meta"], "ref": st["ref"], "ens": st["ens"]}), encoding="utf-8")
    print("saved", len(st["cues"]), "cues")
    return 0


if __name__ == "__main__":
    sys.exit(main())
