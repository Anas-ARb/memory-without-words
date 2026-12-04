"""Item 73B step 1 (audits/2026-11-23_item73b_declared.md): read-only counts for behavioural tagging. 0 EUR, PC.
(i) per world, days 1 to 5, visits only: share of ordinary events (moment, event) with a bite or danger event at any place whose time
    t_s satisfies t_s - 1 h <= t_n <= t_s + 2 h (F1471/F1486 window); also excluding the same visit.
(ii) per seed: ordinary (group, place) memories experienced in days 1 to 5 vs those with a reference core >= FLOOR cells, by kind.
    python -m a0.score73b <out json> [extra seeds as w:s ...]
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

OUT = sys.argv[1]
EXTRA = [tuple(int(x) for x in a.split(":")) for a in sys.argv[2:]]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from cpm import world as W  # noqa: E402

SALIENT = ("bite", "danger")
FLOOR = 4
FLOORS = (1, 4, 10, 20)
SEEDS = [(1170, 117), (1170, 119), (1001, 128), (1001, 127), (1170, 120)]
DIRS = {"i68a": ROOT / "results" / "i68a_cloud" / "results" / "i68a", "i70d": ROOT / "results" / "i70d_cloud" / "results" / "i70d"}
H = 3600.0


def kind(g):
    return "talk" if g.startswith("talk:") else g


def world(w):
    # the project's own PC-built world file (sha256 in results/worlds/manifest.json), as in Items 68e and 70A to 70C
    d = pickle.loads((ROOT / "results" / "worlds" / f"w{w}.pkl").read_bytes())
    return [m for m in d["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]


def window(ms):
    sal = [(m.t, i) for i, m in enumerate(ms) for e in m.events if e in SALIENT]
    out = {"all": [0, 0], "not_same_visit": [0, 0]}
    by = {}
    for i, m in enumerate(ms):
        for e in m.events:
            if e in SALIENT:
                continue
            hit = any(ts - 1 * H <= m.t <= ts + 2 * H for ts, _ in sal)
            hit2 = any(ts - 1 * H <= m.t <= ts + 2 * H and j != i for ts, j in sal)
            out["all"][0] += hit
            out["all"][1] += 1
            out["not_same_visit"][0] += hit2
            out["not_same_visit"][1] += 1
            b = by.setdefault(kind(e), [0, 0])
            b[0] += hit
            b[1] += 1
    res = {k: {"in": v[0], "n": v[1], "share": round(v[0] / v[1], 4) if v[1] else None} for k, v in out.items()}
    res["by_kind"] = {k: {"in": v[0], "n": v[1], "share": round(v[0] / v[1], 4)} for k, v in sorted(by.items())}
    res["salient_events"] = len(sal)
    return res


def ref_of(w, s):
    for d in DIRS.values():
        f = list((d / f"rm_{w}_{s}").glob("*_keep.json"))
        if f:
            return json.loads(f[0].read_text(encoding="utf-8"))["ref"]
    return None


def formed(w, s, ms):
    ref = ref_of(w, s)
    if ref is None:
        return None
    seen = {(e, m.place) for m in ms for e in m.events if e not in SALIENT}
    sizes = {}
    for key, cells in ref.items():
        gi, P = (int(x) for x in key.split("_"))
        sizes[(W.GROUPS[gi], P)] = len(cells)
    out = {}
    for g, P in seen:
        k = kind(g)
        sz = sizes.get((g, P), 0)
        o = out.setdefault(k, {"experienced": 0, **{f"core_ge{f}": 0 for f in FLOORS}})
        o["experienced"] += 1
        for f in FLOORS:
            o[f"core_ge{f}"] += sz >= f
    tot = {"experienced": sum(v["experienced"] for v in out.values()), **{f"core_ge{f}": sum(v[f"core_ge{f}"] for v in out.values()) for f in FLOORS}}
    return {"by_kind": dict(sorted(out.items())), "total": tot}


def main():
    res = {"window": {}, "formed": {}}
    ws = {}
    for w, s in SEEDS + EXTRA:
        if w not in ws:
            ws[w] = world(w)
            res["window"][f"w{w}"] = window(ws[w])
        res["formed"][f"w{w}_s{s}"] = formed(w, s, ws[w])
    Path(OUT).write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
