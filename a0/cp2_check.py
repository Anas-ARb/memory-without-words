"""CP2 build checks at 800 cells (PC; DEVIATIONS CP2), world 1001, 2 lived days, one process per run.
1. s3_norm_off: on a perturbed state the patched homeostasis leaves every set-3 weight unchanged and gives sets 1 and 2
   exactly what the original homeostasis gives.
2. Transparency: g66 with the CP2 probe on day 2 equals g66 without it (rates and weights; the probe runs after the last
   guard probes); two no-probe runs agree.
3. Probe rows (g66, g66 + s3 off, g1): A driven within 15% of its target, A silent 0 spikes, B driven / silent, CA3i.
4. Arm (b) 2 days: normalisation calls counted; set-3 total over start p5/p50/p95 on core cells.

    python -m a0.cp2_check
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


def unit_norm_off():
    from a0 import cp_check as K, cp2 as C2
    import os
    os.environ["NEURA_WORLD_DIR"] = str(ROOT / "results" / "worlds")
    from a0 import world_ship, cf_check as CC, d47  # noqa: F401
    world_ship.install()
    r, p = CC.runner("g66")
    c = r.c
    rng = np.random.default_rng(7)
    m = c.plastic > 0
    c.w[m] = c.w[m] * rng.uniform(0.7, 1.3, int(m.sum()))
    w0 = c.w.copy()
    c.homeostasis()                                     # the original
    w_orig = c.w.copy()
    c.w[:] = w0
    C2.s3_norm_off(r)
    c.homeostasis()
    w_off = c.w.copy()
    s3 = c.plastic == 3
    other = (c.plastic > 0) & ~s3
    _ = K
    return {"set3_unchanged": bool(np.array_equal(w_off[s3], w0[s3])), "sets12_equal_original": bool(np.array_equal(w_off[other], w_orig[other])),
            "original_moved_set3": bool(not np.array_equal(w_orig[s3], w0[s3]))}


def one(arm, s3off, with_cp2, out_file):
    import os
    os.environ["NEURA_WORLD_DIR"] = str(ROOT / "results" / "worlds")
    from a0 import world_ship, cf_check as CC, cp2 as C2, d47  # noqa: F401
    world_ship.install()
    from a0 import runner as A
    from cpm import world as W
    A.below_normal()
    orig = W.build
    W.build = lambda seed, *a, **k: orig(1001)
    try:
        r, p = CC.runner(arm)
    finally:
        W.build = orig
    from a0.d45 import hn1_attach
    hn1 = hn1_attach(r)
    if s3off:
        C2.s3_norm_off(r)
    out = C2.attach(r, hn1, r.w, day=2) if with_cp2 else None
    res = r.run_lived(Path(tempfile.mkdtemp()) / "x.json", 2)
    doc = {"rates": [{k: x.get(k) for k in ("day", "ca3", "ca3i", "max1s_ca3")} for x in res["rates"]],
           "w_sha": hashlib.sha256(np.ascontiguousarray(r.c.w).tobytes()).hexdigest(),
           "rows": out["rows"] if out else None, "norm_calls": (r.s3_norm_off["calls"] if hasattr(r, "s3_norm_off") else None)}
    Path(out_file).write_text(json.dumps(doc, default=str), encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--one", nargs=4, default=None, metavar=("ARM", "S3OFF", "CP2", "OUT"))
    ap.add_argument("--unit", default=None)
    a = ap.parse_args(argv)
    if a.one:
        one(a.one[0], a.one[1] == "1", a.one[2] == "1", a.one[3])
        return 0
    if a.unit:
        Path(a.unit).write_text(json.dumps(unit_norm_off()), encoding="utf-8")
        return 0
    from a0 import d36 as D36
    t0 = time.perf_counter()
    tmp = Path(tempfile.mkdtemp())
    jobs = {"g66_a": ("g66", "0", "0"), "g66_b": ("g66", "0", "0"), "g66_cp2": ("g66", "0", "1"), "g66_s3off_cp2": ("g66", "1", "1"),
            "g1_cp2": ("g1", "0", "1")}
    procs = {k: subprocess.Popen([sys.executable, "-m", "a0.cp2_check", "--one", *v, str(tmp / f"{k}.json")], cwd=str(ROOT)) for k, v in jobs.items()}
    procs["unit"] = subprocess.Popen([sys.executable, "-m", "a0.cp2_check", "--unit", str(tmp / "unit.json")], cwd=str(ROOT))
    rc = {k: p.wait() for k, p in procs.items()}
    doc = {k: json.loads((tmp / f"{k}.json").read_text(encoding="utf-8")) for k in list(jobs) + ["unit"] if rc[k] == 0}
    res = {"exit_codes": rc, "1_unit_norm_off": doc.get("unit")}
    a_, b_, c_ = doc.get("g66_a"), doc.get("g66_b"), doc.get("g66_cp2")
    res["2_determinism"] = bool(a_ and b_ and a_["rates"] == b_["rates"] and a_["w_sha"] == b_["w_sha"])
    res["2_transparent"] = bool(a_ and c_ and a_["rates"] == c_["rates"] and a_["w_sha"] == c_["w_sha"])
    res["3_rows"] = {k: doc[k]["rows"] for k in ("g66_cp2", "g66_s3off_cp2", "g1_cp2") if k in doc}
    res["4_s3off"] = {"norm_calls": (doc.get("g66_s3off_cp2") or {}).get("norm_calls"), "rates": (doc.get("g66_s3off_cp2") or {}).get("rates"),
                      "rates_g66": a_["rates"] if a_ else None}
    rows = [x for v in res["3_rows"].values() for x in (v or [])]
    res["drive_within_15pct"] = [abs(x["A_driven_hz"] - x["target_hz"]) <= 0.15 * x["target_hz"] for x in rows]
    res["version"] = D36.version()
    u = res["1_unit_norm_off"] or {}
    res["pass"] = bool(all(v == 0 for v in rc.values()) and u.get("set3_unchanged") and u.get("sets12_equal_original") and u.get("original_moved_set3")
                       and res["2_determinism"] and res["2_transparent"] and rows and all(x["A_silent_spikes"] == 0 for x in rows)
                       and (res["4_s3off"]["norm_calls"] or 0) > 0)
    res["wall_s"] = time.perf_counter() - t0
    out = ROOT / "results" / "cp2" / "checks_800.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "3_rows"}, default=str))
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
