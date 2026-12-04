"""Item 69b Rung 1 (audits/2026-11-20_item69b_rung1_declared.md): feedback-calibrated rest on a saved day-5 state. PC, 0 EUR.
    NEURA_LOAD_STATE=<state.pkl> python -m a0.rest69_rung1 <out json> -- <the d47 job arguments of the run that saved it>
"""
from __future__ import annotations

import json
import sys

import numpy as np

OUT = sys.argv[1]
JOB = sys.argv[sys.argv.index("--") + 1:]
import os
BAND, BURST, CORE = (float(os.environ.get("NEURA_BAND_LO", "0.04")), 0.30), 0.10, 0.5   # Item 69c: NEURA_BAND_LO=0.10
STEPS, ADAPT_MS, BLOCK_MS, N_BLOCKS = int(os.environ.get("NEURA_MAX_STEPS", "40")), 1000.0, 20000.0, 5
DOWN, UP, DV = (float(x) for x in os.environ.get("NEURA_STEP", "0.8,1.25,0.5").split(","))   # Item 69d: NEURA_STEP=0.9,1.11,0.25
STD_ON, ABORT_ON = os.environ.get("NEURA_REST_STD") == "1", os.environ.get("NEURA_ABORT_FULL") == "1"
ADAPT_B, ADAPT_TAU = float(os.environ.get("NEURA_ADAPT_B", "0")), float(os.environ.get("NEURA_ADAPT_TAU", "84.9"))   # Step 2B
BRAKE_MODE = os.environ.get("NEURA_BRAKE") or None   # Step 2B-2: weak / tight / nostd
INH0, INH_LO, INH_HI, VS_LO, VS_HI = 0.30, 0.05, 1.0, 0.0, 5.0
VARIANTS = {"A_kicks": {"KICK_HZ": 0.1, "SYN_HZ": 0.0}, "B_synaptic": {"KICK_HZ": 0.0, "SYN_HZ": 0.1}}


def bins_of(st, n, rest_ms):
    cell, ms = st["spk_cell"][-1].astype(np.int64), st["spk_ms"][-1].astype(np.int64)
    nb = int(rest_ms // 100)
    act = np.zeros((nb, n), bool)
    if len(cell):
        act[np.minimum(ms // 100, nb - 1), cell] = True
    return act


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
        c0, c1 = c.sl["ca3"]
        n = c1 - c0
        ref = CP.reference_cores(r, CF.gains(CF.ref_arm(r)))
        cores = {f"{W.GROUPS[g]}@{P}": np.asarray(sorted(v), np.int64) - c0 for (g, P), v in ref.items() if len(v) >= 4}
        test = {"bite": "bite@4", "danger": "danger@1"}
        out = {"day": int(day), "core_sizes": {k: int(len(v)) for k, v in cores.items()}, "variants": {}}
        orig_sleep = r._sleep
        st = RS.attach(r, getattr(r, "_hn1", None))
        r._sleep = orig_sleep
        RS.STD, RS.ABORT_FULL = STD_ON, ABORT_ON
        RS.ADAPT_B, RS.ADAPT_TAU = ADAPT_B, ADAPT_TAU                   # Step 2B (0 = off, unchanged path)
        RS.BRAKE_MODE = BRAKE_MODE                                       # Step 2B-2 (None = off, unchanged path)
        out["std"], out["abort_full"], out["steps"] = STD_ON, ABORT_ON, [STEPS, DOWN, UP, DV]
        out["adapt_b"], out["adapt_tau"] = ADAPT_B, ADAPT_TAU
        out["brake_mode"] = BRAKE_MODE
        defaults = {k: getattr(RS, k) for k in ("REST_MS", "KICK_HZ", "SYN_HZ", "INH_SCALE", "V_SHIFT", "BLOCK")}

        def run(ms, block):
            RS.REST_MS, RS.BLOCK = ms, block
            r._rest69_fn(day)
            return bins_of(st, n, ms)

        for vname, vset in VARIANTS.items():
            for k, v in vset.items():
                setattr(RS, k, v)
            inh, vs = INH0, 0.0
            path = []
            ok = False
            for step in range(STEPS):
                RS.INH_SCALE, RS.V_SHIFT = inh, vs
                m = float(run(ADAPT_MS, 100 + step).mean(1).max())
                path.append({"step": step, "inh": round(inh, 4), "v_shift": round(vs, 2), "max_bin_frac": round(m, 4)})
                if BAND[0] <= m <= BAND[1]:
                    ok = True
                    break
                if m < BAND[0]:
                    inh, vs = max(INH_LO, inh * DOWN), min(VS_HI, vs + DV)
                else:
                    inh, vs = min(INH_HI, inh * UP), max(VS_LO, vs - DV)
            res_v = {"adapt_path": path, "in_band": ok, "final_inh": round(inh, 4), "final_v_shift": round(vs, 2)}
            if ok:
                RS.INH_SCALE, RS.V_SHIFT = inh, vs
                rep = {t: 0 for t in test}
                rep_b = {t: 0 for t in test}                        # Step 2B: replay counted only in bounded bins (10% < bin <= 30%)
                bursts, ignite, share_core, share_burst = [], {}, [], []
                fracs, aborted = [], []
                for b in range(1, N_BLOCKS + 1):
                    act = run(BLOCK_MS, b)
                    aborted.append(st["nights"][-1].get("aborted_ms"))
                    fr = act.mean(1)
                    fracs += fr.tolist()
                    for i in np.flatnonzero(fr > BURST):
                        a = act[i]
                        cf = {k: float(a[v].mean()) for k, v in cores.items()}
                        top = max(cf, key=cf.get)
                        ignite[top] = ignite.get(top, 0) + 1
                        bursts.append(round(float(fr[i]), 4))
                        for t, key in test.items():
                            if key in cf and cf[key] >= CORE:
                                rep[t] += 1
                                if fr[i] <= 0.30:
                                    rep_b[t] += 1
                        share_core.append(round(cf[top], 4))
                        share_burst.append(round(float(a[cores[top]].sum() / max(1, a.sum())), 4))
                fr = np.asarray(fracs)
                neutral = {k: v for k, v in ignite.items() if k.split("@")[0] in ("sleep",) or k.startswith("talk:")}
                res_v.update({"blocks_aborted_at_ms": aborted, "n_bins": int(len(fr)), "bins_over_10pct": int((fr > BURST).sum()), "bins_over_30pct": int((fr > 0.30).sum()),
                              "bin_frac_q50_90_99_max": [round(float(x), 4) for x in np.quantile(fr, [0.5, 0.9, 0.99, 1.0])],
                              "replay_bins": rep, "replay_bins_bounded": rep_b,
                              "blocks_runaway": int(sum(1 for a in aborted if a is not None)), "ignites": dict(sorted(ignite.items(), key=lambda x: -x[1])[:10]), "neutral_ignites": neutral,
                              "core_share_active_of_core_mean": round(float(np.mean(share_core)), 4) if share_core else None,
                              "core_share_of_burst_cells_mean": round(float(np.mean(share_burst)), 4) if share_burst else None})
            out["variants"][vname] = res_v
            for k, v in defaults.items():
                setattr(RS, k, v)
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=1)
        print(json.dumps({v: {k: x for k, x in d.items() if k != "adapt_path"} for v, d in out["variants"].items()}, indent=1))
        raise SystemExit(0)

    CK.load = load
    sys.argv = ["d47"] + JOB
    from a0 import d47
    d47.main()


if __name__ == "__main__":
    main()
