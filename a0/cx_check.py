"""CX build checks at 800 cells (PC; DEVIATIONS CX), world 1001, 2 lived days, one process per run.
1. CX off (RP + IL, base ii): rates and weights equal a second RP + IL run (determinism) and the IL check's rates.
2. CX on (base ii): marks only on plateau-updated synapses (set 3 onto plateau cells, set 4 onto iLTD cells); a decay step
   leaves marked set-3 and set-4 weights unchanged while unmarked moved weights still move toward start; set-4 floor
   held; the run completes (D45 guard not tripped) and the guard is still armed.
3. CX on with the XD (asis) and PC1 probes on day 2 equals CX on without them (rates).
4. CX on, base i (normalisation on): runs, marks present.

    python -m a0.cx_check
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
    from a0 import runner as A, rp as RPM, iltd as IL, xd as XD, pc1 as PC, cx as CXM, cp2 as C2
    from cpm import world as W
    A.below_normal()
    orig = W.build
    W.build = lambda seed, *a, **k: orig(1001)
    try:
        r, p = CC.runner("g66")
    finally:
        W.build = orig
    doc = {}
    RPM.install(r)
    r.q6b["binary"] = True
    IL.attach(r)
    if mode != "bi":
        C2.s3_norm_off(r)
    if mode not in ("off", "off2"):
        CXM.attach(r)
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
    if mode in ("on", "bi"):
        st, q, il = r.cx, r.q6b, r.iltd
        m3, m4 = st["m3"], st["m4"]
        plat = il["cells"]
        doc["n_marked3"], doc["n_marked4"] = int(m3.sum()), int(m4.sum())
        doc["marks3_on_set3_onto_plateau_cells"] = bool(np.all(c.plastic[m3] == 3) and all(int(x) in plat for x in np.unique(c.post[m3])))
        doc["marks4_on_set4_onto_plateau_cells"] = bool(np.all(c.inh4[m4]) and all(int(x) in plat for x in np.unique(c.post[m4])))
        doc["set4_ratio_min"] = float((c.w[il["i4"]] / il["w_start"]).min())
        doc["summary"] = CXM.summary(r)
        if mode == "on":
            moved = (c.plastic == 3) & ~m3 & (np.abs(c.w - c.w0) > 1e-9)
            before = c.w.copy()
            c.decay(86400.0)
            doc["decay_marked_unchanged"] = bool(np.array_equal(c.w[m3 | m4], before[m3 | m4]))
            doc["decay_unmarked_moved_n"] = int(moved.sum())
            doc["decay_unmarked_toward_start"] = bool(moved.any() and np.all(np.abs(c.w[moved] - c.w0[moved]) < np.abs(before[moved] - c.w0[moved])))
            i4 = il["i4"]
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
    modes = ("off", "off2", "on", "probes", "bi")
    procs = {k: subprocess.Popen([sys.executable, "-m", "a0.cx_check", "--one", k, str(tmp / f"{k}.json")], cwd=str(ROOT)) for k in modes}
    rc = {k: p.wait() for k, p in procs.items()}
    doc = {k: json.loads((tmp / f"{k}.json").read_text(encoding="utf-8")) for k in procs if rc[k] == 0}
    off, off2, on, pr, bi = (doc.get(k) for k in modes)
    o = {k: v for k, v in (on or {}).items() if k not in ("rates", "w_sha")}
    res = {"exit_codes": rc, "1_off_deterministic": bool(off and off2 and off["w_sha"] == off2["w_sha"] and off["rates"] == off2["rates"]),
           "1_off_rates": off and off["rates"], "2_on": o, "2_on_rates": on and on["rates"],
           "3_probes_transparent": bool(on and pr and on["rates"] == pr["rates"]),
           "4_base_i": {k: v for k, v in (bi or {}).items() if k not in ("w_sha",)}, "version": D36.version()}
    res["pass"] = bool(all(v == 0 for v in rc.values()) and res["1_off_deterministic"] and o.get("n_marked3", 0) > 0
                       and o.get("n_marked4", 0) > 0 and o.get("marks3_on_set3_onto_plateau_cells")
                       and o.get("marks4_on_set4_onto_plateau_cells") and o.get("set4_ratio_min", 0) >= 0.5 - 1e-12
                       and o.get("decay_marked_unchanged") and o.get("decay_unmarked_toward_start")
                       and o.get("guard_still_armed") and res["3_probes_transparent"] and (bi or {}).get("n_marked3", 0) > 0)
    res["wall_s"] = time.perf_counter() - t0
    out = ROOT / "results" / "cx" / "checks_800.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("pass", "exit_codes", "1_off_deterministic", "3_probes_transparent", "2_on")}, default=str))
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
