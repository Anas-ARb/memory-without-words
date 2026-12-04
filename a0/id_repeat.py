"""Queue item 2 part A (owner queue 2026-11-08): cost of the label-free anti-tag to a memory's own repeat encodings, by day. Read-only on logs.
Share of own-memory raises (same_memory_core) and of false raises blocked (any earlier plateau of the pre cell, weight exp(-dt / N) summed >= 0.5), per lived day,
N = 12, 24, 48 h. Needs the per-raise dumps of a0/local_est.py.
    python -m a0.id_repeat
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0.id2_3a import event_hours  # noqa: E402

RUNS = [("w1c", 115, 1001, ""), ("w1c", 116, 1001, ""), ("w1c", 117, 1001, ""), ("w1d", 116, 9003, ""), ("w1d", 116, 1001, "_rb4")]


def one(folder, seed, world, suf):
    base = ROOT / "results" / folder
    tag = f"r6a_q10_q5_q6_a36_cfg66_w{world}_d5_pc1_rp_il_tcs3_nzig_c30_cap12{suf}_s{seed}"
    xt = "" if (world == 1001 and not suf) else f"_w{world}{suf}"
    d = np.load(base / f"local_est_raises{xt}_s{seed}.npz")
    k = json.loads((base / f"{tag}_keep.json").read_text(encoding="utf-8"))
    run = json.loads((base / f"{tag}_run.json").read_text(encoding="utf-8"))
    ens = [np.asarray(e) for e in (k["ens"] or run["ev_ensembles"])]
    log = run["d36a"]["log"]
    th = event_hours(k, world)
    times = {}
    for j, rec in enumerate(log):
        for g in rec["groups"]:
            for c in ens[int(g["g"])][np.asarray(g["hit"], bool)].tolist():
                times.setdefault(c, []).append(j)
    cat, ev, pre, day = d["cat"], d["ev"].astype(np.int64), d["pre"].astype(np.int64), d["day"].astype(np.int64)
    own = cat == "same_memory_core"
    fal = (cat == "own_other_place") | (cat == "other_core") | (cat == "same_visit_memory")
    out = {"run": f"{folder} s{seed} w{world}{suf}", "by_N": {}}
    for N in (12.0, 24.0, 48.0):
        A = np.zeros(len(ev))
        for i, (e, p) in enumerate(zip(ev.tolist(), pre.tolist())):
            for j in times.get(p, ()):
                if j < e:
                    A[i] += np.exp(-(th[e] - th[j]) / N)
        blk = A >= 0.5
        row = {}
        for dd in range(1, 6):
            o, f = own & (day == dd), fal & (day == dd)
            row[str(dd)] = {"own_blocked": round(float(blk[o].mean()), 3) if o.sum() else None, "false_blocked": round(float(blk[f].mean()), 3) if f.sum() else None,
                            "n_own": int(o.sum()), "n_false": int(f.sum())}
        row["all"] = {"own_blocked": round(float(blk[own].mean()), 3), "false_blocked": round(float(blk[fal].mean()), 3)}
        out["by_N"][f"N{int(N)}h"] = row
    return out


def main():
    res = [one(*r) for r in RUNS]
    (ROOT / "results" / "w1d" / "id_repeat.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for r in res:
        print(r["run"])
        for nk, row in r["by_N"].items():
            print("  ", nk, " ".join(f"d{dd}:{row[dd]['own_blocked']}/{row[dd]['false_blocked']}" for dd in ("1", "2", "3", "4", "5")), "all", row["all"])


if __name__ == "__main__":
    main()
