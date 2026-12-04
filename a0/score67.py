"""Item 67 scorer (audits/2026-11-19_item67_declared.md; written before any run). 0 EUR, PC.
    python -m a0.score67 <out json> <wave dir, e.g. results/i67_cloud/results/i67>
(a) G2 with the monitor driving the state at wrong places (median core_Q_final / the old IL's median), pass = all 10 memory-seeds
<= 1.25, fallback >= 9 of 10; (b) recall and strict over the 48 cue trials (mean per memory, then over memories) vs the saved L1 run's
48 trials: recall >= L1 + 0.05 AND strict >= 0.88 on >= 4 of 5 seeds; (c) firing rates and the false-alarm rate. Identity: all arrays
except c*_y / c*_base equal the saved L1 run; the ordinary G2 (pc1) equals L1's.
"""
from __future__ import annotations

import glob
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

OUT, WD = sys.argv[1], Path(sys.argv[2])
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score47c", "/dev/null", str(ROOT / "results" / "c2se_47c_cloud" / "results" / "c2se_47c")]  # score47c reads argv at import
from a0 import score47c as S7  # noqa: E402

SEEDS = [(1170, 117), (1170, 119), (1001, 128), (1001, 127), (1170, 120)]


def load(d):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    return np.load(b + "_keep.npz"), json.loads(Path(b + "_keep.json").read_text(encoding="utf-8")), \
        json.loads(Path(b + ".json").read_text(encoding="utf-8"))


def trial(z, i):
    A, B, core, base, y = (z[f"c{i}_{q}"].astype(np.int64) for q in ("A", "B", "core", "base", "y"))
    n = len(y)
    inc = np.zeros(n, bool)
    inc[core] = True
    cue = np.zeros(n, bool)
    cue[A] = True
    act = y > 0
    inside, false = int((inc & (act | cue)).sum()), int((~inc & act).sum())
    return float((y[B] > base[B]).mean()), inside / max(1, inside + false)


def group(meta, vals):
    mems = sorted({m["memory"] for m in meta})
    rec = np.mean([np.mean([v[0] for m, v in zip(meta, vals) if m["memory"] == mm]) for mm in mems])
    st = np.mean([np.mean([v[1] for m, v in zip(meta, vals) if m["memory"] == mm]) for mm in mems])
    return float(rec), float(st)


def main():
    res, stage1_all = {"seeds": {}}, []
    rows = {}
    for w, s in SEEDS:
        d = WD / f"rm_{w}_{s}"
        key = f"w{w}_s{s}"
        if not list(d.glob("*_keep.npz")):
            res["seeds"][key] = "missing run"
            continue
        _, dref, il, iltag = S7.RUNS[(w, s)]
        _, mem = S7.vis_mem(w)
        zn, kn, jn = load(d)
        zl, kl, _ = load(dref)
        rec_n = [trial(zn, i) for i in range(len(kn["meta"]))]
        rec_l = [trial(zl, i) for i in range(len(kl["meta"]))]
        R, S = group(kn["meta"], rec_n)
        Rl, Sl = group(kl["meta"], rec_l)
        rg = jn["cue30"]["rgate"]
        ilj = json.loads((il / f"r6a_q10_q5_q6_a36_{iltag}_s{s}.json").read_text(encoding="utf-8"))
        g2a = {}
        for name, cq in rg["core_Q_final"].items():
            ilrow = [x for x in ilj["pc1"]["rows"] if x["group"] == name and x["f"] == 0.0][0]
            g2a[name] = round(float(np.median(list(cq.values())) / np.median(list(ilrow["core_Q"].values()))), 3)
        g2_ord_new = S7.g12(d, s, mem, il, iltag)[1]
        g2_ord_l1 = S7.g12(dref, s, mem, il, iltag)[1]
        r = subprocess.run([sys.executable, "-m", "a0.arm_cmp", str(dref), str(d)], capture_output=True, text=True, cwd=ROOT)
        try:
            diff = json.loads(r.stdout)["arrays_different"]
            other = [a for a in diff if not re.match(r"^c\d+_(y|base)$", str(a).split(":")[-1])]
        except Exception as e:                           # reported, never hidden
            other = [f"arm_cmp failed: {e}"]
        cue = rg["cue"]
        after = [x for x in cue if x["n_hist"] >= rg["warmup"]]
        mp = {m for ms in rg["mem_places"].values() for m in ms}
        wrong_fire = [v["fire"] for q, v in rg["place"].items()]
        rows[key] = cue
        stage1_all += [x["rec_stage1"] for x in cue]
        res["seeds"][key] = {"recall_48": round(R, 3), "strict_48": round(S, 3), "L1_recall_48": round(Rl, 3), "L1_strict_48": round(Sl, 3),
                             "b_passes": R >= Rl + 0.05 and S >= 0.88, "G2_monitor_driven": g2a,
                             "G2_ordinary_equals_L1": g2_ord_new == g2_ord_l1, "G2_ordinary": g2_ord_new,
                             "cue_fire_rate_after_warmup": round(float(np.mean([x["fire"] for x in after])), 3) if after else None,
                             "place_fire_rate": round(float(np.mean(wrong_fire)), 3), "places_fired": [q for q, v in rg["place"].items() if v["fire"]],
                             "arrays_different_other_than_cue_trials": other}
    med = float(np.median(stage1_all)) if stage1_all else None
    for key, cue in rows.items():
        hi = [x for x in cue if x["rec_stage1"] > med]
        res["seeds"][key]["false_alarm_rate"] = round(sum(x["fire"] for x in hi) / max(1, len(hi)), 3)
    done = [v for v in res["seeds"].values() if isinstance(v, dict)]
    g2v = [x for v in done for x in v["G2_monitor_driven"].values()]
    n_in = sum(1 for x in g2v if x <= 1.25)
    res["a"] = {"memory_seeds_within_1.25": n_in, "of": len(g2v), "pass": n_in == len(g2v) == 10, "fallback_ge_9_of_10": n_in >= 9}
    nb = sum(1 for v in done if v["b_passes"])
    res["b"] = {"seeds_passing": nb, "of": len(done), "pass": nb >= 4}
    res["median_stage1_recall"] = med
    res["identity_ok"] = all(v["arrays_different_other_than_cue_trials"] == [] and v["G2_ordinary_equals_L1"] for v in done)
    s128 = res["seeds"].get("w1001_s128")
    res["predictions"] = {"P1_G2_all": res["a"]["pass"], "P2_G2_fallback": res["a"]["fallback_ge_9_of_10"], "P3_b": res["b"]["pass"],
                          "P4_s128_misses_b": (not s128["b_passes"]) if isinstance(s128, dict) else None,
                          "P5_place_fire_gt_0.10_some_seed": any(v["place_fire_rate"] > 0.10 for v in done)}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
