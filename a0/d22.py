"""D22 (DEVIATIONS.md D22): S10c's first step. A chunked connection draw (a run-time override of Circuit._connect in
this process only; no frozen file edited), its bit-identity check on D13, and a timing pilot at S10c size (CA3 8,000,
CA3i 1,000, 120-cell ensembles and route registers, ECi 270) on the D21 circuit. Timing only, not a result.

    python -m a0.d22 identity --mode plain          # D13 seed 101 days 1 and 2 with Circuit._connect
    python -m a0.d22 identity --mode chunked        # the same with the chunked draw; compare the two outputs
    python -m a0.d22 pilot --cond on                # S10c, lived day 1, plasticity on (main); --cond off (plastoff)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import circuit as C  # noqa: E402

OUT = ROOT / "results" / "d22"
CHUNK_ROWS = 500


def chunked_connect(self, pre, post, prob, w, plastic=0, kind=0):
    """Circuit._connect with the uniform draw taken in row chunks: the same stream, the same synapse list and order."""
    a0, a1 = self.sl[pre]
    b0, b1 = self.sl[post]
    n_pre, n_post = a1 - a0, b1 - b0
    I, J = [], []
    for r0 in range(0, n_pre, CHUNK_ROWS):
        r1 = min(r0 + CHUNK_ROWS, n_pre)
        m = self.rng.random((r1 - r0, n_post)) < prob
        if pre == post:
            k = np.arange(r0, r1)
            m[k - r0, k] = False
        i, j = np.nonzero(m)
        I.append(i + r0)
        J.append(j)
    i = np.concatenate(I) if I else np.zeros(0, np.int64)
    j = np.concatenate(J) if J else np.zeros(0, np.int64)
    return i + a0, j + b0, np.full(len(i), w), np.full(len(i), plastic, np.int8), np.full(len(i), kind, np.int8)


def rss_mb():
    from cpm import run as R
    return R.peak_rss_mb()


def identity(mode):
    if mode == "chunked":
        C.Circuit._connect = chunked_connect
    from a0 import d13 as D, guards as G
    from cpm import world as W
    params, _ = D.load_params()
    world = W.build(1)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    t0 = time.perf_counter()
    r = D.D13Runner(world, params, 101, "main", lesion_states=())
    for day in (1, 2):
        rr = r._live_day(day, by_day)
        gp, gn = r._guard_cues(day)
        G.g1_day(rr, gp, gn, r.c)
        r._day_probes(day)
    out = {"mode": mode, "state_hash": r.state_hash(), "V_hash": hashlib.sha256(np.ascontiguousarray(r.c.V).tobytes()).hexdigest(),
           "n_spikes": int(r.c.counts.sum()), "n_synapses": int(len(r.c.w)),
           "w_hash": hashlib.sha256(np.ascontiguousarray(r.c.w).tobytes()).hexdigest(),
           "wall_s": round(time.perf_counter() - t0, 1), "peak_rss_mb": rss_mb(), "d13_version": D.version()}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"identity_{mode}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out))


def s10c_params(p):
    q = dict(p)
    for k in ("w_ca3_ca3", "w_ca3_ca3i", "w_ca3i_ca3", "w_ca3_ca1", "w_ens_ca1r", "w_relay", "w_eci_in_fb"):
        q[k] = p[k] / 10.0
    q["w_eci_out"] = p["w_eci_out"] * 36.0 / 270.0
    return q


def pilot(cond):
    C.Circuit._connect = chunked_connect
    from a0 import d18 as D18, d21 as D21
    from cpm import circuit_d21 as C21, world as W
    RT = D18.RT
    RT.RouteCircuit = C21.D21Circuit
    p21, sha21, _, _ = D21.load_params()             # the parameter checks run at D16 sizes, before the S10c sizes
    params = s10c_params(p21)
    C.POP["ca3"], C.POP["ca3i"] = 8000, 1000
    C.EV_ENS = 120
    from cpm import circuit_route as CR
    CR.REG, CR.N_ECI = 120, 270
    world = W.build(1)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    tc0 = time.perf_counter()
    from cpm import encoder as E
    enc = E.Encoder(W.KINDS, W.N_ENC)
    c_alone = C21.D21Circuit(enc.n, len(W.GROUPS), params, 101)
    t_circuit = time.perf_counter() - tc0
    sizes = {k: int(v[1] - v[0]) for k, v in c_alone.sl.items()}
    n_syn = int(len(c_alone.w))
    rss_after_circuit = rss_mb()
    del c_alone

    class OffRunner(D18.D18Runner):
        def __init__(self, world, params, seed):
            RT.RouteRunner.__init__(self, world, params, seed, "plastoff", lesion_states=())
            self.dry_ignore_g1 = True
            self.windows = []
            self.ens = [np.asarray(e) for e in self.c.ev_ca3]
            self.e0 = self.c.sl["ec"][0]
    tb = time.perf_counter()
    r = D18.D18Runner(world, params, 101) if cond == "on" else OffRunner(world, params, 101)
    t_runner = time.perf_counter() - tb
    rss_after_build = rss_mb()
    td = time.perf_counter()
    s0 = r.sim_s
    rr = r._live_day(1, by_day)
    t_day = time.perf_counter() - td
    sim = r.sim_s - s0
    out = {"label": "D22 timing pilot, timing only, NOT A RESULT", "cond": cond, "sizes": sizes, "n_synapses": n_syn,
           "params_sha256_d21": sha21, "t_one_d21_circuit_s": round(t_circuit, 1), "t_runner_build_s": round(t_runner, 1),
           "sim_s_day1": round(sim, 1), "wall_s_day1": round(t_day, 1), "wall_per_sim_s": round(t_day / sim, 3),
           "peak_rss_mb_after_one_circuit": rss_after_circuit, "peak_rss_mb_after_runner_build": rss_after_build,
           "peak_rss_mb_after_day1": rss_mb(), "day1_rates": {k: rr.get(k) for k in ("ca3", "ca3i", "ca1", "dg", "ev", "eci", "ca1r", "ec5")}}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"pilot_{cond}.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    print(json.dumps(out, default=str))


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    ip = sub.add_parser("identity")
    ip.add_argument("--mode", choices=("plain", "chunked"), required=True)
    pp = sub.add_parser("pilot")
    pp.add_argument("--cond", choices=("on", "off"), required=True)
    a = ap.parse_args(argv)
    from a0 import d13 as D, runner as A
    if D.busy():
        raise SystemExit(f"{D.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    if a.cmd == "identity":
        identity(a.mode)
    else:
        pilot(a.cond)
    return 0


if __name__ == "__main__":
    sys.exit(main())
