"""D16 (DEVIATIONS.md D16): driver, version, the route-off twin and the amended lived after-discharge form, on D14.

    python -m a0.d16 twin       # FIRST (owner): the route-off twin, world 1, seed 101, lived days 1 and 2, with the
                                # D3 window recorder; beside it D14's route-on days 1 and 2 replayed with the same
                                # recorder, so that the after-event windows that failed D14's check (d) are named

Amended lived after-discharge form ("amended after D14's failure", D16 item 2): in every D3 window after a visit with
events, the ensemble of each group of that visit fires at most max(2 x the twin's rate in the same window, 1 Hz per
cell); the twin is the same seed, world, days and D3 windows on D14 code with the switch off. D14's original form
(against the windows after event-free visits) is computed and reported, not gated.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import world as W  # noqa: E402
from cpm.circuit import EV_CELLS  # noqa: E402
from cpm.circuit_d16 import D16Circuit  # noqa: E402
from a0 import d13 as D, route as RT, runner as A  # noqa: E402

PARAMS_FILE = ROOT / "a0" / "params_d16.json"
PARAMS_SHA256 = "d7ba0dec5b8e7b38a7c7b8dd1c55ac8d021db542160161f626a402ec9c2795bc"
VERSION_FILES = RT.VERSION_FILES + ("cpm/circuit_d16.py", "a0/d16.py")
OUT = ROOT / "results" / "d16_checks"
LABEL_AMENDED = "amended after D14's failure"


def load_params():
    p = json.loads(PARAMS_FILE.read_text(encoding="utf-8"))
    sha = hashlib.sha256(A.canonical(p)).hexdigest()
    if sha != PARAMS_SHA256:
        raise SystemExit(f"D16 parameter file sha256 {sha} is not {PARAMS_SHA256}")
    p14, _ = RT.load_params()
    if {k: v for k, v in p.items() if k != "eci_to_event"} != p14 or p.get("eci_to_event") is not False:
        raise SystemExit("D16 parameter file is not params_d14 plus eci_to_event false")
    return p, sha


def version() -> str:
    def fsha(f):
        return hashlib.sha256((ROOT / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    text = "".join(f"{f} {fsha(f)}\n" for f in VERSION_FILES) + f"params {PARAMS_SHA256}\n"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class WindowRunner(RT.RouteRunner):
    """RouteRunner (D14 code) that records every D3 window (index, previous visit's groups, per-group event-cell and
    ensemble rates per cell) whether the route switch is on or off; circuit class chosen by the caller."""

    def __init__(self, world, params, seed, cond, circuit_cls=None):
        super().__init__(world, params, seed, cond)
        if circuit_cls is not None:
            self.c = circuit_cls(self.enc.n, len(W.GROUPS), params, seed=seed)
            self._pm = self.c.plastic > 0
            self.d13 = self.c.d13
            self.has_route = self.c.route
        self.windows = []

    def _d3(self, arrival):
        c0, s0 = self.c.counts.copy(), self.sim_s
        A.R.Runner._d3(self, arrival)
        dur = self.sim_s - s0
        if dur <= 0:
            return
        d = self.c.counts - c0
        v0 = self.c.sl["ev"][0]
        rates = {g: [float(d[v0 + g * EV_CELLS: v0 + (g + 1) * EV_CELLS].mean() / dur),
                     float(d[self.c.ev_ca3[g]].mean() / dur)] for g in range(len(W.GROUPS))}
        self.windows.append({"i": len(self.windows), "day": getattr(self, "cur_day", None),
                             "groups": list(self._last_groups), "dur_s": dur, "rates": rates})


def lived_windows(params, seed, days, circuit_cls=None):
    world = W.build(1)
    r = WindowRunner(world, params, seed, "main", circuit_cls)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    from a0 import guards as G
    for day in range(1, days + 1):
        rr = r._live_day(day, by_day)
        gp, gn = r._guard_cues(day)
        g1 = G.g1_day(rr, gp, gn, r.c)
        g1["day"] = day
        r.out["a0"]["g1"].append(g1)
        r._day_probes(day)
    return r.windows, r.sim_s


def original_form(windows) -> list:
    """D14's lived form: against the mean rate of the same cells in windows after event-free visits."""
    base = {}
    for w in windows:
        if not w["groups"]:
            for g, (e, n) in w["rates"].items():
                base.setdefault(int(g), []).append((e, n))
    base = {g: (np.mean([x[0] for x in v]), np.mean([x[1] for x in v])) for g, v in base.items()}
    fails = []
    for w in windows:
        for g in w["groups"]:
            e, n = w["rates"][g]
            be, bn = base.get(g, (0.0, 0.0))
            if e > max(2 * be, 1.0) or n > max(2 * bn, 1.0):
                fails.append({"window": w["i"], "group": g, "ev_hz": e, "ens_hz": n, "limit_ev": max(2 * be, 1.0),
                              "limit_ens": max(2 * bn, 1.0)})
    return fails


def amended_form(route_windows, twin_windows) -> dict:
    """D16 item 2: the just-active groups' ensembles against the twin's rate in the same window."""
    if [w["groups"] for w in route_windows] != [w["groups"] for w in twin_windows]:
        raise A.HarnessFault("route and twin D3 windows differ in their schedule")
    fails, n = [], 0
    for wr, wt in zip(route_windows, twin_windows):
        for g in wr["groups"]:
            n += 1
            lim = max(2 * wt["rates"][g][1], 1.0)
            if wr["rates"][g][1] > lim:
                fails.append({"window": wr["i"], "group": g, "ens_hz": wr["rates"][g][1], "twin_ens_hz": wt["rates"][g][1],
                              "limit": lim})
    return {"label": LABEL_AMENDED, "n_checked": n, "fails": fails, "pass": not fails}


def twin_main():
    """Owner: run the route-off twin first and report group 2's ensemble rate in the windows that failed D14 (d)."""
    p14, _ = RT.load_params()
    off = dict(p14, route=False)
    t0 = time.time()
    tw, sim_t = lived_windows(off, 101, 2)
    t1 = time.time()
    d14, sim_r = lived_windows(p14, 101, 2)                 # D14 as it ran (code c8438bf), route on, same recorder
    t2 = time.time()
    if [w["groups"] for w in tw] != [w["groups"] for w in d14]:
        raise SystemExit("twin and D14 D3 window schedules differ")
    f14 = original_form(d14)
    named = [f for f in f14 if f["group"] == 2]
    out = {"label": "D16 route-off twin (first step, owner), build check, not a result",
           "d14_original_form_fails_replayed": f14,
           "group2_windows": [{"window": f["window"], "day": d14[f["window"]]["day"], "groups": d14[f["window"]]["groups"],
                               "d14_route_on_ens_hz": d14[f["window"]]["rates"][2][1],
                               "twin_ens_hz": tw[f["window"]]["rates"][2][1],
                               "twin_all_groups_ens_hz": {g: v[1] for g, v in tw[f["window"]]["rates"].items()},
                               "twin_all_groups_ev_hz": {g: v[0] for g, v in tw[f["window"]]["rates"].items()},
                               "d14_all_groups_ens_hz": {g: v[1] for g, v in d14[f["window"]]["rates"].items()}}
                              for f in named],
           "n_windows": len(tw), "n_after_event": sum(1 for w in tw if w["groups"]),
           "twin_group2_ens_hz_after_event_windows_with_group2": [w["rates"][2][1] for w in tw if 2 in w["groups"]],
           "speed": {"twin": [sim_t, t1 - t0], "d14_replay": [sim_r, t2 - t1]}}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "twin.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    (OUT / "twin_windows.json").write_text(json.dumps({"twin": tw, "d14": d14}), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("group2_windows", "d14_original_form_fails_replayed", "n_windows",
                                          "n_after_event", "speed")}, indent=1, default=str))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("twin")
    a = ap.parse_args(argv)
    if D.busy():
        raise SystemExit(f"{D.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    if a.cmd == "twin":
        return twin_main()
    return 1


if __name__ == "__main__":
    sys.exit(main())
