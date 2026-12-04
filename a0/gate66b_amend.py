"""Item 66b amendment (declared in audits/2026-11-19_item66b_declared.md, "Second row"): GATE-48 with the smaller-G recall-state runs of
Item 64b (G = 1.25, 1.15), 4 seeds, Item 66's feature and per-seed thresholds unchanged; line >= 3 of 4.
    python -m a0.gate66b_amend <out json>
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

ARGS = list(sys.argv)
OUT = ARGS[1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["gate66b", "/dev/null"]
from a0 import gate66b as G, monitor66 as M  # noqa: E402
from cpm import world as W  # noqa: E402

RES = ROOT / "results"
FOUR = [(1170, 117), (1170, 119), (1001, 128), (1001, 127)]


def main():
    folds = json.loads((ROOT / "audits" / "scores" / "2026-11-19" / "monitor66.json").read_text(encoding="utf-8"))["GATE"]["per_seed"]
    res = {}
    worlds = {}
    for g in ("1.25", "1.15"):
        M.rs_dir = lambda w, s, g=g: RES / "i64b_cloud" / "results" / "i64b" / f"g{g}" / f"rm_{w}_{s}"
        data, dropped = {}, {}
        for w, s in FOUR:
            if w not in worlds:
                wd = pickle.loads((RES / "worlds" / f"w{w}.pkl").read_bytes())   # the project's own PC-built world (sha256 in its manifest)
                worlds[w] = [m for m in wd["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
            data[f"w{w}_s{s}"], dropped[f"w{w}_s{s}"] = M.seed_rows(w, s, worlds[w])
        per, n, med = G.gate48(data, folds)
        res[f"G{g}"] = {"per_seed": per, "seeds_passing": n, "pass": n >= 3, "pairing_dropped": dropped, "median_low_state_recall": round(med, 3)}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
