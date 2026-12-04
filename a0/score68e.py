"""Item 68e (audits/2026-11-20_item68e_declared.md): natural re-fires in the saved logs, and the cortex layer at that count. 0 EUR, PC.
    python -m a0.score68e <out json>
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

OUT = sys.argv[1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score68c", "/dev/null"]
from a0 import score68c as C  # noqa: E402
sys.argv = ["monitor66", "/dev/null"]
from a0 import monitor66 as M66  # noqa: E402
from cpm import world as W  # noqa: E402

M, S = C.M, C.S
FRAC = 0.5


def counts(w, s, mom):
    kj, rg, n, ev = C.load(w, s)
    b = M.base_of(M.WD / f"rm_{w}_{s}")
    z = np.load(b + "_keep.npz")
    rz = np.load(b + "_keep_replay.npz")
    out = {}
    for name in M.HIGH:
        core = np.asarray(sorted(kj["ref"][f"{M.gidx(name)}_{M.tp(name)}"]), np.int64)
        frac = lambda R: float(R[core].mean())  # noqa: E731
        A = [frac(e["R"]) for e in ev if e["kind"] == "cue" and e["memory"] != name]
        Bv = []
        for i, g in enumerate(rg["cue"]):                # stage-2 passes of m's own cue trials
            if g["memory"] == name and g["fire"]:
                dr = f"{g['drive']:g}"
                Ai = z[f"c{i}_A"].astype(np.int64)
                Bv.append(frac(M.recset(rz[f"t{i}_y2"].astype(np.int64), rz[f"base_on_{dr}"].astype(np.int64), Ai)))
        Cc = [frac(e["R"]) for e in ev if e["kind"] == "cue" and e["memory"] == name]
        Cp = [frac(e["R"]) for e in ev if e["kind"] == "place"]
        vc = z["visit_counts"].astype(float)              # learning-day visits: active = rate >= 1 Hz over the visit (monitor66 rule)
        ms = M66.durations(kj["visits"], mom)
        X = (vc / np.maximum(ms / 1000.0, 1e-9)[:, None]) >= 1.0
        D = [float(x[core].mean()) for x in X]
        cnt = lambda v: int(sum(x >= FRAC for x in v))  # noqa: E731
        q = lambda v: [round(float(x), 3) for x in np.quantile(v, [0, 0.5, 0.9, 1.0])] if len(v) else None  # noqa: E731
        out[name] = {"A_natural": cnt(A), "A_n_events": len(A), "A_frac_q0_50_90_100": q(A),
                     "B_stage2_own": cnt(Bv), "B_n": len(Bv), "C_own_cue_trials": cnt(Cc), "C_place_probes": cnt(Cp),
                     "D_learning_visits": cnt(D), "D_n": len(D), "D_frac_q": q(D)}
    return out


def main():
    worlds = {}
    res = {"counts": {}, "rescore": {}, "curve_no_place": {}}
    for w, s in S.SEEDS:
        if w not in worlds:
            wd = pickle.loads((ROOT / "results" / "worlds" / f"w{w}.pkl").read_bytes())   # the project's own PC-built world (sha256 in its manifest)
            worlds[w] = [m for m in wd["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
        res["counts"][f"w{w}_s{s}"] = counts(w, s, worlds[w])
    # (2) rescore at the measured count, per memory: k(m) = A count
    orig = C.train_set
    for w, s in S.SEEDS:
        key = f"w{w}_s{s}"
        kmap = {m: res["counts"][key][m]["A_natural"] for m in M.HIGH}

        def ts(ev, mem, k, hold=None, drop_place=None, no_place=False, _k=kmap):
            kk = _k.get(mem, k)
            return orig(ev, mem, kk, hold=hold, drop_place=drop_place, no_place=True)
        C.train_set = ts
        res["rescore"][key] = C.score_seed(w, s, 0, no_place=True)
        res["rescore"][key]["k_used"] = kmap
        C.train_set = orig
        res["curve_no_place"][key] = {str(k): {q: v for q, v in C.score_seed(w, s, k, no_place=True).items() if q in ("gain", "strict", "added_core_share", "neutral_filled_strict", "G2_filled")} for k in (0, 1, 2, 4, 8)}
    rs = res["rescore"]
    n = sum(v["gain"] >= 0.10 and v["strict"] >= 0.88 for v in rs.values())
    res["line"] = {"seeds_meeting": n, "pass": n >= 4}
    res["predictions"] = {"P1_ge4_natural_every_memory_seed": all(v[m]["A_natural"] >= 4 for v in res["counts"].values() for m in M.HIGH), "P2_line": n >= 4}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
