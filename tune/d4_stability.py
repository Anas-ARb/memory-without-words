"""D4b stability run (world seed 1, circuit seed 101, main condition): test 7 metrics only, no recall score.

    build/venv/Scripts/python.exe tune/d4_stability.py results/pipeline_check/w1_s101_main_d4b.json [--days 48]

Decision (TUNING_LOG 2026-10-29 evening and 2026-10-30 D4b entries; audits/2026-10-30_d4b_design.md):
- days 1 to 38 and the day-38 place probes decide; days 39 to 48 are reported only;
- the frozen cpm/tests.py t7 on those rates and probes (DG and CA3 active fraction as the mean over cues);
- stricter than the frozen code, owner 2026-10-30: every place cue's CA3 active fraction inside 5 to 30% on the
  day-38 probes (per cue); DG stays the mean over cues, its per-cue minimum and maximum reported;
- test 7 items t7 does not check: no 1 s bin above 50 Hz, no layer fully silent in a visit window or a day-38 place
  cue, every plastic weight within [0, w_max] on every day;
- STOP (owner 2026-10-30): more than 25% of CA3 cells at the theta bound (+/-5 mV) on day 38 fails the run.
Nothing here reads event recall (ev_hz of place or item probes) or calls a recall test.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from cpm import circuit as C, run as R, tests as T, world as W  # noqa: E402
from run_all import aion2_running  # noqa: E402

LAYERS = ("dg", "ca3", "ca1", "ev")
CA3_CUE = (0.05, 0.30)            # TESTS_DECLARED test 7, read per cue for CA3 (owner 2026-10-30)
BOUND_STOP = 0.25                 # owner 2026-10-30: theta-bound STOP


def extra_t7(rates, probes):
    """Test 7 items that cpm/tests.py t7 does not check: 1 s windows above 50 Hz, layers silent with input on, and
    every plastic weight within [0, w_max] (w_max = w_max_factor x its starting weight)."""
    bad = []
    for r in rates:
        for k in LAYERS:
            if r.get(f"max1s_{k}", 0.0) > 50.0:
                bad.append((r["day"], f"max1s_{k}", r[f"max1s_{k}"]))
            if r.get(f"silent_win_{k}", 0) > 0:
                bad.append((r["day"], f"silent_visit_windows_{k}", r[f"silent_win_{k}"]))
        if r["w_min"] < 0.0:
            bad.append((r["day"], "w_below_0", r["w_min"]))
        if r["w_max_ratio"] > 1.0 + 1e-9:
            bad.append((r["day"], "w_above_w_max", r["w_max_ratio"]))
    for p in probes:
        for k in ("dg", "ca3", "ca1"):
            if sum(p[k]) == 0:
                bad.append((p["day"], f"silent_place_cue_{k}", p["place"]))
    return bad


def per_cue(probes):
    """Per place cue active fractions (>= 1 spike in the 300 ms read) for DG and CA3, and the CA3 per-cue check."""
    out = {}
    for k in ("dg", "ca3"):
        a = {int(p["place"]): float(np.mean(np.array(p[k]) >= 1)) for p in probes}
        v = np.array(list(a.values()))
        out[k] = {"per_cue": a, "mean": float(v.mean()) if len(v) else None,
                  "min": float(v.min()) if len(v) else None, "max": float(v.max()) if len(v) else None}
    lo, hi = CA3_CUE
    out["ca3"]["cues_outside"] = sorted(c for c, x in out["ca3"]["per_cue"].items() if not lo <= x <= hi)
    out["ca3_per_cue_pass"] = bool(len(out["ca3"]["per_cue"]) == 24 and not out["ca3"]["cues_outside"])
    return out


def summary(world, res, days, probe_days):
    rates = [r for r in res["rates"] if r["day"] in days]
    probes = [p for p in res["probes"] if p["tag"] == "place" and p["place"] < 24 and p["day"] in probe_days]
    t7 = T.t7(world, {"rates": rates, "probes": probes})
    ex = extra_t7(rates, probes)
    return {"t7": t7, "extra_violations": ex[:50], "n_extra": len(ex), "pass": bool(t7["pass"] and not ex)}, probes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--days", type=int, default=W.DAYS)
    a = ap.parse_args()
    if aion2_running():
        raise SystemExit("AION2 is running: no study runs (owner rule)")
    out = Path(a.out)
    if out.exists():
        raise SystemExit(f"{out} exists: refusing to overwrite")
    world = W.build(1)
    res = R.Runner(world, C.default_params(), 101, {"sleep": "replay"}).run(out, days=a.days)
    d38 = next((r for r in res["rates"] if r["day"] == 38), None)
    dec, p38 = summary(world, res, set(range(1, 39)), {38})
    dec["per_cue_day38"] = per_cue(p38)
    dec["pass"] = bool(dec["pass"] and dec["per_cue_day38"]["ca3_per_cue_pass"])
    later = set(range(39, W.DAYS + 1))
    rep_only, p_later = summary(world, res, later, later)
    rep_only["per_cue_by_day"] = {d: per_cue([p for p in p_later if p["day"] == d]) for d in sorted(later)
                                  if any(p["day"] == d for p in p_later)}
    bound = d38["theta_at_bound"] if d38 else None
    rep = {
        "decision_days_1_38_and_day38_probes": dec,
        "theta_at_bound_day38": bound,
        "theta_bound_stop": bool(d38 is None or bound > BOUND_STOP),
        "reported_only_days_39_48": rep_only,
        "d3_ca3_spikes_per_slot": res["d3_ca3_spikes_per_slot"],
        "sim_s": res["sim_s"], "wall_s": res["wall_s"], "peak_rss_mb": res["peak_rss_mb"],
    }
    rep["decision_pass"] = bool(d38 is not None and dec["pass"] and not rep["theta_bound_stop"])
    out.with_suffix(".t7.json").write_text(json.dumps(rep, indent=1), encoding="utf-8")
    print(json.dumps(rep, indent=1))
    print(f"done sim_s {res['sim_s']:.0f} wall {res['wall_s']:.0f} peak MB {res['peak_rss_mb']:.0f} "
          f"decision_pass {rep['decision_pass']}")


if __name__ == "__main__":
    main()
