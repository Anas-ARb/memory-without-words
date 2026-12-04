"""Identity test 1a (owner 2026-11-07, audits/2026-11-07_id1a_result.md): is there memory identity in the event ensembles for same-visit memories? Read-only on logs.
    python -m a0.id1a [folder under results, default d5012_cloud/full/d50] [tag stem, default r6a_q10_q5_q6_a36_cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_mm]
M1: Jaccard of same-visit memories' ensembles (chance 0.036 at 7%). M2: plateau-cell Jaccard, same memory at the same place in two encoding events (within)
against two memories in the same event (between). M3: share of one memory's plateau cells that also plateau for the other memory in the same event.
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FOLDER = sys.argv[1] if len(sys.argv) > 1 else "d5012_cloud/full/d50"
STEM = sys.argv[2] if len(sys.argv) > 2 else "r6a_q10_q5_q6_a36_cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_mm"
SEEDS = range(115, 123)


def jac(a, b):
    u = len(a | b)
    return len(a & b) / u if u else float("nan")


def one(seed):
    b = ROOT / "results" / FOLDER / f"{STEM}_s{seed}"
    k = json.loads(Path(f"{b}_keep.json").read_text(encoding="utf-8"))
    run = json.loads(Path(f"{b}_run.json").read_text(encoding="utf-8"))
    ens = [set(e) for e in k["ens"]]
    ensa = [np.asarray(e) for e in k["ens"]]
    log = run["d36a"]["log"]
    ev = []                                            # (event index, place, {g: plateau cells})
    for i, rec in enumerate(log):
        hits = {int(grp["g"]): set(ensa[int(grp["g"])][np.asarray(grp["hit"], bool)].tolist()) for grp in rec["groups"]}
        ev.append((i, int(rec["place"]), hits))
    m1, between, m3 = [], [], []
    for i, P, hits in ev:
        for g, h in itertools.combinations(sorted(hits), 2):
            m1.append(jac(ens[g], ens[h]))
            if hits[g] and hits[h]:
                between.append(jac(hits[g], hits[h]))
                m3.append(len(hits[g] & hits[h]) / len(hits[g]))
                m3.append(len(hits[g] & hits[h]) / len(hits[h]))
    within = []
    by_gp = {}
    for i, P, hits in ev:
        for g, h in hits.items():
            if h:
                by_gp.setdefault((g, P), []).append(h)
    for sets in by_gp.values():
        for a, c in itertools.combinations(sets, 2):
            within.append(jac(a, c))
    multi = sum(1 for _, _, h in ev if len(h) >= 2)
    med = lambda v: float(np.median(v)) if v else float("nan")  # noqa: E731
    return {"seed": seed, "events": len(ev), "events_with_2plus_memories": multi, "pairs_between": len(between), "pairs_within": len(within),
            "plateau_cells_per_memory_event_median": med([len(h) for _, _, hs in ev for h in hs.values()]),
            "M1_ensemble_jaccard_median": round(med(m1), 4), "M1_ensemble_jaccard_range": [round(min(m1), 4), round(max(m1), 4)] if m1 else None,
            "M2_within_median": round(med(within), 4), "M2_between_median": round(med(between), 4),
            "M2_ratio": round(med(within) / med(between), 2) if between and med(between) > 0 else (float("inf") if within else None),
            "M3_shared_share_median": round(med(m3), 4), "M3_shared_share_max": round(max(m3), 4) if m3 else None}


def main():
    rows = [one(s) for s in SEEDS]
    ratio_ok = sum(1 for r in rows if r["M2_ratio"] is not None and r["M2_ratio"] >= 3)
    m3_all = float(np.median([r["M3_shared_share_median"] for r in rows]))
    m1_all = float(np.median([r["M1_ensemble_jaccard_median"] for r in rows]))
    res = {"folder": FOLDER, "stem": STEM, "chance_jaccard_7pct": round(0.07 / (2 - 0.07), 4), "seeds": rows,
           "M1_median_over_seeds": round(m1_all, 4), "M2_seeds_ratio_ge_3": ratio_ok, "M3_median_over_seeds": round(m3_all, 4),
           "identity_present": bool(ratio_ok >= 7 and m3_all <= 0.15)}
    out = ROOT / "results" / FOLDER / "id1a.json"
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")
    for r in rows:
        print(r)
    print({q: res[q] for q in ("chance_jaccard_7pct", "M1_median_over_seeds", "M2_seeds_ratio_ge_3", "M3_median_over_seeds", "identity_present")})


if __name__ == "__main__":
    main()
