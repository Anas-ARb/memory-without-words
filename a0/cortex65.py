"""Item 65 (audits/2026-11-19_item65_declared.md; written before any number): a cortex-like covariance layer over the recalled CA3 set.
Offline on saved runs, 0 EUR, one light process.
    python -m a0.cortex65 <out json>
Per seed and test memory m: patterns x_v (rate >= 1 Hz) from m's encoding visits; W = sum (x_v - p)(x_v - p)^T, diagonal 0, p = mean over
all 49 visits; k = median active count over m's visits. Recall: s = A + cells with count > 0; O = top-k by h; F = O + A. Scored with
k44's functions (per trial recruited / strict at f = 0.5, drive 0.75; mean per memory, then over memories). Variants: MAIN (Item 64
G = 1.5 runs), SECONDARY (saved L1 runs), controls SHUFFLED and RANDOM on the MAIN input.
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
sys.argv = ["score47c", "/dev/null", str(ROOT / "results" / "c2se_47c_cloud" / "results" / "c2se_47c")]  # score47c reads argv at import
from a0 import score47c as S7, k44, tc_eval as TE  # noqa: E402
from a0.g2_cause49 import durations  # noqa: E402
from cpm import world as W  # noqa: E402

RES = ROOT / "results"
SEEDS = [(1170, 117), (1170, 119), (1001, 128), (1001, 127), (1170, 120)]
GI = {n: i for i, n in enumerate(W.GROUPS)}


def main_dir(w, s):
    d = RES / "i64_g1.5_cloud" / "results" / "i64_g1.5" / f"rm_{w}_{s}"
    return d if list(d.glob("*_keep.npz")) else RES / "i64_g1.5r_cloud" / "results" / "i64_g1.5r" / f"rm_{w}_{s}"


def load(d):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    return np.load(b + "_keep.npz"), json.loads(Path(b + "_keep.json").read_text(encoding="utf-8"))


def patterns(z, k, mom, variant):
    vc = z["visit_counts"].astype(float)
    ms = durations(k["visits"], mom)
    X = ((vc / np.maximum(ms / 1000.0, 1e-9)[:, None]) >= 1.0).astype(float)      # 49 x 8000, rate >= 1 Hz
    rng = np.random.default_rng(65)
    if variant == "shuffled":
        X = X[:, rng.permutation(X.shape[1])]
    elif variant == "random":
        R = np.zeros_like(X)
        for v in range(X.shape[0]):
            R[v, rng.choice(X.shape[1], int(X[v].sum()), replace=False)] = 1.0
        X = R
    return X


def cortex(X, vis_m, s):
    p = X.mean(0)
    D = X[vis_m] - p                                       # m's visits, centred on the background rate
    a = D @ s
    h = a @ D - (D * D * s[None, :]).sum(0)                # field of W = sum D^T D with the diagonal removed
    k = int(np.median(X[vis_m].sum(1)))
    order = np.lexsort((np.arange(len(h)), -h))            # largest h first, ties by cell index
    O = np.zeros(len(h), bool)
    O[order[:k]] = True
    return O, k


def run(z, k, mom, variant):
    X = patterns(z, k, mom, variant)
    per_mem, stats = {}, {"removed": [], "added": [], "removed_outside_core": [], "added_inside_core": [], "k": {}}
    for i, m in enumerate(k["meta"]):
        if m["f"] != 0.5 or m["drive"] != 0.75:
            continue
        g = GI[m["memory"]]
        vis_m = [j for j, v in enumerate(k["visits"]) if g in v["groups"]]
        A, B, core = (z[f"c{i}_{q}"].astype(np.int64) for q in ("A", "B", "core"))
        y = z[f"c{i}_y"].astype(np.int64)
        n = len(y)
        s = np.zeros(n)
        s[A] = 1.0
        s[y > 0] = 1.0
        O, kk = cortex(X, vis_m, s)
        stats["k"][m["memory"]] = kk
        F = O.copy()
        F[A] = True
        inc = np.zeros(n, bool)
        inc[core] = True
        sb = s > 0
        rem, add = sb & ~F, F & ~sb
        stats["removed"].append(int(rem.sum()))
        stats["added"].append(int(add.sum()))
        if rem.sum():
            stats["removed_outside_core"].append(float((rem & ~inc).sum() / rem.sum()))
        if add.sum():
            stats["added_inside_core"].append(float((add & inc).sum() / add.sum()))
        inside, false = int((F & inc).sum()), int((F & ~inc).sum())
        per_mem.setdefault(m["memory"], []).append((float(F[B].mean()), inside / max(1, inside + false)))
    rec = float(np.mean([np.mean([r[0] for r in v]) for v in per_mem.values()]))
    strict = float(np.mean([np.mean([r[1] for r in v]) for v in per_mem.values()]))
    summ = {q: round(float(np.mean(stats[q])), 3) if stats[q] else None for q in ("removed", "added", "removed_outside_core", "added_inside_core")}
    return {"recruited": round(rec, 3), "strict": round(strict, 3), **summ, "k": stats["k"]}


def main():
    worlds, res = {}, {"seeds": {}}
    for w, s in SEEDS:
        if w not in worlds:
            wd = pickle.loads((RES / "worlds" / f"w{w}.pkl").read_bytes())   # the project's own PC-built world (sha256 in its manifest)
            worlds[w] = [m for m in wd["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
        mom = worlds[w]
        _, dref, _, _ = S7.RUNS[(w, s)]
        vis, _ = S7.vis_mem(w)
        l1 = k44.one(dref, w, s, vis)
        zm, km = load(main_dir(w, s))
        zl, kl = load(dref)
        row = {"L1_recruited": l1["recruited"], "L1_strict": l1["strict"]}
        row["MAIN"] = run(zm, km, mom, "learned")
        row["SECONDARY"] = run(zl, kl, mom, "learned")
        row["SHUFFLED"] = run(zm, km, mom, "shuffled")
        row["RANDOM"] = run(zm, km, mom, "random")
        for v in ("MAIN", "SECONDARY", "SHUFFLED", "RANDOM"):
            row[v]["passes"] = row[v]["recruited"] >= l1["recruited"] + 0.05 and row[v]["strict"] >= 0.88
        res["seeds"][f"w{w}_s{s}"] = row
        print(f"w{w} s{s}", {v: (row[v]["recruited"], row[v]["strict"], row[v]["passes"]) for v in ("MAIN", "SECONDARY", "SHUFFLED", "RANDOM")}, flush=True)
    cnt = {v: sum(1 for r in res["seeds"].values() if r[v]["passes"]) for v in ("MAIN", "SECONDARY", "SHUFFLED", "RANDOM")}
    res["lines"] = {"MAIN": {"seeds": cnt["MAIN"], "pass": cnt["MAIN"] >= 4}, "SECONDARY": {"seeds": cnt["SECONDARY"], "pass": cnt["SECONDARY"] >= 3},
                    "CONTROLS": {"shuffled_seeds": cnt["SHUFFLED"], "random_seeds": cnt["RANDOM"], "clean": cnt["SHUFFLED"] <= 1 and cnt["RANDOM"] <= 1}}
    res["predictions"] = {"P1_MAIN": res["lines"]["MAIN"]["pass"], "P2_SECONDARY": res["lines"]["SECONDARY"]["pass"],
                          "P3_control_passes_main_on_ge_2": cnt["SHUFFLED"] >= 2 or cnt["RANDOM"] >= 2}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k_: res[k_] for k_ in ("lines", "predictions")}, indent=1))


if __name__ == "__main__":
    main()
