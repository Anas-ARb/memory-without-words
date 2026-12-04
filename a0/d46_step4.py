"""D46 step 4 (DEVIATIONS.md D46 item 9 and its addendum): the S10c pkg_v2 gain measurement on the Q5 base, on the PC.
Arms s+- (10% of CA3) and i4cm+- (every CA3 cell's set 4), R 8; seeds 101 and 102 set the values, 103 held out.
Each job saves after every repetition and resumes from the last saved one. Outputs results/d46/step4/.

    python -m a0.d46_step4 job --seed 101 --pair s [--scale 0.01]
    python -m a0.d46_step4 analyse
"""
from __future__ import annotations

import argparse
import copy
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d36 as D36, d42 as X, d43 as Z, pkg as K, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402

OUT = ROOT / "results" / "d46" / "step4"
PF = ROOT / "a0" / "params_q5_s10c_gains.json"
R_REPS = 8
PAIRS = {"s": ("s+", "s-"), "i4cm": ("i4cm+", "i4cm-")}
STEP = {"s": 0.1, "i4cm": 0.1}      # log step per pair; D46 step 4 re-declared (owner 2026-11-02): i4cm 0.05 via --step-i
EXTRA = {}                          # owner 2026-11-03 option C: --q6 adds q6_set3_pstdp_off (the Q6 base), as D47 step 5
REF, HELD = (101, 102), 103


def params(scale=1.0):
    r_on = json.loads((ROOT / "a0" / "params_d41_s10c.json").read_text(encoding="utf-8"))["d36_r_on"]
    p = dict(D36.d36_params("s10c"))
    p.update(json.loads(K.PARAM_FILES["s10c"].read_text(encoding="utf-8")))
    p.update(d37_set1_pstdp_off=True, q10_set4_static=False, q5_set2_pstdp_off=True, d36_r_on=r_on,
             pkg_v2=True, pkg_handback=False, pkg_tau_o1_days="inf", pkg_v2_kappa_pop=0.0, pkg_gain_measure=True)
    p = K.prepare(p)
    p = A.apply_time_scale(scale, p) if scale != 1.0 else p
    return dict(p, **EXTRA)


def job(seed, pair, scale=1.0):
    OUT.mkdir(parents=True, exist_ok=True)
    tag = f"f2_s{seed}_{pair}" + ("_smoke" if scale != 1.0 else "")
    fp = OUT / f"{tag}.json"
    out = json.loads(fp.read_text(encoding="utf-8")) if fp.exists() else None
    t0 = time.perf_counter()
    ns, _ = K.nursery_seed()
    r = Z.new_runner(W.build(1), params(scale), seed)
    r.enter_nursery(ns)
    r._live_day(1, r.day_moments)
    print(json.dumps({"day": 1, "wall_s": round(time.perf_counter() - t0, 1), "unit": "S1"}), flush=True)
    c = r.c
    s = r.ca3
    n3 = s.stop - s.start
    sel = np.sort(np.random.default_rng([seed, 34]).choice(n3, n3 // 10, replace=False)) + s.start
    in_sel = np.isin(c.post, sel)
    m4 = np.zeros(len(c.w), bool)
    m4[r.i4] = True
    h = STEP[pair]
    if out is not None and out.get("step", 0.1) != h:
        raise SystemExit(f"saved file has step {out.get('step', 0.1)}, this run {h}: refusing to resume")
    q6 = bool(EXTRA.get("q6_set3_pstdp_off", False))
    if out is not None and bool(out.get("q6", False)) != q6:
        raise SystemExit(f"saved file has q6 {out.get('q6', False)}, this run {q6}: refusing to resume")
    if out is None:
        wk = r._wake[1]
        out = {"seed": seed, "pair": pair, "R": R_REPS, "step": h, "q6": q6, "nursery_seed": ns, "sel": (sel - s.start).tolist(),
               "rstar_S1": (wk[0] / (wk[1] / 1000.0)).tolist(), "runs": {a: {"ca3_counts": [0.0] * n3, "ms": 0.0, "reps_done": 0}
                                                                     for a in PAIRS[pair]}, "version": K.version()}
    unit = 1
    for nm in PAIRS[pair]:
        run = out["runs"][nm]
        for j in range(run["reps_done"], 1 if scale != 1.0 else R_REPS):
            q = copy.deepcopy(r)
            cq = q.c
            cq.rng = np.random.default_rng([seed, 35, j])
            q.rng = np.random.default_rng([seed, 35, j])
            fct = math.exp(h) if nm.endswith("+") else math.exp(-h)
            if nm.startswith("i4cm"):
                cq.w[m4] *= fct
            else:
                cq.w[cq.sc_mask & in_sel] *= fct
            q.plastic = False
            q._sleep = lambda day: None
            q.measure = [np.zeros(cq.N), 0.0]
            q._live_day(2, q.day_moments)
            run["ca3_counts"] = (np.asarray(run["ca3_counts"]) + q.measure[0][s]).tolist()
            # owner 2026-11-03 (per-repetition check): each repetition's per-cell counts and ms, output only
            if run["reps_done"] > 0 and len(run.get("rep_counts", [])) != run["reps_done"]:
                raise SystemExit("saved file has no per-repetition counts for its finished repetitions: refusing to resume")
            rc = q.measure[0][s]
            if not np.array_equal(rc, np.round(rc)):
                raise SystemExit("per-repetition counts are not whole numbers: refusing")
            run.setdefault("rep_counts", []).append(rc.astype(int).tolist())
            run.setdefault("rep_ms", []).append(float(q.measure[1]))
            run["ms"] += q.measure[1]
            run["reps_done"] = j + 1
            del q, cq
            fp.write_text(json.dumps(out), encoding="utf-8")                  # saved after every repetition
            unit += 1
            print(json.dumps({"day": unit, "wall_s": round(time.perf_counter() - t0, 1), "arm": nm, "rep": j}), flush=True)
    out["complete"] = all(v["reps_done"] >= (1 if scale != 1.0 else R_REPS) for v in out["runs"].values())
    fp.write_text(json.dumps(out), encoding="utf-8")
    return out


def _sec(a, b, fl, h=0.1):
    return (np.log(np.maximum(a, fl)) - np.log(np.maximum(b, fl))) / (2.0 * h)


def analyse():
    Tw = 72.4
    res, gs_ref, gi = {}, [], {}
    q6 = bool(EXTRA.get("q6_set3_pstdp_off", False))
    for seed in REF + (HELD,):
        fs = json.loads((OUT / f"f2_s{seed}_s.json").read_text(encoding="utf-8"))
        fi = json.loads((OUT / f"f2_s{seed}_i4cm.json").read_text(encoding="utf-8"))
        if bool(fs.get("q6", False)) != q6 or bool(fi.get("q6", False)) != q6:
            raise SystemExit(f"seed {seed}: a file's q6 differs from this analysis ({q6}): refusing")
        fl = fs["runs"]["s+"]["ms"] / 1000.0 / Tw
        sp, sm = np.asarray(fs["runs"]["s+"]["ca3_counts"]), np.asarray(fs["runs"]["s-"]["ca3_counts"])
        sel = np.asarray(fs["sel"])
        gsc = _sec(sp[sel], sm[sel], fl, fs.get("step", 0.1))
        flp = fi["runs"]["i4cm+"]["ms"] / 1000.0 / Tw
        ip, im = np.asarray(fi["runs"]["i4cm+"]["ca3_counts"]), np.asarray(fi["runs"]["i4cm-"]["ca3_counts"])
        gi[seed] = float(np.mean(-_sec(ip, im, flp, fi.get("step", 0.1))))
        res[str(seed)] = {"G_s_single_p10_p50_p90": np.percentile(gsc, [10, 50, 90]).tolist(), "G_I_pop": gi[seed],
                          "complete": bool(fs.get("complete") and fi.get("complete"))}
        if seed in REF:
            gs_ref += gsc.tolist()
    G_ref_S = float(np.percentile(gs_ref, 90))
    G_I = float(np.mean([gi[s_] for s_ in REF]))
    kpop, ks = 1.0 / G_I, 1.0 / (G_ref_S * 2.0)
    held = json.loads((OUT / f"f2_s{HELD}_s.json").read_text(encoding="utf-8"))
    hp_, hm_ = np.asarray(held["runs"]["s+"]["ca3_counts"]), np.asarray(held["runs"]["s-"]["ca3_counts"])
    hs = np.asarray(held["sel"])
    K103 = _sec(hp_[hs], hm_[hs], held["runs"]["s+"]["ms"] / 1000.0 / Tw, held.get("step", 0.1)) * ks
    out = {"label": f"S10c pkg_v2 gains on the {'Q6' if q6 else 'Q5'} base, build check, not a result", "per_seed": res,
           "G_ref_S": G_ref_S, "G_I_pop_ref": G_I, "kappa_S": ks, "kappa_pop": kpop,
           "ref_seeds": list(REF), "held": HELD, "q6": q6, "steps": dict(STEP),
           "K_pop_held_103": kpop * gi[HELD], "K_S_single_held_103_p10_p50_p90": np.percentile(K103, [10, 50, 90]).tolist(),
           "rule_note": "G_ref,S = 90th percentile of single-cell secants (no all+- arm in step 4)"}
    pf = ROOT / "a0" / "params_q6_s10c_gains.json" if q6 else PF        # not a package value until declared
    pf.write_text(json.dumps({"pkg_g_ref_s": G_ref_S, "pkg_v2_G_I_pop": G_I, "pkg_v2_kappa_pop": kpop,
                              "from": f"S10c gain measure, {'Q6' if q6 else 'Q5'} base, seeds {list(REF)}, R 8, steps {STEP}; not a package value until declared"}, indent=1, sort_keys=True),
                  encoding="utf-8", newline="\n")
    (OUT / "analysis.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    j = sub.add_parser("job")
    j.add_argument("--seed", type=int, required=True)
    j.add_argument("--pair", choices=tuple(PAIRS), required=True)
    j.add_argument("--scale", type=float, default=1.0)
    an = sub.add_parser("analyse")
    for q in (j, an):
        q.add_argument("--step-i", type=float, default=0.1)
        q.add_argument("--out", default=None)
        q.add_argument("--q6", action="store_true")
    an.add_argument("--ref-seeds", default="101,102")
    a = ap.parse_args(argv)
    global OUT, REF
    STEP["i4cm"] = a.step_i
    if a.q6:
        EXTRA["q6_set3_pstdp_off"] = True
    if a.cmd == "analyse":
        REF = tuple(int(x) for x in a.ref_seeds.split(","))
    if a.out:
        OUT = Path(a.out)
    if a.cmd == "analyse":
        analyse()
        return 0
    A.below_normal()
    job(a.seed, a.pair, a.scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
