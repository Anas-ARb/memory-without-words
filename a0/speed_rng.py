"""Where the neuron loop's time goes (owner 2026-11-06). Diagnostic timing only: these variants change the spikes on purpose,
so they measure cost, never results. D1 removes the per-cell normal draw, D2 also removes the per-input uniform draw, D3 also
removes the voltage update's divisions by computing them once per step. Plus numba micro-benchmarks of the draws.
    python -m a0.speed_rng
"""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
from numba import njit

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
SIM_MS = 2000.0


@njit
def bench_normal(n):
    s = 0.0
    for _ in range(n):
        s += np.random.normal()
    return s


@njit
def bench_random(n):
    s = 0.0
    for _ in range(n):
        s += np.random.random()
    return s


@njit
def bench_float(a, n):
    s = 0.0
    for _ in range(n):
        for i in range(a.shape[0]):
            a[i] *= 0.999
    return a[0]


def kernel(edits):
    s = (ROOT / "a0" / "kernel_lean.py").read_text(encoding="utf-8").replace("def kernel_lean(", "def kernel_v(").replace("@njit(cache=True)", "@njit", 1)
    for a, b in edits:
        if s.count(a) < 1:
            raise SystemExit(f"text not found: {a}")
        s = s.replace(a, b)
    f = Path(tempfile.mkdtemp()) / "kv.py"
    f.write_text(s, encoding="utf-8")
    sp = importlib.util.spec_from_file_location("kv", f)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m.kernel_v


def main():
    import os
    os.environ.setdefault("NEURA_WORLD_DIR", str(ROOT / "results" / "worlds"))
    bench_normal(10), bench_random(10), bench_float(np.ones(4), 1)
    n = 50_000_000
    t0 = time.perf_counter(); bench_normal(n); tn = time.perf_counter() - t0
    t0 = time.perf_counter(); bench_random(n); tr = time.perf_counter() - t0
    a = np.ones(24000)
    t0 = time.perf_counter(); bench_float(a, 2000); tf = time.perf_counter() - t0
    res = {"ns_per_normal": round(tn / n * 1e9, 1), "ns_per_uniform": round(tr / n * 1e9, 1), "ns_per_float_update": round(tf / (2000 * 24000) * 1e9, 2)}
    print(res, flush=True)
    from a0.cx_pair_timing import build
    from a0 import lean as LN, rp as RPM, q6b as QB, iltd as IL
    import a0.kernel_lean as KL
    r = build(115)
    RPM.install(r)
    QB.attach(r)
    r.q6b["binary"] = True
    IL.attach(r)
    c = r.c
    c.run = lambda *x, **k: LN.run(c, *x, **k)
    place = np.asarray(r.R[4], float)
    res["cells"] = {"N": int(c.N), "skip": int(c.ext_skip.sum()), "input": int((c.is_input & ~c.ext_skip).sum()), "updated": int((~c.is_input & ~c.ext_skip).sum()), "nf_nonzero": int((c.nf != 0).sum()), "r1_on": bool(c.r1_on), "r1_mask": int(np.sum(c.r1_mask)) if c.r1_on else 0}
    print(res["cells"], flush=True)
    NOISE = "+ noise_mv * nf[i] * sq * np.random.normal() / np.sqrt(tau[i]) * np.sqrt(2.0)"
    UNI = "if np.random.random() < rates_in[i] * dt * 1e-3:"
    POIS_E, POIS_I = "Ie[i] += jE * np.random.poisson(lamE[i] * dt * 1e-3)", "Ii[i] += jI * np.random.poisson(lamI[i] * dt * 1e-3)"
    ks = {"lean": KL.kernel_lean, "D1 no normal": kernel([(NOISE, "+ 0.0")]), "D2 + no uniform": kernel([(NOISE, "+ 0.0"), (UNI, "if False:")]),
          "D3 + no poisson": kernel([(NOISE, "+ 0.0"), (UNI, "if False:"), (POIS_E, "pass"), (POIS_I, "pass")])}
    res["timing"] = {}
    c.set_place(place)
    for name, k in ks.items():
        KL.kernel_lean = k
        c.run(20.0, plastic=False)
        ws = []
        for _ in range(3):
            t0 = time.perf_counter()
            c.run(SIM_MS, plastic=False)
            ws.append(time.perf_counter() - t0)
        res["timing"][name] = {"x_slower_than_real_time": round(float(np.median(ws)) / (SIM_MS / 1000.0), 3)}
        print(name, res["timing"][name], flush=True)
    (ROOT / "results" / "speed_rng.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
