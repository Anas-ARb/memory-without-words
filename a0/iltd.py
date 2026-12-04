"""IL (DEVIATIONS IL, owner 2026-11-04): coincidence iLTD at CA3i -> CA3 (set 4), after Udakis 2020 (F0985, F0986, F1376,
F1377, F1381). Model code (in D36.VERSION_FILES).

After each plastic window with D36a plateaus (c.plat_step set before the call), every set-4 synapse onto a plateau cell:
w <- max(0.5 x w_start, w x (1 - 0.32 c)), c = min(1, r_I / 10 Hz), r_I = the interneuron's rate in that window (spike
count over the window). Rate-based form of Udakis' model rule (dw = -eta r_PV r_soma) because the harness has spike timing
only for CA3; the plateau cell's factor is 1 in its plateau window. Restore: the base lived-time decay toward w_start
(tau_forget_days, 6 days), applied to set 4 by this switch (set 4 is not a kernel plastic set). The D45 set-4-static guard
keeps watching: its reference weights are updated after each iLTD and decay step, so any other set-4 movement still
faults. MODEL-ASSUMPTION: applied to CA3; all CA3i PV-like; the SST iLTP branch omitted; plateau = the T-type Ca2+ signal.
"""
from __future__ import annotations

import os

import numpy as np

K, FLOOR, R_REF = 0.32, 0.5, 10.0


def attach(r):
    c = r.c
    i4 = np.nonzero(c.inh4)[0]
    w_start = c.w[i4].copy()
    by_post = {}
    for j, k in enumerate(i4):
        by_post.setdefault(int(c.post[k]), []).append(j)
    by_post = {k: np.asarray(v) for k, v in by_post.items()}
    st = {"i4": i4, "w_start": w_start, "updates": 0, "windows": 0, "cells": set(), "decays": 0}
    run0, decay0 = c.run, c.decay
    # Item 74 (b) switch test (owner 4 Dec, audits/2026-12-04_item74b_declared.md): NEURA_IL_STOP_DAY=N stops the iLTD
    # lowering after lived day N (the restore decay keeps running). Unset (default): nothing below changes.
    stop = os.environ.get("NEURA_IL_STOP_DAY")
    if stop is not None:
        st.update(stop_day=int(stop), day=0, skipped=0)
        def visit(m, *a, **k):
            st["day"] = int(m.day)
            return type(r)._visit(r, m, *a, **k)      # class lookup at call time: later class-level wrappers still run
        r._visit = visit

    def sync():
        if hasattr(r, "_w4_build"):
            r._w4_build = c.w[r.i4].copy()

    def run(ms, *a, **kw):
        plastic = kw.get("plastic", a[0] if a else True)
        cells = np.nonzero(c.plat_step >= 0)[0] if plastic else np.zeros(0, int)
        if stop is not None and st["day"] > st["stop_day"] and len(cells):
            st["skipped"] += 1
            cells = np.zeros(0, int)
        res = run0(ms, *a, **kw)
        if len(cells):
            cnt = np.asarray(res[0] if isinstance(res, tuple) else res)
            rate = cnt / (ms / 1000.0)
            for cell in cells.tolist():
                js = by_post.get(int(cell))
                if js is None:
                    continue
                k = i4[js]
                cc = np.minimum(1.0, rate[c.pre[k]] / R_REF)
                c.w[k] = np.maximum(FLOOR * w_start[js], c.w[k] * (1.0 - K * cc))
                st["updates"] += len(js)
                st["cells"].add(int(cell))
            st["windows"] += 1
            sync()
        return res

    def decay(lived_s):
        decay0(lived_s)
        if lived_s > 0:
            f = np.exp(-lived_s / (c.p["tau_forget_days"] * 86400.0))
            c.w[i4] = w_start + (c.w[i4] - w_start) * f
            st["decays"] += 1
            sync()
    c.run, c.decay = run, decay
    r.iltd = st
    return st


def summary(r):
    st, c = r.iltd, r.c
    ratio = c.w[st["i4"]] / st["w_start"]
    post = c.post[st["i4"]]
    core = np.isin(post, list(st["cells"])) if st["cells"] else np.zeros(len(post), bool)
    return {"updates": st["updates"], "windows": st["windows"], "decays": st["decays"], "n_cells": len(st["cells"]),
            "set4_ratio_core_p5_p50_p95": np.percentile(ratio[core], [5, 50, 95]).tolist() if core.any() else None,
            "set4_ratio_noncore_p5_p50_p95": np.percentile(ratio[~core], [5, 50, 95]).tolist(),
            "set4_ratio_min": float(ratio.min()),
            **({"stop_day": st["stop_day"], "skipped_windows": st["skipped"]} if "stop_day" in st else {})}
