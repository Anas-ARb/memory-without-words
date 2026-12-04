"""Core-fraction proposal, pre-build check (owner 2026-11-03; report only, no model run).

Core fraction of CA3 per (memory, place) after n own-event exposures (D36a): c(n) = e x min(1, g q) x (1 - 0.858^n), with e the
event ensemble share of CA3 (1.5% now, D4 design choice), q 0.144 the eligible share (DERIVED from CA1 numbers), 0.858 the
per-window survival at the D36a hazard (A36 measured), g a declared salience gain on eligibility (MODEL-ASSUMPTION: the measured
effects are ratios of cells joining, Denny 2014 6.6x shock vs context in CA3 F1299, Cupolillo 2025 3.7x and 3.1x CFC vs home
cage F1300/F1301, about 2x CA1 reward/dopamine F1304/F1307/F1309; no per-lap in vivo number exists, F1317).
Own-core inputs per core cell = p x N x c(n), N 8,000, p 4% or 5.7% (Q6c). Works line: 15 (owner).
Costs: coverage = share of CA3 in at least one of the 9 + talk ensembles (G groups); overlap = share of CA3 in two or more;
false-recall proxy = e (the share of memory A's core that also sits in memory B's ensemble, so B's readers see e of A's drive
through the labelled line), against the owner's 10% false-recall limit.

    python -I a0/core_fraction_prebuild.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
Q, SURV, N = 0.144, 0.858, 8000
LI_PLATEAU = 14 / 185


def c(n, e, g):
    return e * min(1.0, g * Q) * (1.0 - SURV ** n)


def main():
    from cpm import world as W
    G = len(W.GROUPS)
    out = {"groups": list(W.GROUPS), "G": G, "rows": [], "need_core_fraction": {"p 5.7%": 15 / (0.057 * N), "p 4%": 15 / (0.04 * N)},
           "li_plateau_share": LI_PLATEAU}
    for e in (0.015, 0.05, 0.07, 0.10, 0.14, 0.18):
        cov = 1 - (1 - e) ** G
        ov = cov - G * e * (1 - e) ** (G - 1)
        for g, lab in ((1.0, "neutral (talk)"), (2.0, "reward-like (meal, sale)"), (3.7, "aversive, Cupolillo"), (6.6, "aversive, Denny (bite, danger)")):
            row = {"e": e, "g": g, "class": lab, "coverage": round(cov, 3), "overlap_2plus": round(ov, 3), "false_recall_proxy": e,
                   "core_cap_any_n": round(e * min(1, g * Q), 4), "ensemble_share_of_li_7.6pct": round(e / LI_PLATEAU, 2)}
            for n in (1, 3, 5):
                cn = c(n, e, g)
                row[f"c_n{n}"] = round(cn, 4)
                row[f"own_n{n}_p057"] = round(0.057 * N * cn, 1)
                row[f"own_n{n}_p040"] = round(0.04 * N * cn, 1)
            out["rows"].append(row)
    (ROOT / "results" / "core_fraction_prebuild.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("groups", G, out["need_core_fraction"])
    for r in out["rows"]:
        print(r["e"], r["g"], "cov", r["coverage"], "ov", r["overlap_2plus"], "cap", r["core_cap_any_n"],
              "c", r["c_n1"], r["c_n3"], r["c_n5"], "own@5.7", r["own_n1_p057"], r["own_n3_p057"], r["own_n5_p057"], "own@4", r["own_n5_p040"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
