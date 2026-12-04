"""Target cue test (owner 2026-11-06): a fraction f = 0.3, 0.5, 0.7 of the memory's own core cued together, as in the working examples.
Harness only: uses the BS0 probe (place off, event off, bursts in the 300 ms read at 0, 125, 250 ms, onsets within 10 ms, circuit fully
restored after). On the last day, per test memory and f, two random subsets; plus a no-cue baseline. Per-cell read counts over all
CA3 cells give the measured scores (Kopsick 2024 form, on whole-read counts, not 10 ms bins):
- corr_in: Pearson(pattern, cued cells); corr_out: Pearson(pattern, spike counts of uncued-core and non-core cells added to the cue);
- accuracy = 100 x (corr_out - corr_in) / (1 - corr_in), with the output binarised at 1 spike;
- recruited: share of uncued core cells with at least 1 spike above the baseline; false_cells: non-core cells with at least 1 spike;
- precision: core share of all active cells. The CP2 rise is kept for comparison.
Rank 4 (owner 2026-11-07): each cue is repeated with the CA3 -> CA3i drive at x 1.5, 1.0, 0.75 and 0.5 during the probe only, on the same
trained state; weights restored after. Dose (owner 2026-11-07): uncued core cells binned by how many strengthened inputs (w over 1.5 x
start) they get from the cued cells, with the share firing per bin.
"""
from __future__ import annotations

import numpy as np

from cpm import world as W

TEST = {"bite": 4, "danger": 1}
FRACS = (0.3, 0.5, 0.7)
REPS = 2
DRIVES = (1.5, 1.0, 0.75, 0.5)
BINS = (0, 1, 2, 3, 5, 8, 12, 10000)
HOOK = None        # read-only per-cue hook (a0/fcheck.py); None in every wave


def pearson(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.std() == 0 or b.std() == 0:
        return 0.0
    return float(np.corrcoef(a, b)[0, 1])


def attach(r, hn1, world, day=5):
    from a0 import bs0 as BS, cf as CF, cp_probe as CP
    gains = CF.gains(CF.ref_arm(r))                    # g66 except for an arm in CF.SELF_REF
    gi = {n: i for i, n in enumerate(W.GROUPS)}
    out = {"day": day, "rows": []}
    gc = r._guard_cues
    c = r.c
    c0, c1 = c.sl["ca3"]
    i0, i1 = c.sl["ca3i"]

    def guard(d):
        res = gc(d)
        if d != day:
            return res
        ref = CP.reference_cores(r, gains)
        c3 = np.nonzero((c.pre >= c0) & (c.pre < c1) & (c.post >= i0) & (c.post < i1))[0]
        w_ei = c.w[c3].copy()
        s3 = r.q6b["s3"]
        rm = c.p.get("rmode")                            # Item 64: oracle recall state, set-3 (CA3 E-to-E) weights x G in the cue window
        w_rec = c.w[s3].copy() if rm else None
        base_by = {}
        for dr in DRIVES:
            c.w[c3] = w_ei * dr
            if rm:
                c.w[s3] = w_rec * float(rm)
            base_by[dr] = BS.probe(r, hn1=hn1)
            if rm:
                c.w[s3] = w_rec
        c.w[c3] = w_ei
        rg = c.p.get("rgate")                            # Item 67: monitor-gated recall state (audits/2026-11-19_item67_declared.md)
        if rg:
            Gg, pct = float(c.p["rgate_G"]), float(c.p["gate_pct"])
            win, warm = int(c.p["gate_window"]), int(c.p["gate_warmup"])
            w_rg = c.w[s3].copy()
            s3pre, s3post = c.pre[s3], c.post[s3]
            wn = w_rg / r.q6b["w_start"]
            base_on = {}
            for dr in DRIVES:                            # the no-cue baseline in the recall state, once per drive
                c.w[c3] = w_ei * dr
                c.w[s3] = w_rg * Gg
                base_on[dr] = BS.probe(r, hn1=hn1)
                c.w[s3] = w_rg
            c.w[c3] = w_ei
            hist, glog = [], []
            f1c = c.p.get("gate_f1")                     # Item 67e (audits/2026-11-19_item67e_declared.md); wrong places: F1 term does not block (no cue)
            hist1 = []
            srp = c.p.get("save_replay")                 # Item 68 A (audits/2026-11-20_item68A_declared.md): save recall-time CA3 activity, nothing else changes
            rp = {}
            if srp:
                for dr in DRIVES:
                    rp[f"base_lo_{dr:g}"] = base_by[dr][c0:c1].astype(np.int16)
                    rp[f"base_on_{dr:g}"] = base_on[dr][c0:c1].astype(np.int16)

            def f4(cnt_, base_, A_):                     # spread (cv) of learned support among the recalled cells; runtime only
                inR = np.zeros(c.N, bool)
                inR[c0:c1] = cnt_[c0:c1] > base_[c0:c1]
                inR[A_] = True
                sel = inR[s3pre] & inR[s3post]
                s_ = np.bincount(s3post[sel], weights=wn[sel], minlength=c.N)[inR]
                m_ = float(s_.mean()) if len(s_) else 0.0
                return float(s_.std() / m_) if m_ > 0 else 0.0

            def fires(v_, h_):                           # completeness (-F4) in the lowest pct of the last win readouts
                return len(h_) >= warm and v_ >= float(np.quantile(np.asarray(h_[-win:]), 1.0 - pct))
        strong = c.w[s3] > 1.5 * r.q6b["w_start"]
        spre, spost = c.pre[s3][strong], c.post[s3][strong]
        for name, P in TEST.items():
            g = gi[name]
            core = np.asarray(sorted(ref.get((g, P), set())), np.int64)
            if len(core) < 4:
                continue
            pattern = np.zeros(c1 - c0)
            pattern[core - c0] = 1.0
            for f in FRACS:
                for rep in range(REPS):
                    perm = np.random.default_rng([int(r.seed), 61, g, P, int(100 * f), rep]).permutation(core)
                    k = int(round(f * len(core)))
                    A, B = np.sort(perm[:k]), np.sort(perm[k:])
                    m_in = np.isin(spre, A)
                    dose = np.bincount(spost[m_in], minlength=c.N)[B]
                    for dr in DRIVES:
                        c.w[c3] = w_ei * dr
                        if rm:
                            c.w[s3] = w_rec * float(rm)
                        cnt = BS.probe(r, bursts=BS.schedule(r, g, P, A, True), hn1=hn1)
                        if rm:
                            c.w[s3] = w_rec
                        c.w[c3] = w_ei
                        base = base_by[dr]
                        if rg:                           # Item 67: stage 1 read by the monitor; stage 2 with set-3 x G if it fires
                            v1 = f4(cnt, base, A)
                            rec1 = float(np.mean(cnt[B] > base[B]))
                            ti = len(glog)
                            if srp:
                                rp[f"t{ti}_y1"] = cnt[c0:c1].astype(np.int16)
                            fire = fires(v1, hist)
                            if f1c:                      # Item 67e: AND the recalled set vs cue (F1) under f1c x the median of the last win readouts
                                inR1 = cnt[c0:c1] > base[c0:c1]
                                inR1[A - c0] = True
                                u1 = float(inR1.sum()) / len(A)
                                fire = fire and u1 < f1c * float(np.median(np.asarray(hist1[-win:])))
                                hist1.append(u1)
                            if fire:
                                c.w[c3] = w_ei * dr
                                c.w[s3] = w_rg * Gg
                                cnt = BS.probe(r, bursts=BS.schedule(r, g, P, A, True), hn1=hn1)
                                c.w[s3] = w_rg
                                c.w[c3] = w_ei
                                base = base_on[dr]
                                if srp:
                                    rp[f"t{ti}_y2"] = cnt[c0:c1].astype(np.int16)
                            glog.append({"memory": name, "f": f, "rep": rep, "drive": dr, "F4": round(v1, 6), "fire": bool(fire),
                                         "n_hist": len(hist), "rec_stage1": round(rec1, 4), **({"F1": round(u1, 6)} if f1c else {})})
                            hist.append(v1)
                        if HOOK is not None:
                            HOOK(r, name, g, P, f, rep, dr, A, B, core, cnt, base, ref)
                        y = np.asarray(cnt[c0:c1], float)
                        cue = np.zeros(c1 - c0)
                        cue[A - c0] = 1.0
                        act = ((y > 0) | (cue > 0)).astype(float)
                        ci, co = pearson(pattern, cue), pearson(pattern, act)
                        noncore = np.setdiff1d(np.arange(c1 - c0), core - c0)
                        fired = cnt[B] > base[B]
                        rec = float(np.mean(fired))
                        fc = int(np.sum(y[noncore] > 0))
                        inside = int(np.sum(act[core - c0]))
                        dbin = [{"lo": int(a), "n": int(((dose >= a) & (dose < b)).sum()), "fire": round(float(fired[(dose >= a) & (dose < b)].mean()), 3) if ((dose >= a) & (dose < b)).any() else None} for a, b in zip(BINS[:-1], BINS[1:])]
                        out["rows"].append({"seed": int(r.seed), "memory": name, "f": f, "rep": rep, "drive": dr, "n_core": int(len(core)), "corr_in": round(ci, 4), "corr_out": round(co, 4), "accuracy": round(100.0 * (co - ci) / (1.0 - ci), 2),
                                            "recruited": round(rec, 4), "false_cells": fc, "precision": round(inside / max(inside + fc, 1), 4), "rise": round(float(cnt[B].mean() - base[B].mean()), 3),
                                            "noncore_spikes_per_cell": round(float(y[noncore].mean()), 4), "ca3i_hz": round(float(cnt[i0:i1].mean()) / 0.3, 2), "dose": dbin})
        if rg:                                           # Item 67 guard case: the monitor at every place, no cue, history frozen
            from a0 import pc1 as PC1
            vis = [m for m in world["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
            memp = {n: sorted({m.place for m in vis if n in m.events}) for n in TEST}
            cores = {n: np.asarray(sorted(ref.get((gi[n], P_), set())), np.int64) for n, P_ in TEST.items()}
            frozen = list(hist)
            place, cq = {}, {n: {} for n in TEST}
            for Q in range(len(world["places"])):
                rates, _, _ = PC1.partial_rates(r, Q, 0.0)
                cnt = PC1.probe(r, rates, hn1=hn1)
                if srp:
                    rp[f"q{Q}_y1"] = cnt[c0:c1].astype(np.int16)
                v1 = f4(cnt, base_by[1.0], np.zeros(0, np.int64))
                fire = len(frozen) >= warm and v1 >= float(np.quantile(np.asarray(frozen[-win:]), 1.0 - pct))
                if fire:
                    c.w[s3] = w_rg * Gg
                    cnt = PC1.probe(r, rates, hn1=hn1)
                    c.w[s3] = w_rg
                    if srp:
                        rp[f"q{Q}_y2"] = cnt[c0:c1].astype(np.int16)
                place[str(Q)] = {"F4": round(v1, 6), "fire": bool(fire)}
                for n in TEST:
                    if Q not in memp[n] and len(cores[n]) >= 4:
                        cq[n][str(Q)] = float(cnt[cores[n]].mean())
            out["rgate"] = {"G": Gg, "pct": pct, "window": win, "warmup": warm, "cue": glog, "place": place,
                            "core_Q_final": cq, "mem_places": memp, "history_final": [round(x, 6) for x in frozen]}
            if srp:                                      # Item 68 A: two neutral (gain 1) memories, same 24 trials, frozen two-feature gate; after everything else
                frozen1 = list(hist1)
                neu = []
                sl = [(len(v), -P_, (gg, P_)) for (gg, P_), v in ref.items() if gg == gi["sleep"]]
                tk = [(len(v), -gg, -P_, (gg, P_)) for (gg, P_), v in ref.items() if W.GROUPS[gg].startswith("talk:")]
                if sl:
                    neu.append(max(sl)[-1])
                if tk:
                    neu.append(max(tk)[-1])
                nmeta = []
                for gg, P_ in neu:
                    core = np.asarray(sorted(ref[(gg, P_)]), np.int64)
                    if len(core) < 4:
                        nmeta.append({"group": W.GROUPS[gg], "P": int(P_), "skipped": f"core {len(core)} cells"})
                        continue
                    for f in FRACS:
                        for rep in range(REPS):
                            perm = np.random.default_rng([int(r.seed), 61, gg, P_, int(100 * f), rep]).permutation(core)
                            k = int(round(f * len(core)))
                            A, B = np.sort(perm[:k]), np.sort(perm[k:])
                            for dr in DRIVES:
                                j = len(nmeta)
                                c.w[c3] = w_ei * dr
                                cnt = BS.probe(r, bursts=BS.schedule(r, gg, P_, A, True), hn1=hn1)
                                c.w[c3] = w_ei
                                base = base_by[dr]
                                v1 = f4(cnt, base, A)
                                inR1 = cnt[c0:c1] > base[c0:c1]
                                inR1[A - c0] = True
                                u1 = float(inR1.sum()) / max(len(A), 1)
                                fire = len(frozen) >= warm and v1 >= float(np.quantile(np.asarray(frozen[-win:]), 1.0 - pct))
                                if f1c:
                                    fire = fire and u1 < f1c * float(np.median(np.asarray(frozen1[-win:])))
                                rp.update({f"n{j}_A": (A - c0).astype(np.int16), f"n{j}_B": (B - c0).astype(np.int16), f"n{j}_core": (core - c0).astype(np.int16),
                                           f"n{j}_y1": cnt[c0:c1].astype(np.int16)})
                                if fire:
                                    c.w[c3] = w_ei * dr
                                    c.w[s3] = w_rg * Gg
                                    cnt2 = BS.probe(r, bursts=BS.schedule(r, gg, P_, A, True), hn1=hn1)
                                    c.w[s3] = w_rg
                                    c.w[c3] = w_ei
                                    rp[f"n{j}_y2"] = cnt2[c0:c1].astype(np.int16)
                                nmeta.append({"group": W.GROUPS[gg], "P": int(P_), "f": f, "rep": rep, "drive": dr, "F4": round(v1, 6), "F1": round(u1, 6), "fire": bool(fire)})
                m2meta = []
                m2d = world.get("m2_def")
                if m2d:                                  # Item 71 Stage 2 (a0/m2.py): M2 cue trials, same rule as the neutral block; off unless NEURA_M2
                    for Ps, dfn in sorted(m2d["defs"].items()):
                        gg, P_ = gi[dfn["g2"]], int(Ps)
                        core = np.asarray(sorted(ref.get((gg, P_), set())), np.int64)
                        if len(core) < 4:
                            m2meta.append({"group": dfn["g2"], "P": P_, "skipped": f"core {len(core)} cells"})
                            continue
                        for f in FRACS:
                            for rep in range(REPS):
                                perm = np.random.default_rng([int(r.seed), 61, gg, P_, int(100 * f), rep]).permutation(core)
                                k = int(round(f * len(core)))
                                A, B = np.sort(perm[:k]), np.sort(perm[k:])
                                for dr in DRIVES:
                                    j = len(m2meta)
                                    c.w[c3] = w_ei * dr
                                    cnt = BS.probe(r, bursts=BS.schedule(r, gg, P_, A, True), hn1=hn1)
                                    c.w[c3] = w_ei
                                    base = base_by[dr]
                                    v1 = f4(cnt, base, A)
                                    inR1 = cnt[c0:c1] > base[c0:c1]
                                    inR1[A - c0] = True
                                    u1 = float(inR1.sum()) / max(len(A), 1)
                                    fire = len(frozen) >= warm and v1 >= float(np.quantile(np.asarray(frozen[-win:]), 1.0 - pct))
                                    if f1c:
                                        fire = fire and u1 < f1c * float(np.median(np.asarray(frozen1[-win:])))
                                    rp.update({f"m{j}_A": (A - c0).astype(np.int16), f"m{j}_B": (B - c0).astype(np.int16), f"m{j}_core": (core - c0).astype(np.int16),
                                               f"m{j}_y1": cnt[c0:c1].astype(np.int16)})
                                    if fire:
                                        c.w[c3] = w_ei * dr
                                        c.w[s3] = w_rg * Gg
                                        cnt2 = BS.probe(r, bursts=BS.schedule(r, gg, P_, A, True), hn1=hn1)
                                        c.w[s3] = w_rg
                                        c.w[c3] = w_ei
                                        rp[f"m{j}_y2"] = cnt2[c0:c1].astype(np.int16)
                                    m2meta.append({"group": dfn["g2"], "P": P_, "m1": dfn["m1"], "salient": dfn["salient"], "f": f, "rep": rep, "drive": dr,
                                                   "F4": round(v1, 6), "F1": round(u1, 6), "fire": bool(fire)})
                    out["m2_def"] = m2d
                r._replay = {"arrays": rp, "meta": {"gains": dict(zip(W.GROUPS, gains)), "neutral": nmeta, **({"m2": m2meta} if m2d else {}), "drives": list(DRIVES),
                                                    "note": "CA3-local ids; t{i} = cue trial i (same order as keep c{i}); q{Q} = place Q; y1 stage 1, y2 stage 2 where fired"}}
        return res
    r._guard_cues = guard
    return out
