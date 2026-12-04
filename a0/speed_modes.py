"""Speed by mode and by kernel section (owner 2026-11-06, real-time requirement). One job alone on a quiet core, no model change.

Builds seed 115 (lean switch, TC base i form). Times, in times real time (wall / simulated):
(a) learning window: place on, plastic, bins and record, as a visit window;
(b) recall-only read: place on, plasticity off, no recordings;
(c) idle: place off, plasticity off, no recordings;
each with the study kernel and the lean kernel, for SIM_MS of simulated time. Then a section profile of (a) and (b): a copy
of the lean kernel generated with a clock read (Windows QueryPerformanceCounter through ctypes, about 30 ns a read)
between its top-level statements and inside the per-spike loop, so seconds per section are measured, not inferred. The state
is the freshly built network, so rates are near day 1, not day 5.
    python -m a0.speed_modes
"""
from __future__ import annotations

import ctypes
import importlib.util
import json
import re
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
SIM_MS = 5000.0
PROF_MS = 3000.0


def gen_prof():
    """Clock reads between 8-space statements of the step loop and 12-space statements of the per-spike loop."""
    src = (ROOT / "a0" / "kernel_lean.py").read_text(encoding="utf-8").splitlines()
    i0 = next(i for i, ln in enumerate(src) if ln.startswith("    for step in range(n_steps):"))
    spike_start = next(i for i, ln in enumerate(src) if "counts[i] += 1" in ln) - 3
    labels, out = [], []
    cur = None
    for i, ln in enumerate(src):
        lv = len(ln) - len(ln.lstrip())
        st = ln.strip()
        new = None
        if i > i0 and lv == 8 and st and not st.startswith(("else", "elif", "#")):
            new = st[:46]
        elif i > spike_start and lv == 12 and st and not st.startswith(("else", "elif", "#", "continue")) and in_spike(src, i, spike_start):
            new = "spike: " + st[:40]
        if new is not None:
            labels.append(new)
            ind = " " * lv
            out.append(f"{ind}QPC(tb.ctypes); _t = tb[0]; T[{cur if cur is not None else 0}] += _t - t_last[0]; t_last[0] = _t")
            cur = len(labels) - 1
        out.append(ln)
    text = "\n".join(out)
    text = text.replace("plat_step, sched_on):", "plat_step, sched_on, T, tb, t_last):", 1).replace("def kernel_lean(", "def kernel_prof(")
    text = text.replace("@njit(cache=True)", "@njit", 1)
    text = text.replace("from numba import njit\n", "from numba import njit\nimport ctypes\nQPC = ctypes.WinDLL('kernel32').QueryPerformanceCounter\nQPC.argtypes = [ctypes.c_void_p]\nQPC.restype = ctypes.c_int\n", 1)
    if not re.search(r"plat_step, sched_on, T, tb, t_last\)", text):
        raise SystemExit("speed_modes: signature not found")
    f = Path(tempfile.mkdtemp()) / "kernel_prof.py"
    f.write_text(text, encoding="utf-8")
    spec = importlib.util.spec_from_file_location("kernel_prof", f)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.kernel_prof, labels


def in_spike(src, i, start):
    """True while line i is inside the for-i loop opened just before `start`."""
    for j in range(start, i):
        if src[j].startswith("        ") and not src[j].startswith("         ") and src[j].strip() and j > start + 1:
            return False
    return True


def timed(c, ms, **kw):
    t0 = time.perf_counter()
    res = c.run(ms, **kw)
    dt = time.perf_counter() - t0
    cnt = res[0] if isinstance(res, tuple) else res
    return dt, float(np.sum(cnt))


def main():
    import os
    os.environ.setdefault("NEURA_WORLD_DIR", str(ROOT / "results" / "worlds"))
    from a0.cx_pair_timing import build
    from a0 import lean as LN, rp as RPM, q6b as QB, iltd as IL
    from a0.kernel_lean import kernel_lean
    from cpm import circuit_d36 as CD
    r = build(115)
    RPM.install(r)
    QB.attach(r)
    r.q6b["binary"] = True
    IL.attach(r)
    c = r.c
    place = np.asarray(r.R[4], float)
    modes = {"a_learning_window": (place, dict(plastic=True, bins=True, record=True)), "b_recall_only": (place, dict(plastic=False)), "c_idle": (None, dict(plastic=False))}
    res = {"sim_ms": SIM_MS, "n_syn": len(c.w), "n_cells": int(c.N), "dt_ms": 0.25, "modes": {}}
    base_run = type(c).run
    for name, (rates, kw) in modes.items():
        row = {}
        for kname in ("study", "lean"):
            c.run = base_run.__get__(c) if kname == "study" else (lambda *a, **k: LN.run(c, *a, **k))
            c.set_place(rates)
            timed(c, 200.0, plastic=False)                # settle, and numba compile out of the timing
            kw2 = dict(kw)
            timed(c, 50.0, **kw2)
            dt, sp = timed(c, SIM_MS, **kw2)
            row[kname] = {"wall_s": round(dt, 2), "x_slower_than_real_time": round(dt / (SIM_MS / 1000.0), 3), "spikes": sp, "mean_hz": round(sp / c.N / (SIM_MS / 1000.0), 3)}
            print(name, kname, row[kname], flush=True)
        res["modes"][name] = row
    prof, labels = gen_prof()
    freq = ctypes.c_int64()
    ctypes.WinDLL("kernel32").QueryPerformanceFrequency(ctypes.byref(freq))
    res["profile"] = {}
    for name in ("a_learning_window", "b_recall_only"):
        rates, kw = modes[name]
        T = np.zeros(len(labels) + 1, np.int64)
        tb, t_last = np.zeros(1, np.int64), np.zeros(1, np.int64)
        real = CD.__dict__.get("kernel_lean")

        def wrapped(*a):
            return prof(*a, T, tb, t_last)
        import a0.kernel_lean as KL
        KL.kernel_lean = wrapped
        c.run = lambda *a, **k: LN.run(c, *a, **k)
        c.set_place(rates)
        wrapped_ms = 50.0
        c.run(wrapped_ms, **kw)                           # compile
        T[:] = 0
        ctypes.WinDLL("kernel32").QueryPerformanceCounter(ctypes.byref(ctypes.c_int64()))
        t0 = time.perf_counter()
        c.run(PROF_MS, **kw)
        wall = time.perf_counter() - t0
        KL.kernel_lean = kernel_lean
        secs = T / freq.value
        order = np.argsort(-secs)[:12]
        res["profile"][name] = {"wall_s": round(wall, 2), "kernel_s": round(float(secs.sum()), 2), "python_outside_kernel_s": round(wall - float(secs.sum()), 2),
                                "top": [{"section": labels[i] if i < len(labels) else "?", "s": round(float(secs[i]), 3), "share": round(float(secs[i] / max(wall, 1e-9)), 3)} for i in order]}
        print(json.dumps(res["profile"][name], indent=0), flush=True)
    (ROOT / "results" / "speed_modes.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
