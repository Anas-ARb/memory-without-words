"""PC1 build checks at 800 cells (PC; DEVIATIONS PC1), world 1001, 2 lived days, PC1 on day 2, one process per run.
1. Determinism (two no-probe g66 runs) and transparency (g66 with PC1 equals without).
2. Cue: removed counts = round(f x tuned) at every place; the removed sets are identical in g66 and g1 (hash).
3. Theta: the step multipliers average exactly 1 over the 500 ms probe.
4. Rows exist in both arms; A silent gives 0 spikes; drive within 15% of the target (report).

    python -m a0.pc1_check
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


def one(arm, with_pc1, out_file):
    import os
    os.environ["NEURA_WORLD_DIR"] = str(ROOT / "results" / "worlds")
    from a0 import world_ship, cf_check as CC, pc1 as PC, d47  # noqa: F401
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
    out = PC.attach(r, hn1, r.w, day=2) if with_pc1 else None
    res = r.run_lived(Path(tempfile.mkdtemp()) / "x.json", 2)
    drops = {}
    for Q in range(len(r.w["places"])):
        for f in PC.FRACS:
            rates, n_t, k = PC.partial_rates(r, Q, f)
            drops[f"{Q}_{f}"] = [n_t, k, hashlib.sha256(np.nonzero(rates != np.asarray(r.R[Q], float))[0].tobytes()).hexdigest()[:16]]
    doc = {"rates": [{k: x.get(k) for k in ("day", "ca3", "ca3i")} for x in res["rates"]],
           "w_sha": hashlib.sha256(np.ascontiguousarray(r.c.w).tobytes()).hexdigest(), "pc1": out, "drops": drops}
    Path(out_file).write_text(json.dumps(doc, default=str), encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--one", nargs=3, default=None, metavar=("ARM", "PC1", "OUT"))
    a = ap.parse_args(argv)
    if a.one:
        one(a.one[0], a.one[1] == "1", a.one[2])
        return 0
    from a0 import d36 as D36, pc1 as PC
    t0 = time.perf_counter()
    tmp = Path(tempfile.mkdtemp())
    jobs = {"g66_a": ("g66", "0"), "g66_b": ("g66", "0"), "g66_pc1": ("g66", "1"), "g1_pc1": ("g1", "1")}
    procs = {k: subprocess.Popen([sys.executable, "-m", "a0.pc1_check", "--one", *v, str(tmp / f"{k}.json")], cwd=str(ROOT)) for k, v in jobs.items()}
    rc = {k: p.wait() for k, p in procs.items()}
    doc = {k: json.loads((tmp / f"{k}.json").read_text(encoding="utf-8")) for k in jobs if rc[k] == 0}
    res = {"exit_codes": rc}
    a_, b_, c_, g1 = (doc.get(k) for k in ("g66_a", "g66_b", "g66_pc1", "g1_pc1"))
    res["1_determinism"] = bool(a_ and b_ and a_["rates"] == b_["rates"] and a_["w_sha"] == b_["w_sha"])
    res["1_transparent"] = bool(a_ and c_ and a_["rates"] == c_["rates"] and a_["w_sha"] == c_["w_sha"])
    res["2_removed_counts_ok"] = bool(c_ and all(v[1] == int(round(float(k.split("_")[1]) * v[0])) for k, v in c_["drops"].items()))
    res["2_same_sets_both_arms"] = bool(c_ and g1 and c_["drops"] == g1["drops"])
    res["2_tuned_per_place"] = sorted({v[0] for v in (c_ or {}).get("drops", {}).values()})
    n = int(round((500.0) / PC.STEP_MS))
    mids = [(i + 0.5) * PC.STEP_MS for i in range(n)]
    res["3_theta_mean_multiplier"] = float(np.mean([1 + PC.DEPTH * np.cos(2 * np.pi * PC.THETA_HZ * m / 1000.0) for m in mids]))
    th = [x for d in (c_, g1) if d and d.get("pc1") for x in d["pc1"]["theta"]]
    rows = [x for d in (c_, g1) if d and d.get("pc1") for x in d["pc1"]["rows"]]
    res["4_rows"] = len(rows)
    res["4_theta_rows"] = th
    res["4_rows_sample"] = [{k: v for k, v in x.items() if k not in ("core_Q", "ca1r_g")} for x in rows[:6]]
    res["version"] = D36.version()
    res["pass"] = bool(all(v == 0 for v in rc.values()) and res["1_determinism"] and res["1_transparent"] and res["2_removed_counts_ok"]
                       and res["2_same_sets_both_arms"] and abs(res["3_theta_mean_multiplier"] - 1.0) < 1e-9 and rows
                       and all(x["A_silent_spikes"] == 0 for x in th))
    res["wall_s"] = time.perf_counter() - t0
    out = ROOT / "results" / "pc1" / "checks_800.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k not in ("4_rows_sample", "4_theta_rows")}, default=str))
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
