"""Item 66b (audits/2026-11-19_item66b_declared.md; written before any number): GATE-48 with Item 66's features and thresholds unchanged.
    python -m a0.gate66b <out json> [g1.25 dir g1.15 dir]   (the smaller-G row is added later, when Item 64b has reported)
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

ARGS = list(sys.argv)
OUT = ARGS[1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["monitor66", "/dev/null"]
from a0 import monitor66 as M  # noqa: E402  (imports score47c with its own argv)
from cpm import world as W  # noqa: E402

RES = ROOT / "results"


def gate48(data, folds, rs_override=None):
    allrec = [x["rec"] for k in data for x in data[k]]
    med = float(np.median(allrec))
    out = {}
    for k, rows in data.items():
        f, sg, th = folds[k]["feature"], folds[k]["sign"], folds[k]["theta"]
        comb = []
        for x in rows:
            fire = sg * x[f] < th
            rr, ss = (x["rec_rs"], x["strict_rs"]) if rs_override is None else rs_override(k, x)
            comb.append(dict(x, c_rec=(rr if fire else x["rec"]), c_st=(ss if fire else x["strict"]), fired=fire))
        r_, s_ = M.group(comb, "c_rec", "c_st")
        l_r, l_s = M.group(comb, "rec", "strict")
        g4 = [x for x in comb if x["f"] == 0.5 and x["drive"] == 0.75]
        r4, s4 = M.group(g4, "c_rec", "c_st")
        hi = [x for x in comb if x["rec"] > med]
        out[k] = {"L1_recall_48": round(l_r, 3), "L1_strict_48": round(l_s, 3), "recall_48": round(r_, 3), "strict_48": round(s_, 3),
                  "passes": r_ >= l_r + 0.05 and s_ >= 0.88, "fired": sum(x["fired"] for x in comb), "of": len(comb),
                  "false_alarm_rate": round(sum(x["fired"] for x in hi) / max(1, len(hi)), 3), "above_median_trials": len(hi),
                  "recall_4": round(r4, 3), "strict_4": round(s4, 3)}
    n = sum(v["passes"] for v in out.values())
    return out, n, med


def main():
    m66 = json.loads((ROOT / "audits" / "scores" / "2026-11-19" / "monitor66.json").read_text(encoding="utf-8"))
    folds = m66["GATE"]["per_seed"]
    worlds, data = {}, {}
    for w, s in M.SEEDS:
        if w not in worlds:
            wd = pickle.loads((RES / "worlds" / f"w{w}.pkl").read_bytes())   # the project's own PC-built world (sha256 in its manifest)
            worlds[w] = [m for m in wd["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
        data[f"w{w}_s{s}"], _ = M.seed_rows(w, s, worlds[w])
    per, n, med = gate48(data, folds)
    res = {"median_low_state_recall": round(med, 3), "G1.5": {"per_seed": per, "seeds_passing": n, "pass": n >= 4}}
    res["predictions"] = {"P1_GATE48": n >= 4, "P2_no_seed_false_alarm_above_0.15": all(v["false_alarm_rate"] <= 0.15 for v in per.values())}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
