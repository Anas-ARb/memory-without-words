"""B1R evaluation (owner 2026-11-03, DEVIATIONS B1R), report only. From the B1R job files (results/b1r_cloud) and full run
files: per memory row (event group g, place P met in days 1 to 4, probe day at or after its first day):
- normal readout: the readers of g (event cells) at P in the guard probe, against their median over all other places
  that day; recall if above 3 x max(that median, 0.167 Hz), 0.167 Hz being one spike over the 20 event cells in the
  300 ms read (the smallest non-zero value);
- core-silenced readout: the core-mute probe at P (D36a plateau cells silenced) against the same comparator, and its
  unmuted twin; core spikes muted against twin (the mute must silence the core);
- false recall: the same test for g at places that are not g's memory places, split into (a) other memories' places
  (some other event met there in days 1 to 4) and (b) places with no event in days 1 to 4;
- CA1r plateau cells per own-event window (B1R log), against the expected about 17 (120 x 0.142).
Predictions: L1 recall in >= 50% of memory rows (P 0.5); L2 false recall < 20% of non-memory rows (P 0.6); L3 day-4
p95/p5 <= 58.1 on all 4 (P 0.75); L4 CA1r plateau cells per window 1 to 4 of 12 as written, reported against 17 (P 0.6);
owner-added: core-silenced recall in >= 50% of memory rows (P 0.65), L1 (P 0.5).

    python -m a0.b1r_eval
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "results" / "b1r_cloud" / "results" / "b1r"
FULL = ROOT / "results" / "b1r_cloud" / "full" / "b1r"
SEEDS = (115, 116, 117, 118)
FLOOR = 1.0 / (20 * 0.3)


def world():
    sys.path.insert(0, str(ROOT))
    from a0 import world_ship
    world_ship.install()
    from cpm import world as W
    w = W.build(1)
    gi = {g: i for i, g in enumerate(W.GROUPS)}
    mem = {}
    for m in w["moments"]:
        if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 4:
            for e in m.events:
                if e in gi:
                    mem.setdefault((gi[e], m.place), m.day)
    return mem, len(w["places"])


def main():
    mem, n_places = world()
    event_places = {P for (_, P) in mem}
    res, agg = {}, {"mem_rows": 0, "recall": 0, "mute_rows": 0, "mute_recall": 0, "fa_other_rows": 0, "fa_other": 0,
                    "fa_none_rows": 0, "fa_none": 0}
    for s in SEEDS:
        x = json.loads((D / f"r6a_q10_q5_q6_a36_b1r_s{s}.json").read_text(encoding="utf-8"))
        r = json.loads((FULL / f"r6a_q10_q5_q6_a36_b1r_s{s}_run.json").read_text(encoding="utf-8"))
        G = {}
        for p in r["probes"]:
            if p["tag"] == "guard_place":
                G.setdefault(p["day"], {})[p["place"]] = p["ev_hz"]
        rows, fa = [], []
        for d, gp in G.items():
            for g in range(len(next(iter(gp.values())))):
                for P, ev in gp.items():
                    others = [gp[q][g] for q in gp if q != P]
                    base = max(float(np.median(others)), FLOOR)
                    hit = ev[g] > 3 * base
                    if (g, P) in mem and d >= mem[(g, P)]:
                        rows.append({"day": d, "g": g, "place": P, "reader": ev[g], "base": base, "recall": bool(hit)})
                    elif (g, P) not in mem:
                        fa.append({"day": d, "g": g, "place": P, "kind": "other_memory_place" if P in event_places else "no_event_place",
                                   "reader": ev[g], "base": base, "false_recall": bool(hit)})
        mrows = []
        for q in x.get("core_mute") or []:
            gp = G[q["day"]]
            others = [gp[k][q["g"]] for k in gp if k != q["place"]]
            base = max(float(np.median(others)), FLOOR)
            mrows.append({**{k: q[k] for k in ("day", "g", "place", "n_core", "core_spikes_muted", "core_spikes_twin", "ca1r_g_muted", "ca1r_g_twin")},
                          "reader_muted": q["ev_hz_muted"][q["g"]], "reader_twin": q["ev_hz_twin"][q["g"]], "base": base,
                          "recall_muted": bool(q["ev_hz_muted"][q["g"]] > 3 * base), "recall_twin": bool(q["ev_hz_twin"][q["g"]] > 3 * base)})
        per_win = [w_["n"] for w_ in (x.get("b1r") or {}).get("log", [])]
        z = np.load(D / f"r6a_q10_q5_q6_a36_b1r_s{s}_percell.npz")
        c4 = z["ca3_wake"][3] + z["ca3_sleep"][3] + z["ca3_probe"][3]
        m4 = z["ms_wake"][3] + z["ms_sleep"][3] + z["ms_probe"][3]
        rt = c4 / (m4 / 1000.0)
        pos = rt[rt > 0]
        res[str(s)] = {"memory_rows": rows, "false_rows": fa, "mute_rows": mrows, "ca1r_plateaus_per_window": per_win,
                       "b1r": {k: v for k, v in (x.get("b1r") or {}).items() if k != "log"},
                       "p95_over_p5_day4": float(np.percentile(pos, 95) / np.percentile(pos, 5)),
                       "ens_other": x["ens_other"], "filters_days_1_2": x["filters"]["pass"], "hn1_pass": x["hn1_percell"]["pass"]}
        agg["mem_rows"] += len(rows)
        agg["recall"] += sum(q["recall"] for q in rows)
        agg["mute_rows"] += len(mrows)
        agg["mute_recall"] += sum(q["recall_muted"] for q in mrows)
        for q in fa:
            k = "fa_other" if q["kind"] == "other_memory_place" else "fa_none"
            agg[k + "_rows"] += 1
            agg[k] += int(q["false_recall"])
    pw = [n for s in res for n in res[s]["ca1r_plateaus_per_window"]]
    summary = {
        "recall_share": agg["recall"] / max(agg["mem_rows"], 1),
        "recall_share_core_silenced": agg["mute_recall"] / max(agg["mute_rows"], 1),
        "false_recall_other_memory_places": agg["fa_other"] / max(agg["fa_other_rows"], 1),
        "false_recall_no_event_places": agg["fa_none"] / max(agg["fa_none_rows"], 1),
        "false_recall_all": (agg["fa_other"] + agg["fa_none"]) / max(agg["fa_other_rows"] + agg["fa_none_rows"], 1),
        "ca1r_plateaus_per_window_median": float(np.median(pw)) if pw else None, "ca1r_plateaus_per_window_range": [min(pw), max(pw)] if pw else None,
        "core_silenced_ok": all(q["core_spikes_muted"] == 0 for s in res for q in res[s]["mute_rows"]),
        "core_twin_spikes_median": float(np.median([q["core_spikes_twin"] for s in res for q in res[s]["mute_rows"]])) if agg["mute_rows"] else None,
        "p95_over_p5_day4": [res[s]["p95_over_p5_day4"] for s in res], "counts": agg}
    pred = {"L1_recall_ge_50pct": summary["recall_share"] >= 0.5, "L2_false_recall_lt_20pct": summary["false_recall_all"] < 0.2,
            "L3_p95p5_day4_le_58.1_all4": all(v <= 58.1 for v in summary["p95_over_p5_day4"]),
            "L4_as_written_1_to_4_of_12": None, "owner_core_silenced_recall_ge_50pct": summary["recall_share_core_silenced"] >= 0.5}
    out = {"label": "B1R test, report only", "summary": summary, "predictions": pred, "per_seed": res}
    (ROOT / "results" / "b1r_eval.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({"summary": summary, "predictions": pred}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
