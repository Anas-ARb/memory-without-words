"""Item 70A (audits/2026-11-23_item70a_declared.md): retrieval-driven reactivation. 0 EUR, PC, offline on the Item 68 A files.
(1) Lived recall count per memory: visits to the memory's place after it formed (world moments, days 1 to 5, dwell rule), on which
    the event itself does not happen (a place-cued recall opportunity), times whether the gated circuit's own place probe at that
    place recalls >= 50% of the memory's core. Visits where the event recurs are re-exposures (reported, not counted).
(2) The gap filler trained ONLY on those recalls: every cue-tested memory contributes its first k(m) cue-trial recall sets,
    k(m) = its lived count (capped by the trials available); no place probes. Scored as Items 68c/68e (held-out cue trial).
    python -m a0.score70a <out json>
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

OUT = sys.argv[1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score68c", "/dev/null"]
from a0 import score68c as C  # noqa: E402
from cpm import world as W  # noqa: E402

M, S = C.M, C.S
FRAC, DAYS, DAYS_PROJ = 0.5, 5, 38
SALIENT = ("bite", "danger")


def lived(world, g, P, days):
    vis = [m for m in world["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= days and m.place == P]
    first = next((m for m in vis if g in m.events), None)
    if first is None:
        return None, 0, 0
    after = [m for m in vis if m.t > first.t]
    return first, sum(g not in m.events for m in after), sum(g in m.events for m in after)


def counts(w, s, world):
    kj, rg, n, ev = C.load(w, s)
    places = {e["Q"]: e for e in ev if e["kind"] == "place"}
    out = {}
    for key, cells in kj["ref"].items():
        gi, P = (int(x) for x in key.split("_"))
        core = np.asarray(sorted(cells), np.int64)
        if len(core) < 4:
            continue
        g = W.GROUPS[gi]
        name = f"{g}@{P}"
        first, opp, reexp = lived(world, g, P, DAYS)
        _, opp38, _ = lived(world, g, P, DAYS_PROJ)
        q = places.get(str(P), places.get(P))
        frac = float(q["R"][core].mean()) if q is not None else None
        hit = frac is not None and frac >= FRAC
        out[name] = {"group": g, "P": P, "strong": g in SALIENT, "tested": name in (f"{h}@{M.tp(h)}" for h in M.HIGH),
                     "core": int(len(core)), "formed_day": None if first is None else int(first.day),
                     "place_cue_opportunities": opp, "re_exposures": reexp, "probe_core_frac": None if frac is None else round(frac, 3),
                     "probe_recalls": bool(hit), "lived_recalls": int(opp if hit else 0),
                     "projected_38d": int(opp38 if hit else 0)}
    return out


def score(w, s, kmap):
    orig = C.train_set

    def ts(ev, mem, k, hold=None, drop_place=None, no_place=False):
        X = []
        for m in sorted({e["memory"] for e in ev if e["kind"] == "cue"}):
            own = [e for e in ev if e["kind"] == "cue" and e["memory"] == m and (m != mem or hold is None or (e["f"], e["rep"]) != hold)]
            X += [e["R"] for e in own[:kmap.get(m, 0)]]
        if not X:
            return np.zeros((0, len(ev[0]["R"])), bool)
        return np.stack(X)
    C.train_set = ts
    try:
        return C.score_seed(w, s, 0, no_place=True)
    finally:
        C.train_set = orig


def main():
    res = {"counts": {}, "k_used": {}, "score": {}}
    worlds = {}
    for w, s in S.SEEDS:
        if w not in worlds:
            # the project's own PC-built world file (sha256 in results/worlds/manifest.json), as in Item 68e; not external data
            worlds[w] = pickle.loads((ROOT / "results" / "worlds" / f"w{w}.pkl").read_bytes())
        key = f"w{w}_s{s}"
        cnt = counts(w, s, worlds[w])
        res["counts"][key] = cnt
        _, _, _, ev = C.load(w, s)
        tested = sorted({e["memory"] for e in ev if e["kind"] == "cue"})
        kmap = {}
        for m in tested:
            nm = m if "@" in m else f"{m}@{M.tp(m)}"
            avail = sum(e["kind"] == "cue" and e["memory"] == m for e in ev)
            kmap[m] = min(cnt.get(nm, {}).get("lived_recalls", 0), avail)
        res["k_used"][key] = kmap
        res["score"][key] = score(w, s, kmap)
    strong = [v for c in res["counts"].values() for v in c.values() if v["tested"]]
    allstrong = [v for c in res["counts"].values() for v in c.values() if v["strong"]]
    ordinary = [v for c in res["counts"].values() for v in c.values() if not v["strong"]]
    bucket = lambda L: {"0": sum(v["lived_recalls"] == 0 for v in L), "1-3": sum(1 <= v["lived_recalls"] <= 3 for v in L), ">=4": sum(v["lived_recalls"] >= 4 for v in L), "n": len(L)}  # noqa: E731
    res["distribution"] = {"strong_tested": bucket(strong), "strong_all": bucket(allstrong), "ordinary_all": bucket(ordinary)}
    share4 = sum(v["lived_recalls"] >= 4 for v in strong) / len(strong)
    nstrict = sum(v["strict"] >= 0.86 for v in res["score"].values())
    le2 = sum(v["lived_recalls"] <= 2 for v in strong)
    res["line"] = {"strong_ge4_share": share4, "strict_ge086_seeds": nstrict, "pass": share4 >= 0.60 and nstrict >= 4,
                   "stop_most_le2": le2 > len(strong) / 2, "strong_le2": le2}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("distribution", "line", "k_used")}, indent=1, default=float))
    for key, v in res["score"].items():
        print(key, {q: (round(x, 4) if isinstance(x, float) else x) for q, x in v.items() if q in ("gated", "filled", "gain", "strict", "neutral_filled_strict", "G2_filled")})


if __name__ == "__main__":
    main()
