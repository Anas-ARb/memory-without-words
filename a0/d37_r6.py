"""D37 items 5 and 7 / D36 R6 (DEVIATIONS.md D36 item 9, D37): at S10c, seeds 101 and 102, on neura-1 with the PC-built
worlds (D38).
- R6 (B01 + D36 + D36a + D37, calibrated r_on from a0/params_d36_s10c.json): T1-S (nursery S1 plastic, then day 2
  plasticity off; in-event median 5 to 7 Hz), T2 (ensemble waking mean 0.5 to 2.0 Hz on world 1 days 1 and 2) and T3
  (ensemble share at most 0.50). The calibration never saw S10c.
- R6a (B01 with the old set 2, D36 off, + D37): 4 lived days; B01's filters H1 to H6 (a0/s10c.py filters) and D13b's
  smoke gate (c) (day-4 cue mean at or above day 2). No re-tune: a failed filter stops (D37 S4).
Outputs results/d37_r6/ ("build check, not a result"). D38: run with NEURA_WORLD_DIR set (a0/world_ship.install).

    python -m a0.d37_r6 job --kind t1|world|r6a --seed 101 [--scale 0.01]
    python -m a0.d37_r6 evaluate
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import world_ship  # noqa: E402

world_ship.install()

from a0 import d13 as D13, d36 as D36, d36_r5 as R5, runner as A, s10c as S  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402

OUT = ROOT / "results" / "d37_r6"
SEEDS = (101, 102)
SEEDS_R6A = (101, 102, 103, 104)
_orig = D36.d36_params


def _params_s10c(scale):
    def f(*a, **k):
        p = dict(_orig("s10c", **k), d37_set1_pstdp_off=True)
        return A.apply_time_scale(scale, p) if scale != 1.0 else p
    return f


def run_job(kind, seed, scale=1.0):
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    tag = f"{kind}_s{seed}" + ("_smoke" if scale != 1.0 else "")
    if kind in ("t1", "world"):
        D36.d36_params = _params_s10c(scale)
        res = R5.t1(seed) if kind == "t1" else R5.world_days(seed, d36=True)
    else:
        D36.RT.RouteCircuit = D36Circuit
        p, _ = D36.R.load_cand()
        p = dict(p, d37_set1_pstdp_off=True)
        if scale != 1.0:
            p = A.apply_time_scale(scale, p)
        world = W.build(1)
        r = D36.D36Runner(world, p, seed)
        days = 1 if scale != 1.0 else 4
        import numpy as np
        w_start = r.c.w.copy()
        dists = {}
        live = r._live_day

        def spy(day, by_day):
            rr = live(day, by_day)
            c = r.c
            d = {}
            for s_ in (1, 2, 3):
                m = (c.plastic == s_) & (w_start > 0)
                d[str(s_)] = np.percentile(c.w[m] / w_start[m], [5, 50, 95]).tolist()
            i4 = np.nonzero(c.inh4)[0]
            d["4"] = np.percentile(c.w[i4] / w_start[i4], [5, 50, 95]).tolist()
            dists[str(day)] = d
            return rr
        r._live_day = spy
        out = r.run_lived(OUT / f"{tag}_run.json", days)
        n_ca3 = r.c.sl["ca3"][1] - r.c.sl["ca3"][0]
        early = dict(out, rates=[x for x in out["rates"] if x["day"] <= 2],
                     probes=[x for x in out["probes"] if x.get("day", 0) <= 2])
        early["a0"] = dict(out["a0"], g1=[x for x in out["a0"]["g1"] if x["day"] <= 2])
        res = {"kind": "r6a", "seed": seed, "days": days, "filters": S.filters(early, r.c, n_ca3),
               "filters_all_days_report": S.filters(out, r.c, n_ca3), "set_w_over_w_start_p5_p50_p95_by_day": dists,
               "smoke_gate": D13.smoke_gates(out) if days == 4 else None,
               "rates": out.get("rates"), "cue_mean": {x["day"]: x["ca3_cue_mean"] for x in out["a0"]["g1"]},
               "cues_below_5pct": {x["day"]: sum(1 for v in x["ca3_cue"].values() if v < 0.05) for x in out["a0"]["g1"]},
               "ens_other": {x["day"]: x.get("ensemble_other_ratio") for x in out["d13"]["daily"]}}
    res["wall_s"] = time.perf_counter() - t0
    res["world_dir"] = os.environ.get("NEURA_WORLD_DIR")
    (OUT / f"{tag}.json").write_text(json.dumps(res, default=str), encoding="utf-8")
    print(json.dumps({"job": tag, "wall_s": round(res["wall_s"], 1)}), flush=True)
    return res


def evaluate():
    import numpy as np
    per, ok = {}, True
    for s in SEEDS:
        t1 = json.loads((OUT / f"t1_s{s}.json").read_text(encoding="utf-8"))
        wd = json.loads((OUT / f"world_s{s}.json").read_text(encoding="utf-8"))["days"]
        med = float(np.median(t1["rates"])) if t1["rates"] else None
        row = {"T1S_median_hz": med, "T1S": bool(med is not None and 5.0 <= med <= 7.0),
               "T2_ens_mean_hz": [d["ens_mean_hz"] for d in wd], "T2": all(0.5 <= d["ens_mean_hz"] <= 2.0 for d in wd),
               "T3_share": [d["share"] for d in wd], "T3": all(d["share"] <= 0.50 for d in wd)}
        per[str(s)] = row
        ok &= bool(row["T1S"] and row["T2"] and row["T3"])
    r6a_rows = {}
    for s in SEEDS_R6A:
        r6a = json.loads((OUT / f"r6a_s{s}.json").read_text(encoding="utf-8"))
        r6a_rows[str(s)] = {"filters_days_1_2_pass": r6a["filters"]["pass"],
                            "filter_fails": {k: v for k, v in r6a["filters"].items() if k != "pass" and v},
                            "filters_all_4_days_pass_report": r6a["filters_all_days_report"]["pass"],
                            "gate_c_report": ((r6a.get("smoke_gate") or {}).get("c_cue_mean_day4_vs_day2") or {}),
                            "cue_mean": r6a["cue_mean"], "cues_below_5pct": r6a["cues_below_5pct"],
                            "ens_other": r6a["ens_other"], "set_dists_by_day": r6a["set_w_over_w_start_p5_p50_p95_by_day"],
                            "rates_days": [{k: x.get(k) for k in ("day", "ca3", "ca3i", "ca1", "eci", "ev")} for x in r6a["rates"]]}
        ok &= bool(r6a["filters"]["pass"])
    res = {"label": "D37 R6 and R6a, build check, not a result", "per_seed": per, "r6a": r6a_rows,
           "gate_c_pass_seeds": sum(1 for v in r6a_rows.values() if v["gate_c_report"].get("pass")), "pass": bool(ok)}
    (OUT / "evaluate.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps(res, default=str))
    return ok


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    j = sub.add_parser("job")
    j.add_argument("--kind", choices=("t1", "world", "r6a"), required=True)
    j.add_argument("--seed", type=int, required=True)
    j.add_argument("--scale", type=float, default=1.0)
    sub.add_parser("evaluate")
    a = ap.parse_args(argv)
    if a.cmd == "evaluate":
        return 0 if evaluate() else 1
    A.below_normal()
    run_job(a.kind, a.seed, a.scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
