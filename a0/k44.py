"""Item 44b K line (no harm), declared in audits/2026-11-11_item44b_declared.md before the wave.
Per seed, CA2-on minus reference (CA2 off, same seed): paired differences, mean +- SE over the 9 seeds.
K measures (CA3 recall and CA3 / DG activity, the measures Item 38 reported as its key numbers):
  recruited, strict (precision_strict), false_strict  (a0.mg12_eval at drive 0.75, as a0/tools/extra38.py)
  ca3_d5, dg_d5 (day 5 mean rates, run.json), ca3_bin_d5 (day 5 CA3 theta-bin active fraction, run.json)
K holds if every measure has |mean| <= 2 SE (no difference shown).
    python -m a0.k44 <out json> <wave dir>     (wave dir holds ref_<arm>_<seed>/ and on_<arm>_<seed>/)
"""
from __future__ import annotations

import glob
import json
import math
import pickle
import sys
from pathlib import Path

OUT, WAVE = sys.argv[1], Path(sys.argv[2])
sys.argv = sys.argv[:1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import numpy as np  # noqa: E402
from a0 import mg12_eval as M  # noqa: E402
from cpm import world as W  # noqa: E402

TAGW = {1001: "w1001_d5_pc1_rp_il_tcs3", 1170: "w1170_d5_pc1_rp_il_tcs3"}
JOBS = [("L1", 1001, s) for s in (119, 125, 126, 127, 128)] + [("L1w", 1170, s) for s in (116, 117, 119, 120)]
MEAS = ("recruited", "strict", "false_strict", "ca3_d5", "dg_d5", "ca3_bin_d5")


def world(wid):
    # safe: the project's own PC-built world files (results/worlds, sha256 in its manifest)
    w = pickle.loads((ROOT / "results" / "worlds" / f"w{wid}.pkl").read_bytes())
    return [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]


def one(d, wid, s, vis, days=5):
    run = glob.glob(str(d / f"*_cfg66d50_*_s{s}*_run.json"))[0]
    R = json.load(open(run))
    rd = {x["day"]: x for x in R["rates"]}
    last = max(rd) if days != 5 else 5
    o = {"ca3_d5": rd[last]["ca3"], "dg_d5": rd[last]["dg"], "ca3_bin_d5": rd[last].get("ca3_visit_bin_frac")}
    stem = Path(run).name[: -len("_run.json")]
    M.TAG = TAGW[wid].replace("_d5_", f"_d{days}_") if days != 5 else TAGW[wid]
    M.D = d
    suf = stem.split(f"cfg66d50_{M.TAG}")[1].split(f"_s{s}")[0]
    tail = stem.split(f"_s{s}")[1]                    # e.g. "_smoke" at 1% scale
    if tail:
        suf_s = f"{suf}"
        b = d / f"{M.PRE}cfg66d50_{M.TAG}{suf_s}_s{s}{tail}"
        rows = _scores_path(b, s, vis)
    else:
        rows = M.scores("cfg66d50", s, vis, suf)
    g = M.group(rows, 0.75)
    o.update(recruited=g["recruited"], strict=g["precision_strict"], false_strict=g["false_strict"])
    return o


def _scores_path(b, seed, vis):
    from a0 import fcheck2_eval as F2
    z = np.load(f"{b}_keep.npz")
    k = json.loads(Path(f"{b}_keep.json").read_text(encoding="utf-8"))
    ref = F2.cores(k)
    rows = []
    for i, x in enumerate(k["meta"]):
        if x["f"] != 0.5:
            continue
        c = {q: z[f"c{i}_{q}"].astype(np.int64) for q in M.KEYS}
        tk = F2.together(ref, x["g"], x["P"], vis)
        excl = set().union(*[ref[q] for q in tk]) if tk else set()
        rows.append({"seed": seed, "memory": x["memory"], "rep": x["rep"], "drive": x["drive"], **F2.scores(c, ref, excl)})
    return rows


def ms(x):
    x = [v for v in x if v is not None and np.isfinite(v)]
    if not x:
        return None
    m = float(np.mean(x))
    se = float(np.std(x, ddof=1) / math.sqrt(len(x))) if len(x) > 1 else float("nan")
    return [round(m, 5), round(se, 5), len(x)]


def main():
    vis = {w: world(w) for w in (1001, 1170)}
    per, err = {}, {}
    for arm, wid, s in JOBS:
        dr, do = WAVE / f"ref_{arm}_{s}", WAVE / f"{__import__('os').environ.get('K44_ON', 'on')}_{arm}_{s}"
        if not (dr.exists() and do.exists()):
            continue
        try:
            a, b = one(dr, wid, s, vis[wid]), one(do, wid, s, vis[wid])
            per[f"{arm}_{s}"] = {"ref": a, "on": b, "diff": {k: (b[k] - a[k]) if a[k] is not None and b[k] is not None else None for k in MEAS}}
        except Exception as e:  # reported, never hidden
            err[f"{arm}_{s}"] = repr(e)
    summ = {k: {"ref": ms([p["ref"][k] for p in per.values()]), "on": ms([p["on"][k] for p in per.values()]),
                "diff": ms([p["diff"][k] for p in per.values()])} for k in MEAS}
    ok = {k: bool(v["diff"] and abs(v["diff"][0]) <= 2 * v["diff"][1]) for k, v in summ.items()}
    res = {"per_seed": per, "errors": err, "summary": summ, "K_measures": ok, "K": bool(per) and not err and all(ok.values()), "n": len(per)}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({"K": res["K"], "K_measures": ok, "n": len(per), "errors": err, "summary": summ}, indent=1))


if __name__ == "__main__":
    main()
