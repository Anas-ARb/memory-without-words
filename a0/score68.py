"""Item 68 scorer (audits/2026-11-20_item68A_declared.md, 2026-11-20_item68B_declared.md). 0 EUR, PC.
    python -m a0.score68 <out json> [wave dir, default results/i68a_cloud/results/i68a]
Phase A identity vs wave 3 (Item 67e); Phase B: presynaptically normalised Hebbian cortex-like layer on replay events, gap filling,
guard with filling, salience (high vs neutral).
"""
from __future__ import annotations

import glob
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

OUT = sys.argv[1]
ROOT = Path(__file__).resolve().parents[1]
WD = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "results" / "i68a_cloud" / "results" / "i68a"
W3 = ROOT / "results" / "i67e_cloud" / "results" / "i67e"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score67", "/dev/null", "/dev/null"]
from a0 import score67 as S  # noqa: E402

THETA = 0.5
EV_CUE = True                                            # official (declared): replay events include the cue cells; False = supplementary check (Item 68 report)
HIGH = ("bite", "danger")


def base_of(d):
    return glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]


def recset(y, base, A):
    s = y > base
    s[A] = True
    return s


def fill(X, Sset):
    """X: training events x cells (bool). Sset: bool cells. Returns added (bool)."""
    n_i = X.sum(0).astype(float)
    idx = np.flatnonzero(Sset)
    if len(idx) == 0 or len(X) == 0:
        return np.zeros_like(Sset)
    w = np.where(n_i[idx] > 0, 1.0 / np.maximum(n_i[idx], 1), 0.0)
    a = X[:, idx].astype(float) @ w                      # per event: sum over i in S active of 1/n_i
    h = (a @ X.astype(float)) / len(idx)                 # mean over i in S of n_ij / n_i
    return (h >= THETA) & ~Sset


def identity(w, s):
    d = WD / f"rm_{w}_{s}"
    d3 = W3 / f"rm_{w}_{s}"
    r = subprocess.run([sys.executable, "-m", "a0.arm_cmp", str(d3), str(d)], capture_output=True, text=True, cwd=ROOT)
    try:
        cmp = json.loads(r.stdout)
    except Exception as e:                               # reported, never hidden
        cmp = {"arm_cmp_failed": str(e), "stderr": r.stderr[-500:]}
    j = json.loads(Path(base_of(d) + ".json").read_text(encoding="utf-8"))
    j3 = json.loads(Path(base_of(d3) + ".json").read_text(encoding="utf-8"))
    same_cue = j["cue30"] == j3["cue30"] and j["pc1"] == j3["pc1"]
    return {"arm_cmp": cmp, "cue30_and_pc1_json_equal_wave3": same_cue}


def seed(w, s):
    d = WD / f"rm_{w}_{s}"
    b = base_of(d)
    z = np.load(b + "_keep.npz")
    k = json.loads(Path(b + "_keep.json").read_text(encoding="utf-8"))
    j = json.loads(Path(b + ".json").read_text(encoding="utf-8"))
    rz = np.load(b + "_keep_replay.npz")
    rm = json.loads(Path(b + "_keep_replay.json").read_text(encoding="utf-8"))
    rg = j["cue30"]["rgate"]
    n = len(rz["base_lo_1"])
    ev, tag = [], []                                     # replay events and their hold-out keys
    trials = []
    for i, m in enumerate(k["meta"]):                    # cue trials: final counts and baseline as recorded in keep (stage 2 where fired)
        A, B, core = (z[f"c{i}_{q}"].astype(np.int64) for q in ("A", "B", "core"))
        y, base = z[f"c{i}_y"].astype(np.int64), z[f"c{i}_base"].astype(np.int64)
        R = recset(y, base, A)
        ev.append(R if EV_CUE else (y > base))
        tag.append(("cue", m["memory"], m["f"], m["rep"]))
        trials.append({"memory": m["memory"], "f": m["f"], "rep": m["rep"], "A": A, "B": B, "core": core, "R": R, "high": True})
    for jx, nm in enumerate(rm["neutral"]):
        if "skipped" in nm:
            continue
        A, B, core = (rz[f"n{jx}_{q}"].astype(np.int64) for q in ("A", "B", "core"))
        dr = f"{nm['drive']:g}"
        if nm["fire"]:
            y, base = rz[f"n{jx}_y2"].astype(np.int64), rz[f"base_on_{dr}"].astype(np.int64)
        else:
            y, base = rz[f"n{jx}_y1"].astype(np.int64), rz[f"base_lo_{dr}"].astype(np.int64)
        R = recset(y, base, A)
        name = f"{nm['group']}@{nm['P']}"
        ev.append(R if EV_CUE else (y > base))
        tag.append(("cue", name, nm["f"], nm["rep"]))
        trials.append({"memory": name, "f": nm["f"], "rep": nm["rep"], "A": A, "B": B, "core": core, "R": R, "high": False})
    qcnt = {}
    for Q, v in rg["place"].items():
        if v["fire"]:
            y, base = rz[f"q{Q}_y2"].astype(np.int64), rz["base_on_1"].astype(np.int64)
        else:
            y, base = rz[f"q{Q}_y1"].astype(np.int64), rz["base_lo_1"].astype(np.int64)
        R = recset(y, base, np.zeros(0, np.int64))
        ev.append(R)
        tag.append(("place", Q))
        qcnt[Q] = (y, R)
    X = np.stack(ev)
    res = {"n_cells": n, "n_events": len(ev), "neutral": sorted({t["memory"] for t in trials if not t["high"]})}
    per = {}
    added_core = added_all = 0
    for t in trials:
        keep = np.array([tg != ("cue", t["memory"], t["f"], t["rep"]) for tg in tag])
        add = fill(X[keep], t["R"])
        F = t["R"] | add
        inc = np.zeros(n, bool)
        inc[t["core"]] = True
        cue = np.zeros(n, bool)
        cue[t["A"]] = True
        g_rec, f_rec = float(t["R"][t["B"]].mean()), float(F[t["B"]].mean())
        act = F & ~cue
        inside, false = int((inc & (act | cue)).sum()), int((~inc & act).sum())
        if t["high"]:
            added_core += int((add & inc).sum())
            added_all += int(add.sum())
        per.setdefault(t["memory"], []).append({"gated": g_rec, "filled": f_rec, "strict": inside / max(1, inside + false), "n_added": int(add.sum())})
    mems = {m: {q: float(np.mean([x[q] for x in v])) for q in ("gated", "filled", "strict", "n_added")} for m, v in per.items()}
    hi = [mems[m] for m in HIGH if m in mems]
    res["memories"] = {m: {q: round(x, 4) for q, x in v.items()} for m, v in mems.items()}
    res["gated_recall"] = float(np.mean([x["gated"] for x in hi]))
    res["filled_recall"] = float(np.mean([x["filled"] for x in hi]))
    res["filled_strict"] = float(np.mean([x["strict"] for x in hi]))
    res["gain"] = res["filled_recall"] - res["gated_recall"]
    res["meets_1"] = res["gain"] >= 0.05 and res["filled_strict"] >= 0.88
    res["added_core_share"] = (added_core / added_all) if added_all else None
    res["added_cells_total"] = added_all
    res["meets_2"] = bool(added_all) and added_core / added_all >= 0.70
    neu = [mems[m] for m in res["neutral"]]
    res["salience_gain_diff"] = (float(np.mean([x["filled"] - x["gated"] for x in hi])) - float(np.mean([x["filled"] - x["gated"] for x in neu]))) if neu else None
    res["salience_filled_diff"] = (res["filled_recall"] - float(np.mean([x["filled"] for x in neu]))) if neu else None
    _, _, il, iltag = S.S7.RUNS[(w, s)]
    ilj = json.loads((il / f"r6a_q10_q5_q6_a36_{iltag}_s{s}.json").read_text(encoding="utf-8"))
    g2, g2n = {}, {}
    for name in HIGH:
        core = np.asarray(sorted(k["ref"][f"{gidx(name)}_{tp(name)}"]), np.int64)      # CA3-local reference core
        vals, vals0 = [], []
        for Q in rg["core_Q_final"][name]:               # the memory's wrong places (as Item 67)
            y, R = qcnt[Q]
            keep = np.array([tg != ("place", Q) for tg in tag])
            add = fill(X[keep], R)
            vals.append(float((y[core] + add[core]).mean()))
            vals0.append(float(y[core].mean()))
        ilm = float(np.median(list([x for x in ilj["pc1"]["rows"] if x["group"] == name and x["f"] == 0.0][0]["core_Q"].values())))
        g2[name] = round(float(np.median(vals)) / ilm, 3)
        g2n[name] = round(float(np.median(vals0)) / ilm, 3)                           # check: must equal the Item 67e G2 (no filling)
    res["G2_filled"] = g2
    res["G2_no_fill_check"] = g2n
    return res


def gidx(name):
    from cpm import world as W
    return W.GROUPS.index(name)


def tp(name):
    from a0 import cue30 as C
    return C.TEST[name]


def main():
    out = {"phase_A_identity": {}, "seeds": {}}
    for w, s in S.SEEDS:
        key = f"w{w}_s{s}"
        out["phase_A_identity"][key] = identity(w, s)
        out["seeds"][key] = seed(w, s)
    sd = out["seeds"]
    n1 = sum(v["meets_1"] for v in sd.values())
    n2 = sum(v["meets_2"] for v in sd.values())
    g2v = [x for v in sd.values() for x in v["G2_filled"].values()]
    n3 = sum(x <= 1.25 for x in g2v)
    sal = [v["salience_gain_diff"] for v in sd.values() if v["salience_gain_diff"] is not None]
    out["gap_line"] = {"c1_seeds": n1, "c2_seeds": n2, "c3_within": n3, "c3_of": len(g2v),
                       "pass": n1 >= 4 and n2 >= 4 and n3 == len(g2v) == 10}
    out["salience"] = {"mean_gain_diff": float(np.mean(sal)) if sal else None, "n_seeds": len(sal), "met": bool(sal) and float(np.mean(sal)) >= 0.05}
    out["predictions"] = {"P2_c1": n1 >= 4, "P3_c2": n2 >= 4, "P4_salience": out["salience"]["met"], "P5_guard": n3 == len(g2v) == 10}
    Path(OUT).write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
