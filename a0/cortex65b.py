"""Item 65b (audits/2026-11-19_item65b_declared.md; written before any number): clean-only (V1) and size-matched (V2) output rules for
the Item 65 cortex-like layer. Offline on saved runs, 0 EUR, one light process.
    python -m a0.cortex65b <out json>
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
from a0 import score47c as S7, k44  # noqa: E402
from a0.g2_cause49 import durations  # noqa: E402
from cpm import world as W  # noqa: E402

RES = ROOT / "results"
SEEDS = [(1170, 117), (1170, 119), (1001, 128), (1001, 127), (1170, 120)]
GI = {n: i for i, n in enumerate(W.GROUPS)}
QS = [round(0.05 * i, 2) for i in range(11)]


def main_dir(w, s):
    d = RES / "i64_g1.5_cloud" / "results" / "i64_g1.5" / f"rm_{w}_{s}"
    return d if list(d.glob("*_keep.npz")) else RES / "i64_g1.5r_cloud" / "results" / "i64_g1.5r" / f"rm_{w}_{s}"


def load(d):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    return np.load(b + "_keep.npz"), json.loads(Path(b + "_keep.json").read_text(encoding="utf-8"))


def patterns(z, k, mom, variant):
    vc = z["visit_counts"].astype(float)
    ms = durations(k["visits"], mom)
    X = ((vc / np.maximum(ms / 1000.0, 1e-9)[:, None]) >= 1.0).astype(float)
    rng = np.random.default_rng(65)
    if variant == "shuffled":
        X = X[:, rng.permutation(X.shape[1])]
    elif variant == "random":
        R = np.zeros_like(X)
        for v in range(X.shape[0]):
            R[v, rng.choice(X.shape[1], int(X[v].sum()), replace=False)] = 1.0
        X = R
    return X


def field(D, s):
    return (D @ s) @ D - (D * D * s[None, :]).sum(0)


def lowest(h, idx, n):
    """the n cells of idx with the lowest h (ties by cell index)"""
    if n <= 0:
        return np.array([], np.int64)
    o = np.lexsort((idx, h[idx]))
    return idx[o[:n]]


def train_stats(X, vis_m):
    """q* (V1) and r (V2) from leave-one-out denoising on m's encoding visits; corruption 20% drop + same number added."""
    p = X.mean(0)
    rng = np.random.default_rng(651)
    jac = {q: [] for q in QS}
    ratios = []
    for out in vis_m:
        tr = [v for v in vis_m if v != out]
        if not tr:
            continue
        D = X[tr] - p
        x = X[out] > 0
        act = np.flatnonzero(x)
        nd = int(round(0.2 * len(act)))
        drop = rng.choice(act, nd, replace=False) if nd else np.array([], np.int64)
        add = rng.choice(np.flatnonzero(~x), nd, replace=False) if nd else np.array([], np.int64)
        c = x.copy()
        c[drop] = False
        c[add] = True
        ratios.append(x.sum() / max(1, c.sum()))
        h = field(D, c.astype(float))
        cidx = np.flatnonzero(c)
        for q in QS:
            rem = lowest(h, cidx, int(round(q * len(cidx))))
            cl = c.copy()
            cl[rem] = False
            jac[q].append((cl & x).sum() / max(1, (cl | x).sum()))
    mean = {q: float(np.mean(v)) if v else 0.0 for q, v in jac.items()}
    qstar = sorted(QS, key=lambda q: (-mean[q], q))[0]
    return qstar, float(np.mean(ratios)) if ratios else 1.0, mean


def run(z, k, mom, variant):
    X = patterns(z, k, mom, variant)
    p = X.mean(0)
    per = {"V1": {}, "V2": {}}
    st = {v: {"removed": [], "added": [], "rem_out": [], "add_in": []} for v in ("V1", "V2")}
    train = {}
    nonmem = []
    for i, m in enumerate(k["meta"]):
        if m["f"] != 0.5 or m["drive"] != 0.75:
            continue
        g = GI[m["memory"]]
        vis_m = [j for j, v in enumerate(k["visits"]) if g in v["groups"]]
        if m["memory"] not in train:
            train[m["memory"]] = train_stats(X, vis_m)
        qstar, r, _ = train[m["memory"]]
        D = X[vis_m] - p
        A, B, core = (z[f"c{i}_{q}"].astype(np.int64) for q in ("A", "B", "core"))
        y = z[f"c{i}_y"].astype(np.int64)
        n = len(y)
        inc = np.zeros(n, bool)
        inc[core] = True
        if variant == "learned" and len(nonmem) < 2 * len(vis_m):
            for v in vis_m:
                xv = X[v] > 0
                nonmem.append(float((xv & ~inc).sum() / max(1, xv.sum())))
        s = np.zeros(n, bool)
        s[A] = True
        s[y > 0] = True
        h = field(D, s.astype(float))
        isA = np.zeros(n, bool)
        isA[A] = True
        # V1 clean-only
        cand = np.flatnonzero(s & ~isA)
        rem = lowest(h, cand, int(round(qstar * len(cand))))
        F1 = s.copy()
        F1[rem] = False
        # V2 size-matched
        kk = int(round(r * s.sum()))
        order = np.lexsort((np.arange(n), -h))
        F2 = np.zeros(n, bool)
        F2[order[:kk]] = True
        F2[A] = True
        for v, F in (("V1", F1), ("V2", F2)):
            rm, ad = s & ~F, F & ~s
            st[v]["removed"].append(int(rm.sum()))
            st[v]["added"].append(int(ad.sum()))
            if rm.sum():
                st[v]["rem_out"].append(float((rm & ~inc).sum() / rm.sum()))
            if ad.sum():
                st[v]["add_in"].append(float((ad & inc).sum() / ad.sum()))
            inside, false = int((F & inc).sum()), int((F & ~inc).sum())
            per[v].setdefault(m["memory"], []).append((float(F[B].mean()), inside / max(1, inside + false)))
    res = {}
    for v in ("V1", "V2"):
        rec = float(np.mean([np.mean([x[0] for x in a]) for a in per[v].values()]))
        strict = float(np.mean([np.mean([x[1] for x in a]) for a in per[v].values()]))
        res[v] = {"recruited": round(rec, 3), "strict": round(strict, 3),
                  **{q: round(float(np.mean(st[v][q])), 3) if st[v][q] else None for q in ("removed", "added", "rem_out", "add_in")}}
    res["train"] = {mem: {"q_star": t[0], "r": round(t[1], 4)} for mem, t in train.items()}
    if nonmem:
        res["training_pattern_share_outside_core"] = round(float(np.mean(nonmem)), 3)
    return res


def main():
    worlds, out = {}, {"seeds": {}}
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
        row = {"L1_recruited": l1["recruited"], "L1_strict": l1["strict"], "MAIN": run(zm, km, mom, "learned"),
               "SECONDARY": run(zl, kl, mom, "learned"), "SHUFFLED": run(zm, km, mom, "shuffled"), "RANDOM": run(zm, km, mom, "random")}
        for inp in ("MAIN", "SECONDARY", "SHUFFLED", "RANDOM"):
            for v in ("V1", "V2"):
                x = row[inp][v]
                x["passes"] = x["recruited"] >= l1["recruited"] + 0.05 and x["strict"] >= 0.88
        out["seeds"][f"w{w}_s{s}"] = row
        print(f"w{w} s{s}", {inp: {v: (row[inp][v]["recruited"], row[inp][v]["strict"], row[inp][v]["passes"]) for v in ("V1", "V2")} for inp in ("MAIN", "SECONDARY", "SHUFFLED", "RANDOM")},
              "train", row["MAIN"]["train"], flush=True)
    cnt = {(inp, v): sum(1 for r in out["seeds"].values() if r[inp][v]["passes"]) for inp in ("MAIN", "SECONDARY", "SHUFFLED", "RANDOM") for v in ("V1", "V2")}
    out["lines"] = {v: {"MAIN": cnt[("MAIN", v)], "MAIN_pass": cnt[("MAIN", v)] >= 4, "SECONDARY": cnt[("SECONDARY", v)], "SECONDARY_pass": cnt[("SECONDARY", v)] >= 3,
                        "SHUFFLED": cnt[("SHUFFLED", v)], "RANDOM": cnt[("RANDOM", v)], "controls_clean": cnt[("SHUFFLED", v)] <= 1 and cnt[("RANDOM", v)] <= 1} for v in ("V1", "V2")}
    out["predictions"] = {"P1_V1_MAIN": out["lines"]["V1"]["MAIN_pass"], "P2_V2_MAIN": out["lines"]["V2"]["MAIN_pass"],
                          "P3_either_SECONDARY": out["lines"]["V1"]["SECONDARY_pass"] or out["lines"]["V2"]["SECONDARY_pass"],
                          "P4_control_MAIN_ge_2": any(cnt[(c, v)] >= 2 for c in ("SHUFFLED", "RANDOM") for v in ("V1", "V2"))}
    Path(OUT).write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k_: out[k_] for k_ in ("lines", "predictions")}, indent=1))


if __name__ == "__main__":
    main()
