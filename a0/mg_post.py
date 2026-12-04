"""MG post tables from the keep files: strict and association-adjusted scores at the 50% cue, and origin of strong inputs under the gate (no model run).
    python -m a0.mg_post
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

sys.argv = sys.argv[:1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from cpm import world as W  # noqa: E402
from a0 import fcheck2_eval as F2, fcheck_eval as F  # noqa: E402

D = ROOT / "results" / "mg_cloud" / "full" / "mg"
TAG = "r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_tcs3_nzig_c30_cap{}_mg_s{}"
KEYS = ("y", "base", "A", "B", "core")


def main():
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    res = {}
    for cap in (8, 16):
        rows, org = [], {"false": {}, "true_fired": {}}
        for seed in (115, 116, 117, 118):
            b = D / TAG.format(cap, seed)
            z = np.load(f"{b}_keep.npz")
            k = json.loads(Path(f"{b}_keep.json").read_text(encoding="utf-8"))
            ref = F2.cores(k)
            strong = z["w_s3"] > 1.5 * z["w_start"]
            sid = np.nonzero(strong)[0]
            zz = {"st_pre": z["s3_pre"][sid].astype(np.int64), "st_post": z["s3_post"][sid].astype(np.int64), "st_syn": z["s3_id"][sid], "log_syn": z["syn"][z["up"]], "log_ev": z["ev"][z["up"]]}
            for i, x in enumerate(k["meta"]):
                if x["f"] != 0.5:
                    continue
                c = {q: z[f"c{i}_{q}"].astype(np.int64) for q in KEYS}
                tk = F2.together(ref, x["g"], x["P"], vis)
                excl = set().union(*[ref[q] for q in tk]) if tk else set()
                rows.append({"seed": seed, "memory": x["memory"], "drive": x["drive"], **F2.scores(c, ref, excl)})
                if x["drive"] == 0.75:
                    gr = F.groups(c)
                    for name, mask in (("false", gr["false"]), ("true_fired", gr["true_fired"])):
                        o = F2.origin(zz, k["events"], ref, x["g"], x["P"], c, mask)
                        for a, v in o["cross"].items():
                            org[name][a] = org[name].get(a, 0) + v
        res[f"cap{cap}"] = {"rows": rows, "origin": org}
        print("cap", cap)
        for dr in (1.5, 1.0, 0.75, 0.5):
            R = [r for r in rows if r["drive"] == dr]
            print(" x", dr, {q: round(float(np.mean([r[q] for r in R])), 3) for q in ("recruited", "precision_strict", "precision_adjusted", "false_strict", "false_adjusted", "allowed_at_0.9")})
        print(" origin", org)
        for m in ("bite", "danger"):
            for dr in (1.0, 0.75):
                R = [r for r in rows if r["drive"] == dr and r["memory"] == m]
                print(" ", m, dr, {q: round(float(np.mean([r[q] for r in R])), 3) for q in ("recruited", "precision_strict", "precision_adjusted", "false_strict", "false_adjusted")})
    (D / "post_mg.json").write_text(json.dumps(res), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
