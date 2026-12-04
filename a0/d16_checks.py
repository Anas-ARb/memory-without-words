"""D16 build checks (DEVIATIONS.md D16 item 2): D14's checks (a) to (d), the loop check and the probe after-discharge,
unchanged, run on D16 (version 77c57dc7), plus the lived after-discharge form "amended after D14's failure" against
the route-off twin (results/d16_checks/twin_windows.json, recorded by a0.d16 twin); D14's original lived form is
reported, not gated. This file is not a version file: a0/route.py and a0/d16.py are imported, not edited; D14's check
functions get D16's circuit class, version, output folder and label at run time.

    python -m a0.d16_checks a | b | d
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

from cpm.circuit_d16 import D16Circuit  # noqa: E402
from a0 import d13 as D, d16 as D16, route as RT, runner as A  # noqa: E402

D16_VERSION = "77c57dc7bba94aa11032ce93e242b79f78d255634d0ff1f7b25e5e797ccba8f9"


def use_d16():
    RT.RouteCircuit = D16Circuit
    RT.version = D16.version
    RT.OUT = D16.OUT
    RT.LABEL = "D16 build check, not a result. Stage A0. Mechanism only, synthetic data. Not a Stage A result."


def checks_main(which):
    if D16.version() != D16_VERSION:
        raise SystemExit(f"D16 version is {D16.version()[:12]}, not 77c57dc7: not run")
    use_d16()
    D16.OUT.mkdir(parents=True, exist_ok=True)
    p16, sha = D16.load_params()
    rep = {"label": RT.LABEL, "version": D16.version(), "params_sha256": sha}
    t0 = time.time()
    if which == "a":
        ok = RT.check_a(rep)
    elif which == "b":
        ok, _ = RT.check_b(rep, p16)
        ok = ok and bool(rep.get("c", {}).get("pass"))
    else:
        RT.check_d(rep, p16)
        rep["d"]["after_discharge_lived"]["label"] = "D14's original form, reported only (not gated in D16)"
        tw = json.loads((D16.OUT / "twin_windows.json").read_text(encoding="utf-8"))
        ik = lambda ws: [dict(w, rates={int(k): v for k, v in w["rates"].items()}) for w in ws]  # noqa: E731
        twin, d14 = ik(tw["twin"]), ik(tw["d14"])
        route_w, _ = D16.lived_windows(p16, 101, 2, D16Circuit)
        am = D16.amended_form(route_w, twin)
        per = []
        for wr, wt, w14 in zip(route_w, twin, d14):
            for g in wr["groups"]:
                per.append({"window": wr["i"], "day": wr["day"], "group": g, "d16_ens_hz": wr["rates"][g][1],
                            "twin_ens_hz": wt["rates"][g][1], "d14_ens_hz": w14["rates"][g][1],
                            "d16_minus_twin": wr["rates"][g][1] - wt["rates"][g][1],
                            "d14_minus_twin": w14["rates"][g][1] - wt["rates"][g][1],
                            "limit": max(2 * wt["rates"][g][1], 1.0),
                            "d16_ev_hz": wr["rates"][g][0], "twin_ev_hz": wt["rates"][g][0]})
        rep["d"]["after_discharge_lived_amended"] = {**am, "per_window": per}
        rep["d"]["stop"] = bool(rep["d"]["ceiling_breaches"]) or not rep["d"]["L4_lived"]["pass"] or not am["pass"]
        ok = (not rep["d"]["stop"]) and rep["scorer_refusal"]["pass"]
    rep["wall_s"] = round(time.time() - t0, 1)
    (D16.OUT / f"check_{which}.json").write_text(json.dumps(rep, indent=1, default=str), encoding="utf-8")
    print(json.dumps({"which": which, "pass": ok, "wall_s": rep["wall_s"]}), flush=True)
    return 0 if ok else 1


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("which", choices=("a", "b", "d"))
    a = ap.parse_args(argv)
    if D.busy():
        raise SystemExit(f"{D.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    return checks_main(a.which)


if __name__ == "__main__":
    sys.exit(main())
