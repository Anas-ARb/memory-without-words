"""RCU, recall with plasticity on (owner queue 2026-11-08 Item 13 line 8, audits/2026-11-08_line8_update_declared.md). Harness flag, off by default
(--rcu, p["rcu"]); when off nothing here is imported or attached, so every run is unchanged. DIAGNOSTIC; option A is a MODEL-ASSUMPTION [ORACLE].

On the last lived day, right before that day's guard probes (so every day-5 probe, cue30 and the gates measure the updated network), one recall:
1. the cue: cue30's own rep-0 cue at f = 0.5 for the chosen test memory (same random subset A, rng [seed, 61, g, P, 50, 0]), CA3 -> CA3i at x 0.75;
2. a read with plasticity off (a0/bs0.probe, circuit fully restored) and the no-cue baseline at the same drive: the recruited cells R are the
   uncued core cells (B) that fire above baseline, as in the cue30 score;
3. the recall window: the same cue again (pre + read of the BS0 probe), plasticity on (kernel), the raster recorded, then
   - mode "A": every cell of R gets one 300 ms plateau starting at the read onset, and Q6b's own update (q6b._update, same rule, threshold and
     cap) runs once on the recorded window, with the memory-level gate for the cued memory only (a raise needs a pre cell in the cued core).
     MODEL-ASSUMPTION: D36a's own law would give no plateau here (a cell plateaus at most once per memory-place, ~formed), so the recall
     plateau is a new rule: every recruited cell, probability 1 (upper bound of a recall-time update);
   - mode "C": no plateau (control): only what plasticity-on kernel time does in the same window.
   Dynamic state (V, currents, rngs, counts, sim time) is restored afterwards as in bs0.probe; the weights are kept.
Output in r.out["rcu"]: R, the raised and lowered set-3 synapses by source (pre in the cue A / in the uncued core / elsewhere) and by post
(cells also in another memory's core), and the weight change from kernel time alone.
"""
from __future__ import annotations

import os

import numpy as np

from cpm import world as W
from cpm.circuit import DT

DRIVE = 0.75
F = 0.5


def attach(r, hn1, day):
    mode, mem = str(r.c.p["rcu"]).split(":")
    assert mode in ("A", "C", "P", "I", "B") and mem in ("bite", "danger")
    from a0 import bs0 as BS, cf as CF, cp_probe as CP, cue30 as C30, d36 as D36, q6b as QB
    from cpm import run as Rn
    out = {"mode": mode, "memory": mem, "day": day}

    def update():
        c = r.c
        c0, c1 = c.sl["ca3"]
        i0, i1 = c.sl["ca3i"]
        g, P = W.GROUPS.index(mem), C30.TEST[mem]
        ref = CP.reference_cores(r, CF.gains(CF.ref_arm(r)))
        core = np.asarray(sorted(ref.get((g, P), set())), np.int64)
        perm = np.random.default_rng([int(r.seed), 61, g, P, int(100 * F), 0]).permutation(core)
        k = int(round(F * len(core)))
        A, B = np.sort(perm[:k]), np.sort(perm[k:])
        c3 = np.nonzero((c.pre >= c0) & (c.pre < c1) & (c.post >= i0) & (c.post < i1))[0]
        w_ei = c.w[c3].copy()
        bursts = BS.schedule(r, g, P, A, True)
        c.w[c3] = w_ei * DRIVE
        try:
            base = BS.probe(r, hn1=hn1)
            cnt = BS.probe(r, bursts=bursts, hn1=hn1)
            R = B[cnt[B] > base[B]]
            w_before = c.w.copy()
            rec, win_cnt = _plastic_window(r, bursts, hn1)
            w_kernel = c.w.copy()
            st = r.q6b
            n_pot = n_dep = 0
            Rp = R
            if mode == "P" and len(R):                       # line 8b: plateau at D36a's per-window chance, 1 - (1 - h_window)^m (audits/2026-11-08_line8b_declared.md)
                D, D0 = r._drive(g, R)
                m = D36.modulation(D, D0, float(c.p["btsp_mod_k"]), float(c.p["btsp_mod_clip"]))
                pw = 1.0 - np.exp(-r.h_s * m * r.t_ref_s)
                u = np.random.default_rng([int(r.seed), 36, 8, g, P]).random(len(R))
                Rp = R[u < pw]
                out.update({"pw_mean": round(float(pw.mean()), 4), "m_mean": round(float(m.mean()), 4)})
            if mode == "B" and len(R):                       # Item 33b: intermediate dose, a fixed draw of N_B recruited cells (between P ~10 and A ~69)
                nb = min(int(os.environ.get("NEURA_RCU_NB", "30")), len(R))
                Rp = np.sort(np.random.default_rng([int(r.seed), 36, 9, g, P]).choice(R, size=nb, replace=False))
                out.update({"nb": int(nb)})
            if mode in ("A", "P", "I", "B") and len(Rp):
                R_all, R = R, Rp
                s3 = st["s3"]
                by_post = {}
                for kk in s3[np.isin(c.post[s3], R)]:
                    by_post.setdefault(int(c.post[kk]), []).append(int(kk))
                by_post = {kk: np.asarray(v) for kk, v in by_post.items()}
                pre_ms = Rn.CUE_MS - Rn.READ_MS
                hits = {int(x): int(round(pre_ms / DT)) for x in R}
                in_core = np.zeros(c.N, bool)
                in_core[core] = True
                old = st.get("gate_fn")
                if c.p.get("dg_gate") and hasattr(r, "_dgt_pre_ok"):   # Item 27b: on a label-free arm the recall window uses the same label-free gate
                    lf = r._dgt_pre_ok(g, P)                           # (a0/dgt.py pre_ok); every run without --dg-gate keeps the oracle core below
                    out["gate"] = {"kind": "dgt", "pre_ok_cells": int(lf.sum()), "core_in_ok": int(lf[core].sum()), "core": int(len(core))}
                    st["gate_fn"] = lambda syn: lf[c.pre[syn]]
                else:
                    st["gate_fn"] = lambda syn: in_core[c.pre[syn]]
                try:
                    n_pot, n_dep, _ = QB._update(c, st, by_post, hits, rec, int(round(Rn.CUE_MS / DT)), c0)
                finally:
                    st["gate_fn"] = old
                R = R_all
            if mode == "I" and len(R):                       # line 8b: IL's own iLTD (a0/iltd.py) once on the set-4 inputs of the plateau cells
                from a0 import iltd as IL
                il = r.iltd
                i4, w_start = il["i4"], il["w_start"]
                sel = np.isin(c.post[i4], Rp)
                k4 = i4[sel]
                w4_before = c.w[k4].copy()
                rate = win_cnt / (Rn.CUE_MS / 1000.0)
                cc = np.minimum(1.0, rate[c.pre[k4]] / IL.R_REF)
                c.w[k4] = np.maximum(IL.FLOOR * w_start[sel], c.w[k4] * (1.0 - IL.K * cc))
                il["updates"] += int(sel.sum())
                il["cells"].update(int(x) for x in Rp)
                if hasattr(r, "_w4_build"):
                    r._w4_build = c.w[r.i4].copy()
                out.update({"iltd_syn": int(sel.sum()), "iltd_ratio_mean": round(float((c.w[k4] / np.maximum(w4_before, 1e-30)).mean()), 4) if sel.any() else None})
        finally:
            c.w[c3] = w_ei                                   # the drive scaling is not a weight change: restore CA3 -> CA3i exactly
        s3 = r.q6b["s3"]
        dk = c.w[s3] - w_before[s3]
        dq = c.w[s3] - w_kernel[s3]
        up, dn = s3[dq > 1e-12], s3[dq < -1e-12]
        cueA = np.zeros(c.N, bool)
        cueA[A] = True
        unc = np.zeros(c.N, bool)
        unc[B] = True
        other = np.zeros(c.N, bool)
        for key, cells in ref.items():
            if key != (g, P):
                other[list(cells)] = True
        src = lambda syn: {"pre_in_cue": int(cueA[c.pre[syn]].sum()), "pre_in_uncued_core": int(unc[c.pre[syn]].sum()),  # noqa: E731
                           "pre_elsewhere": int((~cueA[c.pre[syn]] & ~unc[c.pre[syn]]).sum()), "post_also_in_other_core": int(other[c.post[syn]].sum())}
        out.update({"core": int(len(core)), "cue": int(len(A)), "uncued": int(len(B)), "recruited_cells": int(len(R)), "recruited_share": round(float(len(R) / max(len(B), 1)), 4), "plateau_cells": int(len(Rp)) if mode != "C" else 0,
                    "q6b_pot": int(n_pot), "q6b_dep": int(n_dep), "raised": int(len(up)), "lowered": int(len(dn)), "raised_by": src(up), "lowered_by": src(dn),
                    "raised_dw_mean": round(float(dq[dq > 1e-12].mean()), 5) if len(up) else 0.0,
                    "kernel_dw_abs_max": float(np.abs(c.w[s3] - w_before[s3] - dq).max()) if len(s3) else 0.0,
                    "kernel_changed_s3": int(np.sum(np.abs(dk - dq) > 1e-12)), "R_cells": R.tolist()})

    def install():
        inner = r._guard_cues

        def guard(d):
            if d == day:
                update()
            return inner(d)

        r._guard_cues = guard
        r.out["rcu"] = out                                # after a state load: the load replaces r.out in place

    if os.environ.get("NEURA_LOAD_STATE"):               # the saved state holds the flag-off wrapper chain: install after it is loaded (a0/ckpt.py)
        r._post_load = list(getattr(r, "_post_load", [])) + [install]
    else:
        install()
    return out


def _plastic_window(r, bursts, hn1):
    """bs0.probe's cue with plasticity on and the CA3 raster recorded; restores the dynamic state but keeps the weights. Returns the raster
    (rows per ms on the lean path, per DT step otherwise)."""
    from a0 import bs0 as BS
    from cpm import run as Rn
    c = r.c
    bcells = np.asarray(sorted({b[0] for b in bursts}), np.int64)
    save = (c.rng.bit_generator.state, r.rng.bit_generator.state, c.counts.copy(), r.sim_s, c.max1s.copy(), c.v_rest[bcells].copy(),
            list(getattr(c, "eli_groups", []) or []))
    base_v = c.v_rest.copy()
    n_syn = len(c.w)
    gen = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in vars(c).items()
           if (isinstance(v, np.ndarray) and v.size != n_syn) or isinstance(v, (int, float, bool, str)) or v is None}
    snap = c.snapshot()
    if hn1 is not None:
        hn1["paused"] = True
    c0, c1 = c.sl["ca3"]
    n_ms = int(round(Rn.CUE_MS))
    raster = np.zeros((n_ms, c1 - c0), np.int16)         # spikes per CA3 cell per ms of the window, placed by absolute time
    cnt = np.zeros(c.N, np.int64)                        # spike counts of every cell over the window (line 8b arm I: the interneuron rates)

    def put(t_ms, rec, ms):
        steps = int(round(ms / DT))
        if rec.shape[0] != (steps + 3) // 4:
            raise RuntimeError("RCU needs the lean path (1 ms raster)")
        for j in range(rec.shape[0]):
            raster[min(int(np.floor(t_ms + j + 1e-9)), n_ms - 1)] += rec[j].astype(np.int16)

    try:
        c.set_place(None)
        c.set_events([])
        pre, read = Rn.CUE_MS - Rn.READ_MS, Rn.READ_MS
        res = c.run(pre, plastic=True, record=True)
        put(0.0, res[-1], pre)
        cnt += np.asarray(res[0], np.int64)
        ev = {}
        for cell, on in bursts:
            ev.setdefault(on, []).append((cell, True))
            ev.setdefault(min(on + BS.BURST_MS, read), []).append((cell, False))
        times = sorted(set([0.0, read] + list(ev)))
        for t0, t1 in zip(times[:-1], times[1:]):
            for cell, start in ev.get(t0, []):
                c.v_rest[cell] = BS.V_BURST if start else base_v[cell]
            if t1 - t0 > 1e-9:
                res = c.run(t1 - t0, plastic=True, record=True)
                put(pre + t0, res[-1], t1 - t0)
                cnt += np.asarray(res[0], np.int64)
        w_keep = c.w.copy()
    finally:
        c.set_events([])
        c.set_place(None)
        c.v_rest[bcells] = save[5]
        for k, v in gen.items():
            if isinstance(v, np.ndarray):
                cur = getattr(c, k)
                if isinstance(cur, np.ndarray) and cur.shape == v.shape:
                    cur[...] = v
                else:
                    setattr(c, k, v)
            else:
                setattr(c, k, v)
        c.restore(snap)
        c.rng.bit_generator.state = save[0]
        r.rng.bit_generator.state = save[1]
        c.counts[:] = save[2]
        r.sim_s = save[3]
        c.max1s[:] = save[4]
        if hasattr(c, "eli_groups"):
            c.eli_groups = save[6]
        if hn1 is not None:
            hn1["paused"] = False
    c.w[:] = w_keep
    return raster, cnt
