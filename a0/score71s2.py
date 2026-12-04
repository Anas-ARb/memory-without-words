"""Item 71 Stage 2 (audits/2026-11-23_item71s2_declared.md): update-a-memory lines U1, U2, U3 from the saved Stage 2 files. Light, read only.
    python -m a0.score71s2 <out json> [<root of the i71s2 results>]
Per seed: arm t (test) and arm c (control) folders t_<w>_<s>, c_<w>_<s>.
- M1 (bite@4, danger@1): recruited = mean over the cue trials of the share of uncued core cells above baseline (final stage); strict =
  core cells / all active cells (cue included), the Items 68 to 70 rule; G2 = median over wrong places of the core mean / IL median.
- M2 (arm t): the same recruited and strict from the M2 trial arrays (keys m{j}_*).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

OUT = sys.argv[1]
ROOT = Path(__file__).resolve().parents[1]
RES = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "results" / "i71s2_cloud" / "results" / "i71s2"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score68c", "/dev/null"]
from a0 import score68c as C  # noqa: E402

M, S = C.M, C.S
SEEDS = [(1170, 117), (1170, 119), (1001, 128)]


def strict_of(R, core, A, n):
    inc = np.zeros(n, bool)
    inc[core] = True
    cue = np.zeros(n, bool)
    cue[A] = True
    act = R & ~cue
    inside, false = int((inc & (act | cue)).sum()), int((~inc & act).sum())
    return inside / max(1, inside + false)


def m1(d, w, s):
    M.WD = d.parent
    kj, rg, n, ev = C.load(w, s) if d.name.startswith("rm_") else _load(d, w, s)
    out = {}
    for name in M.HIGH:
        tr = [e for e in ev if e["kind"] == "cue" and e["memory"] == name]
        out[name] = {"recruited": float(np.mean([e["R"][e["B"]].mean() for e in tr])),
                     "strict": float(np.mean([strict_of(e["R"], e["core"], e["A"], n) for e in tr])), "n": len(tr)}
        _, _, il, iltag = S.S7.RUNS[(w, s)]
        ilj = json.loads((il / f"r6a_q10_q5_q6_a36_{iltag}_s{s}.json").read_text(encoding="utf-8"))
        ilm = float(np.median(list([x for x in ilj["pc1"]["rows"] if x["group"] == name and x["f"] == 0.0][0]["core_Q"].values())))
        vals = list(rg["core_Q_final"][name].values())
        out[name]["G2"] = round(float(np.median(vals)) / ilm, 4)
    return out


def _load(d, w, s):
    """C.load reads <WD>/rm_<w>_<s>; the Stage 2 folders are named t_/c_: point a temporary name at them."""
    import glob
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    orig = M.base_of
    M.base_of = lambda _d: b
    try:
        return C.load(w, s)
    finally:
        M.base_of = orig


def m2(d):
    import glob
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    rz = np.load(b + "_keep_replay.npz")
    rm = json.loads(Path(b + "_keep_replay.json").read_text(encoding="utf-8"))
    j = json.loads(Path(b + ".json").read_text(encoding="utf-8"))
    n = len(rz["base_lo_1"])
    per, skipped = {}, []
    for jx, x in enumerate(rm.get("m2", [])):
        if "skipped" in x:
            skipped.append(x)
            continue
        A, B, core = (rz[f"m{jx}_{q}"].astype(np.int64) for q in ("A", "B", "core"))
        dr = f"{x['drive']:g}"
        y, base = ((rz[f"m{jx}_y2"], rz[f"base_on_{dr}"]) if x["fire"] else (rz[f"m{jx}_y1"], rz[f"base_lo_{dr}"]))
        R = M.recset(y.astype(np.int64), base.astype(np.int64), A)
        key = f"{x['group']}@{x['P']}"
        per.setdefault(key, {"salient": x.get("salient"), "m1": x.get("m1"), "rec": [], "strict": []})
        per[key]["rec"].append(float(R[B].mean()))
        per[key]["strict"].append(strict_of(R, core, A, n))
    res = {k: {"salient": v["salient"], "m1": v["m1"], "recruited": float(np.mean(v["rec"])), "strict": float(np.mean(v["strict"])), "n": len(v["rec"])} for k, v in per.items()}
    return {"m2_def": j["cue30"].get("m2_def"), "m2": res, "skipped": skipped}


def main():
    res = {"seeds": {}}
    for w, s in SEEDS:
        key = f"w{w}_s{s}"
        t, c = RES / f"t_{w}_{s}", RES / f"c_{w}_{s}"
        r = {}
        if t.exists():
            r["t_m1"] = m1(t, w, s)
            r["t_m2"] = m2(t)
        if c.exists():
            r["c_m1"] = m1(c, w, s)
            r["c_m2"] = m2(c)
        if "t_m1" in r and "c_m1" in r:
            u1 = {k: v["recruited"] >= (0.75 if v["salient"] else 0.60) for k, v in r["t_m2"]["m2"].items()}
            u2 = {k: r["t_m1"][k]["recruited"] >= r["c_m1"][k]["recruited"] - 0.05 and r["t_m1"][k]["strict"] >= 0.88 for k in M.HIGH}
            g2 = [r[a][k]["G2"] for a in ("t_m1", "c_m1") for k in M.HIGH]
            r["lines"] = {"U1": u1, "U2": u2, "U3_all_G2_le_125": all(x <= 1.25 for x in g2), "G2": g2,
                          "updated": bool(u1) and all(u1.values()) and all(u2.values()) and all(x <= 1.25 for x in g2)}
        res["seeds"][key] = r
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
