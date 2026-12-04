"""CX evaluation (DEVIATIONS CX): no forgetting decay for plateau-made set-3 changes and iLTD-made set-4 changes, on
RP + IL, bases (i) set-3 normalisation on and (ii) off. Scoring as IL (a0/il_eval.py: CP2 rule, PC1 rule, RR, P7), plus
the day-5 own-core W and the marks (a0/cx.py summary) and set-4 w / w_start onto core vs non-core cells.
Predictions (owner sheet, Claude): (ii) upper >= 4 of 8, P 0.35; (i) upper >= 4 of 8, P 0.25; partial 50% >= 4 of 8 in
either base, P 0.15; (i) false recall < 10% with RR >= 7 of 8, P 0.4; no runaway in both, P 0.5.
Pre-build (DERIVED): core set-4 median 0.68 to 0.72, p5 0.50; own-core W about 1.0 (ii), 0.65 to 0.77 (i).

    python -m a0.cx_eval
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import nr_eval as NE, rp_eval as RE  # noqa: E402

D = ROOT / "results" / "cx_cloud" / "full" / "cx"   # the split to neura-2 failed (Hetzner core limit); all 16 jobs on neura-1
SEEDS = (115, 116, 117, 118)
BASES = {"i": {"g66": "cfg66_w1001_d5_pc1_rp_il_cx", "g1": "cfg1_w1001_d5_pc1_rp_il_cx"},
         "ii": {"g66": "cfg66_w1001_d5_s3n0_pc1_rp_il_cx", "g1": "cfg1_w1001_d5_s3n0_pc1_rp_il_cx"}}


def main():
    out = {}
    for b, tags in BASES.items():
        RE.D, RE.TAGS = D, tags
        NE.D, NE.TAGS = D, tags
        print(f"===== base {b}")
        RE.main()
        rp = json.loads((D / "evaluate.json").read_text(encoding="utf-8"))
        pc = NE.pc1_score()
        js = {arm: [json.loads((D / f"r6a_q10_q5_q6_a36_{t}_s{s}.json").read_text(encoding="utf-8")) for s in SEEDS] for arm, t in tags.items()}
        il = {arm: [x.get("iltd") for x in v] for arm, v in js.items()}
        cx = {arm: [x.get("cx") for x in v] for arm, v in js.items()}
        out[b] = {"completion": {k: {m: v[m] for m in ("passed", "n")} | {"rises": [round(r["rise"], 2) for r in v["rows"]]} for k, v in rp["completion"].items()},
                  "partial": {k: {m: v[m] for m in ("passed", "n")} | {"retention": [round(r["retention"], 2) for r in v["rows"]],
                                                                    "noncore": [None if r["noncore_retention"] is None else round(r["noncore_retention"], 2) for r in v["rows"]]}
                              for k, v in pc.items()},
                  "rr": {arm: {m: v[m] for m in ("recall_passed", "n", "false_recall_share")} for arm, v in rp["rr"].items()},
                  "runaway_any": not rp["predictions"]["no_runaway_P0.7"],
                  "set4_core_p5_p50": {arm: [x["set4_ratio_core_p5_p50_p95"][:2] if x and x.get("set4_ratio_core_p5_p50_p95") else None for x in v] for arm, v in il.items()},
                  "set4_noncore_p50": {arm: [x["set4_ratio_noncore_p5_p50_p95"][1] if x else None for x in v] for arm, v in il.items()},
                  "own_core_W_mean": {arm: [{k: round(y["W_mean"], 3) for k, y in (x or {}).get("own_core", {}).items()} for x in v] for arm, v in cx.items()},
                  "own_core_share_marked": {arm: [{k: round(y["share_marked"], 3) for k, y in (x or {}).get("own_core", {}).items()} for x in v] for arm, v in cx.items()},
                  "cx_marks": {arm: [{k: (x or {}).get(k) for k in ("marked3_now", "marked4_now", "unmarked3_events", "decays")} for x in v] for arm, v in cx.items()}}
        print("PC1", {k: (v["passed"], v["retention"], v["noncore"]) for k, v in out[b]["partial"].items()})
        print("set-4 core p5/p50", out[b]["set4_core_p5_p50"], "own-core W", out[b]["own_core_W_mean"])
    pred = {"ii_upper_ge4_P0.35": out["ii"]["completion"]["upper|g66"]["passed"] >= 4,
            "i_upper_ge4_P0.25": out["i"]["completion"]["upper|g66"]["passed"] >= 4,
            "partial50_ge4_either_P0.15": max(out[b]["partial"]["0.5|g66"]["passed"] for b in out) >= 4,
            "i_false_lt10_and_rr_ge7_P0.4": out["i"]["rr"]["g66"]["recall_passed"] >= 7 and out["i"]["rr"]["g66"]["false_recall_share"] < 0.10,
            "no_runaway_both_P0.5": not out["i"]["runaway_any"] and not out["ii"]["runaway_any"]}
    res = {"bases": out, "predictions": pred}
    (D / "evaluate_cx.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps(res, indent=1, default=str)[:6000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
