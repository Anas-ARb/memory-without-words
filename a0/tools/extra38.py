"""Item 38 extras (from extra36b.py): i38 vs i36b; W, cap, conservation summaries."""
import glob
import json
import pickle
import sys
from pathlib import Path

ROOT = Path("D:/PP/cell-place-memory-a0")
sys.path.insert(0, str(ROOT))
out = sys.argv[1]
sys.argv = sys.argv[:1]
import numpy as np  # noqa: E402
from a0 import mg12_eval as M, tc_eval as TE  # noqa: E402
from cpm import world as W  # noqa: E402

RES = ROOT / "results"
D36 = RES / "i38_cloud" / "results" / "i38"
D35 = RES / "i36b_cloud" / "results" / "i36b"
TAGW = {1001: "w1001_d5_pc1_rp_il_tcs3", 1170: "w1170_d5_pc1_rp_il_tcs3"}
JOBS = [("L1", 1001, s) for s in (119, 125, 126, 127, 128)] + [("L1w", 1170, s) for s in (116, 117, 119, 120)]


def world(wid):
    # safe: the project's own PC-built world files
    w = pickle.loads((RES / "worlds" / f"w{wid}.pkl").read_bytes())
    return [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]


VIS = {w: world(w) for w in (1001, 1170)}


def one(base, arm, wid, s):
    pre = arm if arm in ("L1", "L1w") else ("g1" if wid == 1001 else "g1w")
    d = base / f"{pre}_{s}"
    cf = "cfg66d50" if arm.startswith("L1") else "cfg1"
    run = glob.glob(str(d / f"*_{cf}_*_s{s}_run.json"))[0]
    R = json.load(open(run))
    rd = {x["day"]: x for x in R["rates"]}
    o = {"ca1_d2": rd[2]["ca1"], "ca1_d5": rd[5]["ca1"], "ca1i_d2": rd[2]["ca1i"], "ca1i_d5": rd[5]["ca1i"],
         "ca3_d5": rd[5]["ca3"]}
    o["ca1_ratio"] = o["ca1_d5"] / o["ca1_d2"]
    o["ca1i_ratio"] = o["ca1i_d5"] / o["ca1i_d2"]
    L = glob.glob(str(d / "*_ca1learn.json"))
    if L:
        o["learn"] = {k: v for k, v in json.load(open(L[0])).items() if k not in ("log_head", "update_median_W_by_window_last")}
    if cf == "cfg66d50":
        stem = Path(run).name[: -len("_run.json")]
        M.TAG = TAGW[wid]
        M.D = d
        suf = stem.split(f"{cf[2:] if False else 'cfg66d50'}_{M.TAG}")[1].split(f"_s{s}")[0]
        g = M.group(M.scores("cfg66d50", s, VIS[wid], suf), 0.75)
        o.update(recruited=g["recruited"], strict=g["precision_strict"], false_strict=g["false_strict"])
    return o


res = {}
for base, nm in ((D36, "i38"), (D35, "i36b")):
    for arm0, wid, s in JOBS:
        for arm in (arm0, "g1"):
            try:
                res[f"{nm}:{arm}:{wid}:{s}"] = one(base, arm, wid, s)
            except Exception as e:  # report, do not hide
                res[f"{nm}:{arm}:{wid}:{s}"] = {"error": repr(e)}
json.dump(res, open(out, "w"), indent=1, default=float)


def mean(xs):
    xs = [x for x in xs if x is not None]
    return round(float(np.mean(xs)), 4) if xs else None


summ = {}
for nm in ("i38", "i36b"):
    for a in ("L1", "g1"):
        rows = [v for k, v in res.items() if k.startswith(f"{nm}:{a}") and "error" not in v]
        s = {"n": len(rows)}
        for k in ("ca1_d2", "ca1_d5", "ca1_ratio", "ca1i_d2", "ca1i_d5", "ca1i_ratio", "recruited", "strict", "false_strict"):
            s[k] = mean([r.get(k) for r in rows])
        s["ca1_ratio_max"] = round(max(r["ca1_ratio"] for r in rows), 3) if rows else None
        s["ca1i_ratio_max"] = round(max(r["ca1i_ratio"] for r in rows), 3) if rows else None
        lw = [r["learn"] for r in rows if "learn" in r]
        if lw:
            s["plateaus"] = mean([x["plateaus"] for x in lw])
            s["n_potentiated"] = mean([x["n_potentiated"] for x in lw])
            s["frac_pot"] = mean([x["frac_W_above_1_01"] for x in lw])
            s["pot_W_median"] = mean([x["potentiated_W_median"] for x in lw])
            s["W_p99"] = mean([x["W_p5_p50_p95_p99_max"][3] for x in lw])
            s["W_max"] = round(max(x["W_p5_p50_p95_p99_max"][4] for x in lw), 3)
            s["n_set6"] = lw[0]["n_set6"]
        summ[f"{nm}:{a}"] = s
errs = {k: v["error"] for k, v in res.items() if "error" in v}
print(json.dumps({"summary": summ, "errors": errs}, indent=1))
pairs = [(k.split(":", 1)[1], res[k], res.get("i36b:" + k.split(":", 1)[1])) for k in res if k.startswith("i38:L1")]
for k, a, b in pairs:
    if b and "strict" in a and "strict" in b:
        print(k, "rec", round(a["recruited"], 3), round(b["recruited"], 3), "strict", round(a["strict"], 3), round(b["strict"], 3))
