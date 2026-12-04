"""Q6b (DEVIATIONS.md Q6b, owner 2026-11-03): plateau-gated symmetric BTSP on set 3 (CA3 to CA3), D36a trigger. Model
code (in D36.VERSION_FILES). Form: Li et al. 2024 (Cell; STAR Methods p. e3 to e4, Eq. 1; facts F1290 to F1296).

In each plastic visit window with D36a plateaus (c.plat_step set by the scheduler before the call), the window is run
with record=True; afterwards every set-3 synapse onto a plateau cell is updated once (postsynaptic gating):
- ET of the presynaptic CA3 cell and PT of the plateau are exponential filters, tau 0.67 s each (Li), from 0 at the
  window start, 1 ms steps; ET scaled so a steady 12.4 Hz gives 1 (CA3 in-field peak, Mizuseki 2012, F0036;
  MODEL-ASSUMPTION, owner-accepted); PT scaled to peak 1 for the 300 ms plateau;
- x = the peak over the window of ET x PT; potentiation dW = (1 - W) q+(x), q+ Li's sigmoid (slope 0.1, midpoint 0.25)
  shifted and rescaled so q+(0) = 0 and q+(1) = 1 (MODEL-ASSUMPTION, owner-accepted);
- presynaptic activity threshold (owner 2026-11-03, declared): potentiation only if the input's ET peak in the near
  window (onset - 2 s to plateau end + 2 s) is at least 0.25 (about 3 Hz); with q6b_thr False every input potentiates;
- depotentiation (graded form of Li's binary term for 2 to 4 s offsets, MODEL-ASSUMPTION): an input below the threshold
  near but at or above it 2 to 4 s from the plateau: W <- W (1 - q+(a_far)), a_far its ET peak there;
- W = 0.25 x w / w_start (Li's network start w = 0.25), bounded in [0, 1]; set 3's kernel cap is raised from 2 x to
  4 x w_start (W 1) at attach. The base's per-cell sum normalisation and forgetting decay keep acting on set 3 (kernel
  plastic set 3; owner 2026-10-29: the normalisation is part of the plasticity rule).
With q6b_dry the update is computed but not written (the transparency check).

    python -m a0.q6b check        # build checks at 800 cells (PC)
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import world as W  # noqa: E402
from cpm.circuit import DT  # noqa: E402

WIN_MS = (50, 142, 300, 1000)                            # step 1a windows (owner 2026-11-07: 50, 142 (Mishra 2016, F0940), 300 ms and 1 s)
TAU_MS, FULL_HZ, PLAT_MS, W_START, THR, NEAR_MS, FAR_MS, CAP = 670.0, 12.4, 300.0, 0.25, 0.25, 2000.0, 4000.0, 4.0


def qplus(x):
    s = lambda v: 1.0 / (1.0 + np.exp(-(v - 0.25) / 0.1))  # noqa: E731
    return np.clip((s(x) - s(0.0)) / (s(1.0) - s(0.0)), 0.0, 1.0)


def attach(r):
    c, p = r.c, r.c.p
    c0, c1 = c.sl["ca3"]
    s3 = np.nonzero(c.plastic == 3)[0]
    w_start = c.w[s3].copy()
    cap = float(p.get("q6b_cap", CAP))                   # owner 2026-11-07, rank 3: 8 and 16; default 4 gives the same floats
    c.wcap[s3] = cap * w_start
    if getattr(c, "wcap_orig", None) is not None and len(c.wcap_orig) == len(c.w):
        c.wcap_orig[s3] = cap * w_start
    by_post = {}
    for k in s3:
        by_post.setdefault(int(c.post[k]), []).append(int(k))
    by_post = {k: np.asarray(v) for k, v in by_post.items()}
    st = {"q_w0": 1.0 / cap, "s3": s3, "w_start": w_start, "thr": bool(p.get("q6b_thr", True)), "binary": p.get("q6b_rule") == "binary", "dry": bool(p.get("q6b_dry")), "log": [],
          "plateaus": 0, "n_pot": 0, "n_dep": 0, "windows": 0,
          "win_ms": p.get("q6b_win_ms"), "win_n": p.get("q6b_win_n"), "rel": p.get("q6b_rel")}   # R1 / R2 diagnostics, None by default
    run0 = c.run

    def run(ms, *a, **kw):
        plastic = kw.get("plastic", a[0] if a else True)
        cells = np.nonzero(c.plat_step >= 0)[0]
        if not (plastic and len(cells)):
            return run0(ms, *a, **kw)
        hits = {int(x): int(c.plat_step[x]) for x in cells if c0 <= x < c1}
        want_rec = kw.get("record", False)
        res = run0(ms, *a, **dict(kw, record=True))
        rec = res[-1] if isinstance(res, tuple) else None
        out = res if want_rec else (res[:-1] if len(res) > 2 else res[0])
        n_pot, n_dep, wq = _update(c, st, by_post, hits, rec, int(round(ms / DT)), c0)
        st["plateaus"] += len(hits)
        st["n_pot"] += n_pot
        st["n_dep"] += n_dep
        st["windows"] += 1
        st["log"].append({"win": st["windows"], "place": getattr(r, "_cur_place", None), "cells": sorted(hits),
                          "onset_steps": [hits[k] for k in sorted(hits)], "n_pot": n_pot, "n_dep": n_dep, "W_p50_p95_max": wq})
        return out
    c.run = run
    r.q6b = st
    return st


def _update(c, st, by_post, hits, rec, n, c0):
    cells = [k for k in sorted(hits) if k in by_post]
    if not cells:
        return 0, 0, None
    syn = np.concatenate([by_post[k] for k in cells])
    post_of = np.concatenate([np.full(len(by_post[k]), i) for i, k in enumerate(cells)])
    on_ms = np.array([hits[k] * DT for k in cells])
    cols = c.pre[syn] - c0
    spd = int(round(1.0 / DT))
    n_ms = n // spd
    uc, inv = np.unique(cols, return_inverse=True)
    sp = rec[: n_ms * spd][:, uc].reshape(n_ms, spd, len(uc)).sum(1, dtype=np.int16)
    et = np.zeros(len(uc))
    pt = np.zeros(len(cells))
    pt_peak = 1.0 - np.exp(-PLAT_MS / TAU_MS)
    best = np.zeros(len(syn))
    near = np.zeros(len(syn))
    far = np.zeros(len(syn))
    on_s, end_s = on_ms[post_of], on_ms[post_of] + PLAT_MS
    for t in range(n_ms):
        et += (1.0 / TAU_MS) * (sp[t] * (1000.0 / FULL_HZ) - et)
        pt += (1.0 / TAU_MS) * (((t >= on_ms) & (t < on_ms + PLAT_MS)).astype(float) - pt)
        e = et[inv]
        np.maximum(best, e * pt[post_of] / pt_peak, out=best)
        d = np.where(t < on_s, on_s - t, np.maximum(t - end_s, 0.0))
        m_near = d <= NEAR_MS
        near = np.where(m_near, np.maximum(near, e), near)
        far = np.where((~m_near) & (d <= FAR_MS), np.maximum(far, e), far)
    off = np.r_[0, np.cumsum([len(by_post[k]) for k in cells])]
    if st.get("log_windows") or st.get("win_ms"):     # non-oracle study (owner 2026-11-07): pre spikes in plateau onset - W to end + W; read-only unless win_ms is set
        st["_wins"] = {}
        for wm in sorted(set(WIN_MS) | ({int(st["win_ms"])} if st.get("win_ms") else set())):
            cnt = np.zeros(len(syn), np.int16)
            for i in range(len(cells)):
                lo, hi = max(int(on_ms[i] - wm), 0), min(int(on_ms[i] + PLAT_MS + wm), n_ms)
                if hi > lo:
                    cnt[off[i]:off[i + 1]] = np.minimum(sp[lo:hi, inv[off[i]:off[i + 1]]].sum(0, dtype=np.int64), 32767)
            st["_wins"][wm] = cnt
        if st.get("log_coinc"):                       # identity test 1b proper (owner 2026-11-07): read-only. Per input: pre spikes during the plateau (wp),
            # pre spikes within +/- W ms of a post spike during the plateau (cW), and plateau ms covered by that +/- W mask (covW, the chance baseline)
            pc = np.asarray(cells, np.int64) - c0
            if rec.shape[0] < n_ms * spd:                 # lean path (a0/lean.py): rec is already one row per ms
                spp = (rec[:n_ms][:, pc] > 0).astype(np.int32)
            else:
                spp = (rec[: n_ms * spd][:, pc].reshape(n_ms, spd, len(pc)).sum(1) > 0).astype(np.int32)
            csum = np.vstack([np.zeros((1, len(pc)), np.int32), np.cumsum(spp, 0)])
            tt = np.arange(n_ms)
            wp = np.zeros(len(syn), np.int16)
            for Wc in (5, 10):
                mask = (csum[np.minimum(tt + Wc + 1, n_ms)] - csum[np.maximum(tt - Wc, 0)]) > 0
                cW = np.zeros(len(syn), np.int16)
                cov = np.zeros(len(syn), np.int16)
                for i in range(len(cells)):
                    lo, hi = max(int(on_ms[i]), 0), min(int(on_ms[i] + PLAT_MS), n_ms)
                    if hi > lo:
                        blk = sp[lo:hi, inv[off[i]:off[i + 1]]].astype(np.int64)
                        mk = mask[lo:hi, i]
                        cW[off[i]:off[i + 1]] = np.minimum((blk * mk[:, None]).sum(0), 32767)
                        wp[off[i]:off[i + 1]] = np.minimum(blk.sum(0), 32767)
                        cov[off[i]:off[i + 1]] = int(mk.sum())
                st["_wins"][f"c{Wc}"] = cW
                st["_wins"][f"cov{Wc}"] = cov
            st["_wins"]["wp"] = wp
    k3 = np.searchsorted(st["s3"], syn)
    ws = st["w_start"][k3]
    Wv = st["q_w0"] * c.w[syn] / ws
    if st["thr"]:
        pot = near >= (st.get("burst_thr") or THR)          # S2L diagnostic (a0/s2l.py) may raise the potentiation test; None everywhere else
        dep = (~pot) & (far >= THR)
    else:
        pot = np.ones(len(syn), bool)
        dep = np.zeros(len(syn), bool)
    if st.get("gate") is not None:                    # MG diagnostic (a0/mg.py); None in every other run
        pot = pot & st["gate"][c.pre[syn]]
    if st.get("gate_fn") is not None:                 # MM diagnostic, memory-level gate (a0/mg.py); None in every other run
        pot = pot & st["gate_fn"](syn)
    if st.get("win_ms"):                              # R1 diagnostic (owner 2026-11-07): pre must fire at least win_n spikes within win_ms of the plateau; None everywhere else
        pot = pot & (st["_wins"][int(st["win_ms"])] >= int(st.get("win_n") or 1))
    if st.get("rel"):                                 # R2 diagnostic (owner 2026-11-07): near-plateau trace at least rel x the post cell's strongest input in this window
        mx = np.maximum.reduceat(near, off[:-1])
        pot = pot & (near >= float(st["rel"]) * mx[post_of])
    Wn = Wv.copy()
    if st.get("binary"):                              # RP (owner 2026-11-04): Li 2024 binary rule (Eq. 1) with the activity threshold
        Wn[pot] = 1.0
        Wn[dep] = 0.0
    else:
        Wn[pot] += (1.0 - Wn[pot]) * qplus(best[pot])
        Wn[dep] *= 1.0 - qplus(far[dep])
    if st.get("gain_fn") is not None:                # DGT soft gate (a0/dgt.py, Item 20): raises of untagged pairs scaled; None in every other run
        up = Wn > Wv
        Wn = np.where(up, Wv + (Wn - Wv) * st["gain_fn"](syn), Wn)
    if st.get("dep_fn") is not None:                 # Item 47d overlap depression (a0/dgt.py "sdNN"): marked synapses go to at most Wv x f, no raise; None in every other run
        dm, df = st["dep_fn"](syn)
        Wn = np.where(dm, np.minimum(Wn, Wv * df), Wn)
    Wn = np.clip(Wn, 0.0, 1.0)
    if not st["dry"]:
        c.w[syn] = ws * Wn / st["q_w0"]
    if st.get("on_update") is not None:               # a0/keep.py, read-only
        st["on_update"](c, syn, Wv, Wn, near, far)
    return int(np.sum(Wn > Wv + 1e-12)), int(np.sum(Wn < Wv - 1e-12)), np.percentile(Wn, [50, 95, 100]).tolist()


def summary(r):
    st = r.q6b
    c = r.c
    Wall = W_START * c.w[st["s3"]] / st["w_start"]
    return {"ca3_0": int(c.sl["ca3"][0]), "plateaus": st["plateaus"], "windows": st["windows"], "n_pot": st["n_pot"], "n_dep": st["n_dep"], "thr": st["thr"],
            "W_p5_p50_p95_p99_max": np.percentile(Wall, [5, 50, 95, 99, 100]).tolist(),
            "frac_W_above_0_26": float(np.mean(Wall > 0.26)), "log": st["log"]}


# ---------------------------------------------------------------- build checks at 800 cells (PC)
def _runner(extra, seed=101):
    from a0 import d36 as D36, d47 as P
    from cpm.circuit_d36 import D36Circuit
    D36.RT.RouteCircuit = D36Circuit
    p = dict(D36.d36_params("800"), d37_set1_pstdp_off=True, q10_set4_static=True, **P.Q56, **extra)
    r = D36.D36Runner(W.build(1), p, seed)
    if p.get("q6b"):
        attach(r)
    return r


def _drive(r, w_start_all, o):
    """Recurrent drive onto each plateau cell at its plateau place and at other places, from the run's last-visit CA3
    counts (templates) and the set-3 weights, over the same with the start weights."""
    c = r.c
    st = r.q6b
    tpl = {int(k): v["v"] for k, v in (o.get("templates_ca3") or {}).items()}
    if not tpl or not st["log"]:
        return None
    c0 = c.sl["ca3"][0]
    places = sorted(tpl)
    R = np.array([np.asarray(tpl[P], float) for P in places]).T
    own, oth = [], []
    for x in st["log"]:
        for cell in x["cells"]:
            ks = np.nonzero((c.plastic == 3) & (c.post == cell))[0]
            pre = c.pre[ks] - c0
            d = (R[pre] * c.w[ks][:, None]).sum(0) / np.maximum((R[pre] * w_start_all[ks][:, None]).sum(0), 1e-9)
            if x["place"] in places:
                i = places.index(x["place"])
                own.append(float(d[i]))
                oth.append(float(np.mean(np.delete(d, i))))
    return {"own_over_start_mean": float(np.mean(own)) if own else None, "other_over_start_mean": float(np.mean(oth)) if oth else None,
            "n": len(own)}


def check(days=2):
    t0 = time.perf_counter()
    res = {}
    import tempfile
    tmp = Path(tempfile.mkdtemp())
    off = _runner({})
    o_off = off.run_lived(tmp / "off_run.json", days)
    dry = _runner({"q6b": True, "q6b_dry": True})
    o_dry = dry.run_lived(tmp / "dry_run.json", days)
    res["i_dry_equals_off"] = {"rates": o_off["rates"] == o_dry["rates"], "w": bool(np.array_equal(off.c.w, dry.c.w)),
                               "dry_plateaus": dry.q6b["plateaus"], "dry_n_pot_computed": dry.q6b["n_pot"]}
    arms = {}
    for nm, thr in (("thr", True), ("nothr", False)):
        on = _runner({"q6b": True, "q6b_thr": thr})
        w_start = on.c.w.copy()
        o = on.run_lived(tmp / f"on_{nm}_run.json", days)
        st = on.q6b
        s3 = st["s3"]
        ch = np.nonzero(on.c.w[s3] != w_start[s3])[0]
        plat = set(cl for x in st["log"] for cl in x["cells"])
        Wv = W_START * on.c.w[s3] / st["w_start"]
        other = (on.c.plastic != 3) & (on.c.plastic != 1)
        arms[nm] = {"n_set3_changed": int(len(ch)), "all_changes_on_plateau_cells": bool(all(int(on.c.post[s3[k]]) in plat for k in ch)),
                    "n_plateau_cells": len(plat), "plateaus": st["plateaus"], "n_pot": st["n_pot"], "n_dep": st["n_dep"],
                    "W_min": float(Wv.min()), "W_max": float(Wv.max()), "bounds_ok": bool(Wv.min() >= 0 and Wv.max() <= 1 + 1e-9),
                    "other_sets_static": bool(np.array_equal(on.c.w[other], w_start[other])),
                    "q6_wstep_guard_calls": on.q6_checks,
                    "ca3_by_day": [x.get("ca3") for x in o["rates"]], "max1s_ca3_by_day": [x.get("max1s_ca3") for x in o["rates"]],
                    "W_p50_p95_p99": np.percentile(Wv, [50, 95, 99]).tolist()}
        try:
            arms[nm]["drive"] = _drive(on, w_start, o)
        except Exception as e:                       # report field only
            arms[nm]["drive"] = f"not computed: {e}"
    arms["off_ca3_by_day"] = [x.get("ca3") for x in o_off["rates"]]
    res["arms"] = arms
    a, b = arms["thr"], arms["nothr"]
    rate_diff = max(abs(x / y - 1.0) for x, y in zip(a["ca3_by_day"], b["ca3_by_day"]) if x and y)
    res["threshold_changes_nothing"] = {"rule": "pre-set: CA3 daily rates within 5% and set-3 synapses changed within 10% between arms",
                                        "max_rate_diff": rate_diff,
                                        "changed_ratio": a["n_set3_changed"] / max(b["n_set3_changed"], 1),
                                        "value": bool(rate_diff <= 0.05 and abs(a["n_set3_changed"] / max(b["n_set3_changed"], 1) - 1.0) <= 0.10)}
    from a0 import d36 as D36
    res["version"] = D36.version()
    res["pass"] = bool(res["i_dry_equals_off"]["rates"] and res["i_dry_equals_off"]["w"] and dry.q6b["plateaus"] > 0
                       and all(arms[k]["all_changes_on_plateau_cells"] and arms[k]["bounds_ok"] and arms[k]["other_sets_static"]
                               and arms[k]["n_set3_changed"] > 0 for k in ("thr", "nothr")))
    res["wall_s"] = time.perf_counter() - t0
    out = ROOT / "results" / "q6b" / "checks_800.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "arms"}, default=str))
    print(json.dumps({k: {m: x for m, x in v.items() if m != "log"} if isinstance(v, dict) else v for k, v in arms.items()}, default=str))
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
