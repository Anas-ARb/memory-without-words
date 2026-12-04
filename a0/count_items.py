"""A0 count step (plan section 2.1 and 5.3 step 5): item counts per world at a day-L freeze from the world log only (no
circuit), against the declared minimums, and the power arithmetic of plan 2.4 recomputed with the real counts.

    python -m a0.count_items --worlds 7 8 9 10 11 [--json results/a0/counts.json]

World 1 is the tuning world and may be counted too; worlds 2 to 6 are refused (D6b).
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import tests as T, world as W  # noqa: E402

MINIMUMS = {"true_0_2": 15, "never_true": 100, "oneshot_1b": 8, "groups_t2": 6, "visited": 18, "lure_cases": 10}
ESTIMATES = {"true_0_2": 19, "true_3_7": 12, "never_true": 180, "oneshot_1b": 10, "groups_t2": "7 to 8",
             "visited": "20 to 24", "lure_cases": "unknown"}


def freeze_time(world, L):
    """The lived time of the freeze: the start of day L's sleep (the driver's last _advance)."""
    return next(m.t for m in world["moments"] if m.day == L and "sleep" in m.events and m.place == world["home"])


def oneshot_items(world, L):
    """DEVIATIONS.md D6g item 11: designed items of days L - 2 to L with no rehearsal re-cue before the freeze."""
    out = []
    for tag, items in world["items"].items():
        for k, it in enumerate(items):
            d = it["day"]
            if tag == "oneshot" or not (L - 2 <= d <= L):
                continue
            if tag == "t5_rehearsed" and d + 2 <= L:
                continue
            if tag == "t5c_daily" and d + 1 <= L:
                continue
            out.append((tag, k, it["place"], W.GROUPS.index(it["event"])))
    return out


def counts_for(world, L=5) -> dict:
    t = freeze_time(world, L)
    tr = T.truth(world)                       # D7: (home, sleep) left out
    ages = {}
    for pl in range(24):
        for g in range(len(W.GROUPS)):
            if T.unscored(world, pl, g):
                continue
            ages[(pl, g)] = T._age_days(tr, pl, g, t)
    true02 = [k for k, a in ages.items() if a is not None and 0 <= a <= 2]
    true37 = [k for k, a in ages.items() if a is not None and 2 <= a <= 7]
    never = [k for k, a in ages.items() if a is None]
    groups = sorted({g for (pl, g), a in ages.items() if a is not None and a <= 14})
    visited = sorted({m.place for m in world["moments"] if m.day <= L and m.dwell_min >= W.MIN_VISIT_MIN})
    lures = 0
    for p in world["places"]:
        a = p.similar_to
        if a < 0:
            continue
        for g in range(len(W.GROUPS)):
            if ages.get((a, g)) is not None and ages.get((p.pid, g)) is None and not T.unscored(world, p.pid, g):
                lures += 1
    designed = {tag: sum(1 for it in items if 3 <= it["day"] <= L) for tag, items in world["items"].items()}
    visits = {d: sum(1 for m in world["moments"] if m.day == d and m.dwell_min >= W.MIN_VISIT_MIN
                     and "sleep" not in m.events) for d in range(1, L + 1)}
    return {"L": L, "t_freeze": t, "true_0_2": len(true02), "true_3_7": len(true37), "never_true": len(never),
            "oneshot_1b": len(oneshot_items(world, L)), "groups_t2": len(groups), "visited": len(visited),
            "lure_cases": lures, "designed_items_days_3_to_L": designed, "visits_per_day": visits,
            "home_sleep_unscored": True}


def mcnemar_n(psi, delta, za=1.96, zb=0.8416):
    """Connor 1987 (plan 2.4): n = (za sqrt(psi) + zb sqrt(psi - delta^2))^2 / delta^2."""
    if psi - delta ** 2 <= 0:
        return None
    return (za * math.sqrt(psi) + zb * math.sqrt(psi - delta ** 2)) ** 2 / delta ** 2


def smallest_delta(n, psi_of_delta, za=1.96, zb=0.8416):
    """Smallest delta (step 0.005) whose required n is <= n, psi given as a function of delta."""
    d = 0.005
    while d < 1.0:
        need = mcnemar_n(psi_of_delta(d), d, za, zb)
        if need is not None and need <= n:
            return round(d, 3)
        d += 0.005
    return None


def power_mcnemar(n, psi, delta, za=1.96):
    """Normal-approximation power of the McNemar test with n pairs."""
    if psi - delta ** 2 <= 0:
        return None
    z = (delta * math.sqrt(n) - za * math.sqrt(psi)) / math.sqrt(psi - delta ** 2)
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def power(counts_by_world) -> dict:
    """Plan 2.4 arithmetic with the real counts. psi for test 1 as the plan: delta plus twice the control-only 5%."""
    n1 = [c["true_0_2"] for c in counts_by_world.values()]
    n2 = [c["groups_t2"] for c in counts_by_world.values()]
    ntr = [c["never_true"] for c in counts_by_world.values()]
    pooled1, pooled2 = sum(n1), sum(n2)
    psi1 = lambda d: d + 0.10  # noqa: E731   (plan: delta 0.30 with 5% control-only gives psi 0.40)
    out = {"n_needed_delta_0.30_psi_0.40": mcnemar_n(0.40, 0.30),
           "test1_items_per_world": n1, "test1_pooled_items_one_seed_each": pooled1,
           "test1_smallest_delta_per_world_seeds_correlated": {str(w): smallest_delta(c["true_0_2"], psi1)
                                                              for w, c in counts_by_world.items()},
           "test1_smallest_delta_per_world_seeds_independent": {str(w): smallest_delta(5 * c["true_0_2"], psi1)
                                                               for w, c in counts_by_world.items()},
           "test1_smallest_delta_pooled": smallest_delta(pooled1, psi1),
           "test1_power_pooled_delta_0.30": power_mcnemar(pooled1, 0.40, 0.30),
           "test1_power_min_world_delta_0.30_seeds_correlated": power_mcnemar(min(n1), 0.40, 0.30),
           "test2_pooled_group_cues": pooled2, "test2_smallest_delta_pooled": smallest_delta(pooled2, psi1),
           "test2_power_pooled_delta_0.30": power_mcnemar(pooled2, 0.40, 0.30)}
    se = math.sqrt(0.10 / pooled1)
    out["L0_se_pooled"] = se
    out["L0_upper95_expected"] = 1.645 * se
    z = 0.10 / se - 1.645
    out["L0_chance_under_0.10"] = 0.5 * (1 + math.erf(z / math.sqrt(2)))
    out["false_recall_se_at_0.10_per_run"] = {str(w): math.sqrt(0.09 / c["never_true"]) for w, c in counts_by_world.items()}
    out["min_never_true"] = min(ntr)
    return out


def world_hash(world) -> str:
    """D6h rule 9: sha256 of the built schedule (every moment and every designed item), checked before every run."""
    import hashlib
    rows = [[round(float(m.t), 6), int(m.day), int(m.place), sorted(map(str, m.events)), round(float(m.dwell_min), 6)]
            for m in world["moments"]]
    blob = json.dumps({"moments": rows, "items": world["items"], "home": world["home"]}, sort_keys=True, default=str)
    return hashlib.sha256(blob.encode()).hexdigest()


def provenance() -> dict:
    import hashlib
    import platform
    import subprocess
    import numpy
    sha = {p: hashlib.sha256((ROOT / p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
           for p in ("cpm/world.py", "cpm/encoder.py", "a0/count_items.py")}
    try:
        commit = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True,
                                check=True).stdout.strip()
    except Exception:
        commit = (ROOT / "COMMIT").read_text().strip() if (ROOT / "COMMIT").exists() else None
    return {"commit": commit, "sha256_lf": sha, "python": platform.python_version(), "numpy": numpy.__version__}


def select(start, need, limit, exclude, L):
    """D6h rules 1 to 3, 7 and 8: seeds in increasing order from start; the first `need` that build and meet every
    minimum are chosen; each rejected seed is recorded with its reason or every failing count."""
    chosen, rejected = [], {}
    for s in range(start, limit + 1):
        if s in exclude:
            continue
        try:
            w = W.build(s)
        except (ValueError, AssertionError) as e:   # the frozen generator's own validity rule (D6h rule 1)
            rejected[s] = {"invalid": str(e)}
            continue
        c = counts_for(w, L)
        fail = {k: [c[k], m] for k, m in MINIMUMS.items() if c[k] < m}
        if fail:
            rejected[s] = {"below_minimum": fail, "counts": c}
            continue
        chosen.append({"seed": s, "counts": c, "world_sha256": world_hash(w)})
        if len(chosen) == need:
            break
    return {"rule": "D6h", "start": start, "need": need, "limit": limit, "excluded": sorted(exclude), "L": L,
            "minimums": MINIMUMS, "chosen": chosen, "rejected": rejected, "complete": len(chosen) == need,
            "provenance": provenance(),
            "power": power({x["seed"]: x["counts"] for x in chosen}) if chosen else None}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--worlds", type=int, nargs="+", default=None)
    ap.add_argument("--select-from", type=int, default=None, help="D6h: choose seeds in order from this seed")
    ap.add_argument("--need", type=int, default=5)
    ap.add_argument("--limit", type=int, default=200)
    ap.add_argument("--L", type=int, default=5)
    ap.add_argument("--json", default=None)
    a = ap.parse_args(argv)
    if a.select_from is not None:
        if a.select_from < 11:
            raise SystemExit("A0 selects from 11 upward (D6h); Stage A has its own counting path")
        out = select(a.select_from, a.need, a.limit, {1}, a.L)
        print(json.dumps(out, indent=1, default=str))
        if a.json:
            Path(a.json).parent.mkdir(parents=True, exist_ok=True)
            Path(a.json).write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
        return 0 if out["complete"] else 4
    if not a.worlds:
        raise SystemExit("--worlds or --select-from")
    if any(w in (2, 3, 4, 5, 6) for w in a.worlds):
        raise SystemExit("worlds 2 to 6 are never generated for A0 (D6b)")
    counts, invalid = {}, {}
    for w in a.worlds:
        try:
            counts[w] = counts_for(W.build(w), a.L)
        except ValueError as e:                     # the frozen generator's own validity rule (cpm/world.py build)
            invalid[w] = str(e)
    short = {w: [k for k, m in MINIMUMS.items() if c[k] < m] for w, c in counts.items()}
    out = {"L": a.L, "minimums": MINIMUMS, "plan_estimates": ESTIMATES, "invalid_worlds": invalid,
           "counts": counts, "below_minimum": short,
           "power": power({w: c for w, c in counts.items() if w != 1})
           if any(w != 1 for w in counts) else None}
    print(json.dumps(out, indent=1, default=str))
    if a.json:
        Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        Path(a.json).write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    if invalid:
        return 3
    return 1 if any(c["true_0_2"] < MINIMUMS["true_0_2"] for w, c in counts.items() if w != 1) else 0


if __name__ == "__main__":
    sys.exit(main())
