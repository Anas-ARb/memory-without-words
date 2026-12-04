"""D30 (DEVIATIONS.md D30): D25 check (c)'s turn-on co-measure at S10c, seed 101, on D27r's frozen arm-T state, set
against D27r's lived read drive. Report-only; gates nothing; not a result.

turn_on is built from a0/route.py's own source with one change: cells(g) slices the CA1r and EC5 registers by the
circuit's register size (120 at S10c) instead of 12. A text check confirms nothing else differs.

    python -m a0.d30_turnon run
"""
from __future__ import annotations

import hashlib
import inspect
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d18 as D18, d27r as R  # noqa: E402
from a0 import guards as G, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit_s10c import S10cCircuit  # noqa: E402

RT = D18.RT
OUT = ROOT / "results" / "d30"
D27R_DIR = ROOT / "results" / "d27r" / "9bb7fc221f66b68fd388068f3a69a2b6fa77feeaecb9b83ea300157a6d6fe129"
D21_DIR = R.D21_DIR


def make_turn_on():
    src = inspect.getsource(RT.turn_on)
    new = src.replace('"ca1r": np.arange(c.sl["ca1r"][0] + g * 12, c.sl["ca1r"][0] + (g + 1) * 12)',
                      '"ca1r": np.arange(c.sl["ca1r"][0] + g * REG_, c.sl["ca1r"][0] + (g + 1) * REG_)')
    new = new.replace('"ec5": np.arange(c.sl["ec5"][0] + g * 12, c.sl["ec5"][0] + (g + 1) * 12)',
                      '"ec5": np.arange(c.sl["ec5"][0] + g * REG_, c.sl["ec5"][0] + (g + 1) * REG_)')
    new = new.replace("    c = r.c\n", "    c = r.c\n    REG_ = int(c.sizes[\"reg\"])\n", 1)
    a = [ln for ln in new.splitlines() if "REG_ = int" not in ln]
    a = [ln.replace("g * REG_", "g * 12").replace("(g + 1) * REG_", "(g + 1) * 12") for ln in a]
    if a != src.splitlines() or new == src:
        raise SystemExit("D30: turn_on text check failed")
    ns = dict(vars(RT))
    exec(compile(new, "<d30_turn_on>", "exec"), ns)
    return ns["turn_on"]


def lived_drive(path):
    """Ensemble spikes per s at the learned-state P cues (total and per cell), per round."""
    d = json.loads(Path(path).read_text(encoding="utf-8"))
    ens = [np.asarray(e) for e in d["ev_ensembles"]]
    rs = 0.3 * float(d["a0"].get("time_scale", 1.0))
    out = []
    for lv in d["d18"]["levels"]:
        g = lv["G"]
        P_ = [p for p in d["probes"] if p.get("state") == "learned" and p.get("tag") == "armA" and p.get("which") == "P"
              and p.get("round") == lv["round"]]
        tot = [float(np.asarray(p["ca3"])[ens[g]].sum() / rs) for p in P_]
        out.append({"round": lv["round"], "P": lv["P"], "G": g, "read_level": lv["read_level"],
                    "ens_spikes_per_s_total": float(np.mean(tot)), "per_cell_hz": float(np.mean(tot) / len(ens[g])),
                    "n_cells": int(len(ens[g]))})
    return out


def run():
    turn_on = make_turn_on()
    p, _ = R.load_cand()
    params = dict(p, btsp_wmax=2.0, d20_trig_off=True)
    RT.RouteCircuit = S10cCircuit
    world = W.build(1)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    t0 = time.perf_counter()
    r = R.D27rRunner(world, params, 101)
    rr = r._live_day(1, by_day)
    gp, gn = r._guard_cues(1)
    g1 = G.g1_day(rr, gp, gn, r.c)
    g1["day"] = 1
    r.out["a0"]["g1"].append(g1)
    r._day_probes(1)
    r._advance(D18.READ_T)
    r._freeze(1, False)
    ref = json.loads((D27R_DIR / "w1_s101_T.json").read_text(encoding="utf-8"))["d15"]["frozen_hash"]
    same = r.frozen == ref
    if not same:
        raise A.HarnessFault(f"D30: frozen state {r.frozen[:8]} differs from D27r T's {ref[:8]}")
    t1 = time.perf_counter()
    res = turn_on(r, 1)
    n_ens = int(len(r.c.ev_ca3[0]))
    for row in res["rows"]:
        row["per_cell_hz"] = row["ensemble_spikes_per_s"] / n_ens
    out = {"label": "D30 turn-on co-measure at S10c, report-only, not a result", "seed": 101, "frozen_hash_equal_d27r_T": same,
           "turn_on": res, "switch_point_total_spikes_per_s": res["turn_on_spikes_per_s"],
           "switch_point_per_cell_hz": None if res["turn_on_spikes_per_s"] is None else res["turn_on_spikes_per_s"] / n_ens,
           "lived_read_drive_d27r_B_s101": lived_drive(D27R_DIR / "w1_s101_B.json"),
           "lived_read_drive_d21_B_s101_12cells": lived_drive(D21_DIR / "w1_s101_B.json"),
           "wall_s_day1": t1 - t0, "wall_s_turn_on": time.perf_counter() - t1}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "turn_on_s10c_s101.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    print(json.dumps({"frozen_equal": same, "switch_total": out["switch_point_total_spikes_per_s"],
                      "switch_per_cell_hz": out["switch_point_per_cell_hz"],
                      "rows": [(x["level_hz"], x["loop_cut"], round(x["hit"], 2), round(x["per_cell_hz"], 2)) for x in res["rows"]],
                      "lived_s10c": [(x["round"], round(x["per_cell_hz"], 2)) for x in out["lived_read_drive_d27r_B_s101"]],
                      "lived_d21": [(x["round"], round(x["per_cell_hz"], 2)) for x in out["lived_read_drive_d21_B_s101_12cells"]],
                      "c1": res["c1_pass"], "c3": res["c3_pass"], "loop": {k: res["loop"][k] for k in ("L1_pass", "L2_pass", "L3_pass")}},
                     default=str))


def main(argv=None):
    from a0 import d13 as D13
    if D13.busy():
        raise SystemExit(f"{D13.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
