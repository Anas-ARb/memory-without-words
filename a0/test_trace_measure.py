"""Synthetic tests of a0/trace_measure.py (D12). No A0b run file is opened: every input is generated here, on the
real D6h worlds (rebuilt with their hash check), in the run-file format of a0/runner.py.

    python -m a0.test_trace_measure
"""
from __future__ import annotations

import copy
import itertools
import json
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import tests as T, world as W  # noqa: E402
from a0 import trace_measure as TM  # noqa: E402
from a0.count_items import freeze_time  # noqa: E402

RESULTS = []


def check(name, ok, **info):
    RESULTS.append({"check": name, "pass": bool(ok), **info})
    print(("PASS " if ok else "FAIL ") + name + ("  " + json.dumps(info, default=str) if info else ""), flush=True)


def make_dataset(folder: Path, effect: float, seed: int = 0):
    """50 synthetic files. Each CA3 cell spikes with p 0.08 (counts 1 or 2); in the main run, the ensemble cells of a
    true pair aged 0 to 2 days get an extra probability `effect` on the cue of that place."""
    rng = np.random.default_rng(seed)
    folder.mkdir(parents=True, exist_ok=True)
    for w in TM.WORLDS:
        world = W.build(w)
        tr = T.truth(world)
        tf = freeze_time(world, 5)
        for s in TM.SEEDS:
            ens = [sorted(rng.choice(800, 12, replace=False).tolist()) for _ in range(9)]
            for cond in TM.CONDS:
                probes = []
                for pl in range(24):
                    p_cell = np.full(800, 0.08)
                    if cond == "main" and effect:
                        for g in range(9):
                            a = T._age_days(tr, pl, g, tf)
                            if a is not None and a <= 2 and not T.unscored(world, pl, g):
                                p_cell[ens[g]] += effect
                    ca3 = (rng.random(800) < p_cell).astype(int) * rng.integers(1, 3, 800)
                    probes.append({"tag": "place", "state": "intact", "place": pl, "t": tf, "day": 5,
                                   "ca3": ca3.tolist(), "ev_hz": (rng.random(9) * 0.02).tolist()})
                probes.append({"tag": "place", "state": "L0", "place": 0, "t": tf, "ca3": [9] * 800, "ev_hz": [9] * 9})
                res = {"a0": {"status": "complete", "freeze": {"L": 5, "fallback": False, "t": tf}, "world": w,
                              "cond_name": cond, "circuit_seed": s}, "seed": w, "circuit_seed": s,
                       "ev_ensembles": ens, "probes": probes}
                (folder / f"w{w}_s{s}_{cond}.json").write_text(json.dumps(res), encoding="utf-8")


def run(data: Path, out: Path):
    rc = TM.main(["--data-dir", str(data), "--out-dir", str(out), "--allow-overwrite"])
    r = json.loads((out / "trace_measure.json").read_text(encoding="utf-8")) if rc == 0 else None
    return rc, r


def edit(folder: Path, name: str, fn):
    p = folder / name
    d = json.loads(p.read_text(encoding="utf-8"))
    fn(d)
    p.write_text(json.dumps(d), encoding="utf-8")


def main():
    tmp = Path(tempfile.mkdtemp(prefix="d12_synthetic_"))
    print("synthetic folder", tmp)
    # 1. exact sign-flip against brute force (n 12, chunks of 2^5)
    rng = np.random.default_rng(7)
    d, w = rng.normal(0.1, 1, 12), np.repeat([1 / 15, 1 / 6, 1 / 6, 1 / 6, 1 / 3, 1 / 30], 2)[:12]
    w = w / w.sum()
    t = float(np.dot(w, d))
    brute = sum(abs(np.dot(w, d * np.array(e))) >= abs(t) - 1e-12 for e in itertools.product((-1, 1), repeat=12)) / 4096
    ex = TM.exact_signflip(d, w, chunk_bits=5)
    check("exact sign-flip equals brute-force enumeration (n 12, 128 chunks of 32 vectors)",
          ex["p"] == brute and ex["n_vectors"] == 4096 and ex["n_chunks"] == 128, p=ex["p"], brute=brute)
    # 2. null p is uniform (function level, 300 symmetric null vectors, n 25, the D12 weights)
    keys = [(x, y) for x in TM.WORLDS for y in TM.SEEDS]
    wt = TM.weights(keys)
    ps = []
    t0 = time.time()
    for k in range(300):
        dz = rng.normal(0, 1, 25) * rng.choice([-1, 1], 25)
        ps.append(TM.exact_signflip(dz, wt)["p"])
    ps = np.array(ps)
    frac = float(np.mean(ps < 0.05))
    deciles = np.histogram(ps, bins=10, range=(0, 1))[0].tolist()
    check("null: exact p is uniform (300 null data sets of 25 pairs: fraction p < 0.05 within 0.02 to 0.09, mean p "
          "near 0.5, no empty decile)", 0.02 <= frac <= 0.09 and 0.44 <= ps.mean() <= 0.56 and min(deciles) > 0,
          frac_below_005=frac, mean_p=round(float(ps.mean()), 3), deciles=deciles,
          seconds_per_exact_test=round((time.time() - t0) / 300, 3))
    # 3. planted effect, end to end
    plant = tmp / "planted"
    make_dataset(plant, effect=0.15, seed=1)
    t0 = time.time()
    rc, r = run(plant, tmp / "out_planted")
    wall = time.time() - t0
    check("planted effect (+0.15 spike probability on true 0 to 2 day ensembles, main only): detected with the right "
          "sign, interval excludes 0, the first wording sentence chosen",
          rc == 0 and r["T_cells"] > 0 and r["p_exact_signflip"] < 0.05 and r["ci95_cells"][0] > 0
          and r["wording"]["rule"].startswith("p < 0.05, the interval excludes 0 and T > 0") and r["n_pairs"] == 25
          and r["control_only_T02_minus_N"]["ci95"][0] < 0 < r["control_only_T02_minus_N"]["ci95"][1],
          T=round(r["T_cells"], 3), ci=[round(x, 3) for x in r["ci95_cells"]], p=r["p_exact_signflip"],
          main_only=round(r["main_only_T02_minus_N"]["T"], 3), control_only=round(r["control_only_T02_minus_N"]["T"], 3),
          expected_T=round(0.15 * 12, 2), wall_s_end_to_end=round(wall, 1))
    # 4. leave one world out, by hand
    per = r["per_pair_delta_a"]
    manual = {}
    for x in TM.WORLDS:
        vals = {}
        for k, v in per.items():
            wd = int(k.split("_")[0][1:])
            if wd != x:
                vals.setdefault(wd, []).append(v)
        manual[str(x)] = float(np.mean([np.mean(v) for v in vals.values()]))
    check("leave-one-world-out T equals the hand computation (mean over the 4 other worlds of their seed means)",
          all(abs(manual[k] - r["leave_one_world_out_T"][k]) < 1e-12 for k in manual), loo=r["leave_one_world_out_T"])
    check("the lesion-state probe and the world-1, sealed, shuffle and evoff1 files are never read; 50 sha256 logged "
          "before reading", len(r["inputs"]) == 50 and all(x["file"].endswith(("_main.json", "_plastoff.json"))
                                                          and not x["file"].startswith("w1_") for x in r["inputs"])
          and sum(r["item_counts"]["w12_s101"].values()) == 215, items_w12_s101=r["item_counts"]["w12_s101"])
    # 5. null, end to end
    null = tmp / "null"
    make_dataset(null, effect=0.0, seed=2)
    rc, rn = run(null, tmp / "out_null")
    check("null data set, end to end: the declared rule picks the 'did not hold' sentence unless p < 0.05 by chance",
          rc == 0 and (rn["p_exact_signflip"] >= 0.05 or rn["ci95_cells"][0] <= 0 <= rn["ci95_cells"][1])
          == rn["wording"]["rule"].startswith("p >= 0.05"), T=round(rn["T_cells"], 4), p=rn["p_exact_signflip"],
          rule=rn["wording"]["rule"])
    # 6. bootstrap determinism
    pairs, _ = TM.load_pairs(plant, [])
    ks = sorted(pairs)
    b1, b2 = TM.bootstrap(pairs, ks, 300), TM.bootstrap(pairs, ks, 300)
    check("bootstrap with default_rng(20261031) is reproducible", b1 == b2)
    # 7. exclusion paths
    ex_dir = tmp / "exclusions"
    make_dataset(ex_dir, effect=0.15, seed=1)
    edit(ex_dir, "w12_s101_main.json", lambda d: d["a0"].update(status="harness_fault"))
    edit(ex_dir, "w12_s102_plastoff.json", lambda d: d["a0"]["freeze"].update(L=4))
    edit(ex_dir, "w14_s101_main.json", lambda d: d["a0"]["freeze"].update(fallback=True))
    edit(ex_dir, "w14_s102_plastoff.json", lambda d: d["ev_ensembles"][0].__setitem__(0, 799 - d["ev_ensembles"][0][0]))
    edit(ex_dir, "w18_s101_plastoff.json", lambda d: d["probes"][3].update(t=d["probes"][3]["t"] + 1.0))
    (ex_dir / "w18_s102_main.json").rename(ex_dir / "w18_s102_main.json.removed")
    rc, rx = run(ex_dir, tmp / "out_exclusions")
    reasons = {f"w{e['world']}_s{e['seed']}": e["reason"] for e in rx["excluded"]}
    check("exclusions: incomplete, L mismatch, fallback, ensembles differ, probe times differ and a missing file are "
          "each excluded and printed; 19 pairs remain", rc == 0 and rx["n_pairs"] == 19 and len(reasons) == 6,
          excluded=reasons)
    # 8. identity mismatch stops as a harness fault
    mm = tmp / "mismatch"
    make_dataset(mm, effect=0.0, seed=3)
    edit(mm, "w19_s103_plastoff.json", lambda d: d.update(circuit_seed=104))
    rc_m = TM.main(["--data-dir", str(mm), "--out-dir", str(tmp / "out_mismatch"), "--allow-overwrite"])
    fault = (tmp / "out_mismatch" / "trace_measure_FAULT.txt")
    check("an identity mismatch between paired files stops the script as a harness fault (exit 3, no result file)",
          rc_m == 3 and fault.exists() and not (tmp / "out_mismatch" / "trace_measure.json").exists(),
          fault=fault.read_text(encoding="utf-8").strip() if fault.exists() else None)
    edit(mm, "w19_s103_plastoff.json", lambda d: (d.update(circuit_seed=103), d["a0"].update(cond_name="main")))
    rc_c = TM.main(["--data-dir", str(mm), "--out-dir", str(tmp / "out_mismatch2"), "--allow-overwrite"])
    check("a file whose condition does not match its name stops as a harness fault", rc_c == 3)
    try:
        TM.main(["--data-dir", str(tmp / "sealed"), "--out-dir", str(tmp / "o")])
        refused = False
    except SystemExit:
        refused = True
    check("a data folder under sealed/ is refused", refused)
    try:
        TM.main(["--data-dir", str(plant), "--out-dir", str(tmp / "out_planted")])
        once = False
    except SystemExit:
        once = True
    check("the output is computed once: an existing output folder is refused without the test-only switch", once)
    # 9. banned words outside the declared sentence
    md = (tmp / "out_planted" / "trace_measure.md").read_text(encoding="utf-8")
    body = md.replace(r["wording"]["text"], "")
    banned = ["recall", "remembers", "retrieval", "memory of the event", "learned what happened where", "significant"]
    check("the report carries both banner lines on every table and no banned word outside the declared sentence",
          md.count(TM.BANNER[0]) >= 5 and md.count(TM.BANNER[1]) >= 5
          and not any(b in body.lower() for b in banned))
    n_fail = sum(not x["pass"] for x in RESULTS)
    print(f"{len(RESULTS) - n_fail} of {len(RESULTS)} synthetic checks pass")
    return 1 if n_fail else 0


if __name__ == "__main__":
    sys.exit(main())
