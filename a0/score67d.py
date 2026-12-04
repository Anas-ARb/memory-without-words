"""Item 67d (audits/2026-11-19_item67d_declared.md): SUPPLEMENTARY offline two-feature gate (F4 percentile AND F1 ceiling). 0 EUR, PC.
    python -m a0.score67d <out json>
"""
from __future__ import annotations

import glob
import json
import pickle
import sys
from pathlib import Path

import numpy as np

OUT = sys.argv[1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["monitor66", "/dev/null"]
from a0 import monitor66 as M  # noqa: E402
from cpm import world as W  # noqa: E402

RES = ROOT / "results"
FOUR = [(1170, 117), (1170, 119), (1001, 128), (1001, 127)]
P, WIN, WARM, CMUL = 0.60, 40, 10, 1.25
M.rs_dir = lambda w, s: RES / "i64b_cloud" / "results" / "i64b" / "g1.25" / f"rm_{w}_{s}"
I67B = RES / "i67b_cloud" / "results" / "i67b"


def npz(d):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    return np.load(b + "_keep.npz"), json.loads(Path(b + ".json").read_text(encoding="utf-8"))


def f4_fires(f4s):
    out = []
    for i, v in enumerate(f4s):
        h = f4s[:i]
        out.append(len(h) >= WARM and v >= float(np.quantile(np.asarray(h[-WIN:]), 1.0 - P)))
    return out


def agg(rows, key):
    mems = sorted({r["memory"] for r in rows})
    return float(np.mean([np.mean([r[key] for r in rows if r["memory"] == m]) for m in mems]))


def main():
    worlds, data, dropped = {}, {}, {}
    for w, s in FOUR:
        if w not in worlds:
            wd = pickle.loads((RES / "worlds" / f"w{w}.pkl").read_bytes())   # the project's own PC-built world (sha256 in its manifest), as gate66b_amend
            worlds[w] = [m for m in wd["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
        data[(w, s)], dropped[(w, s)] = M.seed_rows(w, s, worlds[w])
    res = {"note": "SUPPLEMENTARY offline pre-test; s120 excluded (no 64b G 1.25 pair)", "dropped": {f"w{w}_s{s}": d for (w, s), d in dropped.items()},
           "checks": {}, "seeds": {}}
    for (w, s), rows in data.items():                    # checks (i) to (iii) against the in-circuit Item 67b run
        zb, jb = npz(I67B / f"rm_{w}_{s}")
        z64, _ = npz(M.rs_dir(w, s))
        log = jb["cue30"]["rgate"]["cue"]
        f4 = [r["F4_support_cv"] for r in rows]
        fs = f4_fires(f4)
        same_y = all(np.array_equal(zb[f"c{i}_y"], z64[f"c{i}_y"]) for i, g in enumerate(log) if g["fire"])
        res["checks"][f"w{w}_s{s}"] = {"n_rows": len(rows), "n_log": len(log),
                                       "F4_max_abs_diff": float(max(abs(a - g["F4"]) for a, g in zip(f4, log))),
                                       "fire_decisions_equal": [g["fire"] for g in log] == fs,
                                       "boosted_counts_equal_on_fired": bool(same_y)}
    pw_all = {}
    for (w, s), rows in data.items():
        fs = f4_fires([r["F4_support_cv"] for r in rows])
        for i, r in enumerate(rows):
            r["pw"], r["f4fire"] = i >= WARM, fs[i]
        pw_all[(w, s)] = [r for r in rows if r["pw"]]
    med = float(np.median([r["rec"] for v in pw_all.values() for r in v]))
    res["median_stage1_recall_pw_4seeds"] = med
    nb, fa_ok = 0, True
    for (w, s), rows in data.items():
        others = [r["F1_size_vs_cue"] for k, v in data.items() if k != (w, s) for r in v]
        c = CMUL * float(np.median(others))
        out = {"F1_ceiling": round(c, 4)}
        for gate in ("two_feature", "F4_only"):
            for r in rows:
                e = r["f4fire"] and (gate == "F4_only" or r["F1_size_vs_cue"] < c)
                r["e"] = e
                r["gr"], r["gs"] = (r["rec_rs"], r["strict_rs"]) if e else (r["rec"], r["strict"])
            pw = [r for r in rows if r["pw"]]
            hi = [r for r in pw if r["rec"] > med]
            g = {"gain_pw": round(agg(pw, "gr") - agg(pw, "rec"), 3), "strict_pw": round(agg(pw, "gs"), 3), "L1_strict_pw": round(agg(pw, "strict"), 3),
                 "gain_48": round(agg(rows, "gr") - agg(rows, "rec"), 3), "strict_48": round(agg(rows, "gs"), 3),
                 "fire_rate_pw": round(sum(r["e"] for r in pw) / len(pw), 3),
                 "false_alarm_rate_pw": round(sum(r["e"] for r in hi) / max(1, len(hi)), 3), "n_hi": len(hi)}
            g["meets"] = g["gain_pw"] >= 0.05 and g["strict_pw"] >= 0.88
            out[gate] = g
        nb += out["two_feature"]["meets"]
        fa_ok &= out["two_feature"]["false_alarm_rate_pw"] <= 0.30
        res["seeds"][f"w{w}_s{s}"] = out
    res["line_b"] = {"seeds_meeting": nb, "fa_le_0.30_every_seed": fa_ok, "pass": nb >= 3 and fa_ok}
    res["line_b_F4_only_for_comparison"] = {"seeds_meeting": sum(v["F4_only"]["meets"] for v in res["seeds"].values()),
                                            "fa_le_0.30_every_seed": all(v["F4_only"]["false_alarm_rate_pw"] <= 0.30 for v in res["seeds"].values())}
    res["predictions"] = {"P1_line_b": res["line_b"]["pass"], "P2_s128_strict_ge_088": res["seeds"]["w1001_s128"]["two_feature"]["strict_pw"] >= 0.88,
                          "P3_s117_gain_ge_005": res["seeds"]["w1170_s117"]["two_feature"]["gain_pw"] >= 0.05}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
