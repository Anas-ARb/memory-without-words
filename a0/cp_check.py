"""CP build checks at 800 cells (PC; DEVIATIONS CP), world 1001, 2 lived days. Each run in its own process: two runs in
one process are not bit-identical (some module-level state carries over; the first run in a process reproduces the
earlier checks), and every cloud job is its own process.
1. The CP probe is transparent: g66 with and without the probe give the same rates and weights (separate processes),
   and two no-probe runs agree (determinism control).
2. The replayed g66 cores equal the actual cores every day (g66 arm).
3. Probe rows exist in g66 and g1 (g1 probes the same cells); dP, dQ; A silent when muted.

    python -m a0.cp_check
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def run(arm, with_cp, days=2):
    import os
    os.environ["NEURA_WORLD_DIR"] = str(ROOT / "results" / "worlds")
    from a0 import world_ship
    world_ship.install()
    from a0 import cf_check as CC, cp_probe as CP, d47  # noqa: F401  (d47 installs the loader on import: import it first)
    from cpm import world as W
    orig = W.build
    W.build = lambda seed, *a, **k: orig(1001)
    try:
        r, p = CC.runner(arm)
    finally:
        W.build = orig
    if not any(4 in [m.place for m in r.w["moments"] if "bite" in m.events and m.day == d] for d in (1, 2, 3, 4)):
        raise SystemExit("CP check: world 1001 not loaded")
    out = None
    from a0.d45 import hn1_attach
    hn1 = hn1_attach(r)                                   # in both runs, so only the probe differs
    if with_cp:
        out = CP.attach(r, hn1, r.w)
    res = r.run_lived(Path(tempfile.mkdtemp()) / f"{arm}_{with_cp}.json", days)
    return r, res, out


def summ(cp):
    out = []
    for q in cp["rows"]:
        P = q["place"]
        Qs = [k for k in q["B_free"] if k != P]
        dP = q["B_free"][P] - q["B_mutedA"][P]
        dQ = float(np.mean([q["B_free"][k] - q["B_mutedA"][k] for k in Qs]))
        out.append({"day": q["day"], "group": q["group"], "place": P, "n_core": q["n_core"], "dP": dP, "dQ": dQ,
                    "A_free_hz_P": q["A_free_hz"][P], "B_free_P": q["B_free"][P], "B_mutedA_P": q["B_mutedA"][P],
                    "A_muted_spikes_max": max(q["A_muted_spikes"].values())})
    return out


def one(arm, with_cp, out_file):
    from a0 import runner as A
    A.below_normal()
    r, res, cp = run(arm, with_cp)
    doc = {"rates": [{k: x.get(k) for k in ("day", "ca3", "ca3i")} for x in res["rates"]],
           "w_sha": hashlib.sha256(np.ascontiguousarray(r.c.w).tobytes()).hexdigest(),
           "cp_checks": cp["checks"] if cp else None, "rows": summ(cp) if cp else None,
           "mem_places": cp["mem_places"] if cp else None}
    Path(out_file).write_text(json.dumps(doc, default=str), encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--one", nargs=3, default=None, metavar=("ARM", "CP", "OUT"))
    a = ap.parse_args(argv)
    if a.one:
        one(a.one[0], a.one[1] == "1", a.one[2])
        return 0
    from a0 import d36 as D36
    t0 = time.perf_counter()
    tmp = Path(tempfile.mkdtemp())
    jobs = {"g66_nocp_a": ("g66", "0"), "g66_nocp_b": ("g66", "0"), "g66_cp": ("g66", "1"), "g1_cp": ("g1", "1")}
    procs = {k: subprocess.Popen([sys.executable, "-m", "a0.cp_check", "--one", arm, cp, str(tmp / f"{k}.json")], cwd=str(ROOT))
             for k, (arm, cp) in jobs.items()}
    rc = {k: p.wait() for k, p in procs.items()}
    doc = {k: json.loads((tmp / f"{k}.json").read_text(encoding="utf-8")) for k in jobs if rc[k] == 0}
    res = {"exit_codes": rc}
    a_, b_, c_ = doc.get("g66_nocp_a"), doc.get("g66_nocp_b"), doc.get("g66_cp")
    res["0_determinism_two_nocp_runs"] = bool(a_ and b_ and a_["rates"] == b_["rates"] and a_["w_sha"] == b_["w_sha"])
    res["1_transparent"] = {"rates_equal": bool(a_ and c_ and a_["rates"] == c_["rates"]), "w_equal": bool(a_ and c_ and a_["w_sha"] == c_["w_sha"]),
                            "nocp_rates": a_["rates"] if a_ else None, "cp_rates": c_["rates"] if c_ else None}
    res["2_replay_equals_actual"] = c_["cp_checks"] if c_ else None
    res["3_rows_g66"] = c_["rows"] if c_ else None
    res["3_rows_g1"] = doc["g1_cp"]["rows"] if "g1_cp" in doc else None
    res["mem_places"] = c_["mem_places"] if c_ else None
    res["version"] = D36.version()
    res["pass"] = bool(res["0_determinism_two_nocp_runs"] and res["1_transparent"]["rates_equal"] and res["1_transparent"]["w_equal"]
                       and c_ and c_["cp_checks"] and all(x["replay_equals_actual"] for x in c_["cp_checks"])
                       and all(x["A_muted_spikes_max"] == 0 for x in (res["3_rows_g66"] or []) + (res["3_rows_g1"] or [])))
    res["wall_s"] = time.perf_counter() - t0
    out = ROOT / "results" / "cp" / "checks_800.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if not k.startswith("3_")}, default=str))
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
