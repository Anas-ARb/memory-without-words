"""CX option (c), owner 2026-11-04: why about 25% of own-core set-3 pairs were never potentiated. Analysis only: rebuilds
each seed's S10c wiring (no simulation) and reads the logged plateau windows (q6b log: cells and onset steps per
plastic window) of the CX base ii g66 runs.

Q6b potentiates a synapse onto a plateau cell when the presynaptic cell's ET peak within 2 s of the plateau is at least
0.25 (about 3 Hz sustained over the 0.67 s filter). Its own plateau makes a presynaptic core cell burst, so a pair whose
two plateaus fall in the same window with onsets within 2 s + 0.3 s is a sure potentiation. Pairs without that coincidence
depend on the presynaptic cell's place firing near the plateau (not logged per spike). Reported per memory:
- own-core pairs (set-3 synapses with both ends in the g66 reference core) and the measured share marked (a0/cx summary);
- share with a coincident plateau (same window, onset gap <= 2.3 s) in at least one window where the post cell plateaued;
- share where pre and post plateaued in the same window but more than 2.3 s apart;
- share that never shared a window (pre's plateaus all in other windows or other days).

    python -m a0.cx_pair_timing
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

D = ROOT / "results" / "cx_cloud" / "full" / "cx"
TAG = "cfg66_w1001_d5_s3n0_pc1_rp_il_cx"
TEST = {"bite": (0, 4), "danger": (4, 1)}
DT_MS, GAP_MS = 0.25, 2300.0


def build(seed):
    import os
    os.environ.setdefault("NEURA_WORLD_DIR", str(ROOT / "results" / "worlds"))
    from a0 import world_ship
    world_ship.install()
    from a0 import d36 as D36, d47 as D47, cf as CF
    from cpm.circuit_d36 import D36Circuit
    from cpm import world as W
    D36.RT.RouteCircuit = D36Circuit
    p, _ = D36.R.load_cand()
    p = dict(p, d37_set1_pstdp_off=True, q10_set4_static=True, **D47.Q56, **D47.d36a_fields(), cf="g66", world_id=1001, days=5)
    p = CF.params(p, "g66")
    CF.install("g66")
    return D36.D36Runner(W.build(1001), p, seed)


def main():
    from a0 import cf as CF, cp_probe as CP
    out = {}
    for s in (115, 116, 117, 118):
        j = json.loads((D / f"r6a_q10_q5_q6_a36_{TAG}_s{s}.json").read_text(encoding="utf-8"))
        run = json.loads((D / f"r6a_q10_q5_q6_a36_{TAG}_s{s}_run.json").read_text(encoding="utf-8"))
        r = build(s)
        r.sched_log = run["d36a"]["log"]
        cores = CP.reference_cores(r, CF.gains("g66"))
        c = r.c
        s3 = np.nonzero(c.plastic == 3)[0]
        log = j["q6b"]["log"]
        plat = {}                                         # cell -> list of (window, onset ms)
        for w in log:
            for cell, on in zip(w["cells"], w["onset_steps"]):
                plat.setdefault(int(cell), []).append((w["win"], on * DT_MS))
        for mem, key in TEST.items():
            core = np.asarray(sorted(cores.get(tuple(key), set())))
            own = s3[np.isin(c.pre[s3], core) & np.isin(c.post[s3], core)]
            coinc = same_far = never = 0
            for k in own:
                pre, post = int(c.pre[k]), int(c.post[k])
                pw = plat.get(post, [])
                qw = {}
                for win, on in plat.get(pre, []):
                    qw.setdefault(win, []).append(on)
                best = None
                for win, on in pw:
                    if win in qw:
                        g = min(abs(on - x) for x in qw[win])
                        best = g if best is None else min(best, g)
                if best is None:
                    never += 1
                elif best <= GAP_MS:
                    coinc += 1
                else:
                    same_far += 1
            n = len(own)
            meas = (j.get("cx") or {}).get("own_core", {}).get(mem, {})
            out[f"{s}_{mem}"] = {"n_core": len(core), "n_own_pairs": n, "measured_share_marked": meas.get("share_marked"),
                                 "measured_n_own_syn": meas.get("n_own_syn"),
                                 "share_coincident_plateau": coinc / n if n else None,
                                 "share_same_window_far": same_far / n if n else None,
                                 "share_never_same_window": never / n if n else None}
            print(s, mem, json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in out[f"{s}_{mem}"].items()}), flush=True)
        del r, c
    (ROOT / "results" / "cx_pair_timing.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
