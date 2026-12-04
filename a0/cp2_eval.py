"""CP2 evaluation (DEVIATIONS CP2), with the owner's pass rule fixed before the run.

Per arm (a: g66; b: g66, set-3 normalisation off; c: g1), seed 115 to 118, test memory (bite at 4, danger at 1), day 5:
rise = B_driven - B_silent (spikes per B cell per 300 ms read). Pass: rise >= 1.0 AND B_driven >= 2 x B_silent AND, for
arms a and b, rise above the same memory's rise in arm c (paired by seed). Arm c: the first two conditions.
Also: A's achieved drive against target; CA3i in the read; own-core W and core cells' total set-3 weight (a vs b);
P7 and the peak 1-s rule (days 2 to 5); measured times.
Predictions (owner sheet, Claude): a passes >= 4 of 8, P 0.2; b, P 0.45; c, P 0.05; b no runaway, P 0.5.

    python -m a0.cp2_eval
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import cp_eval as CE  # noqa: E402

D = ROOT / "results" / "cp2_cloud" / "full" / "cp2"
SEEDS = (115, 116, 117, 118)
TAGS = {"a": "cfg66_w1001_d5_cp2", "b": "cfg66_w1001_d5_cp2_s3n0", "c": "cfg1_w1001_d5_cp2"}


def main():
    rows, p7, extra = {}, {}, {}
    for arm, t in TAGS.items():
        for s in SEEDS:
            x = json.loads((D / f"r6a_q10_q5_q6_a36_{t}_s{s}.json").read_text(encoding="utf-8"))
            p7[(arm, s)] = CE.p7(x)
            extra[(arm, s)] = {"s3_norm_off_calls": x.get("s3_norm_off_calls")}
            for q in (x.get("cp2") or {}).get("rows", []):
                rows[(arm, s, q["group"])] = dict(q, rise=q["B_driven"] - q["B_silent"])
    out = {}
    for arm in TAGS:
        res = []
        for s in SEEDS:
            for grp in ("bite", "danger"):
                q = rows.get((arm, s, grp))
                if q is None:
                    continue
                c_ = rows.get(("c", s, grp))
                c1 = q["rise"] >= 1.0
                c2 = q["B_driven"] >= 2.0 * q["B_silent"]
                c3 = (q["rise"] > c_["rise"]) if (arm != "c" and c_ is not None) else None
                ok = bool(c1 and c2 and (c3 if arm != "c" else True))
                res.append({"seed": s, "group": grp, "n_core": q["n_core"], "B_driven": q["B_driven"], "B_silent": q["B_silent"], "rise": q["rise"],
                            "rise_c": c_["rise"] if c_ else None, "cond_rise_ge_1": c1, "cond_2x": c2, "cond_above_c": c3, "pass": ok,
                            "A_target_hz": q["target_hz"], "A_driven_hz": q["A_driven_hz"], "A_free_hz_at_P": q["A_free_hz_at_P_this_run"],
                            "ca3i_hz_driven": q["ca3i_hz_driven"], "ca3i_hz_silent": q["ca3i_hz_silent"],
                            "own_W_p5_p50_p95_max": q["own_W_p5_p50_p95_max"], "total_set3_over_start_p5_p50_p95": q["total_set3_over_start_p5_p50_p95"]})
        out[arm] = {"rows": res, "n": len(res), "passed": sum(r["pass"] for r in res),
                    "runaway_any": any(p7[(arm, s)]["runaway"] for s in SEEDS),
                    "p7": {str(s): {k: p7[(arm, s)][k] for k in ("runaway", "over_15pct", "drift", "ca3", "max1s")} for s in SEEDS},
                    "s3_norm_off_calls": [extra[(arm, s)]["s3_norm_off_calls"] for s in SEEDS]}
    pred = {"a_ge4_P0.2": out["a"]["passed"] >= 4, "b_ge4_P0.45": out["b"]["passed"] >= 4, "c_ge4_P0.05": out["c"]["passed"] >= 4,
            "b_no_runaway_P0.5": not out["b"]["runaway_any"]}
    res = {"arms": out, "predictions": pred}
    (D / "evaluate.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    for arm in TAGS:
        o = out[arm]
        print(arm, "passed", o["passed"], "of", o["n"], "runaway", o["runaway_any"])
        for r in o["rows"]:
            print("   ", r["seed"], r["group"], "core", r["n_core"], "B drv/sil %.2f/%.2f rise %.2f (c %s)" % (r["B_driven"], r["B_silent"], r["rise"],
                  None if r["rise_c"] is None else round(r["rise_c"], 2)), "A %.1f->%.1f Hz" % (r["A_target_hz"], r["A_driven_hz"]),
                  "CA3i %.1f/%.1f" % (r["ca3i_hz_driven"], r["ca3i_hz_silent"]), "ownW", r["own_W_p5_p50_p95_max"] and [round(v, 2) for v in r["own_W_p5_p50_p95_max"]],
                  "tot", r["total_set3_over_start_p5_p50_p95"] and [round(v, 2) for v in r["total_set3_over_start_p5_p50_p95"]], "PASS" if r["pass"] else "")
    print(json.dumps(pred))
    return 0


if __name__ == "__main__":
    sys.exit(main())
