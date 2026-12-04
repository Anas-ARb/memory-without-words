"""Item 27a (owner queue 2026-11-09 17:10, audits/2026-11-09_item27_declared.md): line 7 (add), log-only, on the DG-core arms. As
a0/add_split.py (Item 13 line 7), but the plateau cells of each encoding window are the DG-chosen cells (grp["dg_cells"], global ids) instead of
the D36a hits; the CA3 offset c0 between the log's global ids and keep's local ids is derived and checked as in a0/dg_tag3.
    python -m a0.add_split2 <folder pattern with {s}> <stem pattern with {s}> <seed> [<seed> ...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def run(folder, stem, seed):
    D = ROOT / "results" / folder.format(s=seed)
    b = stem.format(s=seed)
    k = json.loads((D / f"{b}_keep.json").read_text(encoding="utf-8"))
    log = json.loads((D / f"{b}_run.json").read_text(encoding="utf-8"))["d36a"]["log"]
    loc = {tuple(int(q) for q in key.split("_")): set(v) for key, v in k["ref"].items()}
    glob = {}
    for rec in log:
        for grp in rec["groups"]:
            glob.setdefault((int(grp["g"]), int(rec["place"])), set()).update(int(x) for x in grp.get("dg_cells", []))
    key0 = next(kk for kk in loc if loc[kk] and glob.get(kk))
    c0 = min(glob[key0]) - min(loc[key0])
    assert all({x - c0 for x in glob[kk]} == loc[kk] for kk in loc if glob.get(kk)), "DG cores in the log do not match keep's reference cores"
    first, order = {}, {}
    for n, rec in enumerate(log):
        P = int(rec["place"])
        for grp in rec["groups"]:
            g = int(grp["g"])
            cells = np.asarray(grp.get("dg_cells", []), np.int64) - c0
            d = first.setdefault((g, P), {})
            o = order.setdefault((g, P), [])
            if len(cells):
                o.append(n)
            for c in cells.tolist():
                d.setdefault(c, len(o) - 1)
    z = np.load(D / f"{b}_keep.npz")
    rows = []
    for i, x in enumerate(k["meta"]):
        if x["f"] != 0.5 or x["drive"] != 0.75:
            continue
        ft = first.get((x["g"], x["P"]), {})
        y, base, Bc = z[f"c{i}_y"], z[f"c{i}_base"], z[f"c{i}_B"]
        rec = y[Bc] > base[Bc]
        vis = np.array([ft.get(int(c), -1) for c in Bc])
        row = {"seed": seed, "memory": x["memory"], "rep": x["rep"], "recruited_all": round(float(rec.mean()), 3)}
        for name, m in (("first", vis == 0), ("later", vis >= 1)):
            row[f"n_{name}"] = int(m.sum())
            row[f"rec_{name}"] = round(float(rec[m].mean()), 3) if m.any() else None
        rows.append(row)
    return rows


def main(argv):
    folder, stem, seeds = argv[0], argv[1], [int(s) for s in argv[2:]]
    per = {}
    for s in seeds:
        rows = run(folder, stem, s)
        f = [r["rec_first"] for r in rows if r["rec_first"] is not None]
        l_ = [r["rec_later"] for r in rows if r["rec_later"] is not None]
        per[s] = {"rec_first": round(float(np.mean(f)), 3), "rec_later": round(float(np.mean(l_)), 3),
                  "gap": round(float(np.mean(f) - np.mean(l_)), 3), "n_first": sum(r["n_first"] for r in rows), "n_later": sum(r["n_later"] for r in rows)}
        print(s, per[s])
    m = {k: round(float(np.mean([v[k] for v in per.values()])), 3) for k in ("rec_first", "rec_later", "gap")}
    m["line7_pass"] = m["rec_later"] >= 0.5 and abs(m["gap"]) <= 0.1
    print("mean", m)
    return {"per_seed": per, "mean": m}


if __name__ == "__main__":
    main(sys.argv[1:])
