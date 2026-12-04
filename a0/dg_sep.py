"""DG_SEP (Item 41, audits/dg_design_note.md section 3 and 4). Read-only, log-only DG checklist D1 to D8 on lived visit windows.

Reads each job's _keep.npz (visit_counts_dg: GC counts per visit; visit_counts: CA3 counts per visit) and _keep.json (visits: place,
groups, day). Rebuilds the EC place rates R with cpm.encoder from the world file (no simulation). Input vector of a visit = EC rates
R[place] (1,284) joined to the event cells (9 x 1,000 at 2.5 Hz for the visit's groups, 0 otherwise). Overlaps are Pearson of the vectors;
Jaccard of active sets (count >= 1) is reported beside. Pairs: all unordered visit pairs in a job.
    python -m a0.dg_sep <results dir> <out json>          (jobs named L1_*, L1w_*, g1_*, g1w_*)
    python -m a0.dg_sep --selftest
"""
from __future__ import annotations

import glob
import json
import pickle
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

N_ELI, R_ON, N_GROUPS = 1000, 2.5, 9
W_EC, P_EC, W_EV, P_EV = 4.0, 0.2, 4.5, 0.2          # drive weights for the reported drive-weighted overlap (E3: 1 of 9 groups)
SIM_LO, SIM_HI, UNREL = 0.5, 0.99, 0.1


def pearson_rows(X):
    X = np.asarray(X, float)
    X = X - X.mean(1, keepdims=True)
    n = np.linalg.norm(X, axis=1)
    n[n == 0] = np.nan
    X = X / n[:, None]
    return X @ X.T


def jaccard_rows(A):
    A = np.asarray(A, bool).astype(float)
    inter = A @ A.T
    s = A.sum(1)
    union = s[:, None] + s[None, :] - inter
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(union > 0, inter / union, np.nan)


def chance_j(a, b):
    """Expected Jaccard of two independent random sets with active fractions a and b (large N)."""
    d = a + b - a * b
    return np.where(d > 0, a * b / d, np.nan)


def spearman(x, y):
    from scipy.stats import spearmanr
    ok = np.isfinite(x) & np.isfinite(y)
    return float(spearmanr(x[ok], y[ok]).correlation) if ok.sum() > 3 else np.nan


def place_rates(wid):
    from cpm import encoder as E, world as W
    w = pickle.loads((ROOT / "results" / "worlds" / f"w{wid}.pkl").read_bytes())   # the project's own world files
    return E.Encoder(W.KINDS, W.N_ENC).for_places(list(w["places"]) + list(w["novel"]))


def inputs(R, visits, weighted=False):
    ec = np.stack([R[v["place"]] for v in visits]).astype(float)
    ev = np.zeros((len(visits), N_GROUPS * N_ELI))
    for i, v in enumerate(visits):
        for g in v["groups"]:
            ev[i, g * N_ELI:(g + 1) * N_ELI] = R_ON
    if weighted:
        ec, ev = ec * W_EC * P_EC, ev * W_EV * P_EV / N_GROUPS
    return np.hstack([ec, ev])


def score_job(R, visits, gc, ca3, rng=None):
    n = len(visits)
    if rng is not None:                                   # D8 control: GC (and CA3) rows permuted across visits
        perm = rng.permutation(n)
        gc, ca3 = gc[perm], ca3[perm]
    iu = np.triu_indices(n, 1)
    rin = pearson_rows(inputs(R, visits))[iu]
    rinw = pearson_rows(inputs(R, visits, True))[iu]
    rg, r3 = pearson_rows(gc)[iu], pearson_rows(ca3)[iu]
    jg = jaccard_rows(gc > 0)[iu]
    act = (gc > 0).mean(1)
    cj = chance_j(act[:, None], act[None, :])[iu]
    same = np.array([[visits[i]["place"] == visits[j]["place"] and sorted(visits[i]["groups"]) == sorted(visits[j]["groups"])
                      for j in range(n)] for i in range(n)])[iu]
    sim = (rin >= SIM_LO) & (rin < SIM_HI) & ~same
    unrel = rin < UNREL
    days = np.array([v["day"] for v in visits])

    def m(x, mask):
        x = x[mask & np.isfinite(x)]
        return float(x.mean()) if len(x) else None
    d1 = act[days == 1].mean() if (days == 1).any() else np.nan
    d5 = act[days == 5].mean() if (days == 5).any() else np.nan
    bins = [-1, 0.1, 0.3, 0.5, 0.7, 0.99, 1.01]
    curve = []
    for lo, hi in zip(bins[:-1], bins[1:]):
        k = (rin >= lo) & (rin < hi)
        curve.append({"in": [lo, hi], "n": int(k.sum()), "r_in": m(rin, k), "r_gc": m(rg, k), "r_ca3": m(r3, k), "j_gc": m(jg, k)})
    sp = [v["place"] for v in visits]
    gr = [tuple(sorted(v["groups"])) for v in visits]
    same_ev_diff_place = np.array([[sp[i] != sp[j] and gr[i] == gr[j] and len(gr[i]) > 0 for j in range(n)] for i in range(n)])[iu]
    same_place_diff_ev = np.array([[sp[i] == sp[j] and gr[i] != gr[j] for j in range(n)] for i in range(n)])[iu]
    return {
        "n_visits": n, "n_pairs": int(len(rin)), "n_sim": int(sim.sum()), "n_unrel": int(unrel.sum()), "n_repeat": int(same.sum()),
        "act_median": float(np.median(act)), "act_p10_p90": [float(x) for x in np.percentile(act, [10, 90])],
        "sim_r_in": m(rin, sim), "sim_r_gc": m(rg, sim), "sim_r_ca3": m(r3, sim), "sim_r_in_weighted": m(rinw, sim),
        "spearman_gc_in": spearman(rg, rin), "spearman_ca3_in": spearman(r3, rin),
        "rep_j_gc": m(jg, same), "unrel_j_gc": m(jg, unrel), "unrel_chance_j": m(cj, unrel), "rep_r_gc": m(rg, same),
        "act_day5_over_day1": float(d5 / d1) if d1 and np.isfinite(d1) and np.isfinite(d5) else None,
        "same_event_diff_place": {"n": int(same_ev_diff_place.sum()), "r_in": m(rin, same_ev_diff_place), "r_gc": m(rg, same_ev_diff_place),
                                  "r_ca3": m(r3, same_ev_diff_place)},
        "same_place_diff_event": {"n": int(same_place_diff_ev.sum()), "r_in": m(rin, same_place_diff_ev), "r_gc": m(rg, same_place_diff_ev),
                                  "r_ca3": m(r3, same_place_diff_ev)},
        "curve": curve}


def ms(x):
    x = np.array([v for v in x if v is not None and np.isfinite(v)], float)
    if len(x) == 0:
        return None
    return [round(float(x.mean()), 4), round(float(x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 1 else 0.0, 4), int(len(x))]


def lines(jobs):
    """D1 to D6 and D2b on a list of per-job scores (means +- SE across jobs, 2 SE rules)."""
    g = lambda k: ms([j[k] for j in jobs])  # noqa: E731
    out = {k: g(k) for k in ("act_median", "sim_r_in", "sim_r_gc", "sim_r_ca3", "spearman_gc_in", "spearman_ca3_in", "rep_j_gc",
                             "unrel_j_gc", "unrel_chance_j", "act_day5_over_day1", "sim_r_in_weighted", "rep_r_gc")}
    d_in_gc = ms([j["sim_r_in"] - j["sim_r_gc"] for j in jobs if j["sim_r_in"] is not None and j["sim_r_gc"] is not None])
    d_ca3_gc = ms([j["sim_r_ca3"] - j["sim_r_gc"] for j in jobs if j["sim_r_ca3"] is not None and j["sim_r_gc"] is not None])
    d_unrel = ms([j["unrel_j_gc"] - j["unrel_chance_j"] for j in jobs if j["unrel_j_gc"] is not None])
    am, rep, un = out["act_median"], out["rep_j_gc"], out["unrel_j_gc"]
    out["D1"] = bool(am and 0.02 <= am[0] <= 0.10)
    out["D2b"] = bool(out["spearman_gc_in"] and out["spearman_gc_in"][0] > 2 * out["spearman_gc_in"][1])
    out["D2"] = bool(d_in_gc and d_in_gc[0] > 2 * d_in_gc[1]) and out["D2b"]
    out["D3"] = bool(d_ca3_gc and d_ca3_gc[0] > 2 * d_ca3_gc[1])
    out["D4"] = bool(rep and un and rep[0] >= 2.5 * un[0])
    out["D5"] = bool(d_unrel and d_unrel[0] <= 2 * d_unrel[1])
    r = out["act_day5_over_day1"]
    out["D6"] = bool(r and 0.8 <= r[0] <= 1.25)
    out["diff_in_minus_gc"], out["diff_ca3_minus_gc"], out["diff_unrel_minus_chance"] = d_in_gc, d_ca3_gc, d_unrel
    return out


def load(jobdir):
    k = glob.glob(str(Path(jobdir) / "*_keep.npz"))
    if not k:
        return None
    z = np.load(k[0])
    js = json.load(open(k[0][:-4] + ".json"))
    return js["visits"], np.asarray(z["visit_counts_dg"]), np.asarray(z["visit_counts"])


def selftest():
    rng = np.random.default_rng(0)
    a = rng.random((3, 50))
    assert abs(pearson_rows(np.vstack([a[0], a[0]]))[0, 1] - 1) < 1e-12
    A = np.zeros((2, 10), bool)
    A[0, :5] = True
    A[1, 5:] = True
    assert jaccard_rows(A)[0, 1] == 0
    N, fa, fb = 20000, 0.05, 0.08
    sims = [jaccard_rows(np.vstack([rng.random(N) < fa, rng.random(N) < fb]))[0, 1] for _ in range(50)]
    cj = float(chance_j(np.array(fa), np.array(fb)))
    assert abs(np.mean(sims) - cj) < 0.003, (np.mean(sims), cj)
    # synthetic job: 3 places, repeats; the output copies the input pattern plus noise, so D2b should hold and permutation should break it
    R = rng.random((3, 1284)) * (rng.random((3, 1284)) < 0.05) * 40
    visits = [{"place": p, "groups": [p], "day": 1 + (i % 5)} for i, p in enumerate([0, 1, 2, 0, 1, 2, 0, 1, 2, 0, 1, 2])]
    proj = rng.random((1284 + 9000, 300)) < 0.01
    X = inputs(R, visits) @ proj
    gc = rng.poisson(np.maximum(X - np.percentile(X, 90, axis=1, keepdims=True), 0) * 0.1)
    s = score_job(R, visits, gc, gc)
    sp_perm = np.mean([score_job(R, visits, gc, gc, rng=np.random.default_rng(i))["spearman_gc_in"] for i in range(20)])
    print("selftest: chance J sim", round(float(np.mean(sims)), 4), "formula", round(cj, 4), "| synthetic spearman", round(s["spearman_gc_in"], 3),
          "permuted mean", round(float(sp_perm), 3), "| rep J", round(s["rep_j_gc"], 3), "unrel J", s["unrel_j_gc"])
    assert s["spearman_gc_in"] > 0.3 and abs(sp_perm) < s["spearman_gc_in"] / 2
    print("SELFTEST PASS")


def main(argv):
    if argv and argv[0] == "--selftest":
        return selftest()
    root, outp = Path(argv[0]), argv[1]
    res = {"jobs": {}, "control": {}}
    Rs = {}
    for d in sorted(root.iterdir()):
        name = d.name
        if not d.is_dir() or not (name.startswith("L1") or name.startswith("g1")):
            continue
        wid = 1170 if "w_" in name[:4] else 1001
        L = load(d)
        if L is None:
            continue
        visits, gc, ca3 = L
        R = Rs.setdefault(wid, place_rates(wid))
        res["jobs"][name] = {"world": wid, **score_job(R, visits, gc, ca3)}
        res["control"][name] = score_job(R, visits, gc, ca3, rng=np.random.default_rng([41, int(name.split("_")[1])]))
    summ = {}
    for arm in ("L1", "g1"):
        for wsel, lab in ((None, "all"), (1001, "w1001"), (1170, "w1170")):
            names = [k for k, v in res["jobs"].items() if k.split("_")[0].rstrip("w") == arm and (wsel is None or v["world"] == wsel)]
            if names:
                summ[f"{arm}:{lab}"] = lines([res["jobs"][k] for k in names])
                summ[f"{arm}:{lab}:control"] = lines([res["control"][k] for k in names])
    res["summary"] = summ
    Path(outp).write_text(json.dumps(res, indent=1), encoding="utf-8")
    for k, v in summ.items():
        print(k, {x: v[x] for x in ("D1", "D2", "D2b", "D3", "D4", "D5", "D6")},
              "act", v["act_median"], "sim in/gc/ca3", v["sim_r_in"], v["sim_r_gc"], v["sim_r_ca3"], "rep/unrel/chance J", v["rep_j_gc"],
              v["unrel_j_gc"], v["unrel_chance_j"], "spearman", v["spearman_gc_in"], "d5/d1", v["act_day5_over_day1"])


if __name__ == "__main__":
    main(sys.argv[1:])
