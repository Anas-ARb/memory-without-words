"""Speed 1 scorer (audits/2026-12-04_speed1_declared.md; written before any data). numpy only, runs on the server.
    python -m a0.score_speed1 <out json> <wave dir>
Arms: R = saved Item 67e runs (results/i67e_cloud/results/i67e/rm_<w>_<s>), Z = <wave>/z_<w>_<s> (--noise zig),
N = <wave>/n_<w>_<s> (--noise-seed 1). Metrics as in a0/score67.py: 48-trial recall and strict (mean per memory, then
over memories), G2 monitor-driven per memory (median core_Q_final / median IL core_Q at f = 0). Speed from each run's
own wall_s. Rates from the job log line of lived day 5. Profile summary from <wave>/profile_day1.txt if present.
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SEEDS = [(1170, 117), (1170, 119), (1001, 128)]
R67E = ROOT / "results" / "i67e_cloud" / "results" / "i67e"
IL = {(1170, 117): ROOT / "results" / "w2_cloud" / "results" / "w2",
      (1170, 119): ROOT / "results" / "i31_cloud" / "results" / "i31" / "ilw_119",
      (1001, 128): ROOT / "results" / "i31_cloud" / "results" / "i31" / "il_128"}
FLOOR = {"recall": 0.01, "strict": 0.01, "G2_bite": 0.05, "G2_danger": 0.05}


def load(d: Path):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    return (np.load(b + "_keep.npz"), json.loads(Path(b + "_keep.json").read_text(encoding="utf-8")),
            json.loads(Path(b + ".json").read_text(encoding="utf-8")))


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


def metrics(d: Path, w, s):
    z, k, j = load(d)
    R, S = group(k["meta"], [trial(z, i) for i in range(len(k["meta"]))])
    il = json.loads((IL[(w, s)] / f"r6a_q10_q5_q6_a36_cfg66_w{w}_d5_pc1_rp_il_s{s}.json").read_text(encoding="utf-8"))
    g2 = {}
    for name, cq in j["cue30"]["rgate"]["core_Q_final"].items():
        ref = [x for x in il["pc1"]["rows"] if x["group"] == name and x["f"] == 0.0][0]
        g2[name.split("@")[0]] = float(np.median(list(cq.values())) / np.median(list(ref["core_Q"].values())))
    cores = {}
    for i, m in enumerate(k["meta"]):
        cores.setdefault(m["memory"], int(len(z[f"c{i}_core"])))
    return {"recall": R, "strict": S, "G2_bite": g2.get("bite"), "G2_danger": g2.get("danger"),
            "wall_s": j.get("wall_s"), "core_sizes": cores}


def day_rates(log: Path, day=5):
    if not log.exists():
        return None
    for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("{") and f'"day": {day},' in line:
            try:
                d = json.loads(line)
                return {"ca3": d.get("ca3"), "ca3i": d.get("ca3i"), "wall_s_day5": d.get("wall_s")}
            except json.JSONDecodeError:
                return None
    return None


def main():
    out, wave = Path(sys.argv[1]), Path(sys.argv[2])
    res, errs = {"seeds": {}}, {}
    for w, s in SEEDS:
        key = f"w{w}_s{s}"
        try:
            r = metrics(R67E / f"rm_{w}_{s}", w, s)
            zz = metrics(wave / f"z_{w}_{s}", w, s)
            nn = metrics(wave / f"n_{w}_{s}", w, s)
            res["seeds"][key] = {"R": r, "Z": zz, "N": nn,
                                 "rates_Z": day_rates(wave / f"job_z_{w}_s{s}.log"), "rates_N": day_rates(wave / f"job_n_{w}_s{s}.log")}
        except Exception as e:                       # reported, never hidden
            errs[key] = repr(e)
    res["errors"] = errs
    done = [v for v in res["seeds"].values()]
    lines = {}
    if len(done) == 3:
        ratios = [v["Z"]["wall_s"] / v["N"]["wall_s"] for v in done]
        lines["S_ratio_mean"] = float(np.mean(ratios))
        lines["S_ratios"] = ratios
        lines["S"] = lines["S_ratio_mean"] <= 0.80
        e = {}
        for m in FLOOR:
            dz = float(np.mean([abs(v["Z"][m] - v["R"][m]) for v in done]))
            dn = float(np.mean([abs(v["N"][m] - v["R"][m]) for v in done]))
            e[m] = {"D_Z": dz, "D_N": dn, "limit": max(1.5 * dn, FLOOR[m]), "pass": dz <= max(1.5 * dn, FLOOR[m])}
        lines["E_metrics"] = e
        lines["E"] = all(x["pass"] for x in e.values())
        q = []
        for v in done:
            rz, rn = v["rates_Z"], v["rates_N"]
            if not rz or not rn:
                q.append(None)
                continue
            q.append(all(abs(rz[c] - rn[c]) / rn[c] <= 0.05 for c in ("ca3", "ca3i")))
        lines["Q_per_seed"] = q
        lines["Q"] = all(x is True for x in q)
        lines["predictions"] = {"P1_S": lines["S"], "P2_ratio_le_070": lines["S_ratio_mean"] <= 0.70, "P3_E": lines["E"], "P4_Q": lines["Q"]}
    res["lines"] = lines
    prof = wave / "profile_day1.txt"
    res["profile_present"] = prof.exists()
    out.write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res["lines"], indent=1, default=float))
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
