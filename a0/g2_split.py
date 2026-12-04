"""G2 split (owner 2026-11-07, 0 EUR, saved files only). Why danger fails G2 under the member gate at cap 12 while bite passes.
G2 itself is the median over non-memory places of the core's mean spikes in the PC1 probe, against IL; PC1 kept no per-cell counts and IL has no keep files.
So the per-cell split uses a proxy from the keep files: each core cell's spike rate in real visits to non-memory places, day 5 against day 1 of the same run (before most learning).
Groups of core cells (priority order): in a core of another memory and of the same memory elsewhere ("both"); another memory only ("bridge"); same memory at another place only; no other core.
    python -m a0.g2_split
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from cpm import world as W  # noqa: E402
from cpm.run import window_ms  # noqa: E402
from a0 import tc_eval as TE  # noqa: E402

SEEDS = (115, 116, 117, 118)
RUNS = {"cap12_mg": ("mg1212_cloud/full/mg12", "_c30_cap12_mg"), "cap8_mg": ("mg_cloud/full/mg", "_c30_cap8_mg")}
TAG = "r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_tcs3_nzig"
IL = ROOT / "results" / "il_cloud" / "full" / "il"
GROUPS = ("both", "bridge", "same_memory_elsewhere", "no_other_core")


def durations(visits, moments):
    out, j = [], 0
    for v in visits:
        while not (moments[j].place == v["place"] and moments[j].day == v["day"]):
            j += 1
        out.append(window_ms(moments[j].dwell_min))
        j += 1
    return np.array(out)


def main():
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    moments = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    mem_places = TE.mem_places_1001()
    gi = {n: i for i, n in enumerate(W.GROUPS)}
    res = {}
    for run, (folder, suf) in RUNS.items():
        D = ROOT / "results" / folder
        out = {m: {"g2_ratio": [], "proxy_ratio": [], "groups": {g: {"cells": 0, "excess": 0.0, "rate_d1": 0.0, "rate_d5": 0.0, "strong_from_other_cores": 0.0} for g in GROUPS}, "core": 0} for m in TE.TEST}
        for s in SEEDS:
            b = D / f"{TAG}{suf}_s{s}"
            z = np.load(f"{b}_keep.npz")
            k = json.loads(Path(f"{b}_keep.json").read_text(encoding="utf-8"))
            j = json.loads(Path(f"{b}.json").read_text(encoding="utf-8"))
            ilj = json.loads((IL / f"r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_s{s}.json").read_text(encoding="utf-8"))
            ref = {tuple(int(q) for q in kk.split("_")): set(v) for kk, v in k["ref"].items()}
            vc = z["visit_counts"].astype(float)
            ms = durations(k["visits"], moments)
            places = np.array([v["place"] for v in k["visits"]])
            days = np.array([v["day"] for v in k["visits"]])
            strong = z["w_s3"] > 1.5 * z["w_start"]
            spre, spost = z["s3_pre"][strong].astype(np.int64), z["s3_post"][strong].astype(np.int64)
            for mem, P in TE.TEST.items():
                g = gi[mem]
                core = sorted(ref[(g, P)])
                same = set().union(*[v for (kg, kp), v in ref.items() if kg == g and kp != P])
                other = set().union(*[v for (kg, kp), v in ref.items() if kg != g])
                off = ~np.isin(places, mem_places[mem])
                d1, d5 = off & (days == 1), off & (days == 5)
                r1 = vc[d1].sum(0) / max(ms[d1].sum() / 1000.0, 1e-9)
                r5 = vc[d5].sum(0) / max(ms[d5].sum() / 1000.0, 1e-9)
                pc = {(x["group"], x["f"]): x for x in j["pc1"]["rows"]}
                pi = {(x["group"], x["f"]): x for x in ilj["pc1"]["rows"]}
                out[mem]["g2_ratio"].append(float(np.median(list(pc[(mem, 0.0)]["core_Q"].values())) / np.median(list(pi[(mem, 0.0)]["core_Q"].values()))))
                out[mem]["proxy_ratio"].append(float(r5[core].mean() / max(r1[core].mean(), 1e-9)))
                out[mem]["core"] += len(core)
                in_other = np.zeros(8000, bool)
                in_other[list(other)] = True
                from_other = np.bincount(spost[in_other[spre]], minlength=8000)
                for c in core:
                    grp = "both" if (c in other and c in same) else "bridge" if c in other else "same_memory_elsewhere" if c in same else "no_other_core"
                    q = out[mem]["groups"][grp]
                    q["cells"] += 1
                    q["excess"] += float(r5[c] - r1[c])
                    q["rate_d1"] += float(r1[c])
                    q["rate_d5"] += float(r5[c])
                    q["strong_from_other_cores"] += float(from_other[c])
        for mem in TE.TEST:
            o = out[mem]
            tot = sum(q["excess"] for q in o["groups"].values())
            for grp, q in o["groups"].items():
                n = max(q["cells"], 1)
                q.update({"share_of_core": round(q["cells"] / o["core"], 3), "share_of_excess": round(q["excess"] / tot, 3) if tot else None, "excess_per_cell_hz": round(q["excess"] / n, 3),
                          "rate_d1_hz": round(q["rate_d1"] / n, 3), "rate_d5_hz": round(q["rate_d5"] / n, 3), "strong_from_other_cores_per_cell": round(q["strong_from_other_cores"] / n, 2)})
                for kk in ("excess", "rate_d1", "rate_d5", "strong_from_other_cores"):
                    q.pop(kk)
            o["core_cells_per_seed"] = o.pop("core") / len(SEEDS)
            o["g2_ratio"] = [round(x, 2) for x in o["g2_ratio"]]
            o["proxy_ratio"] = [round(x, 2) for x in o["proxy_ratio"]]
            o["excess_total_hz_per_core_cell"] = round(tot / (o["core_cells_per_seed"] * len(SEEDS)), 3)
        res[run] = out
    (ROOT / "results" / "g2_split.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for run, out in res.items():
        print("==", run)
        for mem, o in out.items():
            print(mem, "G2", o["g2_ratio"], "proxy", o["proxy_ratio"], "core", o["core_cells_per_seed"], "excess/cell", o["excess_total_hz_per_core_cell"])
            for grp, q in o["groups"].items():
                print("   ", grp, q)
    return 0


if __name__ == "__main__":
    sys.exit(main())
