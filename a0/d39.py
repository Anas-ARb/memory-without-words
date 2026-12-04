"""D39 (DEVIATIONS.md D39): T1 counts only cells whose own-event peak exceeds 2 Hz (Mizuseki 2012's field criterion
mapped to event windows). The T1 measure is R5's (nursery S1 plastic on world 1, then day 2 plasticity off, own-event
rates on day 2), with per-cell, per-event accounting added. Report-only scoring change; no model change.
- own event of cell c: key (place, sorted active groups whose ensemble contains c), over day-2 waking windows
- r(c, e): c's spikes over key e's windows / their time; peak(c) = max over e; counted if peak(c) > 2 Hz
- T1 = median over counted cells of own-event spikes / own-event time (unchanged statistic, band 5 to 7 Hz)
Sizes: "800" (D37 R5 parameters) and "s10c" (R6 parameters, a0/params_d36_s10c.json). Outputs results/d39/.

    python -m a0.d39 job --size 800|s10c --seed 105 [--scale 0.01]
    python -m a0.d39 evaluate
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

OUT = ROOT / "results" / "d39"
PEAK_HZ = 2.0
BAND = (5.0, 7.0)
_orig = D36.d36_params
JOBS = {"rescore_r5": [("800", 105), ("800", 106)], "rescore_r6": [("s10c", 101), ("s10c", 102)],
        "confirm": [("s10c", 107), ("s10c", 108)]}
OLD = {("800", 105): 6.413115549366777, ("800", 106): 6.637100464144175}       # D37 R5 all-cell medians (results/d36/checks/d37_r5.json)


def _params(size, scale):
    if size == "s10c":
        return R6._params_s10c(scale)

    def f(*a, **k):
        p = dict(_orig(*a, **k), d37_set1_pstdp_off=True)
        return A.apply_time_scale(scale, p) if scale != 1.0 else p
    return f


def pct(x, q=(5, 50, 95)):
    return np.percentile(x, q).tolist() if len(x) else None


def run_job(size, seed, scale=1.0, pfun=None, out=None):
    """pfun and out (D41): another parameter function and output folder; defaults are D39's."""
    out = out or OUT
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    D36.d36_params = pfun or _params(size, scale)
    D36.RT.RouteCircuit = D36Circuit
    ns, _ = K.nursery_seed()
    r = D36.D36Runner(W.build(1), D36.d36_params(), seed)
    r.enter_nursery(ns)
    r._live_day(1, r.day_moments)
    r.plastic = False
    r._sleep = lambda day: None
    c = r.c
    ens = [np.asarray(e) for e in c.ev_ca3]
    member = [np.zeros(c.N, bool) for _ in ens]
    for g, e in enumerate(ens):
        member[g][e] = True
    cnt, tim = np.zeros(c.N), np.zeros(c.N)
    ev = {}                                               # (cell, place, groups) -> [spikes, s]
    base = r._run

    def spy(ms, **kw):
        res = base(ms, **kw)
        if c.eli_groups and not r.in_sleep:
            n = res[0] if isinstance(res, tuple) else res
            gs = sorted(set(int(g) for g in c.eli_groups))
            on = np.unique(np.concatenate([ens[g] for g in gs]))
            cnt[on] += n[on]
            tim[on] += ms / 1000.0
            place = r._cur_place
            for cell in on.tolist():
                key = (cell, place, tuple(g for g in gs if member[g][cell]))
                a = ev.setdefault(key, [0.0, 0.0])
                a[0] += float(n[cell])
                a[1] += ms / 1000.0
        return res
    r._run = spy
    r._live_day(2, r.day_moments)
    cells = np.nonzero(tim > 0)[0]
    rates = cnt[cells] / tim[cells]
    peak = {}
    for (cell, _, _), (sp, s) in ev.items():
        peak[cell] = max(peak.get(cell, 0.0), sp / s)
    pk = np.array([peak[int(x)] for x in cells])
    keep = pk > PEAK_HZ
    n_ca3 = c.sl["ca3"][1] - c.sl["ca3"][0]
    res = {"size": size, "seed": seed, "scale": scale, "n_candidates": int(len(cells)), "n_counted": int(keep.sum()),
           "frac_of_candidates": float(keep.mean()) if len(cells) else None, "frac_of_ca3": float(keep.sum() / n_ca3),
           "n_ca3": int(n_ca3), "median_all_hz": float(np.median(rates)) if len(cells) else None,
           "median_rule_hz": float(np.median(rates[keep])) if keep.any() else None,
           "rates_all_p5_p50_p95": pct(rates), "rates_counted_p5_p50_p95": pct(rates[keep]), "peak_p5_p50_p95": pct(pk),
           "n_events_per_cell_p5_p50_p95": pct(np.bincount([k[0] for k in ev], minlength=c.N)[cells]),
           "rates_all": rates.tolist(), "peak": pk.tolist(), "wall_s": time.perf_counter() - t0}
    tag = f"{size}_s{seed}" + ("_smoke" if scale != 1.0 else "")
    (out / f"{tag}.json").write_text(json.dumps(res, default=str), encoding="utf-8")
    print(json.dumps({"job": tag, "median_all": res["median_all_hz"], "median_rule": res["median_rule_hz"],
                      "counted": res["frac_of_candidates"], "wall_s": round(res["wall_s"], 1)}), flush=True)
    return res


def old_median(size, seed):
    if (size, seed) in OLD:
        return OLD[(size, seed)]
    f = ROOT / "results" / "d37_r6_cloud" / "results" / "d37_r6" / f"t1_s{seed}.json"
    return float(np.median(json.loads(f.read_text(encoding="utf-8"))["rates"])) if f.exists() else None


def evaluate():
    rows = {}
    for grp, jobs in JOBS.items():
        for size, seed in jobs:
            f = OUT / f"{size}_s{seed}.json"
            if not f.exists():
                continue
            x = json.loads(f.read_text(encoding="utf-8"))
            old = old_median(size, seed)
            m = x["median_rule_hz"]
            rows[f"{grp}:{size}:{seed}"] = {
                "old_all_cell_median_hz": old, "old_score": None if old is None else bool(BAND[0] <= old <= BAND[1]),
                "rerun_all_cell_median_hz": x["median_all_hz"],
                "reproduces_old": None if old is None else (abs(x["median_all_hz"] - old) < 1e-9),
                "rule_median_hz": m, "rule_score": bool(m is not None and BAND[0] <= m <= BAND[1]),
                "n_candidates": x["n_candidates"], "n_counted": x["n_counted"], "frac_of_candidates": x["frac_of_candidates"],
                "frac_of_ca3": x["frac_of_ca3"], "rates_counted_p5_p50_p95": x["rates_counted_p5_p50_p95"],
                "peak_p5_p50_p95": x["peak_p5_p50_p95"], "n_events_per_cell_p5_p50_p95": x["n_events_per_cell_p5_p50_p95"]}
    conf = [v for k, v in rows.items() if k.startswith("confirm:")]
    res = {"label": "D39 re-score and confirmation, scoring change only", "rows": rows,
           "confirm_pass": bool(len(conf) == 2 and all(v["rule_score"] for v in conf))}
    (OUT / "evaluate.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps(res, default=str))
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    j = sub.add_parser("job")
    j.add_argument("--size", choices=("800", "s10c"), required=True)
    j.add_argument("--seed", type=int, required=True)
    j.add_argument("--scale", type=float, default=1.0)
    sub.add_parser("evaluate")
    a = ap.parse_args(argv)
    if a.cmd == "evaluate":
        evaluate()
        return 0
    A.below_normal()
    run_job(a.size, a.seed, a.scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
