"""Paired noise test on CX base ii (DEVIATIONS NZ, owner 2026-11-06). Bands are fixed here, committed before launch. If the control
arm (exact generator, other noise seed) breaks a band, that is reported and the band is not widened. Live passes only if it stays
inside every band the control stays inside. EV is a separate named test: a failure there is a failure for readout use.
    python -m a0.nz_eval
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import nr_eval as NE, rp_eval as RE, rr_eval as RR, tc_eval as TE  # noqa: E402
from cpm import world as W  # noqa: E402

EXACT = ROOT / "results" / "cx_cloud" / "full" / "cx"
NEW = ROOT / "results" / "nz_cloud" / "full" / "nz"
IL = ROOT / "results" / "il_cloud" / "full" / "il"
SEEDS = (115, 116, 117, 118)
TEST = {"bite": 4, "danger": 1}
BASE = "w1001_d5_s3n0_pc1_rp_il_cx"
ARMS = {"exact": (EXACT, ""), "live": (NEW, "_nzig"), "control": (NEW, "_ns1")}
N_EV = 180
BANDS = {
    "upper_rise_memory": "within 0.25 or 25% of exact, whichever is larger, on each of 8 memories",
    "upper_rise_mean": "within 0.10 and 10% of exact",
    "upper_passes": "within 2 of exact (5 of 8)",
    "steady_rise_mean": "within 0.08 of exact",
    "g1_upper_max": "at most 0.20 in every memory",
    "false_recall": "within 3 points of exact",
    "rr_passed": "within 1 of exact (5 of 8)",
    "g1_ratio_mean": "G1 off-place readout vs IL, mean over 8, within 15% of exact",
    "g2_ratio_mean": "G2 off-place core vs IL, mean over 8, within 15% of exact",
    "leak_verdict": "same G1 and G2 fail count of 8 as exact (both 8), within 1",
    "daily_rates_seed_day": "CA3, CA3i, CA1r daily means within 7% of exact on each seed and day",
    "daily_rates_mean": "the same averaged over seeds, within 4%",
    "drift": "CA3 day 5 / day 2 within 0.08, CA1r within 0.20 of exact, per seed",
    "own_core_w": "mean over memories within 0.02 of exact",
    "ev_day_ratio": "EV: job spike totals, ratio to exact over all 8 jobs in 0.90 to 1.10, and sign-flip permutation p at least 0.05",
    "ev_read_ratio": "EV: spikes in day-5 guard reads, ratio in 0.80 to 1.25, and sign-flip permutation p at least 0.05",
}


def load(d, tag, s):
    j = json.loads((d / f"r6a_q10_q5_q6_a36_{tag}_s{s}.json").read_text(encoding="utf-8"))
    r = json.loads((d / f"r6a_q10_q5_q6_a36_{tag}_s{s}_run.json").read_text(encoding="utf-8"))
    return j, r


def signflip_p(diffs):
    """Exact two-sided sign-flip test on paired differences (all 2^n sign patterns): needs no count distribution."""
    d = np.asarray(diffs, float)
    obs = abs(d.sum())
    tot = [abs(sum(x * y for x, y in zip(sg, d))) for sg in itertools.product((1, -1), repeat=len(d))]
    return float(np.mean(np.asarray(tot) >= obs - 1e-9))


def ev_counts(j, r):
    """Spikes of the event layer per lived day (rate x cells x simulated s) and in the day-5 guard reads (300 ms each)."""
    ms = {b: j["hn1_percell"]["ms_by_bucket"][b] for b in ("wake", "sleep", "probe")}
    days = [sum(ms[b][i] for b in ms) / 1000.0 for i in range(len(ms["wake"]))]
    day = [x["ev"] * N_EV * t for x, t in zip(j["rates"], days)]
    read = [q["lay"]["ev"] * N_EV * 0.3 for q in r["probes"] if q["tag"] == "guard_place" and q["day"] == 5]
    return float(np.sum(day)), float(np.sum(read))


def scores():
    mem = TE.mem_places_1001()
    gi = {n: i for i, n in enumerate(W.GROUPS)}
    ref = {s: TE.offplace(*TE.load(IL, "cfg66_w1001_d5_s3n0_pc1_rp_il", s), mem) for s in SEEDS}
    out = {}
    for arm, (d, suf) in ARMS.items():
        tags = {"g66": f"cfg66_{BASE}{suf}", "g1": f"cfg1_{BASE}{suf}"}
        RE.D, RE.TAGS = d, tags
        NE.D, NE.TAGS = d, tags
        RE.main()
        rp = json.loads((d / "evaluate.json").read_text(encoding="utf-8"))
        o = {"upper": [x["rise"] for x in rp["completion"]["upper|g66"]["rows"]], "upper_passed": rp["completion"]["upper|g66"]["passed"],
             "g1_upper": [x["rise"] for x in rp["completion"]["upper|g1"]["rows"]], "steady": [x["rise"] for x in rp["completion"]["steady|g66"]["rows"]],
             "rr": rp["rr"]["g66"]["recall_passed"], "false": rp["rr"]["g66"]["false_recall_share"], "g1r": [], "g2r": [], "days": {}, "drift": {}, "own_w": [], "ev_day": {}, "ev_read": {}}
        for s in SEEDS:
            j, r = load(d, tags["g66"], s)
            m = TE.offplace(j, r, mem)
            for k in TEST:
                o["g1r"].append(m[k]["ca1r_offplace_hz"] / ref[s][k]["ca1r_offplace_hz"])
                o["g2r"].append(m[k]["core_offplace_hz"] / ref[s][k]["core_offplace_hz"])
            o["days"][s] = [{k: x[k] for k in ("ca3", "ca3i", "ca1r")} for x in j["rates"]]
            o["drift"][s] = m["_drift"]
            own = (j.get("cx") or {}).get("own_core", {})
            o["own_w"] += [v["W_mean"] for v in own.values()]
            for a_, t in tags.items():
                jj, rr = load(d, t, s)
                o["ev_day"][f"{a_}_{s}"], o["ev_read"][f"{a_}_{s}"] = ev_counts(jj, rr)
        out[arm] = o
    return out


def judge(a, e):
    r = {}
    u, ue = np.array(a["upper"]), np.array(e["upper"])
    r["upper_rise_memory"] = bool(np.all(np.abs(u - ue) <= np.maximum(0.25, 0.25 * ue)))
    r["upper_rise_mean"] = bool(abs(u.mean() - ue.mean()) <= 0.10 and abs(u.mean() / ue.mean() - 1) <= 0.10)
    r["upper_passes"] = abs(a["upper_passed"] - e["upper_passed"]) <= 2
    r["steady_rise_mean"] = abs(np.mean(a["steady"]) - np.mean(e["steady"])) <= 0.08
    r["g1_upper_max"] = max(a["g1_upper"]) <= 0.20
    r["false_recall"] = abs(a["false"] - e["false"]) <= 0.03
    r["rr_passed"] = abs(a["rr"] - e["rr"]) <= 1
    r["g1_ratio_mean"] = abs(np.mean(a["g1r"]) / np.mean(e["g1r"]) - 1) <= 0.15
    r["g2_ratio_mean"] = abs(np.mean(a["g2r"]) / np.mean(e["g2r"]) - 1) <= 0.15
    r["leak_verdict"] = sum(x > 1.25 for x in a["g1r"]) >= 7 and sum(x > 1.25 for x in a["g2r"]) >= 7
    sd, mn = [], {k: [] for k in ("ca3", "ca3i", "ca1r")}
    for s in SEEDS:
        for x, y in zip(a["days"][s], e["days"][s]):
            for k in mn:
                sd.append(abs(x[k] / y[k] - 1))
                mn[k].append(x[k] / y[k])
    r["daily_rates_seed_day"] = max(sd) <= 0.07
    r["daily_rates_mean"] = all(abs(np.mean(v) - 1) <= 0.04 for v in mn.values())
    r["drift"] = all(abs(a["drift"][s]["ca3_d5_d2"] - e["drift"][s]["ca3_d5_d2"]) <= 0.08 and abs(a["drift"][s]["ca1r_d5_d2"] - e["drift"][s]["ca1r_d5_d2"]) <= 0.20 for s in SEEDS)
    r["own_core_w"] = abs(np.mean(a["own_w"]) - np.mean(e["own_w"])) <= 0.02
    ks = sorted(a["ev_day"])
    ev = {}
    for name, lo, hi in (("ev_day", 0.90, 1.10), ("ev_read", 0.80, 1.25)):
        x, y = np.array([a[name][k] for k in ks]), np.array([e[name][k] for k in ks])
        ratio, p = float(x.sum() / y.sum()), signflip_p(x - y)
        ev[name] = {"live_or_control_total": round(float(x.sum()), 1), "exact_total": round(float(y.sum()), 1), "ratio": round(ratio, 3), "signflip_p": round(p, 4)}
        r[f"{name}_ratio"] = bool(lo <= ratio <= hi and p >= 0.05)
    return r, ev


def main():
    sc = scores()
    e = sc["exact"]
    res = {"bands": BANDS, "arms": {}}
    for arm in ("live", "control"):
        v, ev = judge(sc[arm], e)
        res["arms"][arm] = {"verdict": v, "ev": ev, "upper": [round(x, 2) for x in sc[arm]["upper"]], "passes": sc[arm]["upper_passed"], "rr": sc[arm]["rr"], "false": round(sc[arm]["false"], 3),
                            "g1_ratio": round(float(np.mean(sc[arm]["g1r"])), 2), "g2_ratio": round(float(np.mean(sc[arm]["g2r"])), 2), "own_w": round(float(np.mean(sc[arm]["own_w"])), 3)}
    res["exact"] = {"upper": [round(x, 2) for x in e["upper"]], "passes": e["upper_passed"], "rr": e["rr"], "false": round(e["false"], 3), "g1_ratio": round(float(np.mean(e["g1r"])), 2), "g2_ratio": round(float(np.mean(e["g2r"])), 2), "own_w": round(float(np.mean(e["own_w"])), 3)}
    lv, ct = res["arms"]["live"]["verdict"], res["arms"]["control"]["verdict"]
    res["control_breaks"] = [k for k, v in ct.items() if not v]
    res["live_fails_where_control_passes"] = [k for k, v in lv.items() if not v and ct.get(k)]
    res["live_accepted"] = not res["live_fails_where_control_passes"]
    res["ev_failure_for_readout_use"] = not (lv["ev_day_ratio"] and lv["ev_read_ratio"])
    w = NEW / "wave_jobs.txt"
    if w.exists():
        rows = [ln.split() for ln in w.read_text().splitlines()]
        wall = [int(x[5]) for x in rows]
        peak = [int(x[6]) for x in rows]
        res["wave"] = {"jobs": len(rows), "wall_s_min_med_max": [min(wall), int(np.median(wall)), max(wall)], "peak_mb_min_med_max": [min(peak), int(np.median(peak)), max(peak)], "rc": sorted({x[4] for x in rows})}
    (NEW / "evaluate_nz.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps(res, indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
