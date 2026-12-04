"""Pre-build check for RP (owner 2026-11-04, option (c)): repeated own-memory plateaus and Li 2024's binary rule on set 3.
Report only, no model run. From the CP g66 run files (world 1001, 5 lived days, seeds 115 to 118):

1. Replay the D36a scheduler log with the one-plateau-per-memory-per-place rule removed (hit = eligible AND u < pw on every
   own-event window; the draws u, m, ms are the logged ones): plateaus per core cell after 4 exposures, core size (the
   union of hits: identical to the logged core by construction), core overlap between memories.
2. Own-core W under Li's binary rule (Eq. 1 with our activity threshold: an input whose ET peak within 2 s of the plateau
   is at least 0.25 -> W = 1; an input below that but at or above it 2 to 4 s away -> W = 0; else unchanged), for a core
   cell's 456 set-3 inputs (p 0.057 x 8,000) drawn from CA3 at the place's template rates with the own-core inputs at the
   core's rates; one update per plateau; then the base per-cell sum normalisation fully converged (W capped at 1), and
   without it.

    python -I a0/rp_prebuild.py
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from a0 import a36_recall as AR  # noqa: E402

D = ROOT / "results" / "cp_cloud" / "full" / "cp"
H_S = -math.log(1 - 0.145) / 5.947375
TAU, FULL, THR = 670.0, 12.4, 0.25
TEST = {"bite": (0, 4), "danger": (4, 1)}


def binary_update(W, rates, rng, win=5800, plat=300):
    on = win // 2
    n = len(rates)
    et = np.zeros(n)
    near = np.zeros(n)
    far = np.zeros(n)
    for t in range(win):
        s = rng.random(n) < rates / 1000.0
        et += (1.0 / TAU) * (s * 1000.0 / FULL - et)
        d = (on - t) if t < on else max(t - (on + plat), 0)
        if d <= 2000:
            near = np.maximum(near, et)
        elif d <= 4000:
            far = np.maximum(far, et)
    W = W.copy()
    pot = near >= THR
    W[pot] = 1.0
    W[(~pot) & (far >= THR)] = 0.0
    return W


def main():
    import pickle
    from cpm import world as W_
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    gi = set(W_.GROUPS)
    vis = [m.day for m in w["moments"] if m.dwell_min >= W_.MIN_VISIT_MIN and any(e in gi for e in m.events)
           and not ("sleep" in m.events and m.place == w["home"])]
    out = {"replay": {}, "W": {}}
    rng = np.random.default_rng(11)
    for s in (115, 116, 117, 118):
        r = json.loads((D / f"r6a_q10_q5_q6_a36_cfg66_w1001_d5_cp_s{s}_run.json").read_text(encoding="utf-8"))
        ens = [np.asarray(e) for e in r["ev_ensembles"]]
        counts, cores_once, cores_rep = {}, {}, {}
        for rec, d in zip(r["d36a"]["log"], vis):
            for g in rec["groups"]:
                u = np.asarray(g["u"], float)
                m = np.asarray(g["m"], float)
                el = np.asarray(g["elig"], bool)
                pw = 1.0 - np.exp(-H_S * m * rec["ms"] / 1000.0)
                hit_rep = el & (u < pw)
                hit = np.asarray(g["hit"], bool)
                key = (g["g"], rec["place"])
                c = counts.setdefault(key, {})
                for cell in ens[g["g"]][hit_rep].tolist():
                    c[cell] = c.get(cell, 0) + 1
                cores_rep.setdefault(key, set()).update(ens[g["g"]][hit_rep].tolist())
                cores_once.setdefault(key, set()).update(ens[g["g"]][hit].tolist())
        row = {}
        for name, (g, P) in TEST.items():
            k = (g, P)
            pl = np.array(list(counts.get(k, {}).values()))
            row[name] = {"core_once": len(cores_once.get(k, ())), "core_repeat": len(cores_rep.get(k, ())),
                         "plateaus_per_core_cell_mean": float(pl.mean()) if len(pl) else 0, "plateaus_per_core_cell_max": int(pl.max()) if len(pl) else 0,
                         "share_with_2plus": float(np.mean(pl >= 2)) if len(pl) else 0}
        a, b = cores_rep.get((0, 4), set()), cores_rep.get((4, 1), set())
        row["overlap_bite_danger_cells"] = len(a & b)
        row["overlap_share_of_smaller"] = len(a & b) / max(min(len(a), len(b)), 1)
        allc = [v for v in cores_rep.values() if len(v) >= 4]
        ov = [len(x & y) / max(min(len(x), len(y)), 1) for i, x in enumerate(allc) for y in allc[i + 1:]]
        row["overlap_all_memory_pairs_mean"] = float(np.mean(ov)) if ov else None
        out["replay"][str(s)] = row
        if s == 115:
            T = {int(k): np.asarray(v["v"], float) / 5.8 for k, v in r["templates_ca3"].items()}
            for name, (g, P) in TEST.items():
                core = np.array(sorted(cores_rep[(g, P)]))
                c0 = min(min(e) for e in ens) if False else None
                rates_P = T[P]
                n_own = int(round(0.057 * len(core)))
                Wres = {}
                for n_pl in (1, 2, 4):
                    Ws_n, Ws_o = [], []
                    for rep in range(20):
                        pre = rng.choice(len(rates_P), 456 - n_own, replace=False)
                        rr = np.concatenate([np.full(n_own, float(np.median(rates_P[np.argsort(rates_P)[-len(core):]]))), rates_P[pre]])
                        Wv = np.full(456, 0.25)
                        for _ in range(n_pl):
                            Wv = binary_update(Wv, rr, rng)
                        own = Wv[:n_own]
                        Ws_o.append(float(own.mean()))
                        scale = (456 * 0.25) / Wv.sum()
                        Wn = np.minimum(Wv * scale, 1.0)
                        for _ in range(30):
                            Wn = np.minimum(Wn * (456 * 0.25) / Wn.sum(), 1.0)
                        Ws_n.append(float(Wn[:n_own].mean()))
                    Wres[f"{n_pl}_plateaus"] = {"own_W_no_norm": float(np.mean(Ws_o)), "own_W_with_norm": float(np.mean(Ws_n))}
                out["W"][name] = {"n_core": len(core), "own_inputs": n_own, "own_rate_hz": float(np.median(rates_P[np.argsort(rates_P)[-len(core):]])),
                                  "share_of_456_inputs_potentiated_1plateau": None, **Wres}
    (ROOT / "results" / "rp_prebuild.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
