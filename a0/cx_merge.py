"""Merge the split CX wave (owner 2026-11-04) into results/cx_merged/cx, with the owner's pre-merge checks.

1. Code identity: files changed between the two shipped commits (neura-1 and neura-2 COMMIT files); none may be a
   model or harness file (anything under cpm/, or a0/*.py, or a VERSION_FILES entry). Listed in the output.
2. No double results: g66 files (cfg66) are taken only from neura-1, g1 files (cfg1) only from neura-2. neura-1 must
   hold no g1 result file (its g1 jobs were stopped by the guard), neura-2 no g66 file. Each of the 16 jobs (2 bases x
   2 arms x 4 seeds) has exactly one .json and one _percell.npz in the merge, and a _run.json if the server wrote one.
3. Combined cost from both jobkit logs (neura-cloud/cx.log, cx2.log "job time" lines) against the 2 EUR run cap.

    python -m a0.cx_merge
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

N1 = ROOT / "results" / "cx_cloud" / "full" / "cx"
N2 = ROOT / "results" / "cx_cloud2" / "full" / "cx"
OUT = ROOT / "results" / "cx_merged" / "cx"
CLOUD = Path(__file__).resolve().parents[1] / "cloud" / "history" / "logs"   # copied from D:/PP/neura-cloud 2026-12-04
SEEDS = (115, 116, 117, 118)
TAGS = {"g66": ("cfg66_w1001_d5_pc1_rp_il_cx", "cfg66_w1001_d5_s3n0_pc1_rp_il_cx"),
        "g1": ("cfg1_w1001_d5_pc1_rp_il_cx", "cfg1_w1001_d5_s3n0_pc1_rp_il_cx")}


def commit_of(log):
    m = re.findall(r"commit ([0-9a-f]{40})", (CLOUD / log).read_text(encoding="utf-8", errors="replace"))
    return m[-1] if m else None


def main():
    from a0 import d36 as D36
    res = {}
    c1, c2 = commit_of("cx.log"), commit_of("cx2.log")
    files = subprocess.run(["git", "diff", "--name-only", f"{c1}..{c2}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    vf = set(D36.VERSION_FILES)
    code = [f for f in files if f.startswith("cpm/") or (f.startswith("a0/") and f.endswith(".py")) or f in vf]
    res["1_code_identity"] = {"neura1_commit": c1, "neura2_commit": c2, "files_changed": files, "model_or_harness_files": code, "pass": not code}
    have1 = sorted(p.name for p in N1.glob("r6a_q10_q5_q6_a36_*_s11?*"))
    have2 = sorted(p.name for p in N2.glob("r6a_q10_q5_q6_a36_*_s11?*"))
    g1_on_n1 = [n for n in have1 if "_cfg1_" in n]
    g66_on_n2 = [n for n in have2 if "_cfg66_" in n]
    OUT.mkdir(parents=True, exist_ok=True)
    per_job = {}
    for arm, src in (("g66", N1), ("g1", N2)):
        for t in TAGS[arm]:
            for s in SEEDS:
                fs = sorted(src.glob(f"r6a_q10_q5_q6_a36_{t}_s{s}*"))
                kinds = [f.name[len(f"r6a_q10_q5_q6_a36_{t}_s{s}"):] for f in fs]
                per_job[f"{t}_s{s}"] = {"server": "neura-1" if src == N1 else "neura-2", "files": kinds}
                for f in fs:
                    shutil.copy2(f, OUT / f.name)
    one_each = all(j["files"].count(".json") == 1 and j["files"].count("_percell.npz") == 1 for j in per_job.values())
    res["2_no_double_results"] = {"g1_files_on_neura1": g1_on_n1, "g66_files_on_neura2": g66_on_n2, "jobs": len(per_job),
                                  "each_job_one_json_one_npz": one_each, "per_job": per_job,
                                  "pass": not g1_on_n1 and not g66_on_n2 and len(per_job) == 16 and one_each}
    cost = {}
    for log in ("cx.log", "cx2.log"):
        m = re.findall(r"job time ([0-9.]+) h, about ([0-9.]+) EUR", (CLOUD / log).read_text(encoding="utf-8", errors="replace"))
        cost[log] = {"h": float(m[-1][0]), "eur": float(m[-1][1])} if m else None
    tot = sum(v["eur"] for v in cost.values() if v)
    res["3_cost"] = {"per_server": cost, "combined_eur": round(tot, 3), "cap_eur_per_run": 2.0, "pass": all(cost.values()) and tot <= 2.0}
    res["pass"] = all(res[k]["pass"] for k in ("1_code_identity", "2_no_double_results", "3_cost"))
    (OUT.parent / "merge_checks.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({k: (v if k == "pass" else {kk: vv for kk, vv in v.items() if kk != "per_job"}) for k, v in res.items()}, indent=1))
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
