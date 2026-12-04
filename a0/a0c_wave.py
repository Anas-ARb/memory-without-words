"""A0c waves (DEVIATIONS.md A0c item 11 step 4), one single-threaded process per run.

    python -m a0.a0c_wave --jobs 3b --workers 5        # wave 1: plasticity-off, seed 101, one per world
    python -m a0.a0c_wave --jobs main --workers 15     # wave 2: the 25 main runs

Results and logs: results/a0c/w<world>_s<seed>_<cond>.json and .log; summary results/a0c/wave_<jobs>.json. A finished
output is never overwritten (skipped).
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "a0c"
WORLDS = (12, 14, 18, 19, 22)
SEEDS = (101, 102, 103, 104, 105)


def jobs(kind):
    if kind == "3b":
        return [(w, 101, "plastoff") for w in WORLDS]
    return [(w, s, "main") for w in WORLDS for s in SEEDS]


def run_job(job):
    w, s, c = job
    out = OUT / f"w{w}_s{s}_{c}.json"
    if out.exists():
        return {"job": out.stem, "skipped": "exists"}
    t0 = time.time()
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1",
               NUMBA_NUM_THREADS="1", PYTHONHASHSEED="0")
    with open(out.with_suffix(".log"), "w") as log:
        p = subprocess.run([sys.executable, "-m", "a0.a0c", "--world", str(w), "--seed", str(s), "--cond", c,
                            "--out", str(out)], cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, env=env)
    status = json.loads(out.read_text(encoding="utf-8"))["a0"]["status"] if out.exists() else None
    return {"job": out.stem, "exit": p.returncode, "status": status, "wall_s": round(time.time() - t0, 1)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", choices=("3b", "main"), required=True)
    ap.add_argument("--workers", type=int, default=15)
    a = ap.parse_args(argv)
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    with ThreadPoolExecutor(a.workers) as ex:
        done = list(ex.map(run_job, jobs(a.jobs)))
    for r in done:
        print(json.dumps(r), flush=True)
    bad = [r for r in done if r.get("exit") not in (None, 0)]
    (OUT / f"wave_{a.jobs}.json").write_text(json.dumps({"jobs": a.jobs, "wall_s": round(time.time() - t0, 1),
                                                          "results": done, "n_failed": len(bad)}, indent=1),
                                             encoding="utf-8")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
