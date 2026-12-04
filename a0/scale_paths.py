"""Scale proposal arithmetic (owner 2026-11-03; report only, no model run).

Works rule (owner): >= 15 own-core recurrent inputs per core cell (Luboeinski-derived, F1069) at the D36a plateau rate.
Core cells per (memory, place) after n own-event exposures at S10c: k(n) = 17.3 (1 - 0.858^n) (eligible pool q x 120;
A36 measured 2.5 after one; audits/2026-11-03_q6b_declaration_draft.md (c)); the event ensemble is 1.5% of CA3, so k
scales with N. Own-core inputs = p x k(n) (random wiring). N_min(n, p) = 15 / (p x k(n) / 8000).
Connectivity, published CA3 range: 0.92% (Guzman 2016 slice, F0119, a lower bound), 2.5% (Kopsick 2024 model, F0262),
4% (review, F0936), 5.7% (12,000 collaterals F0271 over 210,000 cells F0006, DERIVED). The model's 10% is above it.
Cost per 4-day R6a job, from measured times: s/day = a + b x set-3 synapses (millions), fitted on two points:
800 cells (PC, B1R checks 468 s for three 2-day runs: 78 s/day, 63,827 set-3) and S10c (neura-1 A36, 1,635 s per 4 days:
409 s/day, 6.4 M set-3). PC and neura-1 run one job at the same speed (D39 T1-S job: PC 497 s, neura-1 514 s).
Memory: 3.3 GB per S10c job (measured), plus 85 B per extra synapse (71 B measured in the circuit arrays at 800 cells,
plus index arrays, rounded up), plus about 400 other synapses per extra CA3 cell (MODEL estimate), plus Q6b's window
record (23,200 steps x N bytes).

    python -I a0/scale_paths.py
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POOL, SURV, THETA = 17.3, 0.858, 15.0
P_PUB = {"0.92% (Guzman slice, lower bound)": 0.0092, "2.5% (Kopsick model)": 0.025, "4% (review)": 0.04,
         "5.7% (12,000 / 210,000, derived)": 0.057, "10% (current model, outside range)": 0.10}
A_DAY, B_DAY = None, None
EUR_H, JOBS_PER_SERVER = 0.2452, 4
PC_RAM_FREE_GB, PC_RAM_TOTAL_GB, SERVER_RAM_GB = 8.0, 31.8, 32.0


def fit():
    x1, y1, x2, y2 = 0.063827, 78.0, 6.4, 1635.4 / 4
    b = (y2 - y1) / (x2 - x1)
    return y1 - b * x1, b


def k_core(n):
    return POOL * (1.0 - SURV ** n)


def row(n, p, a, b, theta=THETA):
    N = math.ceil(theta * 8000.0 / (p * k_core(n)))
    s3 = N * N * p
    s3_m = s3 / 1e6
    mem = 3.3 + 85e-9 * (s3 - 6.4e6) + 400 * 85e-9 * (N - 8000) + 23200 * N / 1e9
    wall_h = 4 * (a + b * s3_m) / 3600.0
    return {"N_min": N, "core_cells": round(k_core(n) * N / 8000), "in_degree": round(N * p), "set3_synapses_M": round(s3_m, 1),
            "mem_GB": round(mem, 1), "wall_h_per_4day_job": round(wall_h, 1),
            "server_EUR_per_job": round(wall_h * EUR_H / (JOBS_PER_SERVER if mem <= SERVER_RAM_GB / JOBS_PER_SERVER else max(1, int(SERVER_RAM_GB // mem)) or 1), 2)
            if mem <= SERVER_RAM_GB else None,
            "fits_server_32GB": mem <= SERVER_RAM_GB, "brains_on_PC_now": int(PC_RAM_FREE_GB // mem),
            "brains_on_PC_empty": int((PC_RAM_TOTAL_GB - 4.0) // mem)}


def main():
    a, b = fit()
    out = {"fit_s_per_day": {"a": a, "b_per_M_set3": b}, "k_core": {n: round(k_core(n), 2) for n in (1, 3, 5, 10, 50)},
           "rows": {}, "sensitivity": {}}
    for n in (1, 3, 5):
        for lab, p in P_PUB.items():
            out["rows"][f"n{n} p {lab}"] = row(n, p, a, b)
    for th, lab in ((7.3, "Guzman 7.3 coactive inputs (slice)"), (3.3, "Guzman 3.3 (in vivo estimate)")):
        for n in (1, 3, 5):
            out["sensitivity"][f"theta {th} n{n} p 5.7%"] = row(n, 0.057, a, b, th)
    s10c = 0.10 * k_core(5) * 1.0
    out["at_S10c"] = {f"own_core_inputs_n{n}": round(0.10 * k_core(n), 2) for n in (1, 3, 5, 10, 1000)}
    out["at_S10c"]["own_core_n5"] = round(s10c, 2)
    for fr, lab in ((0.0311, "Cupolillo 2025 FLEN 3.11% of CA3"), (0.0354, "Cupolillo 2025 RAM 3.54% of CA3"), (0.05, "capture-corrected about 5% (DERIVED)")):
        out["core_fraction_alternative"] = out.get("core_fraction_alternative", {})
        out["core_fraction_alternative"][lab] = {f"N_min_p{p}": math.ceil(THETA / (p * fr)) for p in (0.04, 0.057, 0.10)}
    (ROOT / "results" / "scale_paths.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
