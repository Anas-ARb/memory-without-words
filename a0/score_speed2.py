"""Speed 2 scorer (audits/2026-12-04_speed2_declared.md; written before any data). numpy only, runs on the server.
    python -m a0.score_speed2 <out json> <speed2 wave dir> <speed1 wave dir>
Arms: R = saved Item 67e runs; Z, N for seeds 117/119/128 from Speed 1 and for 120/127 from this wave; Z2 (fast noise,
noise seed 2) for 117/119/128/120 from this wave. Metrics as in a0/score_speed1.py (same formulas as a0/score67.py).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from a0.score_speed1 import day_rates, group, load, trial

ROOT = Path(__file__).resolve().parents[1]
R67E = ROOT / "results" / "i67e_cloud" / "results" / "i67e"
I31 = ROOT / "results" / "i31_cloud" / "results" / "i31"
IL = {(1170, 117): ROOT / "results" / "w2_cloud" / "results" / "w2", (1170, 119): I31 / "ilw_119", (1001, 128): I31 / "il_128",
      (1170, 120): I31 / "ilw_120", (1001, 127): I31 / "il_127"}
SEEDS = [(1170, 117), (1170, 119), (1001, 128), (1170, 120), (1001, 127)]
OLD = {(1170, 117), (1170, 119), (1001, 128)}
FLOOR = {"recall": 0.01, "strict": 0.01, "G2_bite": 0.05, "G2_danger": 0.05}


def metrics(d: Path, w, s):
    z, k, j = load(d)
    R, S = group(k["meta"], [trial(z, i) for i in range(len(k["meta"]))])
    il = json.loads((IL[(w, s)] / f"r6a_q10_q5_q6_a36_cfg66_w{w}_d5_pc1_rp_il_s{s}.json").read_text(encoding="utf-8"))
    g2 = {}
    for name, cq in j["cue30"]["rgate"]["core_Q_final"].items():
        ref = [x for x in il["pc1"]["rows"] if x["group"] == name and x["f"] == 0.0][0]
        g2[name.split("@")[0]] = float(np.median(list(cq.values())) / np.median(list(ref["core_Q"].values())))
    return {"recall": R, "strict": S, "G2_bite": g2.get("bite"), "G2_danger": g2.get("danger"), "wall_s": j.get("wall_s")}


def arm(name, w, s, s2: Path, s1: Path):
    """(metrics, rates) of one arm and seed; None if the run is not part of the design."""
    if name == "R":
        return metrics(R67E / f"rm_{w}_{s}", w, s), day_rates(R67E / f"job_rm_{w}_s{s}.log")
    if name == "Z2":
        if (w, s) == (1001, 127):
            return None
        return metrics(s2 / f"z2_{w}_{s}", w, s), day_rates(s2 / f"job_z2_{w}_s{s}.log")
    base = s1 if (w, s) in OLD else s2
    p = name.lower()
    return metrics(base / f"{p}_{w}_{s}", w, s), day_rates(base / f"job_{p}_{w}_s{s}.log")


def main():
    out, s2, s1 = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    res, errs, data = {"seeds": {}}, {}, {}
    for w, s in SEEDS:
        key = f"w{w}_s{s}"
        row = {}
        for a in ("R", "N", "Z", "Z2"):
            try:
                v = arm(a, w, s, s2, s1)
                if v is not None:
                    row[a] = {"m": v[0], "rates": v[1]}
            except Exception as e:                   # reported, never hidden
                errs[f"{key}_{a}"] = repr(e)
        res["seeds"][key] = row
        data[(w, s)] = row
    res["errors"] = errs
    full = [r for r in data.values() if all(a in r for a in ("R", "N", "Z"))]
    lines = {"seeds_complete": len(full)}
    if len(full) == 5:
        e = {}
        for m in FLOOR:
            dz = float(np.mean([abs(r["Z"]["m"][m] - r["R"]["m"][m]) for r in full]))
            dn = float(np.mean([abs(r["N"]["m"][m] - r["R"]["m"][m]) for r in full]))
            e[m] = {"D_Z": dz, "D_N": dn, "limit": max(1.5 * dn, FLOOR[m]), "pass": dz <= max(1.5 * dn, FLOOR[m])}
        lines["E5_metrics"], lines["E5"] = e, all(x["pass"] for x in e.values())
        q = {}
        for c in ("ca3", "ca3i"):
            dz = float(np.mean([abs(r["Z"]["rates"][c] - r["R"]["rates"][c]) / r["R"]["rates"][c] for r in full]))
            dn = float(np.mean([abs(r["N"]["rates"][c] - r["R"]["rates"][c]) / r["R"]["rates"][c] for r in full]))
            q[c] = {"rel_Z": dz, "rel_N": dn, "limit": max(1.5 * dn, 0.03), "pass": dz <= max(1.5 * dn, 0.03)}
        lines["Q5_rates"], lines["Q5"] = q, all(x["pass"] for x in q.values())
        over = lambda a: sum(1 for r in full for g in ("G2_bite", "G2_danger") if r[a]["m"][g] > 1.25)
        lines["G5_counts"] = {"Z": over("Z"), "N": over("N"), "R": over("R")}
        lines["G5"] = over("Z") <= over("N") + 1
        z2 = data[(1170, 117)].get("Z2")
        if z2 and z2["rates"]:
            rr = data[(1170, 117)]["R"]["rates"]["ca3i"]
            lines["R117_Z2_ca3i"] = z2["rates"]["ca3i"]
            lines["R117_rel"] = (z2["rates"]["ca3i"] - rr) / rr
            lines["R117_within_5pct"] = abs(lines["R117_rel"]) <= 0.05
        lines["Z2_vs_Z_ca3i_rel"] = {f"w{w}_s{s}": (r["Z2"]["rates"]["ca3i"] - r["Z"]["rates"]["ca3i"]) / r["Z"]["rates"]["ca3i"]
                                     for (w, s), r in data.items() if "Z2" in r and r["Z2"]["rates"] and r["Z"]["rates"]}
        lines["speed_ratio_Z_over_N"] = {f"w{w}_s{s}": r["Z"]["m"]["wall_s"] / r["N"]["m"]["wall_s"] for (w, s), r in data.items() if "Z" in r and "N" in r}
        lines["adopt_allowed"] = lines["E5"] and lines["Q5"] and lines["G5"]
        lines["predictions"] = {"P1_E5": lines["E5"], "P2_Q5": lines["Q5"], "P3_G5": lines["G5"],
                                "P4_R117": lines.get("R117_within_5pct"), "P5_all": lines["adopt_allowed"]}
    res["lines"] = lines
    out.write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(lines, indent=1, default=float))
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
