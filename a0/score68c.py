"""Item 68c (audits/2026-11-20_item68c_declared.md): replay-count sensitivity of the Item 68 cortex-like layer. 0 EUR, PC.
    python -m a0.score68c <out json>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

OUT = sys.argv[1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score68", "/dev/null"]
from a0 import score68 as M  # noqa: E402

S = M.S
KS = (1, 2, 4, 8)


def load(w, s):
    d = M.WD / f"rm_{w}_{s}"
    b = M.base_of(d)
    z = np.load(b + "_keep.npz")
    k = json.loads(Path(b + "_keep.json").read_text(encoding="utf-8"))
    j = json.loads(Path(b + ".json").read_text(encoding="utf-8"))
    rz = np.load(b + "_keep_replay.npz")
    rm = json.loads(Path(b + "_keep_replay.json").read_text(encoding="utf-8"))
    rg = j["cue30"]["rgate"]
    n = len(rz["base_lo_1"])
    ev = []                                              # dicts: kind, memory, f, rep, order, R
    for i, m in enumerate(k["meta"]):
        A, B, core = (z[f"c{i}_{q}"].astype(np.int64) for q in ("A", "B", "core"))
        y, base = z[f"c{i}_y"].astype(np.int64), z[f"c{i}_base"].astype(np.int64)
        ev.append({"kind": "cue", "memory": m["memory"], "f": m["f"], "rep": m["rep"], "A": A, "B": B, "core": core,
                   "R": M.recset(y, base, A), "high": True})
    for jx, nm in enumerate(rm["neutral"]):
        if "skipped" in nm:
            continue
        A, B, core = (rz[f"n{jx}_{q}"].astype(np.int64) for q in ("A", "B", "core"))
        dr = f"{nm['drive']:g}"
        y, base = ((rz[f"n{jx}_y2"], rz[f"base_on_{dr}"]) if nm["fire"] else (rz[f"n{jx}_y1"], rz[f"base_lo_{dr}"]))
        y, base = y.astype(np.int64), base.astype(np.int64)
        ev.append({"kind": "cue", "memory": f"{nm['group']}@{nm['P']}", "f": nm["f"], "rep": nm["rep"], "A": A, "B": B, "core": core,
                   "R": M.recset(y, base, A), "high": False})
    for Q, v in rg["place"].items():
        y, base = ((rz[f"q{Q}_y2"], rz["base_on_1"]) if v["fire"] else (rz[f"q{Q}_y1"], rz["base_lo_1"]))
        y = y.astype(np.int64)
        ev.append({"kind": "place", "Q": Q, "y": y, "R": M.recset(y, base.astype(np.int64), np.zeros(0, np.int64))})
    return k, rg, n, ev


def train_set(ev, mem, k, hold=None, drop_place=None, no_place=False):
    own = [e for e in ev if e["kind"] == "cue" and e["memory"] == mem and (hold is None or (e["f"], e["rep"]) != hold)][:k]
    other = [e for e in ev if e["kind"] == "cue" and e["memory"] != mem]
    pl = [] if no_place else [e for e in ev if e["kind"] == "place" and e["Q"] != drop_place]
    return np.stack([e["R"] for e in own + other + pl])


def score_seed(w, s, k_, no_place=False):
    kj, rg, n, ev = load(w, s)
    per = {}
    ac = aa = 0
    for t in [e for e in ev if e["kind"] == "cue"]:
        X = train_set(ev, t["memory"], k_, hold=(t["f"], t["rep"]), no_place=no_place)
        add = M.fill(X, t["R"])
        F = t["R"] | add
        inc = np.zeros(n, bool)
        inc[t["core"]] = True
        cue = np.zeros(n, bool)
        cue[t["A"]] = True
        act = F & ~cue
        inside, false = int((inc & (act | cue)).sum()), int((~inc & act).sum())
        if t["high"]:
            ac += int((add & inc).sum())
            aa += int(add.sum())
        per.setdefault(t["memory"], []).append({"gated": float(t["R"][t["B"]].mean()), "filled": float(F[t["B"]].mean()),
                                                "strict": inside / max(1, inside + false)})
    mems = {m: {q: float(np.mean([x[q] for x in v])) for q in ("gated", "filled", "strict")} for m, v in per.items()}
    hi = [mems[m] for m in M.HIGH]
    neu = [v for m, v in mems.items() if m not in M.HIGH]
    out = {"gated": float(np.mean([x["gated"] for x in hi])), "filled": float(np.mean([x["filled"] for x in hi])),
           "strict": float(np.mean([x["strict"] for x in hi])), "added_core_share": ac / aa if aa else None, "added_total": aa,
           "neutral_filled_strict": float(np.mean([x["strict"] for x in neu])) if neu else None,
           "neutral": {m: {q: round(x, 4) for q, x in v.items()} for m, v in mems.items() if m not in M.HIGH}}
    out["gain"] = out["filled"] - out["gated"]
    _, _, il, iltag = S.S7.RUNS[(w, s)]
    ilj = json.loads((il / f"r6a_q10_q5_q6_a36_{iltag}_s{s}.json").read_text(encoding="utf-8"))
    places = {e["Q"]: e for e in ev if e["kind"] == "place"}
    g2 = {}
    for name in M.HIGH:
        core = np.asarray(sorted(kj["ref"][f"{M.gidx(name)}_{M.tp(name)}"]), np.int64)
        vals = []
        for Q in rg["core_Q_final"][name]:
            X = train_set(ev, name, k_, drop_place=Q, no_place=no_place)
            add = M.fill(X, places[Q]["R"])
            vals.append(float((places[Q]["y"][core] + add[core]).mean()))
        ilm = float(np.median(list([x for x in ilj["pc1"]["rows"] if x["group"] == name and x["f"] == 0.0][0]["core_Q"].values())))
        g2[name] = round(float(np.median(vals)) / ilm, 3)
    out["G2_filled"] = g2
    out["meets_gain_strict_015"] = out["gain"] >= 0.15 and out["strict"] >= 0.88
    out["meets_added"] = bool(aa) and ac / aa >= 0.70
    return out


def main():
    res = {"k": {}, "k2_no_place_reported_only": {}}
    for k_ in KS:
        res["k"][str(k_)] = {f"w{w}_s{s}": score_seed(w, s, k_) for w, s in S.SEEDS}
    res["k2_no_place_reported_only"] = {f"w{w}_s{s}": score_seed(w, s, 2, no_place=True) for w, s in S.SEEDS}
    k2 = res["k"]["2"]
    n1 = sum(v["meets_gain_strict_015"] for v in k2.values())
    n2 = sum(v["meets_added"] for v in k2.values())
    g2v = [x for v in k2.values() for x in v["G2_filled"].values()]
    n3 = sum(x <= 1.25 for x in g2v)
    res["line_k2"] = {"gain_strict_seeds": n1, "added_seeds": n2, "g2_within": n3, "g2_of": len(g2v), "pass": n1 >= 4 and n2 >= 4 and n3 == len(g2v) == 10}
    k1 = res["k"]["1"]
    res["predictions"] = {"P1_k2_line": res["line_k2"]["pass"], "P2_k1_gain_ge_010_4of5": sum(v["gain"] >= 0.10 for v in k1.values()) >= 4,
                          "P3_neutral_strict_lt_080_3of5_k2": sum((v["neutral_filled_strict"] or 1.0) < 0.80 for v in k2.values()) >= 3}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
