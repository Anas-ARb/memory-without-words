"""Item 70E (audits/2026-11-23_item70e_declared.md): the Item 70D filler at theta 0.4 / 0.5 / 0.6 on 9 seeds, and for the world-1001
strict misses a per-memory split of where the non-core cells come from (the gated recall itself vs the filler's additions).
Read only, light (same files as a0/score70d.py). 0 EUR.
    python -m a0.score70e <out json>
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
sys.argv = ["score70d", "/dev/null"]
from a0 import score70d as D  # noqa: E402

X, A, C, M = D.X, D.A, D.C, D.M
MISSES = ("w1001_s128", "w1001_s119", "w1001_s125")


def kmap(w, s, world):
    cnt = A.counts(w, s, world)
    _, _, _, ev = C.load(w, s)
    km = {}
    for m in sorted({e["memory"] for e in ev if e["kind"] == "cue"}):
        nm = m if "@" in m else f"{m}@{M.tp(m)}"
        c = cnt.get(nm, {})
        avail = sum(e["kind"] == "cue" and e["memory"] == m for e in ev)
        km[m] = min(c.get("re_exposures", 0) + c.get("lived_recalls", 0), avail)
    return km


def split(w, s, km):
    """Per memory: strict of the gated recall alone, strict after filling, mean non-core cells from the recall and from the fill."""
    kj, rg, n, ev = C.load(w, s)
    orig = C.train_set

    def ts(ev_, mem, k, hold=None, drop_place=None, no_place=False):
        Xs = []
        for m in sorted({e["memory"] for e in ev_ if e["kind"] == "cue"}):
            own = [e for e in ev_ if e["kind"] == "cue" and e["memory"] == m and (m != mem or hold is None or (e["f"], e["rep"]) != hold)]
            Xs += [e["R"] for e in own[:km.get(m, 0)]]
        return np.stack(Xs) if Xs else np.zeros((0, n), bool)
    per = {}
    for t in [e for e in ev if e["kind"] == "cue"]:
        Xt = ts(ev, t["memory"], 0, hold=(t["f"], t["rep"]))
        add = M.fill(Xt, t["R"])
        inc = np.zeros(n, bool)
        inc[t["core"]] = True
        cue = np.zeros(n, bool)
        cue[t["A"]] = True
        rec = t["R"] & ~cue
        fil = (t["R"] | add) & ~cue
        s_rec = int((inc & (rec | cue)).sum()) / max(1, int((inc & (rec | cue)).sum()) + int((~inc & rec).sum()))
        s_fil = int((inc & (fil | cue)).sum()) / max(1, int((inc & (fil | cue)).sum()) + int((~inc & fil).sum()))
        per.setdefault(t["memory"], []).append({"strict_gated": s_rec, "strict_filled": s_fil, "noncore_from_recall": int((~inc & rec).sum()),
                                                "noncore_from_fill": int((~inc & add).sum()), "core_from_fill": int((inc & add).sum())})
    C.train_set = orig
    return {m: {q: round(float(np.mean([x[q] for x in v])), 4) for q in v[0]} for m, v in per.items()}


def main():
    res = {"theta": {}, "split": {}, "counts": {}}
    worlds = {}
    th0 = M.THETA
    kms = {}
    for (w, s), d in D.SEEDS:
        M.WD = d
        if w not in worlds:
            # the project's own PC-built world file (sha256 in results/worlds/manifest.json), as in Items 68e and 70A to 70D
            worlds[w] = pickle.loads((ROOT / "results" / "worlds" / f"w{w}.pkl").read_bytes())
        kms[(w, s)] = kmap(w, s, worlds[w])
    for th in (0.4, 0.5, 0.6):
        M.THETA = th
        try:
            row = {}
            for (w, s), d in D.SEEDS:
                M.WD = d
                r = X.run(w, s, kms[(w, s)])
                row[f"w{w}_s{s}"] = {"gain": r["gain"], "strict": r["strict"], "G2_filled": r["G2_filled"], "neutral_filled_strict": r["neutral_filled_strict"]}
            res["theta"][str(th)] = row
            res["counts"][str(th)] = {"n": len(row), "strict_ge086": sum(v["strict"] >= 0.86 for v in row.values()),
                                      "gain_ge012": sum(v["gain"] >= 0.12 for v in row.values()),
                                      "both": sum(v["strict"] >= 0.86 and v["gain"] >= 0.12 for v in row.values()),
                                      "g2_within": sum(x <= 1.25 for v in row.values() for x in v["G2_filled"].values()), "g2_max": max(x for v in row.values() for x in v["G2_filled"].values())}
        finally:
            M.THETA = th0
    for (w, s), d in D.SEEDS:
        key = f"w{w}_s{s}"
        M.WD = d
        res["split"][key] = split(w, s, kms[(w, s)])
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res["counts"], indent=1))
    for key in res["theta"]["0.5"]:
        print(key, " | ".join(f"{th}: {res['theta'][th][key]['gain']:+.3f} {res['theta'][th][key]['strict']:.3f}" for th in ("0.4", "0.5", "0.6")))
    for key, v in res["split"].items():
        print(key, {m: (x["strict_gated"], x["strict_filled"], x["noncore_from_recall"], x["noncore_from_fill"]) for m, x in v.items()})


if __name__ == "__main__":
    main()
