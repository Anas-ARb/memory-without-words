"""What limits A36's learning (owner 2026-11-03), report only, from the full A36 run files (out["d36a"]["log"]: one record
per event window the D36a scheduler saw, a0/d36.py schedule). Per seed: event windows per day, (memory, place) pairs,
ensemble size, eligible cells per pair (q x ensemble), the expected plateaus sum over eligible-not-formed cells of
pw = 1 - exp(-h_s m t) (a0/d36.py line 235) against the observed hits, and the ceilings: all eligible cells of all pairs
met (q-bound) and one plateau per eligible cell per window with pw = 1 (window-bound).

    python -m a0.a36_limits
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "results" / "a36_cloud" / "full" / "a36"
SEEDS = (115, 116, 117, 118)


def day_of_windows(run, n):
    """The log has no day field; the HN1 counts give plateaus per day, and windows are in time order. Days come from the
    world: the scheduler sees event visit windows in visit order, so the k-th record is the k-th event visit of the run."""
    sys.path.insert(0, str(ROOT))
    from a0 import world_ship
    world_ship.install()
    from cpm import world as W
    w = W.build(1)
    gi = set(W.GROUPS)
    days = [m.day for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and any(e in gi for e in m.events)
            and not ("sleep" in m.events and m.place == w["home"])]
    return days[:n] if len(days) >= n else days + [None] * (n - len(days))


def main():
    res = {}
    for s in SEEDS:
        r = json.loads((D / f"r6a_q10_q5_q6_a36_s{s}_run.json").read_text(encoding="utf-8"))
        L, hs = r["d36a"]["log"], r["d36a"]["h_s"]
        days = day_of_windows(r, len(L))
        pairs, exp_tot, obs_tot, by_day, win_ms = {}, 0.0, 0, {}, []
        for rec, d in zip(L, days):
            win_ms.append(rec["ms"])
            for g in rec["groups"]:
                el, fb = np.asarray(g["elig"], bool), np.asarray(g["formed_before"], bool)
                m = np.asarray(g["m"], float)
                pw = 1.0 - np.exp(-hs * m * rec["ms"] / 1000.0)
                e = float(pw[el & ~fb].sum())
                o = int(np.sum(np.asarray(g["hit"], bool)))
                key = (g["g"], rec["place"])
                pairs.setdefault(key, {"ens": len(el), "elig": int(el.sum()), "windows": 0, "hits": 0})
                pairs[key]["windows"] += 1
                pairs[key]["hits"] += o
                exp_tot += e
                obs_tot += o
                bd = by_day.setdefault(str(d), {"windows": 0, "group_windows": 0, "expected": 0.0, "observed": 0})
                bd["group_windows"] += 1
                bd["expected"] += e
                bd["observed"] += o
            by_day.setdefault(str(d), {"windows": 0, "group_windows": 0, "expected": 0.0, "observed": 0})["windows"] += 1
        res[str(s)] = {"h_s_per_s": hs, "event_windows": len(L), "window_ms_median": float(np.median(win_ms)),
                       "pw_at_m1_median_window": float(1 - np.exp(-hs * np.median(win_ms) / 1000.0)),
                       "pairs": len(pairs), "ensemble_size": sorted({v["ens"] for v in pairs.values()}),
                       "eligible_per_pair_median": float(np.median([v["elig"] for v in pairs.values()])),
                       "windows_per_pair": sorted([v["windows"] for v in pairs.values()]),
                       "ceiling_all_eligible_formed": int(sum(v["elig"] for v in pairs.values())),
                       "expected_plateaus": exp_tot, "observed_plateaus": obs_tot, "by_day": by_day,
                       "m_range": None}
        ms = [x for rec in L for g in rec["groups"] for x in g["m"]]
        res[str(s)]["m_range"] = [float(min(ms)), float(max(ms))]
    (ROOT / "results" / "a36_limits.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for s, v in res.items():
        print(s, {k: (round(x, 3) if isinstance(x, float) else x) for k, x in v.items() if k != "by_day"})
        print("   by day", {d: {k: round(x, 2) if isinstance(x, float) else x for k, x in b.items()} for d, b in v["by_day"].items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
