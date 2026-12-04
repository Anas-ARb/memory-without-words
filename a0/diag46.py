"""Item 46: per-cell diagnosis of the CA3 recall ceiling. Declared in audits/2026-11-12_item46_declared.md (before scoring).
Recalled vs missed B cells in the same test (f 0.5, drive 0.75; recalled = y > base, the recruited definition).
    python -m a0.diag46 <out json>
"""
from __future__ import annotations

import glob
import json
import math
import sys
from pathlib import Path

import numpy as np

REF = "results/ca3sel_45c_cloud/results/ca3sel_45c"
REF_JOBS = [f"{REF}/ref_L1_{s}" for s in (119, 125, 126, 127, 128)] + [f"{REF}/ref_L1w_{s}" for s in (116, 117, 119, 120)]
ORA_JOBS = ["results/i23_cloud/results/i23/a_115", "results/i22/b_116", "results/i22s_cloud/results/i22s/b_117", "results/i23_cloud/results/i23/a_118"]
SMOKE_I = "results/ca3lat_45d_cloud/results/ca3lat_45d/smoke/A_L1_119/ca3lat_w.npz"   # CA3i->CA3 pre list, circuit seed 119
N3 = 8000
MEAS = ("W_A", "W_core", "n_A", "D_act", "base", "wake_d5", "I_sum", "I_act", "K_act", "K_Afired", "ratio_D_W")


def ms(x):
    x = [v for v in x if v is not None and np.isfinite(v)]
    if not x:
        return None
    se = float(np.std(x, ddof=1) / math.sqrt(len(x))) if len(x) > 1 else float("nan")
    return [round(float(np.mean(x)), 5), round(se, 5), len(x)]


def job(d):
    kn = glob.glob(f"{d}/*_keep.npz")
    kn = [f for f in kn if "_mm_" in f or "dgghardp5g6" in f] or kn
    z = np.load(kn[0])
    k = json.load(open(kn[0][:-4] + ".json"))
    pc = glob.glob(f"{d}/*_percell.npz")
    wake = np.load(pc[0])["ca3_wake"][-1] if pc else None
    rj = json.load(open(glob.glob(f"{d}/*_run.json")[0]))
    pre, post, w = z["s3_pre"].astype(np.int64), z["s3_post"].astype(np.int64), z["w_s3"].astype(np.float64)
    i_sum = np.bincount(z["w_s4_post"].astype(np.int64), weights=z["w_s4"].astype(np.float64), minlength=N3)
    i_act = None
    if rj["circuit_seed"] == 119 and pc and Path(SMOKE_I).exists():
        s = np.load(SMOKE_I)
        ip, iq = s["pre"] - int(s["ca3i_start"]), s["post"] - int(s["ca3_start"])
        if np.array_equal(np.sort(iq), np.sort(z["w_s4_post"].astype(np.int64))):   # same topology (checked, else skipped)
            rate_i = np.load(pc[0])["ca3i_probe"][-1].astype(np.float64)
            i_act = np.bincount(iq, weights=rate_i[ip], minlength=N3)
    tests, cells = [], []
    for i, x in enumerate(k["meta"]):
        if x["f"] != 0.5 or x["drive"] != 0.75:
            continue
        y, base = z[f"c{i}_y"].astype(np.int64), z[f"c{i}_base"].astype(np.int64)
        A, B, core = (z[f"c{i}_{q}"].astype(np.int64) for q in ("A", "B", "core"))
        if len(B) < 6:
            continue
        isA = np.zeros(N3, bool); isA[A] = True
        isCore = np.zeros(N3, bool); isCore[core] = True
        firedA = isA & (y > base)
        recB = np.zeros(N3, bool); recB[B] = y[B] > base[B]
        act = firedA | recB
        def into(mask_pre, wt=True):
            m = mask_pre[pre]
            return np.bincount(post[m], weights=w[m] if wt else None, minlength=N3)
        W_A, n_A, D = into(isA), into(isA, False), into(firedA)
        W_core = into(isCore)
        selfw = np.zeros(N3); sm = (pre == post) & isCore[pre]
        np.add.at(selfw, post[sm], w[sm])
        W_core = W_core - selfw
        K_act = into(act, False) - np.bincount(post[(pre == post) & act[pre]], minlength=N3)
        K_Af = into(firedA, False)
        r = recB[B]
        row = {"W_A": W_A[B], "W_core": W_core[B], "n_A": n_A[B], "D_act": D[B], "base": base[B].astype(float),
               "wake_d5": wake[B].astype(float) if wake is not None else np.full(len(B), np.nan),
               "I_sum": i_sum[B], "I_act": i_act[B] if i_act is not None else np.full(len(B), np.nan),
               "K_act": K_act[B].astype(float), "K_Afired": K_Af[B].astype(float),
               "ratio_D_W": np.where(W_A[B] > 0, D[B] / np.maximum(W_A[B], 1e-12), np.nan)}
        t = {"recalled": float(r.mean()), "A_fired": float(firedA[A].mean())}
        for m in MEAS:
            v = row[m]
            a, b = v[r], v[~r]
            a, b = a[np.isfinite(a)], b[np.isfinite(b)]
            if len(a) >= 3 and len(b) >= 3:
                sd = math.sqrt(((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1)) / (len(a) + len(b) - 2))
                t[m] = (float(a.mean() - b.mean()), float((a.mean() - b.mean()) / sd) if sd > 0 else np.nan)
            else:
                t[m] = None
            t["mean_" + m] = float(np.nanmean(v)) if np.isfinite(v).any() else None
        tests.append(t)
        cells.append(np.column_stack([r.astype(float), row["K_act"], row["W_A"], row["K_Afired"]]))
    C = np.vstack(cells)
    per = {"n_tests": len(tests), "recalled": float(np.mean([t["recalled"] for t in tests])),
           "A_fired": float(np.mean([t["A_fired"] for t in tests]))}
    for m in MEAS:
        v = [t[m] for t in tests if t[m] is not None]
        per[m] = {"diff": float(np.mean([a for a, _ in v])) if v else None,
                  "d": float(np.nanmean([b for _, b in v])) if v else None,
                  "mean": float(np.nanmean([t["mean_" + m] for t in tests if t["mean_" + m] is not None])) if v else None}
    # chain curve: P(recalled | K_act bin), pooled cells of this seed
    edges = [0, 2, 4, 6, 8, 10, 12, 15, 20, 30, 1000]
    curve = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (C[:, 1] >= lo) & (C[:, 1] < hi)
        curve.append([lo, hi, int(m.sum()), float(C[m, 0].mean()) if m.sum() >= 10 else None])
    per["curve_K_act"] = curve
    per["k50"] = next((lo for lo, hi, n, p in curve if p is not None and p >= 0.5), None)
    # within W_A tertile: correlation of K_Afired (non-circular) and K_act with recalled
    q = np.quantile(C[:, 2], [1 / 3, 2 / 3])
    tb = np.digitize(C[:, 2], q)
    rk, rka = [], []
    for g in range(3):
        m = tb == g
        if m.sum() > 20 and C[m, 0].std() > 0:
            if C[m, 1].std() > 0:
                rk.append(np.corrcoef(C[m, 0], C[m, 1])[0, 1])
            if C[m, 3].std() > 0:
                rka.append(np.corrcoef(C[m, 0], C[m, 3])[0, 1])
    per["r_within_WA_tertile_K_act"] = float(np.mean(rk)) if rk else None
    per["r_within_WA_tertile_K_Afired"] = float(np.mean(rka)) if rka else None
    # and the reverse: W_A within K_Afired tertile
    q2 = np.quantile(C[:, 3], [1 / 3, 2 / 3]); tb2 = np.digitize(C[:, 3], q2); rw = []
    for g in range(3):
        m = tb2 == g
        if m.sum() > 20 and C[m, 0].std() > 0 and C[m, 2].std() > 0:
            rw.append(np.corrcoef(C[m, 0], C[m, 2])[0, 1])
    per["r_within_KAf_tertile_W_A"] = float(np.mean(rw)) if rw else None
    return per


def summarise(per):
    s = {"recalled": ms([p["recalled"] for p in per.values()]), "A_fired": ms([p["A_fired"] for p in per.values()])}
    for m in MEAS:
        s[m] = {q: ms([p[m][q] for p in per.values() if p[m][q] is not None]) for q in ("diff", "d", "mean")}
    for q in ("r_within_WA_tertile_K_act", "r_within_WA_tertile_K_Afired", "r_within_KAf_tertile_W_A"):
        s[q] = ms([p[q] for p in per.values() if p[q] is not None])
    s["k50"] = [p["k50"] for p in per.values()]
    return s


def main(out):
    res = {}
    for name, jobs in (("ref", REF_JOBS), ("oracle", ORA_JOBS)):
        per, err = {}, {}
        for d in jobs:
            try:
                per[Path(d).name] = job(d)
            except Exception as e:  # reported, never hidden
                err[Path(d).name] = repr(e)
        res[name] = {"per_seed": per, "errors": err, "summary": summarise(per) if per else None}
    Path(out).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    for name in res:
        print(name, json.dumps(res[name]["errors"]))
        print(json.dumps(res[name]["summary"], default=float))


if __name__ == "__main__":
    main(sys.argv[1])
