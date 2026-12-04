"""Item 63 part 2 scorer (audits/2026-11-19_item63_declared.md; written before any part-2 result). Saved outputs only, 0 EUR.
    python -m a0.score63p2 <out json>
Seeds: w1170 s117 (results/pcl_61_pc l_117, se_117) and the part-2 runs in results/pcl_63_pc ({l,se}_{world}_{seed}).
Per seed, danger memory: P2a se danger G2 > L1 danger G2 (vs the old IL of that seed, score47c RUNS); P2b pooled seed share of the
danger excess (Item 62 a; se vs L1 on shared core cells) < 0.50; P2c median non-seed rise ratio (Item 62 c) higher in se than in L1.
Each line holds if true in >= 4 of 5 seeds; "replicates" = all three hold. Identity of each new run vs its saved run is reported.
"""
from __future__ import annotations

import glob
import json
import pickle
import subprocess
import sys
from pathlib import Path

import numpy as np

OUT = sys.argv[1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score47c", "/dev/null", str(ROOT / "results" / "c2se_47c_cloud" / "results" / "c2se_47c")]  # score47c reads argv at import
from a0 import score47c as S7  # noqa: E402
from a0.g2_cause49 import durations  # noqa: E402
from cpm import world as W  # noqa: E402

RES = ROOT / "results"
SEEDS = [(1170, 117, RES / "pcl_61_pc" / "l_117", RES / "pcl_61_pc" / "se_117")] + \
        [(w, s, RES / "pcl_63_pc" / f"l_{w}_{s}", RES / "pcl_63_pc" / f"se_{w}_{s}") for w, s in ((1170, 119), (1001, 128), (1001, 127), (1170, 120))]
MEM = "danger"


def load(d):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    return np.load(b + "_keep.npz"), json.loads(Path(b + "_keep.json").read_text(encoding="utf-8")), \
        json.loads(Path(b + ".json").read_text(encoding="utf-8"))


def base_d1(z, k):
    return [z[f"c{i}_base"].astype(np.int64) for i, m in enumerate(k["meta"]) if m["drive"] == 1.0][0]


def one(w, s, dl, ds, worlds):
    out = {}
    dse_old, dref_old, il, iltag = S7.RUNS[(w, s)]
    for tag, new, old in (("L1", dl, dref_old), ("se", ds, dse_old)):
        r = subprocess.run([sys.executable, "-m", "a0.arm_cmp", str(old), str(new)], capture_output=True, text=True, cwd=ROOT)
        try:
            d = json.loads(r.stdout)
            out[f"identity_{tag}"] = {"arrays_identical": not d["arrays_different"], "json_identical": d["identical"]}
        except Exception:                                    # reported, never hidden
            out[f"identity_{tag}"] = f"arm_cmp failed: {r.stdout[-200:]} {r.stderr[-200:]}"
    vis, mem = S7.vis_mem(w)
    g_l = S7.g12(dl, s, mem, il, iltag)[1]
    g_s = S7.g12(ds, s, mem, il, iltag)[1]
    out["G2"] = {"L1": g_l, "se": g_s}
    if w not in worlds:
        wd = pickle.loads((RES / "worlds" / f"w{w}.pkl").read_bytes())   # the project's own PC-built world (sha256 in its manifest)
        worlds[w] = [m for m in wd["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    mom = worlds[w]
    zl, kl, jl = load(dl)
    zs, ks, js = load(ds)
    c0 = int(jl["q6b"]["ca3_0"])
    places = np.array([v["place"] for v in kl["visits"]])
    ms = durations(kl["visits"], mom)
    vcr = zl["visit_counts"].astype(float)
    pl, ps = jl["pc1"]["probecells"][MEM], js["pc1"]["probecells"][MEM]
    memq = set(pl["mem_places"])
    wrong = [q for q in range(len(pl["f0"])) if q not in memq]

    def seeds_of(core, q):
        m = places == q
        return (vcr[m][:, core].sum(0) / max(ms[m].sum() / 1000.0, 1e-9)) >= 1.0 if m.any() else np.zeros(len(core), bool)

    def ratio_median(p, z, k):
        core = np.asarray(p["core"], np.int64) - c0
        base = base_d1(z, k)[core].astype(float)
        inplace = np.mean([np.asarray(p["f0"][str(q)], float) for q in memq], axis=0) - base
        sm, sn = np.zeros(len(core)), np.zeros(len(core))
        for q in wrong:
            sd = seeds_of(core, q)
            ca = np.asarray(p["f0"][str(q)], float)
            ok = (~sd) & (inplace > 0)
            sm[ok] += (ca[ok] - base[ok]) / inplace[ok]
            sn[ok] += 1
        c = sn > 0
        return float(np.median(sm[c] / sn[c])) if c.any() else None
    out["ratio"] = {"L1": ratio_median(pl, zl, kl), "se": ratio_median(ps, zs, ks)}
    # seed share of the excess (se vs L1, shared core cells)
    lmap = {int(x): i for i, x in enumerate(pl["core"])}
    gcs = np.asarray(ps["core"], np.int64)
    sh = np.array([i for i, x in enumerate(gcs) if int(x) in lmap], np.int64)
    li = np.array([lmap[int(gcs[i])] for i in sh], np.int64)
    cells = gcs[sh] - c0
    E, Sd = 0.0, 0.0
    for q in wrong:
        ex = np.asarray(ps["f0"][str(q)], float)[sh] - np.asarray(pl["f0"][str(q)], float)[li]
        if ex.sum() > 0:
            E += ex.sum()
            Sd += ex[seeds_of(cells, q)].sum()
    out["seed_share_pooled"] = round(Sd / E, 3) if E > 0 else None
    out["coverage"] = round(len(sh) / len(gcs), 3)
    out["P2a"] = g_s[MEM] > g_l[MEM]
    out["P2b"] = out["seed_share_pooled"] is not None and out["seed_share_pooled"] < 0.50
    out["P2c"] = out["ratio"]["se"] is not None and out["ratio"]["L1"] is not None and out["ratio"]["se"] > out["ratio"]["L1"]
    return out


def main():
    worlds, res = {}, {"seeds": {}}
    for w, s, dl, ds in SEEDS:
        key = f"w{w}_s{s}"
        if not (glob.glob(str(dl / "*_keep.npz")) and glob.glob(str(ds / "*_keep.npz"))):
            res["seeds"][key] = "missing run"
            continue
        res["seeds"][key] = one(w, s, dl, ds, worlds)
    done = [v for v in res["seeds"].values() if isinstance(v, dict)]
    n = len(done)
    lines = {k: sum(1 for v in done if v[k]) for k in ("P2a", "P2b", "P2c")}
    res["lines"] = {k: {"true_in": v, "of": n, "holds": (v >= 4) if n == 5 else None} for k, v in lines.items()}
    res["replicates"] = (all(x["holds"] for x in res["lines"].values())) if n == 5 else None
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
