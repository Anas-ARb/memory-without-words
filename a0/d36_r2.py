"""D36 R2 (DEVIATIONS.md D36 item 9): the D10 positive control (items 1 to 7 and D11, unchanged) on the D36 version at
800 cells, R1 off, seeds 101 to 110, plasticity-off condition, plants at cap, arms A, B, C. a0/positive_control.py runs
unedited: its D10Runner is composed onto the route runner (RT.RouteRunner, with RT.RouteCircuit = D36Circuit), which
carries the plasticity-off condition, as a0/d15_on_d16.py substituted the circuit for D15. Pass rule D26 item 1 (v):
each arm's rule on 101 to 105 and on 106 to 110 separately. Hold rule D32 item 7: an A2 or A3 failure stops D36.
r_on is D36's start value 2.5 Hz (nothing is calibrated before R2). Outputs: results/d36/r2/ ("build check").

    python -m a0.d36_r2 run --seed 101 [--time-scale 0.01]
    python -m a0.d36_r2 evaluate
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d36 as D36, positive_control as PC, route as RT, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402

OUT = D36.OUT / "r2"
SEEDS = tuple(range(101, 111))


class D36D10Runner(PC.D10Runner, RT.RouteRunner):
    pass


def run_seed(seed, scale=1.0):
    RT.RouteCircuit = D36Circuit
    params = A.apply_time_scale(scale, D36.d36_params("800"))
    world = W.build(PC.WORLD)
    t0 = time.perf_counter()
    run = D36D10Runner(world, params, seed)
    run.out["a0"].update({"world": PC.WORLD, "time_scale": scale, "dry_run": scale != 1.0, "label": PC.LABEL +
                          " D36 R2 build check, not a result.", "d36_version": D36.version()})
    sub = OUT / ("dry" if scale != 1.0 else "runs")
    sub.mkdir(parents=True, exist_ok=True)
    out = sub / f"w1_s{seed}_d10.json"
    if out.exists() and scale == 1.0:
        raise SystemExit(f"{out} exists: refusing to overwrite")
    res = run.run_a0(out)
    print(json.dumps({"seed": seed, "status": res["a0"]["status"], "sim_s": round(res["sim_s"], 1),
                      "wall_s": round(time.perf_counter() - t0, 1),
                      "wall_per_sim": round((time.perf_counter() - t0) / max(res["sim_s"], 1e-9), 4),
                      "peak_mb": round(res["peak_rss_mb"])}), flush=True)
    return out


SCOPE = ("D36 R2 (DEVIATIONS D36 R2): positive control, D10 items 1 to 7 and D11 on the D36 build at 800 cells, R1 off, plasticity off, seeds 101 to 110, arms A, B, C; this field covers arms A and C and the A2/A3 hold rule only")   # owner 2026-11-02: no bare "pass" field


def evaluate():
    world = W.build(PC.WORLD)
    per = {}
    for s in SEEDS:
        f = OUT / "runs" / f"w1_s{s}_d10.json"
        if f.exists():
            per[s] = PC.analyse_seed(json.loads(f.read_text(encoding="utf-8")), world)
    halves = {"101_105": [per[s] for s in SEEDS[:5] if s in per], "106_110": [per[s] for s in SEEDS[5:] if s in per]}
    res = {h: PC.evaluate(v) for h, v in halves.items() if len(v) == 5}
    arm_pass = {a: all(res[h][a]["verdict"] == "PASS" for h in res) and len(res) == 2 for a in ("A", "B", "C")}
    hold = {h: {k: res[h]["A"]["items"][k]["pass"] for k in res[h]["A"]["items"] if k.startswith(("A2", "A3"))}
            for h in res}
    hold_ok = all(all(v.values()) for v in hold.values()) and len(res) == 2
    return D36.write_check("r2", {"n_seeds": len(per), "halves": res, "arm_pass_both_halves": arm_pass,
                                  "hold_rule_A2_A3": hold, "hold_ok": hold_ok, "pass_rule": "arms A and C both halves (D36a Part A)",
                                  "check": SCOPE, "arm_B_verdict": "PASS" if arm_pass["B"] else "FAIL (not in the pass rule)",
                                  "armA_C_hold_rule_pass": bool(arm_pass["A"] and arm_pass["C"] and hold_ok)})


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    rp = sub.add_parser("run")
    rp.add_argument("--seed", type=int, required=True)
    rp.add_argument("--time-scale", type=float, default=1.0)
    sub.add_parser("evaluate")
    a = ap.parse_args(argv)
    if a.cmd == "evaluate":
        return 0 if evaluate()["pass"] else 1
    from a0 import d13 as D13
    if D13.busy():
        raise SystemExit(f"{D13.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    if not D36.check_gen()["pass"]:
        raise SystemExit("check-gen failed: refusing")
    run_seed(a.seed, a.time_scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
