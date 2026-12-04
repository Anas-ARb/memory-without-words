"""Step 2B scorer (audits/2026-12-04_step2b_declared.md; written before any data). Standard library only, runs on the server.
    python -m a0.score_step2b <out json> <wave dir>
Reads <wave dir>/rung_s<seed>_b<tag>.json (a0/rest69_rung1.py outputs) for seeds 117, 119 and b_a tags b0, b3525, b705, b141.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

SEEDS = (117, 119)
BS = (("b0", 0.0), ("b3525", 3.525), ("b705", 7.05), ("b141", 14.1))
VARS = ("A_kicks", "B_synaptic")


def cell(d, v):
    r = (d or {}).get("variants", {}).get(v)
    if not r:
        return None
    if not r.get("in_band"):
        return {"in_band": False}
    nb = int(r["bins_over_10pct"]) - int(r["bins_over_30pct"])
    return {"in_band": True, "R": int(r["blocks_runaway"]), "Nb": nb, "rep_b": r["replay_bins_bounded"],
            "rep_all": r["replay_bins"], "bins_over_10pct": r["bins_over_10pct"], "bins_over_30pct": r["bins_over_30pct"],
            "max_bin_q": r.get("bin_frac_q50_90_99_max")}


def main():
    out, wave = Path(sys.argv[1]), Path(sys.argv[2])
    table, errs = {}, {}
    for s in SEEDS:
        for tag, b in BS:
            p = wave / f"rung_s{s}_{tag}.json"
            try:
                d = json.loads(p.read_text(encoding="utf-8"))
            except Exception as e:                       # reported, never hidden
                errs[p.name] = repr(e)
                d = None
            for v in VARS:
                table[f"s{s}_{tag}_{v}"] = cell(d, v)
    g = lambda s, tag, v: table.get(f"s{s}_{tag}_{v}")  # noqa: E731
    ok = lambda x: x is not None and x.get("in_band")   # noqa: E731
    lines = {}
    lines["B0"] = any(all(ok(g(s, "b0", v)) and g(s, "b0", v)["R"] >= 4 for s in SEEDS) for v in VARS)
    cand = []
    for tag, b in BS[1:]:
        for v in VARS:
            if all(ok(g(s, tag, v)) and g(s, tag, v)["R"] <= 1 for s in SEEDS):
                b2 = all(g(s, tag, v)["Nb"] >= 5 for s in SEEDS)
                b3 = all(g(s, tag, v)["rep_b"].get("bite", 0) >= 4 and g(s, tag, v)["rep_b"].get("danger", 0) >= 4 for s in SEEDS)
                cand.append({"b_a": b, "variant": v, "B1": True, "B2": b2, "B3": b3})
    lines["B1_candidates"] = cand
    lines["B1"] = bool(cand)
    lines["B2"] = any(c["B2"] for c in cand)
    sup = [c for c in cand if c["B2"] and c["B3"]]
    lines["supported"] = bool(sup)
    lines["supported_smallest_b_a"] = min((c["b_a"] for c in sup), default=None)
    pa = []
    for s in SEEDS:
        lo, hi = g(s, "b0", "A_kicks"), g(s, "b141", "A_kicks")
        pa.append(ok(lo) and ok(hi) and hi["R"] <= lo["R"])
    lines["P5_A_runaway_not_up_both"] = all(pa)
    lines["predictions"] = {"P1_B0": lines["B0"], "P2_B1": lines["B1"], "P3_B1_B2": lines["B1"] and lines["B2"],
                            "P4_supported": lines["supported"], "P5": lines["P5_A_runaway_not_up_both"]}
    res = {"table": table, "lines": lines, "errors": errs}
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(lines, indent=1))
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
