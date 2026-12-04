"""CF diagnostic evaluation (DEVIATIONS CF), report only, from results/cf_cloud/full/cf.

Per arm (g66, g37, g1) and seed 115 to 118, per memory row (event group g, place P met in days 1 to 4; probe day d at or after
its first day), scored against its own exposure count (own-event windows of (g, P) in the D36a log through day d - 1):
- next-day recall (B1R rule: the readers of g at P above 3 x max(median over the other places that day, 0.167 Hz)) for rows
  with no exposure on day d itself ("pure"), and for all rows;
- core silenced (core-mute probes) and the unmuted twin, same rule;
- false recall split: other memories' places, and places with no event in days 1 to 4;
- own-core inputs per core cell measured on the built wiring (cf.summary), by event class;
- sparse/strong: guard probes, share of CA3 cells with at least 1 spike in the 300 ms read and spikes per active cell;
- P7 and the peak 1-s rate (a0/q6b_eval.p7), H1 to H6 (filters days 1 and 2), T1 and the T1-S sparse check (cf_t1_<arm>.json).
Predictions: owner sheet C1 at g 6.6 P 0.25, C1 at g 3.7 P 0.1, C3 P 0.6, C4 P 0.5; Claude's C1 0.3, C2 0.8, C3 0.6, C4 0.5, C5 0.5.
C1: aversive (bite, danger) memories with 3 or more exposures, pure next-day recall in at least 80% of their rows.

    python -m a0.cf_eval
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import a36_recall as AR, q6b_eval as QE  # noqa: E402

D = ROOT / "results" / "cf_cloud" / "full" / "cf"
SEEDS = (115, 116, 117, 118)
FLOOR = 1.0 / (20 * 0.3)
CLASS = {"bite": "aversive", "danger": "aversive", "meal": "reward", "sale": "reward", "sleep": "neutral"}


def cls(name):
    return CLASS.get(name, "neutral")


def share(rows, key):
    return {"n": len(rows), "share": (float(np.mean([q[key] for q in rows])) if rows else None)}


def main():
    from cpm import world as W
    mem, vis_days = AR.world_memories()
    event_places = {P for (_, P) in mem}
    out = {}
    for arm in ("g66", "g37", "g1"):
        A = {"rows": [], "mute": [], "false": [], "own_core": [], "sparse": [], "p7": {}, "filters": {}, "plateaus": {}}
        for s in SEEDS:
            tag = f"r6a_q10_q5_q6_a36_cf{arm}_s{s}"
            x = json.loads((D / f"{tag}.json").read_text(encoding="utf-8"))
            r = json.loads((D / f"{tag}_run.json").read_text(encoding="utf-8"))
            exp = {}                                            # (g, P) -> list of days with an own-event window
            for rec, d in zip(r["d36a"]["log"], vis_days):
                for grp in rec["groups"]:
                    exp.setdefault((grp["g"], rec["place"]), []).append(d)
            G = {}
            for p in r["probes"]:
                if p["tag"] == "guard_place":
                    G.setdefault(p["day"], {})[p["place"]] = p
                    cnt = np.asarray(p["ca3"], float)
                    act = cnt >= 1
                    A["sparse"].append({"seed": s, "day": p["day"], "active_share": float(act.mean()),
                                        "spikes_per_active": float(cnt[act].mean()) if act.any() else 0.0})
            for d, gp in G.items():
                for g in range(len(W.GROUPS)):
                    for P, pr in gp.items():
                        ev = pr["ev_hz"]
                        base = max(float(np.median([gp[q]["ev_hz"][g] for q in gp if q != P])), FLOOR)
                        hit = bool(ev[g] > 3 * base)
                        if (g, P) in mem and d >= mem[(g, P)]:
                            days = exp.get((g, P), [])
                            n_exp = sum(1 for k in days if k <= d - 1)
                            A["rows"].append({"seed": s, "day": d, "g": g, "group": W.GROUPS[g], "class": cls(W.GROUPS[g]), "place": P,
                                              "n_exp": n_exp, "same_day": bool(d in days), "recall": hit})
                        elif (g, P) not in mem:
                            A["false"].append({"seed": s, "kind": "other_memory_place" if P in event_places else "no_event_place",
                                               "class": cls(W.GROUPS[g]), "false_recall": hit})
            for q in x.get("core_mute") or []:
                gp = G[q["day"]]
                base = max(float(np.median([gp[k]["ev_hz"][q["g"]] for k in gp if k != q["place"]])), FLOOR)
                days = exp.get((q["g"], q["place"]), [])
                A["mute"].append({"seed": s, "day": q["day"], "group": W.GROUPS[q["g"]], "class": cls(W.GROUPS[q["g"]]),
                                  "n_exp": sum(1 for k in days if k <= q["day"] - 1), "n_core": q["n_core"],
                                  "core_spikes_muted": q["core_spikes_muted"], "core_spikes_twin": q["core_spikes_twin"],
                                  "recall_muted": bool(q["ev_hz_muted"][q["g"]] > 3 * base), "recall_twin": bool(q["ev_hz_twin"][q["g"]] > 3 * base)})
            for cr in (x.get("cf") or {}).get("cores", []):
                A["own_core"].append({"seed": s, "class": cls(cr["group"]), **cr})
            A["p7"][str(s)] = QE.p7(x)
            A["filters"][str(s)] = {"days_1_2_pass": x["filters"]["pass"], "detail": {k: v for k, v in x["filters"].items() if k != "pass"}}
            A["plateaus"][str(s)] = (x.get("q6b") or {}).get("plateaus")
        t1f = D / f"cf_t1_{arm}.json"
        t1 = json.loads(t1f.read_text(encoding="utf-8")) if t1f.exists() else {}
        summ = {}
        for c_ in ("aversive", "reward", "neutral"):
            rr = [q for q in A["rows"] if q["class"] == c_]
            pure = [q for q in rr if not q["same_day"] and q["n_exp"] >= 1]
            summ[c_] = {"pure_next_day_by_exposures": {k: share([q for q in pure if (q["n_exp"] == k if k < 3 else q["n_exp"] >= 3)], "recall")
                                                       for k in (1, 2, 3)},
                        "all_rows": share(rr, "recall"),
                        "core_silenced": share([q for q in A["mute"] if q["class"] == c_], "recall_muted"),
                        "core_twin": share([q for q in A["mute"] if q["class"] == c_], "recall_twin"),
                        "own_core_inputs_mean": float(np.mean([q["own_core_inputs_mean"] for q in A["own_core"] if q["class"] == c_])) if any(q["class"] == c_ for q in A["own_core"]) else None,
                        "core_size_mean": float(np.mean([q["n_core"] for q in A["own_core"] if q["class"] == c_])) if any(q["class"] == c_ for q in A["own_core"]) else None}
        fa = {k: share([q for q in A["false"] if q["kind"] == k], "false_recall") for k in ("other_memory_place", "no_event_place")}
        fa["all"] = share(A["false"], "false_recall")
        sp = {"active_share_mean": float(np.mean([q["active_share"] for q in A["sparse"]])),
              "spikes_per_active_mean": float(np.mean([q["spikes_per_active"] for q in A["sparse"]]))}
        c1 = summ["aversive"]["pure_next_day_by_exposures"][3]
        out[arm] = {"summary": summ, "false_recall": fa, "sparse_guard_probes": sp,
                    "T1_S": {k: t1.get(k) for k in ("T1_rule_median_hz", "T1_in_band_5_7", "share_active_300ms", "spikes_per_active_cell",
                                                    "share_ge7hz_at_place", "row_ca3_hz", "row_ca3i_hz")},
                    "T1_S_filters_day2": t1.get("filters_day2"),
                    "runaway_any": any(v["runaway"] for v in A["p7"].values()), "p7": A["p7"], "filters": A["filters"],
                    "q6b_plateaus": A["plateaus"], "core_silenced_ok": all(q["core_spikes_muted"] == 0 for q in A["mute"]),
                    "C1_aversive_ge3_pure_recall_ge_80pct": (c1["share"] is not None and c1["share"] >= 0.8),
                    "C2_neutral_no_recall": all(not q["recall"] for q in A["rows"] if q["class"] == "neutral"),
                    "C3_no_runaway": not any(v["runaway"] for v in A["p7"].values()),
                    "C4_false_recall_lt_10pct": (fa["all"]["share"] is not None and fa["all"]["share"] < 0.10),
                    "C5_T1_in_band": t1.get("T1_in_band_5_7"),
                    "rows": A}
    (D / "evaluate.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    for arm, v in out.items():
        print(arm, json.dumps({k: v[k] for k in v if k not in ("rows", "p7", "filters", "T1_S_filters_day2")}, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
