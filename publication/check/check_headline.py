"""Stand-alone check of the headline recall table (Item 67e, the working design), needing only Python 3 and numpy.

    python check_headline.py <proof-pack folder>

It recomputes, from the raw saved outputs in the proof pack, the numbers printed in the PDF's results table:
recall and strict precision over the 48 place-cue trials per seed (gated circuit and the ungated L1 baseline), the
recall gain, and the wrong-place guard G2 (bite, danger). It then compares each number with the published value and
prints MATCH or DIFFERENT. Nothing here imports the model; the formulas are the same as the project scorer
(a0/score67.py, functions trial and group; G2 as in its main loop).

Definitions (per cue trial i, saved arrays c{i}_A, c{i}_B, c{i}_core, c{i}_base, c{i}_y):
  recall  = share of the memory core's held-out half (B) whose recall-time count y exceeds its baseline count
  strict  = inside / (inside + false), inside = core cells active or cued, false = non-core cells active
  per seed: mean over trials per memory, then mean over memories
  G2      = median core activity at wrong places with the gate driving the state / median core activity of the
            reference (IL) run at the true place with no cue noise (f = 0). Line: G2 <= 1.25.
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

import numpy as np

SEEDS = [(1170, 117), (1170, 119), (1001, 128), (1001, 127), (1170, 120)]
# Published values (audits/2026-11-20_item67e_report.md): gated recall, gated strict, L1 recall, G2 bite, G2 danger
PUBLISHED = {
    (1170, 117): (0.441, 0.925, 0.395, 0.993, 1.122),
    (1170, 119): (0.487, 0.926, 0.427, 0.908, 0.810),
    (1001, 128): (0.614, 0.883, 0.551, 0.670, 1.016),
    (1001, 127): (0.469, 0.915, 0.419, 0.815, 0.871),
    (1170, 120): (0.453, 0.934, 0.388, 0.836, 1.088),
}
TOL = 0.0005


def load(d: Path):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    z = np.load(b + "_keep.npz")
    keep = json.loads(Path(b + "_keep.json").read_text(encoding="utf-8"))
    main = json.loads(Path(b + ".json").read_text(encoding="utf-8")) if Path(b + ".json").exists() else None
    return z, keep, main


def trial(z, i):
    A, B, core, base, y = (z[f"c{i}_{q}"].astype(np.int64) for q in ("A", "B", "core", "base", "y"))
    n = len(y)
    inc = np.zeros(n, bool)
    inc[core] = True
    cue = np.zeros(n, bool)
    cue[A] = True
    act = y > 0
    inside, false = int((inc & (act | cue)).sum()), int((~inc & act).sum())
    return float((y[B] > base[B]).mean()), inside / max(1, inside + false)


def group(meta, vals):
    mems = sorted({m["memory"] for m in meta})
    rec = np.mean([np.mean([v[0] for m, v in zip(meta, vals) if m["memory"] == mm]) for mm in mems])
    st = np.mean([np.mean([v[1] for m, v in zip(meta, vals) if m["memory"] == mm]) for mm in mems])
    return float(rec), float(st)


def main():
    pack = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    root = pack / "data" / "headline_67e"
    rows, ok = [], True
    for w, s in SEEDS:
        zg, kg, jg = load(root / "gated" / f"w{w}_s{s}")
        zl, kl, _ = load(root / "L1" / f"w{w}_s{s}")
        R, S = group(kg["meta"], [trial(zg, i) for i in range(len(kg["meta"]))])
        Rl, _ = group(kl["meta"], [trial(zl, i) for i in range(len(kl["meta"]))])
        il = json.loads(next((root / "il" / f"w{w}_s{s}").glob("*.json")).read_text(encoding="utf-8"))
        g2 = {}
        for name, cq in jg["cue30"]["rgate"]["core_Q_final"].items():
            ref = [x for x in il["pc1"]["rows"] if x["group"] == name and x["f"] == 0.0][0]
            g2[name] = float(np.median(list(cq.values())) / np.median(list(ref["core_Q"].values())))
        bite = next(v for k, v in g2.items() if k.startswith("bite"))
        danger = next(v for k, v in g2.items() if k.startswith("danger"))
        mine = (R, S, Rl, bite, danger)
        same = [abs(a - b) <= TOL for a, b in zip(mine, PUBLISHED[(w, s)])]
        ok &= all(same)
        rows.append((w, s, mine, same))
    print("world seed | recall gated | strict | recall L1 | gain | G2 bite | G2 danger | vs published")
    for w, s, (R, S, Rl, b, d), same in rows:
        print(f"{w} {s} | {R:.3f} | {S:.3f} | {Rl:.3f} | {R - Rl:+.3f} | {b:.3f} | {d:.3f} | "
              f"{'MATCH' if all(same) else 'DIFFERENT ' + str(same)}")
    print("ALL MATCH" if ok else "SOME VALUES DIFFER FROM THE PUBLISHED TABLE")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
