"""Noise-only spread of every gate and measure (owner 2026-11-07). No run. From the NZ arms on CX base ii: exact and control differ only in
the noise seed (one control seed), so each pair gives one sample of pure noise. SD per run = sqrt(mean(d^2) / 2), d = control - exact. A
second estimate adds the live arm as a third noise realisation. Then every earlier G3 call (TC, CX) is placed against its line in
units of that SD, and alternative G3 measures are compared on the same pairs. Thresholds are not changed here.
    python -m a0.noise_spread
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import nz_eval as N, rp_eval as RE, rr_eval as RR, tc_eval as TE  # noqa: E402
from cpm import world as W  # noqa: E402

SEEDS = N.SEEDS
G3_CA3, G3_CA1R = 1.15, 1.25


def daily(j, k):
    return [x[k] for x in j["rates"]]


def g3_forms(v):
    v = np.asarray(v, float)
    t = np.arange(1, 6) - 3.0
    return {"d5_d2": v[4] / v[1], "last2_first2": (v[3] + v[4]) / (v[0] + v[1]), "last3_first2": v[2:].mean() / v[:2].mean(), "slope_per_day": float((t * v).sum() / (t * t).sum() / v.mean())}


def false_share(r, mem):
    gi = {n: i for i, n in enumerate(W.GROUPS)}
    hit = []
    for name in TE.TEST:
        rates = RR.ca1r_by_place(r, gi[name])
        for Q in rates:
            if Q not in mem[name]:
                rq, dq, _ = RR.score(rates, Q)
                hit.append(bool(rq >= 2.0 and dq >= 1.0))
    return float(np.mean(hit))


def gather():
    mem = TE.mem_places_1001()
    gi = {n: i for i, n in enumerate(W.GROUPS)}
    ref = {s: TE.offplace(*TE.load(N.IL, "cfg66_w1001_d5_s3n0_pc1_rp_il", s), mem) for s in SEEDS}
    out = {}
    for arm, (d, suf) in N.ARMS.items():
        tag = f"cfg66_{N.BASE}{suf}"
        tags = {"g66": tag, "g1": f"cfg1_{N.BASE}{suf}"}
        RE.D, RE.TAGS = d, tags
        with contextlib.redirect_stdout(io.StringIO()):
            RE.main()
        rp = json.loads((d / "evaluate.json").read_text(encoding="utf-8"))
        up = {(x["seed"], x["group"]): x for x in rp["completion"]["upper|g66"]["rows"]}
        st = {(x["seed"], x["group"]): x for x in rp["completion"]["steady|g66"]["rows"]}
        rr = {(x["seed"], x["memory"]): x for x in rp["rr"]["g66"]["rows"]}
        o = {}
        for s in SEEDS:
            j, r = N.load(d, tag, s)
            m = TE.offplace(j, r, mem)
            o[f"false_recall_pct|{s}"] = 100 * false_share(r, mem)
            for f in ("ca3", "ca1r", "ca3i"):
                for k, v in g3_forms(daily(j, f)).items():
                    o[f"G3_{f}_{k}|{s}"] = v
            for g in TE.TEST:
                o[f"upper_rise|{s}_{g}"] = up[(s, g)]["rise"]
                o[f"steady_rise|{s}_{g}"] = st[(s, g)]["rise"]
                o[f"rr_ratio|{s}_{g}"] = rr[(s, g)]["ratio"]
                o[f"rr_rise_hz|{s}_{g}"] = rr[(s, g)]["rise_hz"]
                o[f"G1_ratio|{s}_{g}"] = m[g]["ca1r_offplace_hz"] / ref[s][g]["ca1r_offplace_hz"]
                o[f"G2_ratio|{s}_{g}"] = m[g]["core_offplace_hz"] / ref[s][g]["core_offplace_hz"]
        o["_pass_upper"] = {f"{k[0]}_{k[1]}": bool(v["passed"]) for k, v in up.items()}
        o["_pass_rr"] = {f"{k[0]}_{k[1]}": bool(v["passed"]) for k, v in rr.items()}
        out[arm] = o
    return out


def spread(x):
    measures = sorted({k.split("|")[0] for k in x["exact"] if "|" in k})
    res = {}
    for m in measures:
        ks = [k for k in x["exact"] if k.startswith(m + "|")]
        e = np.array([x["exact"][k] for k in ks])
        c = np.array([x["control"][k] for k in ks])
        l_ = np.array([x["live"][k] for k in ks])
        d = c - e
        tri = np.stack([e, c, l_])
        res[m] = {"n": len(ks), "exact_mean": round(float(e.mean()), 3), "sd_run": round(float(np.sqrt((d ** 2).mean() / 2)), 3), "max_abs_d": round(float(np.abs(d).max()), 3), "sd_run_3_streams": round(float(np.sqrt(tri.var(0, ddof=1).mean())), 3)}
    return res


def main():
    x = gather()
    sp = spread(x)
    flips = {}
    for name in ("_pass_upper", "_pass_rr"):
        e, c, l_ = x["exact"][name], x["control"][name], x["live"][name]
        flips[name[6:]] = {"control_vs_exact": [k for k in e if e[k] != c[k]], "live_vs_exact": [k for k in e if e[k] != l_[k]], "exact_pass": sum(e.values()), "control_pass": sum(c.values()), "live_pass": sum(l_.values())}
    sd_ca3, sd_ca1r = sp["G3_ca3_d5_d2"]["sd_run_3_streams"], sp["G3_ca1r_d5_d2"]["sd_run_3_streams"]
    calls = []
    for name, d, tag in (("CX ii", N.EXACT, "cfg66_w1001_d5_s3n0_pc1_rp_il_cx"), ("CX i", N.EXACT, "cfg66_w1001_d5_pc1_rp_il_cx"), ("IL ii", N.IL, "cfg66_w1001_d5_s3n0_pc1_rp_il"), ("IL i", N.IL, "cfg66_w1001_d5_pc1_rp_il"),
                         ("TC i s3", TE.D, "cfg66_w1001_d5_pc1_rp_il_tcs3"), ("TC i s34", TE.D, "cfg66_w1001_d5_pc1_rp_il_tcs34"), ("TC ii s3", TE.D, "cfg66_w1001_d5_s3n0_pc1_rp_il_tcs3"), ("TC ii s34", TE.D, "cfg66_w1001_d5_s3n0_pc1_rp_il_tcs34")):
        for s in SEEDS:
            j, _ = N.load(d, tag, s)
            a, b = daily(j, "ca3"), daily(j, "ca1r")
            fa, fb = g3_forms(a), g3_forms(b)
            ok = fa["d5_d2"] <= G3_CA3 and fb["d5_d2"] <= G3_CA1R
            za, zb = (fa["d5_d2"] - G3_CA3) / sd_ca3, (fb["d5_d2"] - G3_CA1R) / sd_ca1r
            calls.append({"run": name, "seed": s, "ca3": round(fa["d5_d2"], 3), "ca1r": round(fb["d5_d2"], 3), "verdict": "pass" if ok else "fail", "ca3_margin_sd": round(za, 1), "ca1r_margin_sd": round(zb, 1), "within_2sd": bool(abs(za) <= 2 or abs(zb) <= 2),
                          "ca3_last2_first2": round(fa["last2_first2"], 3), "ca1r_last2_first2": round(fb["last2_first2"], 3)})
    res = {"spread": sp, "flips": flips, "g3_calls": calls}
    (ROOT / "results" / "noise_spread.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(f"{'measure':26s}{'n':>3s}{'mean':>9s}{'SD run':>8s}{'3 str':>8s}{'max d':>8s}")
    for k, v in sp.items():
        print(f"{k:26s}{v['n']:3d}{v['exact_mean']:9.3f}{v['sd_run']:8.3f}{v['sd_run_3_streams']:8.3f}{v['max_abs_d']:8.3f}")
    print(json.dumps(flips))
    print(f"{'run':11s}{'seed':>5s}{'CA3':>7s}{'CA1r':>7s}{'':6s}{'SD to line':>12s}{'last2/first2':>14s}")
    for c in calls:
        print(f"{c['run']:11s}{c['seed']:5d}{c['ca3']:7.2f}{c['ca1r']:7.2f} {c['verdict']:5s}{c['ca3_margin_sd']:6.1f}{c['ca1r_margin_sd']:6.1f} {c['ca3_last2_first2']:7.2f}{c['ca1r_last2_first2']:7.2f}{'  near' if c['within_2sd'] else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
