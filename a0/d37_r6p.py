"""D37 R6 follow-up (owner 2026-11-02, report-only, PC): the paired plasticity-off arm at S10c on seeds 102 and 101, and
R6's T1-S re-run with the reads R6 did not save. Licenses nothing; no fix.
- t1x: R6's T1-S (a0/d37_r6 t1, nursery S1 plastic, then day 2 plasticity off), plus in-event CA3i and non-ensemble CA3
  rates, whole day-2 waking rates, and every plastic set's w over w_start (5th/50th/95th) after day 1 and day 2. Its
  median must equal neura-1's R6 value (reproduction check, reported).
- paired: the same with day 1 plasticity off (a0/d37_r5 paired); T1-S/paired ratio.
One job at a time (owner: the PC is above 75% with one S10c job). Outputs results/d37_r6p/ ("report-only").

    python -m a0.d37_r6p job --kind t1x|paired --seed 102
    python -m a0.d37_r6p evaluate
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

from a0 import d36 as D36, d37_r6 as R6, pkg as K, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402

OUT = ROOT / "results" / "d37_r6p"
R6_DIR = ROOT / "results" / "d37_r6_cloud" / "results" / "d37_r6"
SEEDS = (102, 101)


def set_dists(c, w_start):
    d = {}
    for s_ in (1, 2, 3):
        m = (c.plastic == s_) & (w_start > 0)
        d[str(s_)] = np.percentile(c.w[m] / w_start[m], [5, 50, 95]).tolist() if m.any() else None
    if getattr(c, "inh4", None) is not None and np.any(c.inh4):
        i4 = np.nonzero(c.inh4)[0]
        d["4"] = np.percentile(c.w[i4] / w_start[i4], [5, 50, 95]).tolist()
    return d


def run_job(kind, seed, scale=1.0):
    """t1x or paired; the measure is R5.t1's spy with CA3i and non-ensemble counters added."""
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    D36.d36_params = R6._params_s10c(scale)
    D36.RT.RouteCircuit = D36Circuit
    ns, _ = K.nursery_seed()
    r = D36.D36Runner(W.build(1), D36.d36_params(), seed)
    r.enter_nursery(ns)
    c = r.c
    w_start = c.w.copy()
    if kind == "paired":
        r.plastic = False
    r._live_day(1, r.day_moments)
    dists = {"1": set_dists(c, w_start)}
    r.plastic = False
    r._sleep = lambda day: None
    ens = [np.asarray(e) for e in c.ev_ca3]
    c0, c1 = c.sl["ca3"]
    i0, i1 = c.sl["ca3i"]
    any_ens = np.zeros(c.N, bool)
    any_ens[np.unique(np.concatenate(ens))] = True
    non = np.zeros(c.N, bool)
    non[c0:c1] = True
    non &= ~any_ens
    cnt, tim = np.zeros(c.N), np.zeros(c.N)
    acc = {"ev_ms": 0.0, "ev_ca3i": 0.0, "ev_non": 0.0, "ev_act_other": 0.0, "ev_act_other_cells_ms": 0.0,
           "wk_ms": 0.0, "wk_ca3i": 0.0, "wk_non": 0.0, "wk_ens": 0.0}
    n_ens = int(any_ens.sum())
    base = r._run

    def spy(ms, **kw):
        res = base(ms, **kw)
        if not r.in_sleep:
            n = res[0] if isinstance(res, tuple) else res
            acc["wk_ms"] += ms
            acc["wk_ca3i"] += float(n[i0:i1].sum())
            acc["wk_non"] += float(n[non].sum())
            acc["wk_ens"] += float(n[any_ens].sum())
            if c.eli_groups:
                on = np.unique(np.concatenate([ens[g] for g in set(c.eli_groups)]))
                cnt[on] += n[on]
                tim[on] += ms / 1000.0
                oth = np.zeros(c.N, bool)
                oth[c0:c1] = True
                oth[on] = False
                acc["ev_ms"] += ms
                acc["ev_ca3i"] += float(n[i0:i1].sum())
                acc["ev_non"] += float(n[non].sum())
                acc["ev_act_other"] += float(n[oth].sum())
                acc["ev_act_other_cells_ms"] += float(oth.sum()) * ms
        return res
    r._run = spy
    r._live_day(2, r.day_moments)
    dists["2"] = set_dists(c, w_start)
    cells = np.nonzero(tim > 0)[0]
    rates = (cnt[cells] / tim[cells]).tolist()
    ev_s, wk_s = acc["ev_ms"] / 1000.0, acc["wk_ms"] / 1000.0
    n_i, n_non = i1 - i0, int(non.sum())
    res = {"kind": kind, "seed": seed, "rates": rates, "n_cells": int(len(cells)),
           "median_hz": float(np.median(rates)) if rates else None,
           "rates_p5_p25_p50_p75_p95": np.percentile(rates, [5, 25, 50, 75, 95]).tolist() if rates else None,
           "in_event_s": ev_s, "in_event_ca3i_hz": acc["ev_ca3i"] / n_i / ev_s if ev_s else None,
           "in_event_non_ensemble_ca3_hz": acc["ev_non"] / n_non / ev_s if ev_s else None,
           "in_event_active_other_ca3_hz": (acc["ev_act_other"] / (acc["ev_act_other_cells_ms"] / 1000.0)
                                           if acc["ev_act_other_cells_ms"] else None),
           "day2_waking_s": wk_s, "day2_waking_ca3i_hz": acc["wk_ca3i"] / n_i / wk_s,
           "day2_waking_non_ensemble_ca3_hz": acc["wk_non"] / n_non / wk_s,
           "day2_waking_ensemble_ca3_hz": acc["wk_ens"] / n_ens / wk_s,
           "n_ca3i": int(n_i), "n_non_ensemble": n_non, "n_ensemble": n_ens,
           "set_w_over_w_start_p5_p50_p95": dists, "wall_s": time.perf_counter() - t0, "peak_rss_mb": A.peak_rss_mb()
           if hasattr(A, "peak_rss_mb") else None}
    (OUT / f"{kind}_s{seed}{'_smoke' if scale != 1.0 else ''}.json").write_text(json.dumps(res, default=str), encoding="utf-8")
    print(json.dumps({"job": f"{kind}_s{seed}", "median_hz": res["median_hz"], "wall_s": round(res["wall_s"], 1)}),
          flush=True)
    return res


def evaluate():
    rows = {}
    for s in SEEDS:
        f1, fp = OUT / f"t1x_s{s}.json", OUT / f"paired_s{s}.json"
        if not (f1.exists() and fp.exists()):
            continue
        t, pa = json.loads(f1.read_text(encoding="utf-8")), json.loads(fp.read_text(encoding="utf-8"))
        r6 = json.loads((R6_DIR / f"t1_s{s}.json").read_text(encoding="utf-8"))
        r6_med = float(np.median(r6["rates"]))
        keys = ("median_hz", "rates_p5_p25_p50_p75_p95", "n_cells", "in_event_ca3i_hz", "in_event_non_ensemble_ca3_hz",
                "in_event_active_other_ca3_hz", "day2_waking_ca3i_hz", "day2_waking_non_ensemble_ca3_hz",
                "day2_waking_ensemble_ca3_hz", "set_w_over_w_start_p5_p50_p95")
        rows[str(s)] = {"t1x": {k: t[k] for k in keys}, "paired": {k: pa[k] for k in keys},
                        "T1S_over_paired": t["median_hz"] / pa["median_hz"] if pa["median_hz"] else None,
                        "reproduces_neura1_R6": {"neura1_median_hz": r6_med, "pc_median_hz": t["median_hz"],
                                                 "rates_equal": r6["rates"] == t["rates"]}}
    res = {"label": "D37 R6 follow-up, report-only", "per_seed": rows}
    (OUT / "evaluate.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps(res, default=str))
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    j = sub.add_parser("job")
    j.add_argument("--kind", choices=("t1x", "paired"), required=True)
    j.add_argument("--seed", type=int, required=True)
    j.add_argument("--scale", type=float, default=1.0)
    sub.add_parser("evaluate")
    a = ap.parse_args(argv)
    if a.cmd == "evaluate":
        evaluate()
        return 0
    A.below_normal()
    run_job(a.kind, a.seed, a.scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
