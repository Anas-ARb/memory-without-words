"""BS0 build checks at 800 cells (PC; DEVIATIONS BS0), world 1001, 2 lived days, BS0 on day 2, one process per run.
1. Determinism (two no-probe g66 runs) and transparency (g66 with BS0 equals without).
2. Rows exist in both arms; A silent gives 0 spikes; achieved A spikes per isolated burst (bursty arm) within 4.5 to 7.5 (declared about 6;
   the upper arm's count is reported: mass bursts recruit CA3i);
   bursty-arm burst counts against the expected 0.1 x 3 cycles x |A|.

    python -m a0.bs0_check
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
    from a0 import world_ship, cf_check as CC, bs0 as PC, d47  # noqa: F401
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
    doc = {"rates": [{k: x.get(k) for k in ("day", "ca3", "ca3i")} for x in res["rates"]],
           "w_sha": hashlib.sha256(np.ascontiguousarray(r.c.w).tobytes()).hexdigest(), "bs0": out}
    Path(out_file).write_text(json.dumps(doc, default=str), encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--one", nargs=3, default=None, metavar=("ARM", "PC1", "OUT"))
    a = ap.parse_args(argv)
    if a.one:
        one(a.one[0], a.one[1] == "1", a.one[2])
        return 0
    from a0 import d36 as D36, bs0 as PC
    t0 = time.perf_counter()
    tmp = Path(tempfile.mkdtemp())
    jobs = {"g66_a": ("g66", "0"), "g66_b": ("g66", "0"), "g66_bs0": ("g66", "1"), "g1_bs0": ("g1", "1")}
    procs = {k: subprocess.Popen([sys.executable, "-m", "a0.bs0_check", "--one", *v, str(tmp / f"{k}.json")], cwd=str(ROOT)) for k, v in jobs.items()}
    rc = {k: p.wait() for k, p in procs.items()}
    doc = {k: json.loads((tmp / f"{k}.json").read_text(encoding="utf-8")) for k in jobs if rc[k] == 0}
    res = {"exit_codes": rc}
    a_, b_, c_, g1 = (doc.get(k) for k in ("g66_a", "g66_b", "g66_bs0", "g1_bs0"))
    res["1_determinism"] = bool(a_ and b_ and a_["rates"] == b_["rates"] and a_["w_sha"] == b_["w_sha"])
    res["1_transparent"] = bool(a_ and c_ and a_["rates"] == c_["rates"] and a_["w_sha"] == c_["w_sha"])
    rows = [x for d in (c_, g1) if d and d.get("bs0") for x in d["bs0"]["rows"]]
    res["2_rows"] = rows
    res["2_spikes_per_burst"] = [round(x["A_spikes_per_burst_bursty"], 2) for x in rows]          # isolated bursts: the mechanism check
    res["2_spikes_per_burst_upper_report"] = [round(x["A_spikes_per_burst_upper"], 2) for x in rows]  # mass bursts recruit CA3i: report only
    res["2_bursts_bursty_vs_expected"] = [(x["n_bursts_bursty"], round(0.1 * 3 * x["nA"], 1)) for x in rows]
    res["version"] = D36.version()
    res["pass"] = bool(all(v == 0 for v in rc.values()) and res["1_determinism"] and res["1_transparent"] and rows
                       and all(x["A_silent_spikes"] == 0 for x in rows) and all(4.5 <= v <= 7.5 for v in res["2_spikes_per_burst"]))
    res["wall_s"] = time.perf_counter() - t0
    out = ROOT / "results" / "bs0" / "checks_800.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k not in ("2_rows",)}, default=str))
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
