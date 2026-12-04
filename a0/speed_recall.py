"""Recall-only kernel test (owner 2026-11-06, real-time requirement). Harness only: measures what recall-only can reach before
any model change is proposed. A copy of a0/kernel_lean.py is rewritten in text:
- V1: the two trace loops (xpre, ypost) run only when plastic_on (nothing reads the traces with plasticity off);
- V2: V1 + cells with ext_skip are left out of the per-step loops (they never draw a random number and never fire without
  the event raster, which is off here);
- V3: V2 + spikers are collected in the neuron loop, so the delivery loop visits only them, in the same ascending order.
Each variant runs the same read from the same state and seed and must give the same spike counts per cell as the lean kernel.
Three repeats per mode, median reported; recall (place on) and idle (place off). Also the labelled section profile.
    python -m a0.speed_recall
"""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
SIM_MS = 3000.0
SRC = ROOT / "a0" / "kernel_lean.py"
LOOP_DECAY = """        for i in range(N):
            xpre[i] *= dp
            ypost[i] *= dm
"""
LOOP_ADD = """        for i in range(N):
            if spk[i]:
                xpre[i] += 1.0
                ypost[i] += 1.0
"""
NEURON_HEAD = """        for i in range(N):
            spk[i] = False
            if ext_skip[i]:  # D36
                continue  # D36
"""
DELIVERY_HEAD = """        for i in range(N):
            if not spk[i]:
                continue
"""


def indent_block(block):
    return "".join("    " + ln + "\n" for ln in block.splitlines())


def variant(level):
    s = SRC.read_text(encoding="utf-8").replace("def kernel_lean(", "def kernel_v(").replace("@njit(cache=True)", "@njit", 1)
    s = s.replace("from cpm.circuit_d18 import btsp_dw", "from cpm.circuit_d18 import btsp_dw", 1)
    for blk in (LOOP_DECAY, LOOP_ADD, NEURON_HEAD, DELIVERY_HEAD):
        if s.count(blk) != 1:
            raise SystemExit(f"speed_recall: text not found: {blk[:40]}")
    s = s.replace(LOOP_DECAY, "        if plastic_on:\n" + indent_block(LOOP_DECAY))
    s = s.replace(LOOP_ADD, "        if plastic_on:\n" + indent_block(LOOP_ADD))
    if level >= 2:
        s = s.replace("    for step in range(n_steps):\n", "    act = np.nonzero(~ext_skip)[0]\n    sl = np.zeros(N, np.int64)\n    for step in range(n_steps):\n        ns = 0\n", 1)
        s = s.replace(NEURON_HEAD, "        for ia in range(act.shape[0]):\n            i = act[ia]\n            spk[i] = False\n")
        s = s.replace(DELIVERY_HEAD, "        for ii in range(ns):\n            i = sl[ii]\n" if level >= 3 else "        for ia in range(act.shape[0]):\n            i = act[ia]\n            if not spk[i]:\n                continue\n")
    if level >= 3:
        s = s.replace("""                if np.random.random() < rates_in[i] * dt * 1e-3:
                    spk[i] = True
""", """                if np.random.random() < rates_in[i] * dt * 1e-3:
                    spk[i] = True
                    sl[ns] = i
                    ns += 1
""")
        s = s.replace("""                if V[i] >= v_th:
                    spk[i] = True
""", """                if V[i] >= v_th:
                    spk[i] = True
                    sl[ns] = i
                    ns += 1
""")
    f = Path(tempfile.mkdtemp()) / f"kernel_v{level}.py"
    f.write_text(s, encoding="utf-8")
    spec = importlib.util.spec_from_file_location(f"kernel_v{level}", f)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.kernel_v


def main():
    import os
    os.environ.setdefault("NEURA_WORLD_DIR", str(ROOT / "results" / "worlds"))
    from a0.cx_pair_timing import build
    from a0 import lean as LN, rp as RPM, q6b as QB, iltd as IL
    import a0.kernel_lean as KL
    r = build(115)
    RPM.install(r)
    QB.attach(r)
    r.q6b["binary"] = True
    IL.attach(r)
    c = r.c
    c.run = lambda *a, **k: LN.run(c, *a, **k)
    base = KL.kernel_lean
    kernels = {"lean": base, "V1 no traces": variant(1), "V2 + active cells": variant(2), "V3 + spiker list": variant(3)}
    place = np.asarray(r.R[4], float)
    c.set_place(place)
    c.run(300.0, plastic=False)
    snap = c.snapshot()
    gstate, rstate = c.rng.bit_generator.state, r.rng.bit_generator.state
    res = {"sim_ms": SIM_MS, "note": "median of 3; spikes must equal the lean kernel from the same state and seed", "modes": {}}
    for mode, rates in (("recall", place), ("idle", None)):
        c.set_place(rates)
        ref, row = None, {}
        for name, k in kernels.items():
            KL.kernel_lean = k
            c.restore(snap)
            c.rng.bit_generator.state = gstate
            c.run(20.0, plastic=False)                    # compile outside the timing
            walls, cnt = [], None
            for _ in range(3):
                c.restore(snap)
                c.rng.bit_generator.state = gstate
                t0 = time.perf_counter()
                cnt = c.run(SIM_MS, plastic=False)
                walls.append(time.perf_counter() - t0)
            if ref is None:
                ref = cnt.copy()
            w = float(np.median(walls))
            row[name] = {"wall_s": round(w, 2), "x_slower_than_real_time": round(w / (SIM_MS / 1000.0), 3), "repeats": [round(x, 2) for x in walls], "spikes": int(cnt.sum()), "identical_spikes": bool(np.array_equal(cnt, ref))}
            print(mode, name, row[name], flush=True)
        res["modes"][mode] = row
    KL.kernel_lean = base
    (ROOT / "results" / "speed_recall.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
