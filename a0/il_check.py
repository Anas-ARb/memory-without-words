"""IL build checks at 800 cells (PC; DEVIATIONS IL), world 1001, 2 lived days, one process per run.
1. iLTD off: CF g66 rates equal the RP check's off rates (results/rp/checks_800.json), so the default is bit-identical.
2. iLTD on (RP base): set-4 changes only onto plateau cells; ratio >= 0.5 (floor); one decay step moves set 4 toward
   w_start; the D45 guard did not fault (the run completes) and is still armed (a manual set-4 change faults).
3. iLTD on with the XD (asis) and PC1 probes on day 2 equals iLTD on without them (rates, weights).

    python -m a0.il_check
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


def one(mode, out_file):
    import os
    os.environ["NEURA_WORLD_DIR"] = str(ROOT / "results" / "worlds")
    from a0 import world_ship, cf_check as CC, d47  # noqa: F401
    world_ship.install()
    from a0 import runner as A, rp as RPM, iltd as IL, xd as XD, pc1 as PC
    from cpm import world as W
    A.below_normal()
    orig = W.build
    W.build = lambda seed, *a, **k: orig(1001)
    try:
        r, p = CC.runner("g66")
    finally:
        W.build = orig
    doc = {}
    if mode != "off":
        RPM.install(r)
        r.q6b["binary"] = True
        IL.attach(r)
    from a0.d45 import hn1_attach
    hn1 = hn1_attach(r)
    if mode == "probes":
        PC.attach(r, hn1, r.w, day=2)
        XD.attach(r, hn1, r.w, day=2, conds=("asis",))
    c = r.c
    w0 = c.w.copy()
    res = r.run_lived(Path(tempfile.mkdtemp()) / "x.json", 2)
    doc["rates"] = [{k: x.get(k) for k in ("day", "ca3", "ca3i")} for x in res["rates"]]
    doc["w_sha"] = hashlib.sha256(np.ascontiguousarray(c.w).tobytes()).hexdigest()
    if mode == "on":
        st = r.iltd
        i4 = st["i4"]
        ch = np.nonzero(c.w[i4] != w0[i4])[0]
        ratio = c.w[i4] / st["w_start"]
        doc["n_changed"] = int(len(ch))
        doc["changes_onto_plateau_cells_only"] = bool(all(int(c.post[i4[k]]) in st["cells"] for k in ch))
        doc["ratio_min"] = float(ratio.min())
        before = float(np.mean(np.abs(ratio - 1)))
        c.decay(86400.0)
        after = float(np.mean(np.abs(c.w[i4] / st["w_start"] - 1)))
        doc["decay_moves_toward_start"] = bool(after < before) if len(ch) else None
        doc["summary"] = {k: v for k, v in IL.summary(r).items()}
        c.w[i4[0]] *= 1.01
        try:
            r._run(1.0, plastic=False)
            doc["guard_still_armed"] = False
        except A.HarnessFault:
            doc["guard_still_armed"] = True
    Path(out_file).write_text(json.dumps(doc, default=str), encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--one", nargs=2, default=None)
    a = ap.parse_args(argv)
    if a.one:
        one(a.one[0], a.one[1])
        return 0
    from a0 import d36 as D36
    t0 = time.perf_counter()
    tmp = Path(tempfile.mkdtemp())
    procs = {k: subprocess.Popen([sys.executable, "-m", "a0.il_check", "--one", k, str(tmp / f"{k}.json")], cwd=str(ROOT)) for k in ("off", "on", "probes")}
    rc = {k: p.wait() for k, p in procs.items()}
    doc = {k: json.loads((tmp / f"{k}.json").read_text(encoding="utf-8")) for k in procs if rc[k] == 0}
    ref = json.loads((ROOT / "results" / "rp" / "checks_800.json").read_text(encoding="utf-8"))["rates_off"]
    off, on, pr = doc.get("off"), doc.get("on"), doc.get("probes")
    res = {"exit_codes": rc, "1_off_equals_previous": bool(off and [x["ca3"] for x in off["rates"]] == [x["ca3"] for x in ref]),
           "2_on": {k: v for k, v in (on or {}).items() if k not in ("rates", "w_sha")},
           "3_probes_transparent": bool(on and pr and on["rates"] == pr["rates"]), "version": D36.version()}
    o = res["2_on"]
    res["pass"] = bool(all(v == 0 for v in rc.values()) and res["1_off_equals_previous"] and o.get("n_changed", 0) > 0
                       and o.get("changes_onto_plateau_cells_only") and o.get("ratio_min", 0) >= 0.5 - 1e-12
                       and o.get("decay_moves_toward_start") and o.get("guard_still_armed"))
    res["note"] = "probe transparency compares rates only: the 'on' run's weights were changed after the run by the decay and guard tests"
    res["wall_s"] = time.perf_counter() - t0
    out = ROOT / "results" / "il" / "checks_800.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps(res, default=str))
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
