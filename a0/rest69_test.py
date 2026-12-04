"""Item 69b (audits/2026-11-20_item69b_declared.md): the Item 69 rest on a saved trained state, on the PC. Harness only, 0 EUR.
    NEURA_LOAD_STATE=<state.pkl> python -m a0.rest69_test <out json> -- <the d47 job arguments of the run that saved it>
Loads the state through a0/ckpt (exact resume), then, before any guard probe, runs the Item 69 rest on a copy (a0/rest69: state
restored after each variant) for the declared variants and exits. Measures per variant: CA3 rate, the largest share of CA3 active in
a 100 ms bin, bins with > 10% of CA3 active (bursts), and per test memory (bite@4, danger@1) the bins re-firing >= 50% of its
reference core (line 1 of Item 69, here for one night).
"""
from __future__ import annotations

import json
import sys

import numpy as np

OUT = sys.argv[1]
JOB = sys.argv[sys.argv.index("--") + 1:]
VARIANTS = {"V0_declared": {}, "V1_inh0.1": {"INH_SCALE": 0.1}, "V2_kick28ms": {"KICK_MS": 28.0}}


def main():
    from a0 import ckpt as CK
    from a0 import rest69 as RS
    load0 = CK.load

    def load(r, path):
        res = load0(r, path)
        from a0 import cp_probe as CP, cf as CF
        from cpm import world as W
        day = res[0]
        c = r.c
        c0 = c.sl["ca3"][0]
        ref = CP.reference_cores(r, CF.gains(CF.ref_arm(r)))
        gi = {n: i for i, n in enumerate(W.GROUPS)}
        cores = {n: np.asarray(sorted(ref.get((gi[n], P), set())), np.int64) - c0 for n, P in (("bite", 4), ("danger", 1))}
        out = {"day": int(day), "core_sizes": {n: int(len(v)) for n, v in cores.items()}, "variants": {}}
        base = {k: getattr(RS, k) for k in ("INH_SCALE", "KICK_MS", "KICK_HZ", "REST_MS")}
        for name, ch in VARIANTS.items():
            for k, v in {**base, **ch}.items():
                setattr(RS, k, v)
            orig = r._sleep
            st = RS.attach(r, getattr(r, "_hn1", None))
            r._sleep = orig                         # only the rest itself is used here
            r._rest69_fn(day)
            n = c.sl["ca3"][1] - c0
            cell, ms = st["spk_cell"][-1].astype(np.int64), st["spk_ms"][-1].astype(np.int64)
            nb = int(RS.REST_MS // 100)
            act = np.zeros((nb, n), bool)
            act[np.minimum(ms // 100, nb - 1), cell] = True
            frac = act.mean(1)
            res_v = {"rate_hz": st["nights"][-1]["rate_hz"], "max_bin_frac": round(float(frac.max()), 4),
                     "bins_over_10pct": int((frac > 0.10).sum()), "bins_over_30pct": int((frac > 0.30).sum()), "constants": {**base, **ch}}
            for nme, core in cores.items():
                cf = act[:, core].mean(1) if len(core) else np.zeros(nb)
                res_v[f"{nme}_bins_ge50"] = int((cf >= 0.5).sum())
                res_v[f"{nme}_max_core_frac"] = round(float(cf.max()), 4)
            out["variants"][name] = res_v
        for k, v in base.items():
            setattr(RS, k, v)
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=1)
        print(json.dumps(out, indent=1))
        raise SystemExit(0)

    CK.load = load
    sys.argv = ["d47"] + JOB
    from a0 import d47
    d47.main()


if __name__ == "__main__":
    main()
