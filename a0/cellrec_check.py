"""CELLREC path check at 800 cells (PC): RP + IL + CX (base ii) with CELLREC on, world 1001, 2 lived days; plateau rows
recorded, counts shape (plateaus, CA3 cells), save works, and the rates equal the same run without CELLREC (separate
process).   python -m a0.cellrec_check
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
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
    from a0 import rp as RPM, iltd as IL, cx as CXM, cp2 as C2, cellrec as CR
    from cpm import world as W
    orig = W.build
    W.build = lambda seed, *a, **k: orig(1001)
    try:
        r, p = CC.runner("g66")
    finally:
        W.build = orig
    RPM.install(r)
    r.q6b["binary"] = True
    IL.attach(r)
    C2.s3_norm_off(r)
    CXM.attach(r)
    if mode == "on":
        CR.attach(r)
    res = r.run_lived(Path(tempfile.mkdtemp()) / "x.json", 2)
    doc = {"rates": [{k: x.get(k) for k in ("day", "ca3", "ca3i")} for x in res["rates"]]}
    if mode == "on":
        f = Path(tempfile.mkdtemp()) / "c.npz"
        doc["save"] = CR.save(r, f, {"pc1_test_core": [1, 2, 3]})
        z = np.load(f)
        doc["shapes"] = {k: list(z[k].shape) for k in z.files}
        doc["n_ca3"] = int(r.c.sl["ca3"][1] - r.c.sl["ca3"][0])
        doc["counts_max"] = int(z["plat_counts"].max()) if z["plat_counts"].size else None
    Path(out_file).write_text(json.dumps(doc), encoding="utf-8")


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    if argv[:1] == ["--one"]:
        one(argv[1], argv[2])
        return 0
    tmp = Path(tempfile.mkdtemp())
    ps = {k: subprocess.Popen([sys.executable, "-m", "a0.cellrec_check", "--one", k, str(tmp / f"{k}.json")], cwd=str(ROOT)) for k in ("off", "on")}
    rc = {k: p.wait() for k, p in ps.items()}
    d = {k: json.loads((tmp / f"{k}.json").read_text(encoding="utf-8")) for k in ps if rc[k] == 0}
    on, off = d.get("on", {}), d.get("off", {})
    sh = on.get("shapes", {})
    ok = bool(rc == {"off": 0, "on": 0} and on["rates"] == off["rates"] and sh.get("plat_post", [0])[0] > 0
              and sh.get("plat_counts", [0, 0])[1] == on.get("n_ca3"))
    res = {"pass": ok, "exit_codes": rc, "rates_equal": on.get("rates") == off.get("rates"), "on": {k: v for k, v in on.items() if k != "rates"}}
    print(json.dumps(res))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
