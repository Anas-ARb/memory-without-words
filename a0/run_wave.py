"""Run A0 jobs in parallel, one single-threaded process each (DEVIATIONS.md D6 to D6h, A0b).

    python -m a0.run_wave --jobs pipeline --workers 2      # world 1, seed 101: main, then its plasticity-off control
    python -m a0.run_wave --jobs a0 --workers 15           # the D6h worlds: the 60 A0 runs

The 60 A0 runs: per D6h world, main and plasticity-off at circuit seeds 101 to 105 (D6c), shuffled labels and 8c
(evoff1) at seed 101. A0b item 5: every control starts only after its paired main run has finished and is frozen at
that run's L (--pair-with); the mains go first, each main's controls are queued when it finishes. A finished output
is never overwritten (the job is skipped). Results and logs: <results>/w<world>_s<seed>_<cond>.json and .log (results
folder from a0/paths.py, results/a0b/ by default); the wave summary in <results>/wave_<jobs>.json.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0.paths import results_dir  # noqa: E402

OUT = results_dir()
SEEDS = (101, 102, 103, 104, 105)


def jobs(kind):
    """Main runs, each with the controls paired to it (A0b item 5)."""
    if kind == "pipeline":
        return {(1, 101): ["plastoff"]}
    from a0.worlds import a0_worlds
    out = {}
    for w in a0_worlds():                                            # D6h
        for s in SEEDS:
            out[(w, s)] = ["plastoff"] + (["shuffle", "evoff1"] if s == 101 else [])
    return out


def aion2_running() -> bool:
    if sys.platform != "win32":
        return False
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "(Get-Process -Name AION2 -ErrorAction SilentlyContinue | Measure-Object).Count"],
                       capture_output=True, text=True)
    return r.stdout.strip() not in ("", "0")


def run_job(job):
    w, s, c = job
    out = OUT / f"w{w}_s{s}_{c}.json"
    pair = [] if c == "main" else ["--pair-with", str(OUT / f"w{w}_s{s}_main.json")]
    if pair and not out.exists():
        from a0.runner import paired_main_L
        try:
            paired_main_L(Path(pair[1]), w, s)
        except SystemExit as e:                                  # main stopped as unstable or missing: no pair
            return {"job": f"w{w}_s{s}_{c}", "skipped": f"not run: {e}"}
    if out.exists():
        return {"job": f"w{w}_s{s}_{c}", "skipped": "exists"}
    while aion2_running():
        time.sleep(60)
    t0 = time.time()
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1",
               NUMBA_NUM_THREADS="1", PYTHONHASHSEED="0")
    with open(out.with_suffix(".log"), "w") as log:
        p = subprocess.run([sys.executable, "-m", "a0.runner", "--world", str(w), "--seed", str(s), "--cond", c,
                            "--out", str(out)] + pair, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, env=env)
    status = None
    if out.exists():
        try:
            status = json.loads(out.read_text(encoding="utf-8"))["a0"]["status"]
        except Exception as e:                                   # noqa: BLE001  (reported, never swallowed silently)
            status = f"unreadable: {e}"
    return {"job": f"w{w}_s{s}_{c}", "exit": p.returncode, "status": status, "wall_s": round(time.time() - t0, 1)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", choices=("pipeline", "a0"), required=True)
    ap.add_argument("--workers", type=int, default=15)
    a = ap.parse_args(argv)
    if aion2_running():
        raise SystemExit("AION2 is running: no study runs (owner rule)")
    OUT.mkdir(parents=True, exist_ok=True)
    plan = jobs(a.jobs)
    n_jobs = sum(1 + len(v) for v in plan.values())
    t0 = time.time()
    done = []
    with ThreadPoolExecutor(a.workers) as ex:
        pending = {ex.submit(run_job, (w, s, "main")): (w, s, "main") for (w, s) in plan}
        while pending:
            fin, _ = wait(list(pending), return_when=FIRST_COMPLETED)
            for f in fin:
                w, s, c = pending.pop(f)
                r = f.result()
                done.append(r)
                print(time.strftime("%H:%M:%S"), json.dumps(r), flush=True)
                if c == "main":                                      # A0b item 5: its controls follow its L
                    for cc in plan[(w, s)]:
                        pending[ex.submit(run_job, (w, s, cc))] = (w, s, cc)
    js = list(range(n_jobs))
    bad = [r for r in done if r.get("exit") not in (None, 0)]
    summary = {"jobs": a.jobs, "n": len(js), "workers": a.workers, "wall_s": round(time.time() - t0, 1),
               "results": done, "n_failed_process": len(bad)}
    (OUT / f"wave_{a.jobs}.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "results"}), flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
