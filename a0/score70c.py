"""Item 70C (audits/2026-11-23_item70c_declared.md): robustness, ordinary-memory count rule, theta sensitivity of the Item 70B filler.
0 EUR, PC, offline, read only.
    python -m a0.score70c <out json>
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
sys.argv = ["score70a", "/dev/null"]
from a0 import score70a as A  # noqa: E402

C, M, S = A.C, A.M, A.S
RULE_K = 3


def kmaps():
    out, worlds = {}, {}
    for w, s in S.SEEDS:
        if w not in worlds:
            # the project's own PC-built world file (sha256 in results/worlds/manifest.json), as in Items 68e, 70A, 70B
            worlds[w] = pickle.loads((ROOT / "results" / "worlds" / f"w{w}.pkl").read_bytes())
        cnt = A.counts(w, s, worlds[w])
        _, _, _, ev = C.load(w, s)
        km = {}
        for m in sorted({e["memory"] for e in ev if e["kind"] == "cue"}):
            nm = m if "@" in m else f"{m}@{M.tp(m)}"
            c = cnt.get(nm, {})
            avail = sum(e["kind"] == "cue" and e["memory"] == m for e in ev)
            km[m] = min(c.get("re_exposures", 0) + c.get("lived_recalls", 0), avail)
        out[(w, s)] = km
    return out


def run(w, s, kmap, rule=False):
    orig = C.train_set

    def ts(ev, mem, k, hold=None, drop_place=None, no_place=False):
        if rule and mem not in M.HIGH and kmap.get(mem, 0) < RULE_K:
            return np.zeros((0, len(ev[0]["R"])), bool)            # ordinary memory under the count rule: no fill
        X = []
        for m in sorted({e["memory"] for e in ev if e["kind"] == "cue"}):
            own = [e for e in ev if e["kind"] == "cue" and e["memory"] == m and (m != mem or hold is None or (e["f"], e["rep"]) != hold)]
            X += [e["R"] for e in own[:kmap.get(m, 0)]]
        return np.stack(X) if X else np.zeros((0, len(ev[0]["R"])), bool)
    C.train_set = ts
    try:
        r = C.score_seed(w, s, 0, no_place=True)
    finally:
        C.train_set = orig
    neu = r["neutral"]
    r["neutral_filled_recall"] = float(np.mean([v["filled"] for v in neu.values()])) if neu else None
    r["neutral_gated_recall"] = float(np.mean([v["gated"] for v in neu.values()])) if neu else None
    return r


def keep(r):
    return {q: r[q] for q in ("gated", "filled", "gain", "strict", "G2_filled", "neutral_filled_strict", "neutral_filled_recall", "neutral_gated_recall", "neutral")}


def main():
    km = kmaps()
    th0 = M.THETA
    res = {"seeds": [f"w{w}_s{s}" for w, s in S.SEEDS], "k_used": {f"w{w}_s{s}": v for (w, s), v in km.items()},
           "no_rule": {}, "rule_k3": {}, "theta": {}}
    for (w, s), k in km.items():
        key = f"w{w}_s{s}"
        res["no_rule"][key] = keep(run(w, s, k))
        res["rule_k3"][key] = keep(run(w, s, k, rule=True))
    for th in (0.4, 0.5, 0.6):
        M.THETA = th
        try:
            res["theta"][str(th)] = {f"w{w}_s{s}": keep(run(w, s, k)) for (w, s), k in km.items()}
        finally:
            M.THETA = th0
    nr = res["no_rule"]
    n = len(nr)
    g = sum(v["gain"] >= 0.12 for v in nr.values())
    st = sum(v["strict"] >= 0.86 for v in nr.values())
    res["line"] = {"n_seeds": n, "gain_ge012": g, "strict_ge086": st, "pass": g >= 0.8 * n and st >= 0.8 * n,
                   "strict_out": n - st, "stop": (n - st) > 0.4 * n}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    for part in ("no_rule", "rule_k3"):
        for key, v in res[part].items():
            print(part, key, {q: (round(v[q], 4) if isinstance(v[q], float) else v[q]) for q in ("gain", "strict", "neutral_gated_recall", "neutral_filled_recall", "neutral_filled_strict")})
    for th, d in res["theta"].items():
        for key, v in d.items():
            print("theta", th, key, round(v["gain"], 4), round(v["strict"], 4), round(v["neutral_filled_strict"], 4), v["G2_filled"])
    print(json.dumps(res["line"]))


if __name__ == "__main__":
    main()
