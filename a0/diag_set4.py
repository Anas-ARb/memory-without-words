"""D29 diagnostic (ii) (DEVIATIONS.md D29 item 1): the two halves of every set-4 update, per CA3 cell and day, on the
current D13 rule at S10c (candidate B01, seed 101, lived days 1 to 3). Diagnostics only; not a result.

The recording kernel is generated from cpm.circuit_d21._kernel_d21's own source plus lines tagged "# D29 rec" that
write only to five new per-post-cell arrays; with those lines and the extra arguments removed the text equals
_kernel_d21 (gated check). It replaces circuit_d21._kernel_d21 in this process only; no file is edited.
    Y  = sum of eta x y_post at CA3i spikes          (coincidence half at interneuron spikes)
    Al = sum of -eta x alpha_post at CA3i spikes     (rate half)
    X  = sum of eta x x_pre at CA3 spikes            (coincidence half at pyramidal spikes)
    R1, R2 = the realised changes after clipping at CA3i and at CA3 spikes

    python -m a0.diag_set4 run
"""
from __future__ import annotations

import inspect
import json
import sys
import time
from pathlib import Path

import numpy as np
from numba import njit

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import s10c as S, guards as G, runner as A  # noqa: E402
from cpm import circuit_d21 as C21, world as W  # noqa: E402
from cpm.circuit_d18 import btsp_dw  # noqa: E402
from cpm.circuit_s10c import S10cCircuit  # noqa: E402

T = "  # D29 rec"
OUT = ROOT / "results" / "d29"
CONF = ROOT / "results" / "s10c_retune" / "cloud" / "B01_s101_d4_summary.json"


def make_kernel():
    src = inspect.getsource(C21._kernel_d21.py_func)
    lines = src.splitlines()
    out = []
    n_w4 = 0
    for ln in lines:
        if ln.startswith("@"):
            continue
        if ln.rstrip().endswith("gate):  # D21 gate"):
            out.append(ln.replace("gate):  # D21 gate", "gate,  # D21 gate"))
            out.append("                d4y, d4a, d4x, d4r1, d4r2):" + T)
            continue
        out.append(ln.replace("def _kernel_d21(", "def _kernel_d29("))
        s = ln.strip()
        ind = ln[:len(ln) - len(ln.lstrip())]
        if s == "v = w[k] + eta4 * (ypost[post[k]] - alpha[post[k]])":
            out += [ind + "d4y[post[k]] += eta4 * ypost[post[k]]" + T, ind + "d4a[post[k]] -= eta4 * alpha[post[k]]" + T,
                    ind + "wo4 = w[k]" + T]
        elif s == "v = w[k] + eta4 * xpre[pre[k]]":
            out += [ind + "d4x[post[k]] += eta4 * xpre[pre[k]]" + T, ind + "wo4 = w[k]" + T]
        elif s == "w[k] = wmin4 if v < wmin4 else (wmax4 if v > wmax4 else v)":
            n_w4 += 1
            out.append(ind + ("d4r1" if n_w4 == 1 else "d4r2") + "[post[k]] += w[k] - wo4" + T)
    if n_w4 != 2:
        raise SystemExit("D29: set-4 lines not found as expected")
    text = "\n".join(out) + "\n"
    back = [ln for ln in text.splitlines() if not ln.endswith(T)]
    back = [ln.replace("_kernel_d29(", "_kernel_d21(").replace("gate,  # D21 gate", "gate):  # D21 gate") for ln in back]
    orig = [ln for ln in lines if not ln.startswith("@")]
    if back != orig:
        raise SystemExit("D29: text check against _kernel_d21 failed")
    ns = {"np": np, "btsp_dw": btsp_dw}
    exec(compile(text, "<d29_kernel>", "exec"), ns)
    return njit(ns["_kernel_d29"])


ACC = {}


def install():
    k29 = make_kernel()

    def wrapper(*args):
        N = len(args[1])
        if not ACC or len(ACC["d4y"]) != N:
            for nm in ("d4y", "d4a", "d4x", "d4r1", "d4r2"):
                ACC[nm] = np.zeros(N)
        k29(*args, ACC["d4y"], ACC["d4a"], ACC["d4x"], ACC["d4r1"], ACC["d4r2"])
    C21._kernel_d21 = wrapper


def run():
    install()
    p = json.loads((S.GRID / "B01.json").read_text(encoding="utf-8"))
    S.RT.RouteCircuit = S10cCircuit
    world = W.build(1)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    t0 = time.perf_counter()
    r = S.S10cRunner(world, p, 101)
    r.early_stop = False
    c = r.c
    c0, c1 = c.sl["ca3"]
    n4 = np.bincount(c.post[c.inh4], minlength=c.N)[c0:c1]
    ens = np.unique(np.concatenate([np.asarray(e) for e in c.ev_ca3])) - c0
    days = []
    for day in (1, 2, 3):
        for v in ACC.values():
            v[:] = 0.0
        rr = r._live_day(day, by_day)
        gp, gn = r._guard_cues(day)
        g1 = G.g1_day(rr, gp, gn, c)
        g1["day"] = day
        r.out["a0"]["g1"].append(g1)
        r._day_probes(day)
        pc = r.out["d13"]["daily"][-1]["per_cell"]
        days.append({"day": day, "rates": {k: rr.get(k) for k in ("ca3", "ca3i", "ca1", "dg", "ev", "eci", "ca1r", "ec5")},
                     "cue_mean": g1["ca3_cue_mean"],
                     **{nm: ACC[nm][c0:c1].tolist() for nm in ("d4y", "d4a", "d4x", "d4r1", "d4r2")},
                     "r0_hz": pc["r0_hz"], "waking_rate_hz": pc["waking_rate_hz"], "set4_mean_per_post": pc["set4_mean_per_post"]})
        print(json.dumps({"day": day, "wall_s": round(time.perf_counter() - t0, 1), "ca3": rr["ca3"], "ca3i": rr["ca3i"],
                          "cue_mean": g1["ca3_cue_mean"], "sum_Y": float(ACC["d4y"].sum()), "sum_Al": float(ACC["d4a"].sum()),
                          "sum_X": float(ACC["d4x"].sum())}), flush=True)
    ref = json.loads(CONF.read_text(encoding="utf-8"))["rates"][:3] if CONF.exists() else None
    keys = ("ca3", "ca3i", "ca1", "dg", "ev", "eci", "ca1r", "ec5")
    ident = None if ref is None else all(d["rates"][k] == rr_.get(k) for d, rr_ in zip(days, ref) for k in keys)
    out = {"label": "D29 diagnostic (ii), not a result", "cand": "B01", "seed": 101, "identity_days_1_3_vs_confirmation": ident,
           "n4_per_cell": n4.tolist(), "ensemble_cells": ens.tolist(), "days": days, "wall_s": time.perf_counter() - t0}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "diag_ii_B01_s101.json").write_text(json.dumps(out), encoding="utf-8")
    print(json.dumps({"identity_days_1_3_vs_confirmation": ident, "wall_s": round(out["wall_s"], 1)}))
    analyse(out)


def analyse(out):
    d3 = out["days"][2]
    n4 = np.asarray(out["n4_per_cell"], float)
    Y, Al, X = (np.asarray(d3[k]) for k in ("d4y", "d4a", "d4x"))
    R = np.asarray(d3["d4r1"]) + np.asarray(d3["d4r2"])
    r0 = np.asarray(d3["r0_hz"], float)
    rate = np.asarray(d3["waking_rate_hz"], float)
    ens = np.zeros(len(n4), bool)
    ens[out["ensemble_cells"]] = True
    q1, q2 = np.quantile(r0[~ens], [1 / 3, 2 / 3])
    groups = {"ensemble": ens, "non_ens_low_r0": (~ens) & (r0 <= q1), "non_ens_mid_r0": (~ens) & (r0 > q1) & (r0 <= q2),
              "non_ens_high_r0": (~ens) & (r0 > q2)}
    res = {}
    for g, m in groups.items():
        per = lambda a: float(np.mean(a[m] / np.maximum(n4[m], 1)))  # noqa: E731
        coinc = Y[m] + X[m]
        share = float(np.sum(coinc) / max(np.sum(coinc) + np.sum(np.abs(Al[m])), 1e-12))
        res[g] = {"n": int(m.sum()), "Y_per_syn": per(Y), "Al_per_syn": per(Al), "X_per_syn": per(X),
                  "net_intended_per_syn": per(Y + Al + X), "realised_per_syn": per(R),
                  "coincidence_share": share, "rate_over_r0": float(np.mean(rate[m]) / max(np.mean(r0[m]), 1e-12)),
                  "frac_cells_net_positive_while_below_r0": float(np.mean(((Y + Al + X)[m] > 0) & (rate[m] < r0[m])))}
    out_a = {"day": 3, "groups": res}
    (OUT / "diag_ii_analysis.json").write_text(json.dumps(out_a, indent=1), encoding="utf-8")
    for g, v in res.items():
        print(g, json.dumps({k: (round(x, 4) if isinstance(x, float) else x) for k, x in v.items()}))


def main(argv=None):
    from a0 import d13 as D13
    if D13.busy():
        raise SystemExit(f"{D13.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
