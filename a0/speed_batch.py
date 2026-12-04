"""Rank 2 (owner 2026-11-06): same random stream, batched. Harness test of a kernel variant, before any model change.

The neuron loop of a0/kernel_lean.py is split in two. A draw pass makes the same calls in the same cell order (uniform for
input cells, uniform for ev_drive cells, normal for cells out of refractory), so the stream is unchanged. An update pass over
the contiguous cell range then does the voltage arithmetic with the same evaluation order, in a form the compiler can
vectorise. r1_on runs keep the original loop. Must give identical spikes and state from the same start; recall and a
plastic window are both compared on spike counts, V, Ie, Ii and w. Three repeats, median.
    python -m a0.speed_batch
"""
from __future__ import annotations

import hashlib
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
OLD = """        for i in range(N):
            spk[i] = False
            if ext_skip[i]:  # D36
                continue  # D36
            if is_input[i]:
                if np.random.random() < rates_in[i] * dt * 1e-3:
                    spk[i] = True
                continue
            if ev_drive[i] > 0.0 and np.random.random() < ev_drive[i] * dt * 1e-3:
                Ie[i] += w_ev_in
            if ref[i] > 0.0:
                ref[i] -= dt
                V[i] = v_reset
            else:
                V[i] += dt * (v_rest[i] - V[i]) / tau[i] + (Ie[i] - Ii[i]) * dt / tau[i] \\
                    + noise_mv * nf[i] * sq * np.random.normal() / np.sqrt(tau[i]) * np.sqrt(2.0)  # D31/D32
                if V[i] >= v_th:
                    spk[i] = True
                    V[i] = v_reset
                    ref[i] = ref_t[i]
            Ie[i] *= de
            Ii[i] *= di
            if r1_on and r1_mask[i]:  # D31/D32
                Ie[i] += jE * np.random.poisson(lamE[i] * dt * 1e-3)  # D31/D32
                Ii[i] += jI * np.random.poisson(lamI[i] * dt * 1e-3)  # D31/D32
"""
NEW_PASS = """        for i in range(N):
            spk[i] = False
            if ext_skip[i]:
                continue
            if is_input[i]:
                if np.random.random() < rates_in[i] * dt * 1e-3:
                    spk[i] = True
                continue
            if ev_drive[i] > 0.0 and np.random.random() < ev_drive[i] * dt * 1e-3:
                Ie[i] += w_ev_in
            if ref[i] <= 0.0:
                zv[i] = np.random.normal()
        _lean_update(u0, u1, V, Ie, Ii, ref, tau, ref_t, v_rest, stau, pn, zv, spk, dt, v_th, v_reset, de, di, s2)
"""
HELPER = """
@njit(cache=True)
def _lean_update(u0, u1, V, Ie, Ii, ref, tau, ref_t, v_rest, stau, pn, zv, spk, dt, v_th, v_reset, de, di, s2):
    for i in range(u0, u1):
        inref = ref[i] > 0.0
        x = V[i] + (dt * (v_rest[i] - V[i]) / tau[i] + (Ie[i] - Ii[i]) * dt / tau[i] + pn[i] * zv[i] / stau[i] * s2)
        fire = (not inref) and x >= v_th
        V[i] = v_reset if (inref or fire) else x
        ref[i] = (ref[i] - dt) if inref else (ref_t[i] if fire else ref[i])
        spk[i] = fire
        Ie[i] *= de
        Ii[i] *= di

"""
INIT = """    zv = np.zeros(N)
    stau = np.sqrt(tau)
    pn = noise_mv * nf * sq
    s2 = np.sqrt(2.0)
    idx = np.nonzero(~(is_input | ext_skip))[0]
    u0, u1 = int(idx[0]), int(idx[-1]) + 1
    if u1 - u0 != idx.shape[0] or r1_on:
        raise ValueError("kernel_batch: update cells are not contiguous, or r1_on")
    for step in range(n_steps):
"""


def build_kernel():
    s = (ROOT / "a0" / "kernel_lean.py").read_text(encoding="utf-8")
    if s.count(OLD) != 1 or s.count("    for step in range(n_steps):\n") != 1:
        raise SystemExit("speed_batch: kernel text not found")
    s = s.replace(OLD, NEW_PASS).replace("    for step in range(n_steps):\n", INIT).replace("def kernel_lean(", "def kernel_batch(").replace("@njit(cache=True)", "@njit", 1)
    s = s.replace("\n\n@njit\ndef kernel_batch(", "\n" + HELPER + "@njit\ndef kernel_batch(", 1)
    f = Path(tempfile.mkdtemp()) / "kernel_batch.py"
    f.write_text(s, encoding="utf-8")
    sp = importlib.util.spec_from_file_location("kernel_batch", f)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m.kernel_batch


def sha(c):
    h = hashlib.sha256()
    for a in (c.V, c.Ie, c.Ii, c.ref, c.w, c.xpre, c.ypost):
        h.update(np.ascontiguousarray(a).tobytes())
    return h.hexdigest()[:16]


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
    c.set_place(np.asarray(r.R[4], float))
    c.run(300.0, plastic=False)
    snap = c.snapshot()
    extra = (c.ref.copy(),)
    st = c.rng.bit_generator.state
    batch = build_kernel()
    res = {"sim_ms": SIM_MS, "modes": {}}
    for mode, kw in (("recall", dict(plastic=False)), ("learning", dict(plastic=True, bins=True, record=True))):
        row, ref_sha, ref_cnt = {}, None, None
        for name, k in (("lean", base), ("batch", batch)):
            KL.kernel_lean = k
            c.restore(snap)
            c.rng.bit_generator.state = st
            c.run(20.0, plastic=False)
            walls = []
            for _ in range(3):
                c.restore(snap)
                c.ref[:] = extra[0]
                c.rng.bit_generator.state = st
                t0 = time.perf_counter()
                out = c.run(SIM_MS, **kw)
                walls.append(time.perf_counter() - t0)
            cnt = out[0] if isinstance(out, tuple) else out
            h = sha(c)
            if ref_sha is None:
                ref_sha, ref_cnt = h, cnt.copy()
            w = float(np.median(walls))
            row[name] = {"x_slower_than_real_time": round(w / (SIM_MS / 1000.0), 3), "repeats": [round(x, 2) for x in walls], "state_sha": h, "identical_state": h == ref_sha, "identical_spikes": bool(np.array_equal(cnt, ref_cnt)), "spikes": int(cnt.sum())}
            print(mode, name, row[name], flush=True)
        res["modes"][mode] = row
    KL.kernel_lean = base
    (ROOT / "results" / "speed_batch.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
