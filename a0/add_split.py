"""Item 13 line 7 (add), log-only: for each test memory (cued in cue30), split its core by the encoding window that first tagged each cell
(D36a schedule log, hit = scheduled plateau), then score recruited per split from the existing per-cell cue30 counts (keep.npz y, base, B).
    python -m a0.add_split [structure]     (structure: counts only, no recall numbers)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "results" / "d5012_cloud" / "full" / "d50"
B = "r6a_q10_q5_q6_a36_cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_mm_s{}"
SEEDS = range(115, 123)


def first_tag(seed):
    k = json.loads((D / (B.format(seed) + "_keep.json")).read_text(encoding="utf-8"))
    log = json.loads((D / (B.format(seed) + "_run.json")).read_text(encoding="utf-8"))["d36a"]["log"]
    ens = {int(g): np.asarray(v) for g, v in (k["ens"].items() if isinstance(k["ens"], dict) else enumerate(k["ens"]))}
    first, order = {}, {}
    for n, rec in enumerate(log):
        P = int(rec["place"])
        for grp in rec["groups"]:
            g = int(grp["g"])
            cells = ens[g][np.asarray(grp["hit"], bool)]
            d = first.setdefault((g, P), {})
            o = order.setdefault((g, P), [])
            if len(cells):
                o.append(n)
            for c in cells.tolist():
                d.setdefault(c, len(o) - 1)          # visit rank of this memory-place (0 = first visit with plateaus)
    return k, first


def main(structure):
    out = []
    for s in SEEDS:
        k, first = first_tag(s)
        ref = {tuple(int(q) for q in key.split("_")): set(v) for key, v in k["ref"].items()}
        z = None if structure else np.load(D / (B.format(s) + "_keep.npz"))
        for i, x in enumerate(k["meta"]):
            if x["f"] != 0.5 or x["drive"] != 0.75:
                continue
            key = (x["g"], x["P"])
            ft = first.get(key, {})
            miss = len(ref[key] - set(ft))
            row = {"seed": s, "memory": x["memory"], "rep": x["rep"], "core": len(ref[key]), "not_in_log": miss,
                   "visits": (max(ft.values()) + 1) if ft else 0}
            if z is not None:
                y, base, Bc = z[f"c{i}_y"], z[f"c{i}_base"], z[f"c{i}_B"]
                rec = (y[Bc] > base[Bc])
                vis = np.array([ft.get(int(c), -1) for c in Bc])
                row["recruited_all"] = round(float(rec.mean()), 3)
                for name, m in (("first", vis == 0), ("later", vis >= 1), ("v4", vis == 3)):
                    row[f"n_{name}"] = int(m.sum())
                    row[f"rec_{name}"] = round(float(rec[m].mean()), 3) if m.any() else None
            else:
                cnt = {}
                for v in ft.values():
                    cnt[v] = cnt.get(v, 0) + 1
                row["cells_by_visit"] = [cnt.get(v, 0) for v in range(row["visits"])]
            out.append(row)
    return out


if __name__ == "__main__":
    st = len(sys.argv) > 1 and sys.argv[1] == "structure"
    rows = main(st)
    if st:
        for r in rows:
            if r["rep"] == 0:
                print(r)
    else:
        (ROOT / "results" / "evdg").mkdir(parents=True, exist_ok=True)
        (ROOT / "results" / "evdg" / "add_split_d50.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
        print(json.dumps(rows, indent=0)[:200])
