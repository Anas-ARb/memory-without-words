"""CA2 lines C1 to C6 (Item 44b; audits/ca2_design_note.md section 3, measures fixed in audits/2026-11-11_item44b_declared.md).
Reads <job>/ca2_rec.npz written by `python -m a0.ca2 --ca2 job ...` (a0/ca2.py recorder). Per job, then mean +- SE over jobs.
  C1 lived wake rate: CA2 above CA1 and above CA3 (each difference > 2 SE).
  C2 drift: same-place pairs on consecutive days: CA1 r minus CA2 r > 2 SE.
  C3 time over context, within CA2: (same place, next day) r minus (other place, same day) r, mean + 2 SE < 0.10.
  C4 EC drive: day 4 and 5 probes, CA2 spikes with EC and ELI -> CA2 off over intact, mean + 2 SE <= 0.30.
  C5 CA1 place spared: CA1 place specificity (same-place r minus other-place r over the day 4 and 5 probes) with CA2 -> CA1 off
     minus intact, |mean| <= 2 SE (no change shown) AND the specificity with CA2 off stays > 0 by 2 SE.
  C6 event identity: lived pairs at the same place with different event sets: (1 - r) in CA2 minus (1 - r) in CA1 > 2 SE.
  C7 replay lead: not measured in this build (declared).
    python -m a0.ca2_score <out json> <job dir> [<job dir> ...]
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np


def pr(a, b):
    a, b = a.astype(float), b.astype(float)
    a, b = a - a.mean(), b - b.mean()
    d = math.sqrt(float((a * a).sum() * (b * b).sum()))
    return float((a * b).sum() / d) if d > 0 else float("nan")


def mean_ok(x):
    x = [v for v in x if v is not None and np.isfinite(v)]
    return float(np.mean(x)) if x else None


def ms(x):
    x = [v for v in x if v is not None and np.isfinite(v)]
    if not x:
        return None
    m = float(np.mean(x))
    se = float(np.std(x, ddof=1) / math.sqrt(len(x))) if len(x) > 1 else float("nan")
    return [round(m, 4), round(se, 4), len(x)]


def job(d):
    z = np.load(Path(d) / "ca2_rec.npz")
    meta = json.loads(str(z["meta"]))
    V = meta["visits"]
    L = {k: z[f"lived_{k}"] for k in ("ca2", "ca1", "ca3")}
    sec = sum(v["ms"] for v in V) / 1000.0
    o = {f"hz_{k}": float(a.sum() / (a.shape[1] * sec)) for k, a in L.items()}
    n = len(V)
    c2, c1, c3, c6a, c6b = [], [], [], [], []
    for i in range(n):
        for j in range(i + 1, n):
            vi, vj = V[i], V[j]
            same_p = vi["place"] == vj["place"]
            if same_p and vj["day"] == vi["day"] + 1 and sorted(vi["groups"]) == sorted(vj["groups"]):
                c2.append((pr(L["ca1"][i], L["ca1"][j]), pr(L["ca2"][i], L["ca2"][j])))
                c3.append(("next", pr(L["ca2"][i], L["ca2"][j])))
            if not same_p and vj["day"] == vi["day"]:
                c3.append(("other", pr(L["ca2"][i], L["ca2"][j])))
            if same_p and vi["day"] == vj["day"] and sorted(vi["groups"]) != sorted(vj["groups"]):
                c6a.append(1 - pr(L["ca2"][i], L["ca2"][j]))
                c6b.append(1 - pr(L["ca1"][i], L["ca1"][j]))
    o["c2_ca1_minus_ca2"] = mean_ok([a - b for a, b in c2])
    o["c2_n"] = len(c2)
    nx, ot = mean_ok([r for t, r in c3 if t == "next"]), mean_ok([r for t, r in c3 if t == "other"])
    o["c3_next_minus_other"] = (nx - ot) if nx is not None and ot is not None else None
    o["c3_r_next"], o["c3_r_other"] = nx, ot
    o["c6_ca2_minus_ca1"] = mean_ok([a - b for a, b in zip(c6a, c6b)])
    o["c6_n"] = len(c6a)
    P = meta["probe_visits"]
    if len(P):
        o["c4_ratio"] = float(z["no_ec_ca2"].sum() / max(1, z["intact_ca2"].sum()))

        def spec(a):
            s, d_ = [], []
            for i in range(len(P)):
                for j in range(i + 1, len(P)):
                    (s if P[i]["place"] == P[j]["place"] else d_).append(pr(a[i], a[j]))
            ss, dd = mean_ok(s), mean_ok(d_)
            return (ss - dd) if ss is not None and dd is not None else None
        on, off = spec(z["intact_ca1"]), spec(z["no_ca2_ca1_ca1"])
        o["c5_spec_on"], o["c5_spec_off"] = on, off
        o["c5_off_minus_on"] = (off - on) if on is not None and off is not None else None
    return o


def score(outp, dirs):
    J = {Path(d).name: job(d) for d in dirs}
    js = list(J.values())
    S = {k: ms([j.get(k) for j in js]) for k in sorted({k for j in js for k in j})}
    d21 = ms([j["hz_ca2"] - j["hz_ca1"] for j in js])
    d23 = ms([j["hz_ca2"] - j["hz_ca3"] for j in js])
    S["c1_ca2_minus_ca1"], S["c1_ca2_minus_ca3"] = d21, d23
    gt = lambda m: bool(m and m[0] > 2 * m[1])  # noqa: E731
    lines = {"C1": gt(d21) and gt(d23), "C2": gt(S.get("c2_ca1_minus_ca2")),
             "C3": bool(S.get("c3_next_minus_other") and S["c3_next_minus_other"][0] + 2 * S["c3_next_minus_other"][1] < 0.10),
             "C4": bool(S.get("c4_ratio") and S["c4_ratio"][0] + 2 * S["c4_ratio"][1] <= 0.30),
             "C5": bool(S.get("c5_off_minus_on") and abs(S["c5_off_minus_on"][0]) <= 2 * S["c5_off_minus_on"][1]
                        and S.get("c5_spec_off") and S["c5_spec_off"][0] > 2 * S["c5_spec_off"][1]),
             "C6": gt(S.get("c6_ca2_minus_ca1")), "C7": False}
    lines["n_pass_C1_C7"] = int(sum(lines[k] for k in ("C1", "C2", "C3", "C4", "C5", "C6", "C7")))
    res = {"jobs": J, "summary": S, "lines": lines, "note": "C7 not measured in this build (declared); counts as not passed"}
    Path(outp).write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({"lines": lines, "summary": S}, indent=1))
    return res


if __name__ == "__main__":
    score(sys.argv[1], sys.argv[2:])
