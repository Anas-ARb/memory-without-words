"""Keep everything, every run (owner 2026-11-07, speed fix 2). Harness only, read-only, on in every job: so a later question reads a file instead of replaying a job.
Saved to <tag>_keep.npz and <tag>_keep.json next to the run files:
- every Q6b update: synapses with a near-plateau trace at or over the threshold (syn, near, raised, update index), and the visit it happened in;
- per-visit CA3 spike counts (visits x cells);
- every cue30 read: per-cell spikes and no-cue spikes, cued, uncued and core cells, reference cores, ensembles;
- weights on the last day: set 3 (with pre and post), set 1, set 4.
"""
from __future__ import annotations

import json
import os

import numpy as np


def attach(r):
    from a0 import cue30 as C30, q6b as QB
    c = r.c
    c0, c1 = c.sl["ca3"]
    st = {"w50": [], "w142": [], "w300": [], "w1000": [], "wc5": [], "wcov5": [], "wc10": [], "wcov10": [], "wwp": [], "syn": [], "near": [], "up": [], "ev": [], "events": [], "visits": [], "vc": [], "cues": [], "meta": [], "ref": None, "ens": None}
    ctx = {"place": None, "groups": [], "day": None}

    def on_update(cc, syn, wv, wn, near, far):
        m = near >= QB.THR
        st["syn"].append(syn[m].astype(np.int64))
        st["near"].append(near[m].astype(np.float32))
        st["up"].append((wn > wv + 1e-12)[m])
        st["ev"].append(np.full(int(m.sum()), len(st["events"]), np.int32))
        for wm, cnt in (r.q6b.get("_wins") or {}).items():
            st[f"w{wm}"].append(cnt[m])
        st["events"].append(dict(ctx))
    if hasattr(r, "q6b"):
        r.q6b["on_update"] = on_update
        r.q6b["log_windows"] = True                    # read-only (owner 2026-11-07, step 1a)
        r.q6b["log_coinc"] = bool(os.environ.get("A0_LOG_COINC"))   # read-only few-ms coincidence log (owner 2026-11-07, identity test 1b); off unless set
    visit0 = r._visit
    d0, d1 = c.sl["dg"]
    dg_rec = bool(c.p.get("dg_rec"))                 # Item 18b (owner queue 2026-11-09): per-visit granule cell counts; off in every other run

    def visit(m):
        n0 = c.counts[c0:c1].copy()
        g0 = c.counts[d0:d1].copy() if dg_rec else None
        ctx.update(place=int(m.place), groups=[int(g) for g in r._groups(m.events)], day=int(m.day))
        try:
            return visit0(m)
        finally:
            st["visits"].append(dict(ctx))
            st["vc"].append((c.counts[c0:c1] - n0).astype(np.int16))
            if dg_rec:
                st.setdefault("vc_dg", []).append((c.counts[d0:d1] - g0).astype(np.int16))
            ctx.update(place=None, groups=[], day=None)
    r._visit = visit
    hook0 = C30.HOOK

    def hook(r_, name, g, P, f, rep, dr, A, B, core, cnt, base, ref):
        st["meta"].append({"memory": name, "g": int(g), "P": int(P), "f": float(f), "rep": int(rep), "drive": float(dr)})
        st["cues"].append({"y": np.asarray(cnt[c0:c1], np.int16), "base": np.asarray(base[c0:c1], np.int16), "A": np.asarray(A - c0, np.int16), "B": np.asarray(B - c0, np.int16), "core": np.asarray(core - c0, np.int16)})
        if st["ref"] is None:
            st["ref"] = {f"{k[0]}_{k[1]}": sorted(int(x) - c0 for x in v) for k, v in ref.items()}
            st["ens"] = [(np.asarray(x) - c0).tolist() for x in c.ev_ca3]
        if hook0 is not None:
            hook0(r_, name, g, P, f, rep, dr, A, B, core, cnt, base, ref)
    C30.HOOK = hook
    return st


def save(r, st, path):
    c = r.c
    c0 = c.sl["ca3"][0]
    cat = lambda k, t: np.concatenate(st[k]) if st[k] else np.zeros(0, t)  # noqa: E731
    arr = {"syn": cat("syn", np.int64), "near": cat("near", np.float32), "up": cat("up", bool), "ev": cat("ev", np.int32), **{w: cat(w, np.int16) for w in ("w50", "w142", "w300", "w1000", "wc5", "wcov5", "wc10", "wcov10", "wwp") if st[w]}}
    arr["visit_counts"] = np.stack(st["vc"]) if st["vc"] else np.zeros((0, 0), np.int16)
    if st.get("vc_dg"):                               # Item 18b: granule counts per visit and the mossy wiring (pre granule index, post CA3 index)
        d0 = c.sl["dg"][0]
        mf = np.nonzero((c.pre >= d0) & (c.pre < c.sl["dg"][1]) & (c.post >= c0) & (c.post < c.sl["ca3"][1]))[0]
        arr.update({"visit_counts_dg": np.stack(st["vc_dg"]), "mf_pre": (c.pre[mf] - d0).astype(np.int32), "mf_post": (c.post[mf] - c0).astype(np.int16)})
    s3 = np.nonzero(c.plastic == 3)[0]
    arr.update({"s3_id": s3, "s3_pre": (c.pre[s3] - c0).astype(np.int16), "s3_post": (c.post[s3] - c0).astype(np.int16), "w_s3": c.w[s3].astype(np.float32), "w_s1": c.w[c.plastic == 1].astype(np.float32),
                "w_s4": c.w[c.inh4].astype(np.float32), "w_s4_post": (c.post[c.inh4] - c0).astype(np.int16)})
    if hasattr(c, "eli_set2"):                          # set 2 (ELI to CA3), owner 2026-11-07
        s2 = np.asarray(c.eli_set2)
        arr.update({"w_s2": c.w[s2].astype(np.float32), "w0_s2": c.w0[s2].astype(np.float32), "s2_post": (c.post[s2] - c0).astype(np.int16)})
    if hasattr(r, "q6b"):
        arr["w_start"] = np.asarray(r.q6b["w_start"], np.float32)
    for i, x in enumerate(st["cues"]):
        arr.update({f"c{i}_{k}": v for k, v in x.items()})
    np.savez_compressed(f"{path}.npz", **arr)
    with open(f"{path}.json", "w", encoding="utf-8") as f:
        json.dump({k: st[k] for k in ("events", "visits", "meta", "ref", "ens")}, f)
    rpd = getattr(r, "_replay", None)                  # Item 68 A: a separate file, only with --save-replay; the files above are unchanged
    if rpd:
        np.savez_compressed(f"{path}_replay.npz", **rpd["arrays"])
        with open(f"{path}_replay.json", "w", encoding="utf-8") as f:
            json.dump(rpd["meta"], f)
