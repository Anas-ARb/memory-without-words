"""Item 10 (c), log-only: within each encoding window with 2+ memories, how far apart in time are the plateaus of the different memories?
Reads the d36a schedule log (onset step per ensemble cell, DT 0.25 ms; hit = scheduled plateau) of the D50 reference arm, seeds 115 to 122.
Per window and memory pair: median onset of each memory's plateau cells, |difference of medians|, the share of cross-memory cell pairs within 1 s and
within 5 s of each other, and the same for within-memory pairs (reference). Also the window length.
    python -m a0.plat_timing [folder] [tag-without-seed]
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DT = 0.25
FOLD = sys.argv[1] if len(sys.argv) > 1 else "d5012_cloud/full/d50"
TAG = sys.argv[2] if len(sys.argv) > 2 else "r6a_q10_q5_q6_a36_cfg66d50_w1001_d5_pc1_rp_il_tcs3_c30_cap12_mm"


def main():
    rows, cross1, cross5, own1, own5, win = [], [], [], [], [], []
    for s in range(115, 123):
        f = ROOT / "results" / FOLD / f"{TAG}_s{s}_run.json"
        log = json.loads(f.read_text(encoding="utf-8"))["d36a"]["log"]
        for rec in log:
            if len(rec["groups"]) < 2:
                continue
            on = {}
            for g in rec["groups"]:
                h = np.asarray(g["hit"], bool)
                if h.sum():
                    on[int(g["g"])] = np.asarray(g["onset"], float)[h] * DT / 1000.0
            if len(on) < 2:
                continue
            win.append(rec["ms"] / 1000.0)
            for a, b in itertools.combinations(sorted(on), 2):
                d = np.abs(on[a][:, None] - on[b][None, :])
                rows.append({"seed": s, "wi": rec["wi"], "place": rec["place"], "g": [a, b], "n": [len(on[a]), len(on[b])],
                             "median_onset_s": [round(float(np.median(on[a])), 2), round(float(np.median(on[b])), 2)],
                             "abs_median_diff_s": round(float(abs(np.median(on[a]) - np.median(on[b]))), 2), "window_s": round(rec["ms"] / 1000.0, 2)})
                cross1.append(float((d <= 1.0).mean()))
                cross5.append(float((d <= 5.0).mean()))
            for g, x in on.items():
                if len(x) > 1:
                    dd = np.abs(x[:, None] - x[None, :])[np.triu_indices(len(x), 1)]
                    own1.append(float((dd <= 1.0).mean()))
                    own5.append(float((dd <= 5.0).mean()))
    md = np.array([r["abs_median_diff_s"] for r in rows])
    out = {"folder": FOLD, "pairs": len(rows), "windows_s_median": round(float(np.median(win)), 2),
           "abs_median_diff_s": {"median": round(float(np.median(md)), 2), "p10": round(float(np.percentile(md, 10)), 2), "p90": round(float(np.percentile(md, 90)), 2), "max": round(float(md.max()), 2)},
           "cross_pairs_within_1s": round(float(np.mean(cross1)), 3), "cross_pairs_within_5s": round(float(np.mean(cross5)), 3),
           "own_pairs_within_1s": round(float(np.mean(own1)), 3), "own_pairs_within_5s": round(float(np.mean(own5)), 3), "rows": rows}
    (ROOT / "results" / "evdg").mkdir(parents=True, exist_ok=True)
    (ROOT / "results" / "evdg" / "plat_timing_d50.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "rows"}, indent=1))


if __name__ == "__main__":
    main()
