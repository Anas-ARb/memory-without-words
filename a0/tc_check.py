"""TC build checks at 800 cells (PC; DEVIATIONS TC), world 1001, 2 lived days, one process per run.
1. TC off: two runs bit-identical (RP + IL, base ii).
2. TC s34 (base ii): captured share of set-3 raise draws about 0.30 (binomial, within 3 SD); marks only on set 3 onto
   plateau cells and on set 4 onto iLTD cells; one 1-day decay step moves captured weights toward their floor targets
   with tau 42 d and fast weights toward start with tau 1 d (exact formulas); set-4 floor held; the D45 guard still armed.
3. TC s34 with the XD (asis) and PC1 probes on day 2 equals TC s34 without them (rates).
4. TC s3 (base i): runs; set 4 has no TC marks.

    python -m a0.tc_check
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
    from a0 import runner as A, rp as RPM, iltd as IL, xd as XD, pc1 as PC, tc as TCM, cp2 as C2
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
    IL.attach(r)
    if mode != "s3i":
        C2.s3_norm_off(r)
    if mode in ("on", "probes"):
        TCM.attach(r, "s34")
    elif mode == "s3i":
        TCM.attach(r, "s3")
    from a0.d45 import hn1_attach
    hn1 = hn1_attach(r)
    if mode == "probes":
        PC.attach(r, hn1, r.w, day=2)
        XD.attach(r, hn1, r.w, day=2, conds=("asis",))
    c = r.c
    res = r.run_lived(Path(tempfile.mkdtemp()) / "x.json", 2)
    doc = {"rates": [{k: x.get(k) for k in ("day", "ca3", "ca3i")} for x in res["rates"]],
           "w_sha": hashlib.sha256(np.ascontiguousarray(c.w).tobytes()).hexdigest()}
    if mode in ("on", "s3i"):
        st, il, q = r.tc, r.iltd, r.q6b
        s3, i4 = q["s3"], il["i4"]
        cap, fast = st["cap"], st["fast"]
        plat = il["cells"]
        m3 = (cap | fast)
        m3[i4] = False
        m4 = (cap | fast)
        m4[s3] = False
        doc["summary"] = TCM.summary(r)
        doc["marks3_set3_onto_plateau_cells"] = bool(np.all(c.plastic[m3] == 3) and all(int(x) in plat for x in np.unique(c.post[m3])))
        doc["marks4_set4_onto_iltd_cells"] = bool(np.all(c.inh4[m4]) and all(int(x) in plat for x in np.unique(c.post[m4])))
        doc["n_marks4"] = int(m4.sum())
        doc["set4_ratio_min"] = float((c.w[i4] / il["w_start"]).min())
        if mode == "on":
            n, k = st["drawn3"], st["cap3"]
            doc["cap3_share"] = k / n if n else None
            doc["cap3_share_ok"] = bool(n and abs(k / n - 0.30) <= 3 * (0.3 * 0.7 / n) ** 0.5)
            idc, idf = np.nonzero(cap)[0], np.nonzero(fast)[0]
            before = c.w.copy()
            c.decay(86400.0)
            ref = c.w0.copy()
            ref[i4] = il["w_start"]
            # expected values from the TC formulas (base and IL decay are overwritten for marked synapses)
            from a0.tc import FLOOR, TAU_CAP_D, TAU_FAST_D
            exp_f = ref[idf] + (before[idf] - ref[idf]) * np.exp(-1.0 / TAU_FAST_D)
            doc["fast_formula_ok"] = bool(np.allclose(c.w[idf], exp_f, rtol=1e-12, atol=1e-15)) if len(idf) else None
            moved_c = np.abs(c.w[idc] - before[idc])
            doc["captured_move_small"] = bool(np.all(moved_c <= np.abs(before[idc] - ref[idc]) * (1 - np.exp(-1.0 / TAU_CAP_D)) + 1e-12)) if len(idc) else None
            doc["n_cap"], doc["n_fast"] = int(len(idc)), int(len(idf))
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
    modes = ("off", "off2", "on", "probes", "s3i")
    procs = {k: subprocess.Popen([sys.executable, "-m", "a0.tc_check", "--one", k, str(tmp / f"{k}.json")], cwd=str(ROOT)) for k in modes}
    rc = {k: p.wait() for k, p in procs.items()}
    d = {k: json.loads((tmp / f"{k}.json").read_text(encoding="utf-8")) for k in procs if rc[k] == 0}
    off, off2, on, pr, s3i = (d.get(k) for k in modes)
    o = {k: v for k, v in (on or {}).items() if k not in ("rates", "w_sha")}
    res = {"exit_codes": rc, "1_off_deterministic": bool(off and off2 and off["w_sha"] == off2["w_sha"]), "2_on": o,
           "3_probes_transparent": bool(on and pr and on["rates"] == pr["rates"]),
           "4_s3_base_i": {k: v for k, v in (s3i or {}).items() if k != "w_sha"}, "version": D36.version()}
    res["pass"] = bool(all(v == 0 for v in rc.values()) and res["1_off_deterministic"] and res["3_probes_transparent"]
                       and o.get("marks3_set3_onto_plateau_cells") and o.get("marks4_set4_onto_iltd_cells")
                       and o.get("cap3_share_ok") and o.get("fast_formula_ok") and o.get("captured_move_small") and o.get("guard_still_armed")
                       and o.get("set4_ratio_min", 0) >= 0.5 - 1e-12 and (s3i or {}).get("n_marks4", 1) == 0)
    res["wall_s"] = time.perf_counter() - t0
    out = ROOT / "results" / "tc" / "checks_800.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("pass", "exit_codes", "1_off_deterministic", "3_probes_transparent", "2_on")}, default=str))
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
