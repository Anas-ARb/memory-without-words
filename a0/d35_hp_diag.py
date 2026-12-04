"""Report-only diagnostic of D35 check (h') (owner 2026-11-01: "re-run with independent noise seeds per run and with the
P-A hand-back included as D31 declares; report whether the low reads are noise, the missing hand-back, or a real bias").
No rule or gate changes; nothing here is gated. Outputs: results/pkg/diag/hp_diag.json, marked "diagnostic, not a
result". Uses the (h') cell and constants of a0/pkg.py unchanged (input rate from results/pkg/checks/hp.json).

    python -m a0.d35_hp_diag
"""
from __future__ import annotations

import json
import math
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import pkg as K  # noqa: E402
from cpm.circuit import DT  # noqa: E402

OUT = ROOT / "results" / "pkg" / "diag"
N_SETS = 6
READ_S = 1000.0
STARTS = {"H+": (math.exp(0.1), 3.0), "H-": (math.exp(-0.1), 3.0), "w4+": (1.0, 3.0 * math.exp(0.1)),
          "w4-": (1.0, 3.0 * math.exp(-0.1))}


def consts():
    tab = json.loads(K.PARAM_FILES["800"].read_text(encoding="utf-8"))
    hp = json.loads((K.CHECKS / "hp.json").read_text(encoding="utf-8"))
    return {"re": hp["input_rate_hz"], "kappa_s": hp["kappa_s"], "lam": hp["lambda"], "r_ref": tab["pkg_r_i_ref"]}


def one(args):
    """One (h') run: the check's loop unchanged, with its own noise seeds; handback adds D31 item 4 (P-A) at every day
    advance from the end of day 2: w4 <- w* + (w4 - w*) exp(-1 day / tau_H), tau_H 2 days, w* = 3.0 mV (the cell's
    weight before the start offset), clipped to [0, 15]."""
    cond, start, k = args
    c = consts()
    h0, w40 = STARTS[start]
    base = 300_000 + (100_000 if cond == "handback" else 0) + 10_000 * k + 1_000 * list(STARTS).index(start)
    Tw, target, rf = 72.4, 0.5, 1.0 / 72.4
    S_, nE = K.ca3_cell(c["re"], h0, rate_i=c["r_ref"], w4=w40, inh4=True)
    K.kcall(S_, int(round(2000.0 / DT)), base, noise_mv=0.5)
    H, rbar, cnt = h0, 0.0, 0
    t = Tw / 18
    days = []
    for day in range(1, 7):
        for _ in range(18):
            S_["w"][:nE] = 1.2 * H
            if day >= 2:
                S_["o1d"][-1] = float(K.o1_factor(np.array([rbar]), np.array([target]), c["lam"], rf)[0])
            c0 = int(S_["counts"][-1])
            cnt += 1
            K.kcall(S_, int(round(t * 1000.0 / DT)), base + 1 + cnt, plastic_on=day >= 2, eta4=0.0616, noise_mv=0.5,
                    o1_on=True)
            r_ = (S_["counts"][-1] - c0) / t
            rbar = K.sensor_step(rbar, r_, t, 0.25 * Tw)
            if day >= 2:
                H = float(K.h_window(np.array([H]), c["kappa_s"], t, Tw, np.array([target]), np.array([rbar]), rf, 0.5,
                                     2.0)[0])
        if cond == "handback" and day >= 2:
            S_["w"][nE:] = np.clip(3.0 + (S_["w"][nE:] - 3.0) * math.exp(-1.0 / 2.0), 0.0, 15.0)
        days.append({"day": day, "H": H, "w4": float(np.mean(S_["w"][nE:])), "rbar": rbar})
    rd = K.ca3_rate(c["re"], H, READ_S, base + 900, rate_i=c["r_ref"], w4=S_["w"][nE:].copy())
    return {"cond": cond, "start": start, "set": k, "read_hz": rd, "H": H, "w4": float(np.mean(S_["w"][nE:])),
            "days": days}


def ref_read(k):
    c = consts()
    return K.ca3_rate(c["re"], 1.0, READ_S, 390_000 + 100 * k, rate_i=c["r_ref"], w4=3.0)


def main():
    from a0 import d13 as D13, runner as A
    if D13.busy():
        raise SystemExit(f"{D13.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    t0 = time.perf_counter()
    jobs = [(cd, st, k) for cd in ("declared", "handback") for st in STARTS for k in range(N_SETS)]
    with Pool(int(__import__("os").environ.get("DIAG_JOBS", "4"))) as pool:
        runs = pool.map(one, jobs)
        refs = pool.map(ref_read, range(N_SETS))
    q = lambda a: {"mean": float(np.mean(a)), "se": float(np.std(a, ddof=1) / math.sqrt(len(a))), "n": len(a)}  # noqa: E731
    summ = {"reference_H1_w4_3": {**q(refs), "reads": refs}}
    for cd in ("declared", "handback"):
        rr = [r["read_hz"] for r in runs if r["cond"] == cd]
        summ[cd] = {"all": q(rr), **{st: q([r["read_hz"] for r in runs if r["cond"] == cd and r["start"] == st])
                                     for st in STARTS},
                    "lnH_spread_Hpair": float(np.mean([math.log(r["H"]) for r in runs if r["cond"] == cd and r["start"] == "H+"])
                                              - np.mean([math.log(r["H"]) for r in runs if r["cond"] == cd and r["start"] == "H-"])),
                    "w4_by_start": {st: float(np.mean([r["w4"] for r in runs if r["cond"] == cd and r["start"] == st]))
                                    for st in STARTS}}
    out = {"label": "D35 (h') diagnostic, report-only, not a result", "version": K.version(), "consts": consts(),
           "n_sets": N_SETS, "read_s": READ_S, "summary": summ, "runs": runs, "wall_s": time.perf_counter() - t0}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "hp_diag.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main()
