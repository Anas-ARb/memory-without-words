"""NR build check at 800 cells (PC; DEVIATIONS NR), world 1001, 2 lived days, one process per run: RP (repeats + binary
Q6b) with set-3 normalisation off; the XD ("as is") and PC1 probes on day 2 must leave the run bit-identical; rows exist;
normalisation calls skip set 3; W reaches about 1.

    python -m a0.nr_check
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


def one(probes, out_file):
    import os
    os.environ["NEURA_WORLD_DIR"] = str(ROOT / "results" / "worlds")
    from a0 import world_ship, cf_check as CC, d47  # noqa: F401
    world_ship.install()
    from a0 import runner as A, rp as RPM, cp2 as C2, xd as XD, pc1 as PC
    from cpm import world as W
    A.below_normal()
    orig = W.build
    W.build = lambda seed, *a, **k: orig(1001)
    try:
        r, p = CC.runner("g66")
    finally:
        W.build = orig
    RPM.install(r)
    r.q6b["binary"] = True
    C2.s3_norm_off(r)
    from a0.d45 import hn1_attach
    hn1 = hn1_attach(r)
    xo = po = None
    if probes:
        po = PC.attach(r, hn1, r.w, day=2)
        xo = XD.attach(r, hn1, r.w, day=2, conds=("asis",))
    res = r.run_lived(Path(tempfile.mkdtemp()) / "x.json", 2)
    qs = r.q6b
    Wv = 0.25 * r.c.w[qs["s3"]] / qs["w_start"]
    doc = {"rates": [{k: x.get(k) for k in ("day", "ca3", "ca3i", "max1s_ca3")} for x in res["rates"]],
           "w_sha": hashlib.sha256(np.ascontiguousarray(r.c.w).tobytes()).hexdigest(),
           "norm_calls": r.s3_norm_off["calls"], "W_max": float(Wv.max()), "W_p99": float(np.percentile(Wv, 99)),
           "n_W_ge_0_99": int(np.sum(Wv >= 0.99)), "xd_rows": len(xo["rows"]) if xo else None, "pc1_rows": len(po["rows"]) if po else None}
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
    procs = {k: subprocess.Popen([sys.executable, "-m", "a0.nr_check", "--one", v, str(tmp / f"{k}.json")], cwd=str(ROOT)) for k, v in (("base", "0"), ("probes", "1"))}
    rc = {k: p.wait() for k, p in procs.items()}
    doc = {k: json.loads((tmp / f"{k}.json").read_text(encoding="utf-8")) for k in procs if rc[k] == 0}
    b, q = doc.get("base"), doc.get("probes")
    res = {"exit_codes": rc, "transparent": bool(b and q and b["rates"] == q["rates"] and b["w_sha"] == q["w_sha"]),
           "base": b, "probes": {k: q[k] for k in ("xd_rows", "pc1_rows")} if q else None, "version": D36.version()}
    res["pass"] = bool(all(v == 0 for v in rc.values()) and res["transparent"] and b["norm_calls"] > 0 and b["W_max"] >= 0.99
                       and q["xd_rows"] and q["pc1_rows"])
    res["wall_s"] = time.perf_counter() - t0
    out = ROOT / "results" / "nr" / "checks_800.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps(res, default=str))
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
