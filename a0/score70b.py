"""Item 70B (audits/2026-11-23_item70b_declared.md): the filler trained on every lived reactivation = re-exposures of the event at the
memory's place (days 1 to 5, after formation) + the place-cued gated recalls of Item 70A. Same method as a0/score70a.py otherwise.
    python -m a0.score70b <out json>
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

OUT = sys.argv[1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score70a", "/dev/null"]
from a0 import score70a as A  # noqa: E402

C, M, S = A.C, A.M, A.S


def main():
    res = {"k_used": {}, "score": {}, "k_strong": {}}
    worlds = {}
    for w, s in S.SEEDS:
        if w not in worlds:
            # the project's own PC-built world file (sha256 in results/worlds/manifest.json), as in Items 68e and 70A
            worlds[w] = pickle.loads((ROOT / "results" / "worlds" / f"w{w}.pkl").read_bytes())
        key = f"w{w}_s{s}"
        cnt = A.counts(w, s, worlds[w])
        _, _, _, ev = C.load(w, s)
        kmap = {}
        for m in sorted({e["memory"] for e in ev if e["kind"] == "cue"}):
            nm = m if "@" in m else f"{m}@{M.tp(m)}"
            c = cnt.get(nm, {})
            avail = sum(e["kind"] == "cue" and e["memory"] == m for e in ev)
            kmap[m] = min(c.get("re_exposures", 0) + c.get("lived_recalls", 0), avail)
        res["k_used"][key] = kmap
        res["score"][key] = A.score(w, s, kmap)
    sc = res["score"]
    n_gain = sum(v["gain"] >= 0.12 for v in sc.values())
    n_strict = sum(v["strict"] >= 0.86 for v in sc.values())
    g2 = [x for v in sc.values() for x in v["G2_filled"].values()]
    n_g2 = sum(x <= 1.25 for x in g2)
    n_low = sum(v["gain"] < 0.06 for v in sc.values())
    res["line"] = {"gain_ge012_seeds": n_gain, "strict_ge086_seeds": n_strict, "g2_within": n_g2, "g2_of": len(g2),
                   "pass": n_gain >= 4 and n_strict >= 4 and n_g2 == len(g2) == 10, "stop_gain_lt006_seeds": n_low, "stop": n_low >= 3}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("line", "k_used")}, indent=1, default=float))
    for key, v in sc.items():
        print(key, {q: (round(x, 4) if isinstance(x, float) else x) for q, x in v.items() if q in ("gated", "filled", "gain", "strict", "added_core_share", "neutral_filled_strict", "G2_filled")})


if __name__ == "__main__":
    main()
