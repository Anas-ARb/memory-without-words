"""FC evaluation (DEVIATIONS FC, owner 2026-11-07). Reads results/fcheck/fc_g66 and fc_g1. Decision rule fixed in DEVIATIONS before the run.
    python -m a0.fcheck_eval
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import r34_eval as E  # noqa: E402

D = ROOT / "results" / "fcheck"
ALLOWED = 23
MEASURES = ("dose", "w_a", "n_a", "e_recv", "i_recv", "w4", "w4_ratio", "strong_in", "s3_in", "ec_here", "ec_best", "v_rest", "theta", "life_hz", "base_spk")


def auc(a, b):
    """P(a > b), ties half; a and b are 1-d."""
    if not len(a) or not len(b):
        return None
    x = np.concatenate([a, b])
    _, inv, cnt = np.unique(x, return_inverse=True, return_counts=True)
    cum = np.cumsum(cnt)
    rank = (cum - (cnt - 1) / 2.0)[inv]
    return float((rank[: len(a)].sum() - len(a) * (len(a) + 1) / 2.0) / (len(a) * len(b)))


def load(cf):
    z = np.load(D / f"fc_{cf}.npz")
    m = json.loads((D / f"fc_{cf}.json").read_text(encoding="utf-8"))
    return z, m


def cue(z, i):
    return {k: z[f"c{i}_{k}"] for k in ("y", "base", "A", "B", "core", "dose", "w_a", "n_a", "e_recv", "i_recv")}


def table(z, c, P):
    places = z["s_places"].tolist()
    ec = z["s_ec_drive"]
    t = {"dose": c["dose"], "w_a": c["w_a"], "n_a": c["n_a"], "e_recv": c["e_recv"], "i_recv": c["i_recv"], "w4": z["s_w4"], "w4_ratio": z["s_w4"] / np.maximum(z["s_w4_0"], 1e-9),
         "strong_in": z["s_strong_in"], "s3_in": z["s_s3_in"], "ec_here": ec[places.index(P)], "ec_best": ec.max(0), "v_rest": z["s_v_rest"], "theta": z["s_theta"] if len(z["s_theta"]) == len(c["y"]) else np.zeros(len(c["y"])),
         "life_hz": z["s_life_spikes"] / float(z["s_sim_s"]), "base_spk": c["base"]}
    return {k: np.asarray(v, float) for k, v in t.items()}


def groups(c):
    n = len(c["y"])
    B, core = np.zeros(n, bool), np.zeros(n, bool)
    B[c["B"]] = True
    core[c["core"]] = True
    return {"true_fired": B & (c["y"] > c["base"]), "true_silent": B & ~(c["y"] > c["base"]), "false": ~core & (c["y"] > 0), "silent_noncore": ~core & (c["y"] == 0)}


def classify(cells, g, P, ref, ens):
    """Priority order; one class per cell."""
    own_other, other_same, other_other = set(), set(), set()
    for k, v in ref.items():
        kg, kp = (int(x) for x in k.split("_"))
        if kg == g and kp == P:
            continue
        (own_other if kg == g else other_same if kp == P else other_other).update(v)
    own_ens = set(ens[g])
    any_ens = set().union(*[set(e) for e in ens])
    out = dict.fromkeys(("own_memory_other_place", "other_memory_same_place", "other_memory_other_place", "own_ensemble_no_core", "other_ensemble_no_core", "no_memory"), 0)
    for x in cells.tolist():
        k = "own_memory_other_place" if x in own_other else "other_memory_same_place" if x in other_same else "other_memory_other_place" if x in other_other else "own_ensemble_no_core" if x in own_ens else "other_ensemble_no_core" if x in any_ens else "no_memory"
        out[k] += 1
    return out


def top_cores(cells, silent, ref):
    a, b = set(cells.tolist()), set(silent.tolist())
    rows = []
    for k, v in ref.items():
        s = set(v)
        rows.append({"core": k, "n": len(s), "false_in": len(a & s), "share_false": round(len(a & s) / max(1, len(a)), 3), "share_silent": round(len(b & s) / max(1, len(b)), 4)})
    return sorted(rows, key=lambda r: -r["false_in"])[:6]


def threshold(t, c):
    res = {}
    n = len(c["y"])
    core = np.zeros(n, bool)
    core[c["core"]] = True
    B = c["B"]
    for k in ("dose", "w_a"):
        v = t[k]
        th = float(np.sort(v[B])[len(B) // 2])       # 50% of the uncued core at or over it
        res[k] = {"th": round(th, 2), "core_over": round(float((v[B] >= th).mean()), 3), "noncore_over": int(((v >= th) & ~core).sum())}
    return res


def arm(cf, dr):
    z, m = load(cf)
    idx = [i for i, x in enumerate(m["meta"]) if x["drive"] == dr]
    rows = []
    for i in idx:
        x, c = m["meta"][i], cue(z, i)
        t, gr = table(z, c, x["P"]), groups(c)
        row = {"memory": x["memory"], "rep": x["rep"], "n": {k: int(v.sum()) for k, v in gr.items()}, "false_spontaneous": int((gr["false"] & (c["base"] > 0)).sum()), "false_above_base": int((gr["false"] & (c["y"] > c["base"])).sum()),
               "median": {k: {g: round(float(np.median(t[k][v])), 3) if v.any() else None for g, v in gr.items()} for k in MEASURES},
               "mean": {k: {g: round(float(np.mean(t[k][v])), 3) if v.any() else None for g, v in gr.items()} for k in MEASURES},
               "auc_false_vs_silent": {k: auc(t[k][gr["false"]], t[k][gr["silent_noncore"]]) for k in MEASURES}, "auc_false_vs_truefired": {k: auc(t[k][gr["false"]], t[k][gr["true_fired"]]) for k in MEASURES},
               "threshold": threshold(t, c), "class": classify(np.nonzero(gr["false"])[0], x["g"], x["P"], m["ref"], m["ens"]), "class_silent": classify(np.nonzero(gr["silent_noncore"])[0], x["g"], x["P"], m["ref"], m["ens"]),
               "top_cores": top_cores(np.nonzero(gr["false"])[0], np.nonzero(gr["silent_noncore"])[0], m["ref"])}
        p = np.asarray(z["s_places"]).tolist().index(x["P"])
        best = z["s_ec_drive"].argmax(0)
        row["share_best_place_here"] = {g: round(float((best[v] == p).mean()), 3) if v.any() else None for g, v in gr.items()}
        rows.append(row)
    return rows


def overlap(dr):
    za, ma = load("g66")
    zb, mb = load("g1")
    out = []
    for i, x in enumerate(ma["meta"]):
        if x["drive"] != dr:
            continue
        j = next(q for q, y in enumerate(mb["meta"]) if y == x)
        a, b = groups(cue(za, i))["false"], groups(cue(zb, j))["false"]
        out.append({"memory": x["memory"], "rep": x["rep"], "g66": int(a.sum()), "g1": int(b.sum()), "both": int((a & b).sum())})
    return out


def identity(cf, tag):
    """All 48 cue30 rows against the R34 job of the same arm."""
    a = json.loads((D / f"r6a_q10_q5_q6_a36_{tag}.json").read_text(encoding="utf-8"))["cue30"]["rows"]
    b = json.loads((E.D / f"r6a_q10_q5_q6_a36_{tag}.json").read_text(encoding="utf-8"))["cue30"]["rows"]
    return {"rows": len(a), "equal": sum(x == y for x, y in zip(a, b)), "same_length": len(a) == len(b)}


def main():
    res = {"identity": {}}
    for cf, k in (("cfg66", "g66"), ("cfg1", "g1")):
        res["identity"][k] = identity(cf, f"{cf}_{E.TAG}_c30_cap8_s115")
    for k in ("g66", "g1"):
        res[k] = {str(dr): arm(k, dr) for dr in (0.75, 1.0)}
    res["overlap"] = {str(dr): overlap(dr) for dr in (0.75, 1.0)}
    g = res["g66"]["0.75"]
    best = [min(r["threshold"]["dose"]["noncore_over"], r["threshold"]["w_a"]["noncore_over"]) for r in g]
    res["decision"] = {"allowed": ALLOWED, "noncore_over_better_threshold_by_cue": best, "mean": float(np.mean(best)), "pattern_cannot_meet_target": bool(np.mean(best) > ALLOWED)}
    (D / "evaluate_fc.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({"identity": res["identity"], "decision": res["decision"], "overlap": res["overlap"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
