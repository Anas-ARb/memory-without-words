"""Run Stage A: every (world, circuit seed, condition) as its own single process, several in parallel.

    python run_all.py --worlds 2 3 4 5 6 --workers 4 [--only main]

Conditions per world (TESTS_DECLARED.md 1.1, 5, 5.1): main with circuit seeds 101 to 105 (sleep replay); with circuit
seed 101: no sleep, dose-matched awake re-presentation, plasticity off from day 1, place labels shuffled, event-to-CA3
plasticity off from day 39 (8c). Refuses to start while AION2 runs (owner rule) and checks it before every job.
Results: results/stage_a/w<world>_s<seed>_<condition>.json, logs beside them.
"""
import argparse
import json
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "results" / "stage_a"
CONDS = {"main": {"sleep": "replay"}, "nosleep": {"sleep": "none"}, "dose": {"sleep": "dose"},
         "plastoff": {"sleep": "replay", "plasticity_off": True}, "shuffle": {"sleep": "replay", "shuffle_labels": True},
         "evoff39": {"sleep": "replay", "lesion_ev_plast_from": 39}}


def aion2_running() -> bool:
    if sys.platform != "win32":
        return False
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "(Get-Process -Name AION2 -ErrorAction SilentlyContinue | Measure-Object).Count"],
                       capture_output=True, text=True)
    return r.stdout.strip() not in ("", "0")


def job(world, seed, cond):
    out = OUT / f"w{world}_s{seed}_{cond}.json"
    if out.exists():
        return f"{out.name} exists"
    while aion2_running():
        time.sleep(60)
    code = ("import json,sys; from pathlib import Path; from cpm import world as W, circuit as C, run as R;"
            f"w=W.build({world}); r=R.Runner(w, C.default_params(), {seed}, json.loads(sys.argv[1]));"
            f"r.run(Path(sys.argv[2]))")
    with open(out.with_suffix(".log"), "w") as log:
        p = subprocess.run([sys.executable, "-c", code, json.dumps(CONDS[cond]), str(out)], cwd=HERE, stdout=log,
                           stderr=subprocess.STDOUT)
    return f"{out.name} exit {p.returncode}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--worlds", type=int, nargs="+", required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--only", nargs="*", default=None)
    a = ap.parse_args()
    if aion2_running():
        raise SystemExit("AION2 is running: no study runs (owner rule)")
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = []
    for wd in a.worlds:
        for s in range(101, 106):
            jobs.append((wd, s, "main"))
        for c in CONDS:
            if c != "main":
                jobs.append((wd, 101, c))
    if a.only:
        jobs = [j for j in jobs if j[2] in a.only]
    with ThreadPoolExecutor(a.workers) as ex:
        for msg in ex.map(lambda j: job(*j), jobs):
            print(time.strftime("%H:%M"), msg, flush=True)


if __name__ == "__main__":
    main()
