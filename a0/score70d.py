"""Item 70D (audits/2026-11-23_item70d_declared.md): Items 70B and 70C (count rule) on 9 seeds = the 5 Item 68 A seeds + the 4 Item 70D
seeds. Method unchanged (a0/score70b.py, a0/score70c.py); only the seed list and the folder per seed change. 0 EUR, PC.
    python -m a0.score70d <out json> [--only68]
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

OUT = sys.argv[1]
ONLY68 = "--only68" in sys.argv
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score70c", "/dev/null"]
from a0 import score70c as X  # noqa: E402

A, C, M = X.A, X.C, X.M
D68 = ROOT / "results" / "i68a_cloud" / "results" / "i68a"
D70 = ROOT / "results" / "i70d_cloud" / "results" / "i70d"
SEEDS = [((1170, 117), D68), ((1170, 119), D68), ((1001, 128), D68), ((1001, 127), D68), ((1170, 120), D68)]
if not ONLY68:
    SEEDS += [((1001, 119), D70), ((1001, 125), D70), ((1001, 126), D70), ((1170, 116), D70)]


def main():
    res = {"seeds": {}, "line": {}}
    worlds = {}
    for (w, s), d in SEEDS:
        M.WD = d
        if w not in worlds:
            # the project's own PC-built world file (sha256 in results/worlds/manifest.json), as in Items 68e and 70A to 70C
            worlds[w] = pickle.loads((ROOT / "results" / "worlds" / f"w{w}.pkl").read_bytes())
        cnt = A.counts(w, s, worlds[w])
        _, _, _, ev = C.load(w, s)
        km = {}
        for m in sorted({e["memory"] for e in ev if e["kind"] == "cue"}):
            nm = m if "@" in m else f"{m}@{M.tp(m)}"
            c = cnt.get(nm, {})
            avail = sum(e["kind"] == "cue" and e["memory"] == m for e in ev)
            km[m] = min(c.get("re_exposures", 0) + c.get("lived_recalls", 0), avail)
        key = f"w{w}_s{s}"
        nr, rl = X.run(w, s, km), X.run(w, s, km, rule=True)
        res["seeds"][key] = {"group": "68a" if d == D68 else "70d", "k_used": km, "no_rule": X.keep(nr), "rule_k3": X.keep(rl)}
    v = [x["no_rule"] for x in res["seeds"].values()]
    n = len(v)
    g = sum(x["gain"] >= 0.12 for x in v)
    st = sum(x["strict"] >= 0.86 for x in v)
    g2 = [y for x in v for y in x["G2_filled"].values()]
    res["line"] = {"n_seeds": n, "gain_ge012": g, "strict_ge086": st, "pass": g >= 0.8 * n and st >= 0.8 * n,
                   "strict_out": n - st, "stop": (n - st) > 0.4 * n, "g2_within": sum(y <= 1.25 for y in g2), "g2_of": len(g2)}
    new = [x["no_rule"] for x in res["seeds"].values() if x["group"] == "70d"]
    res["line_70d_only"] = {"n": len(new), "gain_ge012": sum(x["gain"] >= 0.12 for x in new), "strict_ge086": sum(x["strict"] >= 0.86 for x in new)}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    for key, x in res["seeds"].items():
        y = x["no_rule"]
        print(key, x["group"], x["k_used"], {q: (round(y[q], 4) if isinstance(y[q], float) else y[q]) for q in ("gated", "filled", "gain", "strict", "G2_filled", "neutral_filled_strict", "neutral_gated_recall")},
              "rule neutral strict", round(x["rule_k3"]["neutral_filled_strict"], 4))
    print(json.dumps({"line": res["line"], "line_70d_only": res["line_70d_only"]}))


if __name__ == "__main__":
    main()
