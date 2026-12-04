"""Identity tests 1b proper (few-ms coincidence) and the anti-tag with controls (owner 2026-11-07, audits/2026-11-07_id1bms_antitag_result.md). Read-only on w1c logs.
Needs the per-raise dump first: python -m a0.local_est w1c <seed>, for each seed.
    python -m a0.id1bms [folder, default w1c] [seeds, default 115,116,117]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0.id1b import auc  # noqa: E402
from a0.id2_3a import event_hours  # noqa: E402

FOLDER = sys.argv[1] if len(sys.argv) > 1 else "w1c"
SEEDS = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else "115,116,117").split(",")]
WORLD = int(sys.argv[3]) if len(sys.argv) > 3 else 1001
SUF = sys.argv[4] if len(sys.argv) > 4 else ""
TAG = f"r6a_q10_q5_q6_a36_cfg66_w{WORLD}_d5_pc1_rp_il_tcs3_nzig_c30_cap12{SUF}"
TEST_SEEDS = (116, 117)
PLAT_MS = 300.0


def one(seed):
    base = ROOT / "results" / FOLDER
    xt = "" if (WORLD == 1001 and not SUF) else f"_w{WORLD}{SUF}"
    d = np.load(base / f"local_est_raises{xt}_s{seed}.npz")
    k = json.loads((base / f"{TAG}_s{seed}_keep.json").read_text(encoding="utf-8"))
    run = json.loads((base / f"{TAG}_s{seed}_run.json").read_text(encoding="utf-8"))
    ens = [np.asarray(e) for e in (k["ens"] or run["ev_ensembles"])]
    log = run["d36a"]["log"]
    th = event_hours(k, WORLD)
    hit = [{int(g["g"]): set(ens[int(g["g"])][np.asarray(g["hit"], bool)].tolist()) for g in rec["groups"]} for rec in log]
    cat, ev, pre, post, day = d["cat"], d["ev"].astype(np.int64), d["pre"].astype(np.int64), d["post"].astype(np.int64), d["day"].astype(np.int64)
    own = cat == "same_memory_core"
    negs = {"same_visit": cat == "same_visit_memory", "across_visits": (cat == "own_other_place") | (cat == "other_core")}
    out = {"seed": seed, "n": {"own": int(own.sum()), **{q: int(m.sum()) for q, m in negs.items()}}}

    # 1b proper (only when the coincidence logger was on)
    has_c = "wwp" in d.files
    wp = d["wwp"].astype(float) if has_c else None
    meas = {}
    for W in ((5, 10) if has_c else ()):
        f = d[f"wc{W}"] / np.maximum(wp, 1.0)
        meas[f"c{W}"] = d[f"wc{W}"].astype(float)
        meas[f"share{W}"] = f
        meas[f"excess{W}"] = f - d[f"wcov{W}"] / PLAT_MS
    out["1b"] = None if not has_c else {"auc": {q: {mk: round(auc(mv[own], mv[m]), 3) for mk, mv in meas.items()} for q, m in negs.items()},
                 "cov5_median_ms": float(np.median(d["wcov5"])), "cov10_median_ms": float(np.median(d["wcov10"])),
                 "share5_median_own_other": [round(float(np.median(meas["share5"][own])), 3), round(float(np.median(meas["share5"][negs["same_visit"]])), 3)]}

    # anti-tag scores: plateaus of the pre cell before this event, for a memory other than (diff), the same as (same), or any of the post's memories
    plat = {}
    for j, hs in enumerate(hit):
        for g, cells in hs.items():
            for c in cells:
                plat.setdefault(c, []).append((j, g))
    pg = [{} for _ in hit]
    for j, hs in enumerate(hit):
        for g, cells in hs.items():
            for c in cells:
                pg[j].setdefault(c, set()).add(g)

    def scores(N):
        Ad, As, Aa = np.zeros(len(ev)), np.zeros(len(ev)), np.zeros(len(ev))
        for i, (e, p, q) in enumerate(zip(ev.tolist(), pre.tolist(), post.tolist())):
            G = pg[e].get(q, set())
            for j, g in plat.get(p, ()):
                if j < e:
                    w = np.exp(-(th[e] - th[j]) / N)
                    Aa[i] += w
                    if g in G:
                        As[i] += w
                    else:
                        Ad[i] += w
        return Ad, As, Aa

    at = {}
    for N in (1.0, 3.0, 6.0, 12.0, 24.0, 48.0, 120.0):
        Ad, As, Aa = scores(N)
        r = {q: round(auc(Ad[m], Ad[own]), 3) for q, m in negs.items()}
        r["label_free_own_blocked"] = round(float((Aa[own] >= 0.5).mean()), 3)        # reported curve (amendment after seed 115), not a line
        r["label_free_false_blocked"] = round(float((Aa[negs['across_visits']] >= 0.5).mean()), 3)
        r["label_free_same_visit_blocked"] = round(float((Aa[negs['same_visit']] >= 0.5).mean()), 3)
        if N == 3.0:
            neg = negs["across_visits"]
            num = den = 0.0                              # (a) within-window matching
            for e in np.unique(ev):
                o, n_ = own & (ev == e), neg & (ev == e)
                if o.sum() and n_.sum():
                    a_ = auc(Ad[n_], Ad[o])
                    w_ = float(o.sum() * n_.sum())
                    num += a_ * w_
                    den += w_
            r["a_window_matched"] = round(num / den, 3) if den else None
            r["b_label_free_auc"] = round(auc(Aa[neg], Aa[own]), 3)
            r["b_own_blocked_at_0.5"] = round(float((Aa[own] >= 0.5).mean()), 3)
            r["b_own_with_same_memory_plateau_3h"] = round(float((As[own] >= 0.5).mean()), 3)
            r["b_false_blocked_at_0.5"] = round(float((Aa[neg] >= 0.5).mean()), 3)
            byday = {}
            for dd in (2, 3, 4, 5):
                o, n_ = own & (day == dd), neg & (day == dd)
                byday[str(dd)] = {"auc": round(auc(Ad[n_], Ad[o]), 3) if o.sum() and n_.sum() else None, "n_own": int(o.sum()), "n_false": int(n_.sum())}
            r["c_by_day"] = byday
            elig = [v["auc"] for v in byday.values() if v["n_own"] >= 100 and v["n_false"] >= 100 and v["auc"] is not None]
            r["pass"] = {"primary": r["across_visits"] >= 0.6, "a": (r["a_window_matched"] or 0) >= 0.6,
                         "b": r["b_label_free_auc"] >= 0.6 and r["b_own_blocked_at_0.5"] <= 0.20, "c": all(a_ >= 0.5 for a_ in elig)}
        at[f"N{int(N)}h"] = r
    out["antitag"] = at
    return out


def main():
    rows = [one(s) for s in SEEDS]
    b1 = [r for r in rows]
    best = {}
    for r in b1:
        for mk, v in ((r["1b"] or {}).get("auc", {}).get("same_visit", {})).items():
            best.setdefault(mk, []).append(v)
    surv_1b = any(sum(1 for v in vals if v >= 0.6) >= 2 for vals in best.values())
    test = [r for r in rows if r["seed"] in TEST_SEEDS]
    surv_at = bool(test) and len(test) == len(TEST_SEEDS) and all(all(r["antitag"]["N3h"]["pass"].values()) for r in test)
    res = {"folder": FOLDER, "seeds": rows, "1b_survives": surv_1b, "antitag_survives": surv_at}
    (ROOT / "results" / FOLDER / f"id1bms_w{WORLD}{SUF}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
