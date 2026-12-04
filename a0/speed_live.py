"""Rank 1 harness test (owner 2026-11-06): the lean kernel with the per-cell normal taken from a0/fast_normal.py (ziggurat on
xoshiro256++), filled once per step, then the pure update pass of a0/speed_batch.py. Spikes differ from the exact stream by
design; here only speed and the gross rate are measured. Three repeats, median; recall and idle.
    python -m a0.speed_live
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
from a0 import fast_normal as FN  # noqa: E402
from a0.speed_batch import HELPER, OLD  # noqa: E402

SIM_MS = 3000.0
NEW = """        zig_fill(zv[u0:u1], u1 - u0, zs, zx, zr)
        for i in range(u0):
            spk[i] = False
            if ext_skip[i]:
                continue
            if is_input[i]:
                if np.random.random() < rates_in[i] * dt * 1e-3:
                    spk[i] = True
        for i in range(u1, N):
            spk[i] = False
        if anyev:
            for i in range(u0, u1):
                if ev_drive[i] > 0.0 and np.random.random() < ev_drive[i] * dt * 1e-3:
                    Ie[i] += w_ev_in
        _lean_update(u0, u1, V, Ie, Ii, ref, tau, ref_t, v_rest, stau, pn, zv, spk, dt, v_th, v_reset, de, di, s2)
"""
INIT = """    zv = np.zeros(N)
    stau = np.sqrt(tau)
    pn = noise_mv * nf * sq
    s2 = np.sqrt(2.0)
    idx = np.nonzero(~(is_input | ext_skip))[0]
    u0, u1 = int(idx[0]), int(idx[-1]) + 1
    anyev = bool(np.any(ev_drive > 0.0))
    if u1 - u0 != idx.shape[0] or r1_on or bool(np.any(is_input[u1:] & ~ext_skip[u1:])):
        raise ValueError("kernel_live: update cells are not contiguous, or r1_on")
    for step in range(n_steps):
"""


def build_kernel():
    s = (ROOT / "a0" / "kernel_lean.py").read_text(encoding="utf-8")
    if s.count(OLD) != 1:
        raise SystemExit("speed_live: kernel text not found")
    s = s.replace(OLD, NEW).replace("    for step in range(n_steps):\n", INIT).replace("def kernel_lean(", "def kernel_live(").replace("@njit(cache=True)", "@njit", 1)
    s = s.replace("plat_step, sched_on):", "plat_step, sched_on, zs, zx, zr):", 1)
    s = s.replace("from cpm.circuit_d18 import btsp_dw", "from cpm.circuit_d18 import btsp_dw\nfrom a0.fast_normal import zig_fill", 1)
    s = s.replace("\n\n@njit\ndef kernel_live(", "\n" + HELPER + "@njit\ndef kernel_live(", 1)
    f = Path(tempfile.mkdtemp()) / "kernel_live.py"
    f.write_text(s, encoding="utf-8")
    sp = importlib.util.spec_from_file_location("kernel_live", f)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m.kernel_live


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
    c.run = lambda *x, **k: LN.run(c, *x, **k)
    base = KL.kernel_lean
    live = build_kernel()
    zs, zx, zr = FN.seed_state(115), np.asarray(FN.ZX), np.asarray(FN.ZR)

    def wrapped(*a):
        return live(*a, zs, zx, zr)
    place = np.asarray(r.R[4], float)
    c.set_place(place)
    c.run(300.0, plastic=False)
    snap = c.snapshot()
    st = c.rng.bit_generator.state
    res = {"sim_ms": SIM_MS, "modes": {}}
    for mode, rates in (("recall", place), ("idle", None)):
        c.set_place(rates)
        row = {}
        for name, k in (("exact", base), ("ziggurat", wrapped)):
            KL.kernel_lean = k
            c.restore(snap)
            c.rng.bit_generator.state = st
            c.run(20.0, plastic=False)
            ws, sp = [], []
            for _ in range(3):
                c.restore(snap)
                c.rng.bit_generator.state = st
                t0 = time.perf_counter()
                cnt = c.run(SIM_MS, plastic=False)
                ws.append(time.perf_counter() - t0)
                sp.append(int(cnt.sum()))
            row[name] = {"x_slower_than_real_time": round(float(np.median(ws)) / (SIM_MS / 1000.0), 3), "repeats": [round(x, 2) for x in ws], "spikes": sp}
            print(mode, name, row[name], flush=True)
        res["modes"][mode] = row
    KL.kernel_lean = base
    (ROOT / "results" / "speed_live.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
