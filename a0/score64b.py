"""Item 64b scorer (audits/2026-11-19_item64b_declared.md; written before any 64b result). 0 EUR, PC.
    python -m a0.score64b <out json> <i64b dir, e.g. results/i64b_cloud/results/i64b>
Runs a0.score64 on each G folder (g1.25, g1.15; 4 seeds, s120 missing unless added) and applies LINE S: recruited >= L1 + 0.05
AND strict >= 0.88 on >= 3 of 4 seeds (w1170 s117, s119; w1001 s128, s127). G = 1.5 points (Item 64) are read from
audits/scores/2026-11-19/score64.json for the curve and prediction 2.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

OUT, D = sys.argv[1], Path(sys.argv[2])
ROOT = Path(__file__).resolve().parents[1]
FOUR = ["w1170_s117", "w1170_s119", "w1001_s128", "w1001_s127"]


def main():
    res = {"G": {}}
    g15 = json.loads((ROOT / "audits" / "scores" / "2026-11-19" / "score64.json").read_text(encoding="utf-8"))["seeds"]
    res["G"]["1.5"] = {k: {x: g15[k][x] for x in ("gain", "strict", "G2b_recall_state_on_no_cue")} for k in FOUR}
    for g in ("1.25", "1.15"):
        tmp = Path(OUT).with_name(f"score64_g{g}.json")
        r = subprocess.run([sys.executable, "-m", "a0.score64", str(tmp), str(D / f"g{g}")], capture_output=True, text=True, cwd=ROOT)
        if r.returncode != 0:
            res["G"][g] = {"error": r.stderr[-400:]}
            continue
        s = json.loads(tmp.read_text(encoding="utf-8"))["seeds"]
        rows = {k: s[k] for k in FOUR if isinstance(s.get(k), dict)}
        ok = [k for k, v in rows.items() if v["gain"] >= 0.05 and v["strict"] >= 0.88]
        res["G"][g] = {k: {x: v[x] for x in ("recruited", "L1_recruited", "gain", "strict", "G2a", "G2a_equals_L1", "G2b_recall_state_on_no_cue",
                                             "arrays_different_other_than_cue_trials")} for k, v in rows.items()}
        res["G"][g]["LINE_S"] = {"seeds_meeting": ok, "n": len(ok), "of": len(rows), "pass": len(ok) >= 3 if len(rows) == 4 else None}
    passes = [g for g in ("1.25", "1.15") if isinstance(res["G"].get(g), dict) and res["G"][g].get("LINE_S", {}).get("pass")]
    mean = lambda g: sum(res["G"][g][k]["gain"] for k in FOUR if k in res["G"][g]) / max(1, sum(1 for k in FOUR if k in res["G"][g]))  # noqa: E731
    st125 = [res["G"]["1.25"][k]["strict"] for k in FOUR if k in res["G"].get("1.25", {})]
    res["predictions"] = {"P1_some_G_passes_S": bool(passes),
                          "P2_gain125_ge_half_gain15": ("1.25" in res["G"] and "error" not in res["G"]["1.25"]) and mean("1.25") >= 0.5 * mean("1.5"),
                          "P3_strict125_ge_0.88_on_3of4": sum(1 for x in st125 if x >= 0.88) >= 3}
    res["passing_G"] = passes
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
