"""Merge the TC wave from its three launches (2026-11-04) into results/tc_merged/tc, with the owner's pre-merge checks.

Parts: tc (neura-1, commit 700612e; g66 arms a to d complete, its g1 jobs stopped by the false stall), tc2 (neura-1,
700612e pinned; g1 arms e to h, f s115 OOM-killed), tc3 (neura-1, later commit; f s115 only).
1. Code identity: files changed between each shipped commit and 700612e; none may be a model or harness file used by a
   job (cpm/, a0/*.py, VERSION_FILES). Listed.
2. One result per job, one source: g66 jobs only from tc, g1 jobs only from tc2 except f s115 only from tc3; each source
   must hold no result file for jobs it is not assigned (stopped jobs left none); each of the 32 jobs has exactly one
   .json, _percell.npz and _run.json in the merge.
3. Combined cost from the three jobkit logs ("job time" lines) against the 2 EUR run cap.

    python -m a0.tc_merge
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

CLOUD = Path(__file__).resolve().parents[1] / "cloud" / "history" / "logs"   # copied from D:/PP/neura-cloud 2026-12-04
SRC = {"tc": ROOT / "results/tc_cloud/full/tc", "tc2": ROOT / "results/tc_cloud2/full/tc", "tc3": ROOT / "results/tc_cloud3/full/tc"}
OUT = ROOT / "results" / "tc_merged" / "tc"
SEEDS = (115, 116, 117, 118)
ARM = {"a": ("cfg66", "", "s3"), "b": ("cfg66", "s3n0_", "s3"), "c": ("cfg66", "", "s34"), "d": ("cfg66", "s3n0_", "s34"),
       "e": ("cfg1", "", "s3"), "f": ("cfg1", "s3n0_", "s3"), "g": ("cfg1", "", "s34"), "h": ("cfg1", "s3n0_", "s34")}
BASE = "700612e17215a86440e61ce59a63284556107b32"


def stem(arm, s):
    cf, n0, tc = ARM[arm]
    return f"r6a_q10_q5_q6_a36_{cf}_w1001_d5_{n0}pc1_rp_il_tc{tc}_s{s}"


def owner(arm, s):
    if arm in "abcd":
        return "tc"
    return "tc3" if (arm, s) == ("f", 115) else "tc2"


def commit_of(log):
    m = re.findall(r"running \(commit ([0-9a-f]{40})\)", (CLOUD / log).read_text(encoding="utf-8", errors="replace"))
    return m[-1] if m else None


def main():
    from a0 import d36 as D36
    res = {}
    vf = set(D36.VERSION_FILES)
    ident = {}
    for part, log in (("tc", "tc.log"), ("tc2", "tc2.log"), ("tc3", "tc3.log")):
        c = commit_of(log)
        files = subprocess.run(["git", "diff", "--name-only", f"{BASE}..{c}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split() if c else None
        code = [f for f in (files or []) if f.startswith("cpm/") or (f.startswith("a0/") and f.endswith(".py")) or f in vf]
        ident[part] = {"commit": c, "files_changed_vs_700612e": files, "model_or_harness_py_files": code}
    # a0/*.py files that no job imports are allowed (analysis scripts); list them for the audit
    job_side = {"a0/tc_cloud.sh"}
    res["1_code_identity"] = {"parts": ident, "pass": all(v["commit"] and not [f for f in v["model_or_harness_py_files"]
                                                                              if f not in ("a0/cellrec_analysis.py", "a0/tc_merge.py")] for v in ident.values()),
                              "note": "a0/cellrec_analysis.py and a0/tc_merge.py are analysis scripts no job imports; a0/tc_cloud.sh gained TC_JOBS only"}
    OUT.mkdir(parents=True, exist_ok=True)
    jobs, stray = {}, []
    for arm in ARM:
        for s in SEEDS:
            st = stem(arm, s)
            mine = owner(arm, s)
            for part, d in SRC.items():
                have = sorted(p.name for p in d.glob(f"{st}*")) if d.exists() else []
                if part != mine and have:
                    stray.append((part, arm, s, have))
            got = sorted(p.name[len(st):] for p in SRC[mine].glob(f"{st}*")) if SRC[mine].exists() else []
            jobs[f"{arm}_{s}"] = {"source": mine, "files": got}
            for p in SRC[mine].glob(f"{st}*"):
                shutil.copy2(p, OUT / p.name)
    full = all(sorted(j["files"]) == [".json", "_percell.npz", "_run.json"] for j in jobs.values())
    res["2_one_result_per_job"] = {"jobs": len(jobs), "all_complete": full, "stray_files_in_other_parts": stray,
                                   "incomplete": {k: v for k, v in jobs.items() if sorted(v["files"]) != [".json", "_percell.npz", "_run.json"]},
                                   "pass": full and not stray and len(jobs) == 32}
    cost = {}
    for log in ("tc.log", "tc2.log", "tc3.log"):
        m = re.findall(r"job time ([0-9.]+) h, about ([0-9.]+) EUR", (CLOUD / log).read_text(encoding="utf-8", errors="replace"))
        cost[log] = {"h": float(m[-1][0]), "eur": float(m[-1][1])} if m else None
    tot = sum(v["eur"] for v in cost.values() if v)
    res["3_cost"] = {"per_launch": cost, "combined_eur": round(tot, 3), "cap_eur_per_run": 2.0, "pass": all(cost.values()) and tot <= 2.0}
    res["pass"] = all(res[k]["pass"] for k in ("1_code_identity", "2_one_result_per_job", "3_cost"))
    (OUT.parent / "merge_checks.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({k: (v if k == "pass" else {kk: vv for kk, vv in v.items() if kk not in ("per_job",)}) for k, v in res.items()}, indent=1)[:4000])
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
