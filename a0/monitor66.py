"""Item 66 (audits/2026-11-19_item66_declared.md; written before any number): recall-monitor features from runtime-available quantities,
leave-one-seed-out tests, null, and the gate simulation. Offline, 0 EUR, one light process.
    python -m a0.monitor66 <out json>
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
from a0 import score47c as S7  # noqa: E402
from a0.g2_cause49 import durations, spearmanr_np  # noqa: E402
from cpm import world as W  # noqa: E402

RES = ROOT / "results"
SEEDS = [(1170, 117), (1170, 119), (1001, 128), (1001, 127), (1170, 120)]
FEATS = ["F1_size_vs_cue", "F2_size_vs_expected", "F3_support_mean", "F4_support_cv", "F5_cue_supported", "F6_count_mean", "F7_count_ge2"]
GI = {n: i for i, n in enumerate(W.GROUPS)}


def rs_dir(w, s):
    d = RES / "i64_g1.5_cloud" / "results" / "i64_g1.5" / f"rm_{w}_{s}"
    return d if list(d.glob("*_keep.npz")) else RES / "i64_g1.5r_cloud" / "results" / "i64_g1.5r" / f"rm_{w}_{s}"


def load(d):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    return np.load(b + "_keep.npz"), json.loads(Path(b + "_keep.json").read_text(encoding="utf-8"))


def target(y, base, A, B, core):
    n = len(y)
    inc = np.zeros(n, bool)
    inc[core] = True
    cue = np.zeros(n, bool)
    cue[A] = True
    act = y > 0
    inside, false = int((inc & (act | cue)).sum()), int((~inc & act).sum())
    return float((y[B] > base[B]).mean()), inside / max(1, inside + false)


def seed_rows(w, s, mom):
    _, dref, _, _ = S7.RUNS[(w, s)]
    zl, kl = load(dref)
    zr, kr = load(rs_dir(w, s))
    pre, post = zl["s3_pre"].astype(np.int64), zl["s3_post"].astype(np.int64)
    wn = zl["w_s3"] / zl["w_start"]
    vc = zl["visit_counts"].astype(float)
    ms = durations(kl["visits"], mom)
    X = (vc / np.maximum(ms / 1000.0, 1e-9)[:, None]) >= 1.0
    E = {m: float(np.median(X[[j for j, v in enumerate(kl["visits"]) if GI[m] in v["groups"]]].sum(1))) for m in GI if m in ("bite", "danger")}
    rows, dropped = [], 0
    for i, m in enumerate(kl["meta"]):
        same = (m == kr["meta"][i]) and all(np.array_equal(zl[f"c{i}_{q}"], zr[f"c{i}_{q}"]) for q in ("A", "B", "core", "base"))
        if not same:
            dropped += 1
            continue
        A, B, core, base = (zl[f"c{i}_{q}"].astype(np.int64) for q in ("A", "B", "core", "base"))
        y = zl[f"c{i}_y"].astype(np.int64)
        yr = zr[f"c{i}_y"].astype(np.int64)
        n = len(y)
        inR = y > base
        inR[A] = True
        Ridx = np.flatnonzero(inR)
        sel = inR[pre] & inR[post]
        sr = np.bincount(post[sel], weights=wn[sel], minlength=n)[Ridx]
        med = float(np.median(sr))
        cue_sr = np.bincount(post[sel], weights=wn[sel], minlength=n)[A]
        f = {"F1_size_vs_cue": len(Ridx) / len(A), "F2_size_vs_expected": len(Ridx) / E[m["memory"]],
             "F3_support_mean": float(sr.mean()), "F4_support_cv": float(sr.std() / sr.mean()) if sr.mean() > 0 else 0.0,
             "F5_cue_supported": float((cue_sr >= med).mean()), "F6_count_mean": float(y[Ridx].mean()), "F7_count_ge2": float((y[Ridx] >= 2).mean())}
        rec_l, st_l = target(y, base, A, B, core)
        rec_r, st_r = target(yr, base, A, B, core)
        rows.append({"memory": m["memory"], "f": m["f"], "drive": m["drive"], **f, "rec": rec_l, "strict": st_l, "rec_rs": rec_r, "strict_rs": st_r})
    return rows, dropped


def choose(train, tgt):
    best = None
    for f in FEATS:
        r = spearmanr_np(np.array([x[f] for x in train]), np.array([x[tgt] for x in train]))
        if np.isfinite(r) and (best is None or abs(r) > abs(best[1])):
            best = (f, r)
    return best[0], (1.0 if best[1] >= 0 else -1.0)


def loso(data, tgt, perm_rng=None):
    keys = list(data)
    held, pooled_x, pooled_y = {}, [], []
    for k in keys:
        train = [x for kk in keys if kk != k for x in data[kk]]
        test = data[k]
        if perm_rng is not None:
            tv = np.array([x[tgt] for x in train])
            train = [dict(x, **{tgt: v}) for x, v in zip(train, perm_rng.permutation(tv))]
        f, sg = choose(train, tgt)
        xv = sg * np.array([x[f] for x in test])
        yv = np.array([x[tgt] for x in test])
        if perm_rng is not None:
            yv = perm_rng.permutation(yv)
        held[k] = {"feature": f, "sign": sg, "rho": spearmanr_np(xv, yv)}
        pooled_x += list(xv)
        pooled_y += list(yv)
    return held, spearmanr_np(np.array(pooled_x), np.array(pooled_y))


def combo(data, tgt):
    keys, out = list(data), {}
    for k in keys:
        tr = [x for kk in keys if kk != k for x in data[kk]]
        Xt = np.array([[x[f] for f in FEATS] for x in tr])
        mu, sd = Xt.mean(0), Xt.std(0) + 1e-12
        Z = np.column_stack([np.ones(len(tr)), (Xt - mu) / sd])
        beta = np.linalg.lstsq(Z, np.array([x[tgt] for x in tr]), rcond=None)[0]
        Xs = np.array([[x[f] for f in FEATS] for x in data[k]])
        pred = np.column_stack([np.ones(len(Xs)), (Xs - mu) / sd]) @ beta
        out[k] = spearmanr_np(pred, np.array([x[tgt] for x in data[k]]))
    return out


def group(rows, rk, sk):
    mems = sorted({x["memory"] for x in rows})
    rec = np.mean([np.mean([x[rk] for x in rows if x["memory"] == m]) for m in mems])
    st = np.mean([np.mean([x[sk] for x in rows if x["memory"] == m]) for m in mems])
    return float(rec), float(st)


def gate(data, l1rec):
    keys, res = list(data), {}
    gtr = {k: [x for x in data[k] if x["f"] == 0.5 and x["drive"] == 0.75] for k in keys}
    allrec = [x["rec"] for k in keys for x in gtr[k]]
    high = float(np.median(allrec))
    for k in keys:
        trk = [kk for kk in keys if kk != k]
        f, sg = choose([x for kk in trk for x in data[kk]], "rec")
        vals = np.array([sg * x[f] for kk in trk for x in gtr[kk]])
        best = None
        for q in np.linspace(0, 1, 21):
            th = float(np.quantile(vals, q))
            n_ok, sts, recs = 0, [], []
            for kk in trk:
                comb = [dict(x, c_rec=(x["rec_rs"] if sg * x[f] < th else x["rec"]), c_st=(x["strict_rs"] if sg * x[f] < th else x["strict"])) for x in gtr[kk]]
                r_, s_ = group(comb, "c_rec", "c_st")
                n_ok += int(r_ >= l1rec[kk] + 0.05 and s_ >= 0.88)
                sts.append(s_)
                recs.append(r_)
            key = (n_ok, float(np.mean(sts)), float(np.mean(recs)))
            if best is None or key > best[0]:
                best = (key, th)
        th = best[1]
        comb = [dict(x, c_rec=(x["rec_rs"] if sg * x[f] < th else x["rec"]), c_st=(x["strict_rs"] if sg * x[f] < th else x["strict"]),
                     fired=sg * x[f] < th) for x in gtr[k]]
        r_, s_ = group(comb, "c_rec", "c_st")
        fired = [x for x in comb if x["fired"]]
        res[k] = {"feature": f, "sign": sg, "theta": th, "recall": round(r_, 3), "strict": round(s_, 3), "L1_recall": l1rec[k],
                  "passes": r_ >= l1rec[k] + 0.05 and s_ >= 0.88, "fired": len(fired), "of": len(comb),
                  "false_alarms": sum(1 for x in fired if x["rec"] >= high)}
    return res, high


def main():
    worlds, data, dropped, l1rec = {}, {}, {}, {}
    from a0 import k44
    for w, s in SEEDS:
        if w not in worlds:
            wd = pickle.loads((RES / "worlds" / f"w{w}.pkl").read_bytes())   # the project's own PC-built world (sha256 in its manifest)
            worlds[w] = [m for m in wd["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
        key = f"w{w}_s{s}"
        data[key], dropped[key] = seed_rows(w, s, worlds[w])
        _, dref, _, _ = S7.RUNS[(w, s)]
        vis, _ = S7.vis_mem(w)
        l1rec[key] = k44.one(dref, w, s, vis)["recruited"]
        print(key, "trials", len(data[key]), "dropped", dropped[key], flush=True)
    res = {"pairing_dropped": dropped}
    for tgt, name, line in (("rec", "COMPLETENESS", 0.5), ("strict", "PURITY", 0.4)):
        held, pooled = loso(data, tgt)
        res[name] = {"held_out": held, "pooled_rho": round(pooled, 3), "positive_in": sum(1 for v in held.values() if v["rho"] > 0),
                     "combination_rho": {k: round(v, 3) for k, v in combo(data, tgt).items()}}
        res[name]["pass"] = (res[name]["positive_in"] >= 4 and pooled >= line) if name == "COMPLETENESS" else pooled >= line
    rng = np.random.default_rng(66)
    nulls = [loso(data, "rec", perm_rng=rng)[1] for _ in range(200)]
    res["NULL"] = {"median_pooled_rho": round(float(np.median(nulls)), 3), "within_0.10": abs(float(np.median(nulls))) <= 0.10}
    g, high = gate(data, l1rec)
    res["GATE"] = {"per_seed": g, "high_recall_threshold": round(high, 3), "seeds_passing": sum(1 for v in g.values() if v["passes"])}
    res["GATE"]["pass"] = res["GATE"]["seeds_passing"] >= 4
    res["predictions"] = {"P1_COMPLETENESS": res["COMPLETENESS"]["pass"], "P2_PURITY": res["PURITY"]["pass"], "P3_GATE": res["GATE"]["pass"],
                          "P4_NULL_within": res["NULL"]["within_0.10"]}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
