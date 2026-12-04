"""B1R (DEVIATIONS.md B1R, owner 2026-11-03): CA1 BTSP at CA3 to CA1r, triggered by the event. Model code (in
D36.VERSION_FILES).

Set 5 = the general CA3 to CA1r synapses (cpm/circuit_route.py line 94; start weight w_ca3_ca1). Not marked plastic in
the kernel: no pair STDP, no sum normalisation, no forgetting decay. In each plastic visit window, for each event group G
on in it at the visited place, each CA1r(G) cell not yet formed for (G, place) plateaus with pw = 1 - exp(-h_s t)
(D36a's hazard), onset uniform in the window, draws default_rng([circuit seed, 38, window index]). After the window,
each plateau cell's set-5 weights integrate btsp_dw (cpm/circuit_d18.py, Milstein eq. 1) at 1 ms over the window, with
ET from the presynaptic CA3 cells' recorded spikes and IS from the plateau, both from 0 at the window start; W bounded
at 2.5 (MODEL-ASSUMPTION, Milstein's calibration). With params "b1r_dry" the update is computed but not written (the
transparency check).

    python -m a0.ca1btsp check        # build checks at 800 cells (PC)
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import world as W  # noqa: E402
from cpm.circuit import DT  # noqa: E402
from cpm.circuit_d18 import btsp_dw  # noqa: E402

WMAX = 2.5                 # MODEL-ASSUMPTION (Milstein 2021's calibration range for W)


def attach(r):
    c, p = r.c, r.c.p
    ca3 = slice(*c.sl["ca3"])
    r0, r1 = c.sl["ca1r"]
    G = len(W.GROUPS)
    reg = (r1 - r0) // G
    w_start = c.w.copy()
    s5 = np.nonzero((c.pre >= ca3.start) & (c.pre < ca3.stop) & (c.post >= r0) & (c.post < r1) & (c.kind == 0)
                    & (c.plastic == 0) & (w_start == p["w_ca3_ca1"]))[0]
    w0 = w_start[s5].copy()
    t_ref_s = float(p.get("btsp_t_ref_ms") or 5947.375) / 1000.0
    h_s = -math.log(1.0 - float(p["btsp_h_window"])) / t_ref_s
    st = {"s5": s5, "w0": w0, "reg": reg, "formed": {}, "wi": 0, "log": [], "plateaus": 0, "dry": bool(p.get("b1r_dry")),
          "h_s": h_s}
    syn_by_post = {}
    for k in s5:
        syn_by_post.setdefault(int(c.post[k]), []).append(int(k))
    syn_by_post = {k: np.asarray(v) for k, v in syn_by_post.items()}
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
        rr = np.random.default_rng([r.seed, 38, wi])
        pw = 1.0 - math.exp(-h_s * ms / 1000.0)
        hits = {}
        for g in sorted(set(groups)):
            key = (int(g), int(place))
            fm = st["formed"].setdefault(key, np.zeros(reg, bool))
            u = rr.random(reg)
            on = rr.integers(0, max(lim, 0) + 1, size=reg)
            h = (~fm) & (u < pw) if lim >= 1 else np.zeros(reg, bool)
            for j in np.nonzero(h)[0]:
                cell = r0 + int(g) * reg + int(j)
                hits[cell] = min(hits.get(cell, int(on[j])), int(on[j]))
            fm |= h
        if not hits:
            return run0(ms, *a, **kw)
        want_rec = kw.get("record", False)
        kw2 = dict(kw, record=True)
        res = run0(ms, *a, **kw2)
        rec = res[-1]
        out = res if want_rec else res[:-1]
        _update(c, st, syn_by_post, hits, rec, n, ca3.start)
        st["plateaus"] += len(hits)
        st["log"].append({"wi": wi, "place": int(place), "groups": [int(g) for g in groups], "cells": sorted(hits),
                          "n": len(hits)})
        return out
    c.run = run
    r.b1r = st
    return st


def _update(c, st, syn_by_post, hits, rec, n, ca3_0):
    p = c.p
    syn = np.concatenate([syn_by_post[cell] for cell in hits])
    post_of = np.concatenate([np.full(len(syn_by_post[cell]), i) for i, cell in enumerate(hits)])
    onset = np.array([hits[cell] for cell in hits])
    cols = c.pre[syn] - ca3_0
    spd = int(round(1.0 / DT))                       # steps per ms
    n_ms = n // spd
    uc, inv = np.unique(cols, return_inverse=True)
    sp = rec[: n_ms * spd][:, uc].reshape(n_ms, spd, len(uc)).sum(1).astype(np.float64)   # spikes per ms per pre cell
    tau_et, tau_is = p["btsp_tau_et_s"] * 1000.0, p["btsp_tau_is_s"] * 1000.0
    lam_et, lam_is, plat = 1.0 / p["btsp_et_full_hz"], float(c.lam_is), float(p["btsp_plateau_ms"])
    on_ms = onset * DT
    et = np.zeros(len(uc))
    isg = np.zeros(len(hits))
    k5 = np.searchsorted(st["s5"], syn)
    w = c.w[syn].copy()
    w0 = st["w0"][k5]
    kp, km, ap, bp, am, bm = (float(p[k]) for k in ("btsp_kp", "btsp_km", "btsp_ap", "btsp_bp", "btsp_am", "btsp_bm"))
    for t in range(n_ms):
        et += (1.0 / tau_et) * (lam_et * sp[t] * 1000.0 - et)
        drive = np.where((t >= on_ms) & (t < on_ms + plat), lam_is, 0.0)
        isg += (1.0 / tau_is) * (drive - isg)
        x = et[inv] * isg[post_of]
        w = w + btsp_dw(w, w0, x, 0.001, WMAX, kp, km, ap, bp, am, bm)
        w = np.clip(w, 0.0, WMAX * w0)
    if not st["dry"]:
        c.w[syn] = w


# ---------------------------------------------------------------- build checks at 800 cells (PC)
def _runner(extra, seed=101):
    from a0 import d36 as D36, d47 as P
    from cpm.circuit_d36 import D36Circuit
    D36.RT.RouteCircuit = D36Circuit
    p = dict(D36.d36_params("800"), d37_set1_pstdp_off=True, q10_set4_static=True, **P.Q56, **extra)
    r = D36.D36Runner(W.build(1), p, seed)
    if p.get("b1r"):
        attach(r)
    return r


def check(days=2):
    t0 = time.perf_counter()
    res = {}
    import tempfile
    tmp = Path(tempfile.mkdtemp())
    off = _runner({})
    o_off = off.run_lived(tmp / "off_run.json", days)
    dry = _runner({"b1r": True, "b1r_dry": True})
    o_dry = dry.run_lived(tmp / "dry_run.json", days)
    res["i_dry_equals_off"] = {"rates": o_off["rates"] == o_dry["rates"], "w": bool(np.array_equal(off.c.w, dry.c.w)),
                               "dry_plateaus": dry.b1r["plateaus"]}
    on = _runner({"b1r": True})
    w_start = on.c.w.copy()
    on.run_lived(tmp / "on_run.json", days)
    st = on.b1r
    s5 = st["s5"]
    changed = np.nonzero(on.c.w[s5] != w_start[s5])[0]
    plat_cells = set(c for x in st["log"] for c in x["cells"])
    res["ii_changes_only_on_plateau_cells"] = {"n_changed": int(len(changed)),
                                               "all_on_plateau_cells": bool(all(int(on.c.post[s5[k]]) in plat_cells for k in changed)),
                                               "n_plateau_cells": len(plat_cells), "plateaus": st["plateaus"], "n_set5": int(len(s5))}
    ratio = on.c.w[s5] / st["w0"]
    res["iii_bounds"] = {"min_W": float(ratio.min()), "max_W": float(ratio.max()), "ok": bool(ratio.min() >= 0 and ratio.max() <= WMAX + 1e-9)}
    r0 = on.c.sl["ca1r"][0]
    own = all(((c - r0) // st["reg"]) in x["groups"] for x in st["log"] for c in x["cells"])
    res["iv_own_event_windows"] = {"ok": bool(own), "windows_with_plateaus": len(st["log"])}
    res["pass"] = bool(res["i_dry_equals_off"]["rates"] and res["i_dry_equals_off"]["w"] and res["ii_changes_only_on_plateau_cells"]["all_on_plateau_cells"]
                       and res["iii_bounds"]["ok"] and res["iv_own_event_windows"]["ok"] and st["plateaus"] > 0)
    res["wall_s"] = time.perf_counter() - t0
    out = ROOT / "results" / "b1r" / "checks_800.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    ch = sub.add_parser("check")
    ch.add_argument("--days", type=int, default=2)
    a = ap.parse_args(argv)
    from a0 import runner as A
    A.below_normal()
    return 0 if check(a.days)["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
