"""CA1L (Item 36b; design audits/ca1_btsp_design_note.md): BTSP on CA3 -> CA1 ("set 6": excitatory CA3 synapses onto the 400 "ca1"
cells; kernel-fixed, plastic 0). Adapted from a0/ca1btsp.py (B1R, set 5 onto CA1r). Off unless the environment variable NEURA_CA1LEARN is
set: "1" (update written) or "dry" (update computed, not written: the run must equal flag off). a0/d45.py attaches it and writes
<tag>_ca1learn.json.

In each plastic visit window with event groups on and a place visited (the same windows B1R used), each CA1 cell that is not yet formed for
(group, place) and is in that place's EC-gate (the top 20% of CA1 cells by EC input from the place's EC rates) plateaus with
pw = 1 - exp(-h_s * window) (D36a's hazard, as B1R), onset uniform in the window, draws rng [seed, 39, window index]. After the window each
plateau cell's set-6 weights integrate btsp_dw (Milstein eq. 1, cpm/circuit_d18.py) at 1 ms over the window with ET from the presynaptic CA3
spikes recorded in it and IS from the plateau. ET full at 12.4 Hz (the owner-declared B1R scale (a); B1R at 40 Hz gave no learning).
W bounded in [0, 2.5 x w0] (MODEL-ASSUMPTION, Milstein's calibration). [MODEL-ASSUMPTION: the EC gate stands for EC3 instructive input.]
"""
from __future__ import annotations

import json
import math
import os

import numpy as np

from cpm.circuit import DT
from cpm.circuit_d18 import btsp_dw

WMAX = 2.5
ET_FULL_HZ = 12.4
GATE_FRAC = 0.20

# Item 38 (audits/ca1_specificity_research.md candidates 1 and 2; design audits/ca1_btsp_design_note.md section 8). Both default off: with
# neither set, every line below is skipped and the update is the Item 36b update.
# NEURA_CA1L_GATE="mem:<rho>": per-memory plateau gate, score = rho z(EC drive) + sqrt(1 - rho^2) xi_g, xi_g ~ N(0,1) from rng
#   [seed, 40, g, place] (a new stream), top GATE_FRAC per (group, place) (Grienberger and Magee 2022 F1084/F1121; Wu and Maass 2025
#   F1771/F1774). rho [MODEL-ASSUMPTION]; rho = 1 gives the Item 36b gate.
# NEURA_CA1L_CAP="<mV>": per CA1 cell, the mean depolarisation added by its potentiated set-6 inputs at this window's CA3 rates,
#   dV = tau_e/1000 x sum (W - w0) r (the kernel's current-kick units: a weight w adds w x tau_e mV.ms per spike), is held at or under
#   the ramp size (6.73 mV per induction, F0002) by scaling (W - w0) of that cell; threshold distance about 15 mV (F1199).
# NEURA_CA1L_CONS="1": heterosynaptic sum conservation on plateau cells: if sum W > sum w0, inputs silent in the window are scaled down
#   (floor 0) until the sum equals sum w0 (F0371, F1171-F1173 qualitative; strength c = 0 [MODEL-ASSUMPTION]).


def attach(r):
    c, p = r.c, r.c.p
    mode = os.environ.get("NEURA_CA1LEARN", "")
    c3a, c3b = c.sl["ca3"]
    a0_, a1_ = c.sl["ca1"]
    e0, e1 = c.sl["ec"]
    w_start = c.w.copy()
    s6 = np.nonzero((c.pre >= c3a) & (c.pre < c3b) & (c.post >= a0_) & (c.post < a1_) & (c.kind == 0) & (c.plastic == 0))[0]
    w0 = w_start[s6].copy()
    ecs = np.nonzero((c.pre >= e0) & (c.pre < e1) & (c.post >= a0_) & (c.post < a1_) & (c.kind == 0))[0]
    t_ref_s = float(p.get("btsp_t_ref_ms") or 5947.375) / 1000.0
    h_s = -math.log(1.0 - float(p["btsp_h_window"])) / t_ref_s
    n_ca1 = a1_ - a0_
    st = {"mode": mode, "s6": s6, "w0": w0, "n_set6": int(len(s6)), "formed": {}, "gate": {}, "wi": 0, "windows": 0, "plateaus": 0,
          "log": [], "dry": mode == "dry", "h_s": h_s}
    gs = os.environ.get("NEURA_CA1L_GATE", "")
    if gs:
        assert gs.startswith("mem:"), gs
        st["rho"] = float(gs.split(":", 1)[1])
        st["gate_mem"] = {}
    cap = os.environ.get("NEURA_CA1L_CAP", "")
    if cap:
        st["cap_mv"] = float(cap)
        st["tau_e"] = float(p["tau_e"])
        st["cap_n"] = 0
        st["cap_dv"] = []
    if os.environ.get("NEURA_CA1L_CONS", "") == "1":
        st["cons"] = True
        st["cons_n"] = 0
        st["cons_frac"] = []
    syn_by_post = {}
    for k in s6:
        syn_by_post.setdefault(int(c.post[k]), []).append(int(k))
    syn_by_post = {k: np.asarray(v) for k, v in syn_by_post.items()}

    def gate(place):
        if place not in st["gate"]:
            rates = np.asarray(r.R[place], float)
            drive = np.bincount(c.post[ecs] - a0_, weights=c.w[ecs] * rates[c.pre[ecs] - e0], minlength=n_ca1)
            k = max(1, int(round(GATE_FRAC * n_ca1)))
            m = np.zeros(n_ca1, bool)
            m[np.argsort(-drive, kind="stable")[:k]] = True
            st["gate"][place] = m
            st.setdefault("drive", {})[place] = drive
        return st["gate"][place]

    def gate_mem(g, place):
        key = (g, place)
        if key not in st["gate_mem"]:
            gate(place)
            d = st["drive"][place]
            z = (d - d.mean()) / (d.std() + 1e-12)
            xi = np.random.default_rng([int(r.seed), 40, int(g), int(place)]).standard_normal(n_ca1)
            rho = st["rho"]
            s = rho * z + math.sqrt(max(0.0, 1.0 - rho * rho)) * xi
            k = max(1, int(round(GATE_FRAC * n_ca1)))
            m = np.zeros(n_ca1, bool)
            m[np.argsort(-s, kind="stable")[:k]] = True
            st["gate_mem"][key] = m
        return st["gate_mem"][key]

    run0 = c.run

    def run(ms, *a, **kw):
        plastic = kw.get("plastic", a[0] if a else True)
        bins = kw.get("bins", False)
        place = getattr(r, "_cur_place", None)
        groups = list(getattr(c, "eli_groups", []) or [])
        if not (plastic and bins and r.plastic and not getattr(c, "trig_off", False) and place is not None and groups):
            return run0(ms, *a, **kw)
        n = int(round(ms / DT))
        lim = n - int(round(p["btsp_plateau_ms"] / DT))
        wi = st["wi"]
        st["wi"] += 1
        st["windows"] += 1
        rr = np.random.default_rng([int(r.seed), 39, wi])
        pw = 1.0 - math.exp(-h_s * ms / 1000.0)
        gm = gate(int(place))
        hits = {}
        for g in sorted(set(groups)):
            key = (int(g), int(place))
            fm = st["formed"].setdefault(key, np.zeros(n_ca1, bool))
            u = rr.random(n_ca1)
            on = rr.integers(0, max(lim, 0) + 1, size=n_ca1)
            gg = gate_mem(int(g), int(place)) if "rho" in st else gm
            h = (~fm) & gg & (u < pw) if lim >= 1 else np.zeros(n_ca1, bool)
            for j in np.nonzero(h)[0]:
                cell = a0_ + int(j)
                if cell in syn_by_post:
                    hits[cell] = min(hits.get(cell, int(on[j])), int(on[j]))
            fm |= h
        if not hits:
            return run0(ms, *a, **kw)
        want_rec = kw.get("record", False)
        res = run0(ms, *a, **dict(kw, record=True))
        rec = res[-1]
        out = res if want_rec else res[:-1]
        _update(c, st, syn_by_post, hits, rec, n, c3a)
        st["plateaus"] += len(hits)
        if len(st["log"]) < 2000:
            st["log"].append({"wi": wi, "place": int(place), "groups": [int(g) for g in groups], "n": len(hits)})
        return out
    c.run = run
    r.ca1l = st
    return st


def _update(c, st, syn_by_post, hits, rec, n, ca3_0):
    p = c.p
    syn = np.concatenate([syn_by_post[cell] for cell in hits])
    post_of = np.concatenate([np.full(len(syn_by_post[cell]), i) for i, cell in enumerate(hits)])
    onset = np.array([hits[cell] for cell in hits])
    cols = c.pre[syn] - ca3_0
    spd = int(round(1.0 / DT))
    n_ms = n // spd
    uc, inv = np.unique(cols, return_inverse=True)
    if rec.shape[0] >= n_ms * spd:                    # raster per kernel step (B1R's layout): sum each ms
        sp = rec[: n_ms * spd][:, uc].reshape(n_ms, spd, len(uc)).sum(1).astype(np.float64)
    else:                                             # raster already per ms (this circuit records 1 row per ms)
        n_ms = min(n_ms, rec.shape[0])
        sp = rec[:n_ms][:, uc].astype(np.float64)
    tau_et, tau_is = p["btsp_tau_et_s"] * 1000.0, p["btsp_tau_is_s"] * 1000.0
    lam_et, lam_is, plat = 1.0 / ET_FULL_HZ, float(c.lam_is), float(p["btsp_plateau_ms"])
    on_ms = onset * DT
    et = np.zeros(len(uc))
    isg = np.zeros(len(hits))
    k6 = np.searchsorted(st["s6"], syn)
    w = c.w[syn].copy()
    w0 = st["w0"][k6]
    kp, km, ap, bp, am, bm = (float(p[k]) for k in ("btsp_kp", "btsp_km", "btsp_ap", "btsp_bp", "btsp_am", "btsp_bm"))
    for t in range(n_ms):
        et += (1.0 / tau_et) * (lam_et * sp[t] * 1000.0 - et)
        drive = np.where((t >= on_ms) & (t < on_ms + plat), lam_is, 0.0)
        isg += (1.0 / tau_is) * (drive - isg)
        x = et[inv] * isg[post_of]
        w = w + btsp_dw(w, w0, x, 0.001, WMAX, kp, km, ap, bp, am, bm)
        w = np.clip(w, 0.0, WMAX * w0)
    if "cap_mv" in st or "cons" in st:
        r_pre = sp.sum(0)[inv] * (1000.0 / max(n_ms, 1))          # Hz of each synapse's CA3 cell in this window
        npost = len(hits)
        if "cap_mv" in st:
            dv = st["tau_e"] / 1000.0 * np.bincount(post_of, weights=(w - w0) * r_pre, minlength=npost)
            f = np.where(dv > st["cap_mv"], st["cap_mv"] / np.maximum(dv, 1e-12), 1.0)
            w = w0 + (w - w0) * f[post_of]
            st["cap_n"] += int((f < 1.0).sum())
            st["cap_dv"].extend(float(x) for x in dv)
        if "cons" in st:
            s_now = np.bincount(post_of, weights=w, minlength=npost)
            s_0 = np.bincount(post_of, weights=w0, minlength=npost)
            silent = r_pre == 0.0
            s_sil = np.bincount(post_of, weights=np.where(silent, w, 0.0), minlength=npost)
            exc = s_now - s_0
            fs = np.where((exc > 0) & (s_sil > 0), np.clip((s_sil - exc) / np.maximum(s_sil, 1e-12), 0.0, 1.0), 1.0)
            w = np.where(silent, w * fs[post_of], w)
            st["cons_n"] += int((fs < 1.0).sum())
            st["cons_frac"].extend(float(x) for x in fs)
    if not st["dry"]:
        c.w[syn] = w
    st.setdefault("dw_last", []).append(float(np.median(w / w0)))


def summary(r):
    st = r.ca1l
    c = r.c
    W = c.w[st["s6"]] / st["w0"]
    pot = W[W > 1.01]
    return {"mode": st["mode"], "n_set6": st["n_set6"], "windows": st["windows"], "plateaus": st["plateaus"],
            "plateau_cells_formed": int(sum(int(v.sum()) for v in st["formed"].values())),
            "W_p5_p50_p95_p99_max": [round(float(x), 4) for x in np.percentile(W, [5, 50, 95, 99, 100])],
            "frac_W_above_1_01": round(float(np.mean(W > 1.01)), 5), "n_potentiated": int(len(pot)),
            "potentiated_W_median": round(float(np.median(pot)), 4) if len(pot) else None,
            "update_median_W_by_window_last": [round(x, 4) for x in st.get("dw_last", [])[-20:]], "log_head": st["log"][:20],
            **({"gate_rho": st["rho"], "gate_mem_keys": len(st["gate_mem"]),
                "gate_overlap_with_place_gate": round(float(np.mean([(m & st["gate"][k[1]]).sum() / max(1, m.sum())
                                                                      for k, m in st["gate_mem"].items()])), 4) if st["gate_mem"] else None}
               if "rho" in st else {}),
            **({"cap_mv": st["cap_mv"], "cap_cells_scaled": st["cap_n"],
                "cap_dv_p50_p95_max": [round(float(x), 3) for x in np.percentile(st["cap_dv"], [50, 95, 100])] if st["cap_dv"] else None}
               if "cap_mv" in st else {}),
            **({"cons_cells_scaled": st["cons_n"],
                "cons_factor_p5_p50": [round(float(x), 4) for x in np.percentile(st["cons_frac"], [5, 50])] if st["cons_frac"] else None}
               if "cons" in st else {})}


def save(r, path):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(summary(r), fh)
