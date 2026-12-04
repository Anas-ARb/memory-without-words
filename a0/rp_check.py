"""RP build checks at 800 cells (PC; DEVIATIONS RP), world 1001, 2 lived days, one process per run.
1. Switches off: g66 rates equal the CP check's g66 no-probe rates (results/cp/checks_800.json), so the new code paths
   leave the default bit-identical.
2. RP on (repeats + binary rule), g66: scheduler calls counted; the core (union of hits per memory) equals the RP-off
   core; some core cells plateau more than once; set-3 changes only on synapses onto plateau cells; W at most 1.

    python -m a0.rp_check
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


def one(rp_on, out_file):
    import os
    os.environ["NEURA_WORLD_DIR"] = str(ROOT / "results" / "worlds")
    from a0 import world_ship, cf_check as CC, d47  # noqa: F401
    world_ship.install()
    from a0 import runner as A
    from cpm import world as W
    A.below_normal()
    orig = W.build
    W.build = lambda seed, *a, **k: orig(1001)
    try:
        r, p = CC.runner("g66")
    finally:
        W.build = orig
    if rp_on:
        from a0 import rp as RPM
        RPM.install(r)
        r.q6b["binary"] = True
    from a0.d45 import hn1_attach
    hn1_attach(r)
    c = r.c
    w0 = c.w.copy()
    res = r.run_lived(Path(tempfile.mkdtemp()) / "x.json", 2)
    cores, counts = {}, {}
    for rec in r.sched_log:
        for g in rec["groups"]:
            hit = np.asarray(g["hit"], bool)
            cells = np.asarray(c.ev_ca3[g["g"]])[hit].tolist()
            key = f"{g['g']}_{rec['place']}"
            cores.setdefault(key, set()).update(cells)
            for x in cells:
                counts[x] = counts.get(x, 0) + 1
    qs = r.q6b
    sel = qs["s3"]
    ch = np.nonzero(c.w[sel] != w0[sel])[0]
    plat = set(x for lg in qs["log"] for x in lg["cells"])
    Wv = 0.25 * c.w[sel] / qs["w_start"]
    doc = {"rates": [{k: x.get(k) for k in ("day", "ca3", "ca3i")} for x in res["rates"]],
           "w_sha": hashlib.sha256(np.ascontiguousarray(c.w).tobytes()).hexdigest(),
           "cores": {k: sorted(v) for k, v in cores.items()}, "max_plateaus_per_cell": max(counts.values()) if counts else 0,
           "cells_with_2plus": sum(1 for v in counts.values() if v >= 2), "rp_calls": (r.rp["calls"] if hasattr(r, "rp") else None),
           "set3_changes_on_plateau_cells_only": bool(all(int(c.post[sel[k]]) in plat for k in ch)), "W_max": float(Wv.max()),
           "q6b_plateaus": qs["plateaus"]}
    Path(out_file).write_text(json.dumps(doc), encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--one", nargs=2, default=None)
    a = ap.parse_args(argv)
    if a.one:
        one(a.one[0] == "1", a.one[1])
        return 0
    from a0 import d36 as D36
    t0 = time.perf_counter()
    tmp = Path(tempfile.mkdtemp())
    jobs = {"off": "0", "on": "1"}
    procs = {k: subprocess.Popen([sys.executable, "-m", "a0.rp_check", "--one", v, str(tmp / f"{k}.json")], cwd=str(ROOT)) for k, v in jobs.items()}
    rc = {k: p.wait() for k, p in procs.items()}
    doc = {k: json.loads((tmp / f"{k}.json").read_text(encoding="utf-8")) for k in jobs if rc[k] == 0}
    ref = json.loads((ROOT / "results" / "cp" / "checks_800.json").read_text(encoding="utf-8"))["1_transparent"]["nocp_rates"]
    off, on = doc.get("off"), doc.get("on")
    res = {"exit_codes": rc,
           "1_off_equals_previous": bool(off and [x["ca3"] for x in off["rates"]] == [x["ca3"] for x in ref]),
           "2_core_union_equal": bool(off and on and off["cores"] == on["cores"]),
           "2_on": {k: on[k] for k in ("max_plateaus_per_cell", "cells_with_2plus", "rp_calls", "set3_changes_on_plateau_cells_only", "W_max", "q6b_plateaus")} if on else None,
           "2_off": {k: off[k] for k in ("max_plateaus_per_cell", "cells_with_2plus", "q6b_plateaus")} if off else None,
           "rates_on": on["rates"] if on else None, "rates_off": off["rates"] if off else None, "version": D36.version()}
    o = res["2_on"] or {}
    res["pass"] = bool(all(v == 0 for v in rc.values()) and res["1_off_equals_previous"] and res["2_core_union_equal"]
                       and (o.get("rp_calls") or 0) > 0 and o.get("set3_changes_on_plateau_cells_only") and o.get("W_max", 2) <= 1 + 1e-9)
    res["wall_s"] = time.perf_counter() - t0
    out = ROOT / "results" / "rp" / "checks_800.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps(res, default=str))
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
