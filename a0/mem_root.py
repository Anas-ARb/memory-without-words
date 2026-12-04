"""Root cause of job memory growth (owner 2026-11-06). Harness only, no model change: runs the TC base-i g66 seed 115 job
exactly as a0/d47.py does, with memory instrumentation around it. Arms (--arm):
- control: per-phase RSS only.
- trace: as control, plus at each day end tracemalloc top lines and growth, per-attribute deep sizes of the runner and
  circuit, a gc.collect with RSS before and after, glibc mallinfo2, numba NRT allocation counts.
- trim: gc.collect + malloc_trim(0) after every plastic window and at each day end.
- env: as control; the launcher sets glibc allocator variables (no code change).
- lean2: the a0/lean.py switch (window memory; no accumulators, no weight copies, 1 ms raster).
- lean: as control, and after every visit drops r.masks (read only by the D20 freeze report) and the held research
  records (c.last_rec, c.keep_rec, c.last_window, r._d36_rec). Proof arm for the fix; no model file changes.
Output <out>/<arm>/mem.json. The job's own result files go to the same folder for the identity check against
results/tc_merged (a0/mem_root_eval.py).
    python -m a0.mem_root --arm control --out results/memroot [--scale 0.01]
"""
from __future__ import annotations

import argparse
import ctypes
import gc
import json
import os
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
MB = 1024.0 * 1024.0
LINUX = sys.platform.startswith("linux")
LIBC = ctypes.CDLL("libc.so.6") if LINUX else None


class Mallinfo2(ctypes.Structure):
    _fields_ = [(k, ctypes.c_size_t) for k in ("arena", "ordblks", "smblks", "hblks", "hblkhd", "usmblks", "fsmblks", "uordblks", "fordblks", "keepcost")]


def rss():
    if LINUX:
        d = {}
        with open("/proc/self/status") as f:
            for line in f:
                if line.startswith(("VmRSS", "VmHWM", "RssAnon")):
                    k, v = line.split(":")
                    d[k] = int(v.split()[0]) / 1024.0
        return d.get("VmRSS", 0.0), d.get("VmHWM", 0.0), d.get("RssAnon", 0.0)
    from a0.mem_inventory import rss as w
    m = w()
    return m["ws_mb"], m["peak_ws_mb"], m["private_mb"]


def mallinfo():
    if not LINUX:
        return None
    LIBC.mallinfo2.restype = Mallinfo2
    m = LIBC.mallinfo2()
    return {k: round(getattr(m, k) / MB, 1) for k in ("arena", "hblkhd", "uordblks", "fordblks", "keepcost")} | {"hblks": m.hblks}


def trim():
    gc.collect()
    if LINUX:
        LIBC.malloc_trim(0)


def nrt_stats():
    try:
        from numba.core.runtime import rtsys
        s = rtsys.get_allocation_stats()
        return {"alloc": s.alloc, "free": s.free, "mi_alloc": s.mi_alloc, "mi_free": s.mi_free}
    except Exception as e:  # noqa: BLE001  report-only
        return {"error": repr(e)}


def deep(obj, seen, depth=0):
    i = id(obj)
    if i in seen or depth > 12:
        return 0
    seen.add(i)
    if isinstance(obj, np.ndarray):
        if obj.base is not None:
            return sys.getsizeof(obj) + deep(obj.base, seen, depth + 1)
        return sys.getsizeof(obj) + obj.nbytes
    if isinstance(obj, (int, float, str, bytes, bool, type(None))):
        return sys.getsizeof(obj)
    n = sys.getsizeof(obj)
    if isinstance(obj, dict):
        for k, v in obj.items():
            n += deep(k, seen, depth + 1) + deep(v, seen, depth + 1)
    elif isinstance(obj, (list, tuple, set, frozenset)):
        for v in obj:
            n += deep(v, seen, depth + 1)
    elif hasattr(obj, "__dict__") and type(obj).__module__.split(".")[0] in ("a0", "cpm"):
        for v in vars(obj).values():
            n += deep(v, seen, depth + 1)
    return n


def top_attrs(r):
    seen, out = set(), {}
    for prefix, o in (("c.", r.c), ("r.", r)):
        for k, v in vars(o).items():
            if k == "c":
                continue
            n = deep(v, seen)
            if n >= 1024 * 1024:
                out[prefix + k] = round(n / MB, 1)
    return dict(sorted(out.items(), key=lambda kv: -kv[1])[:30])


def stat_rows(stats, n=15):
    rows = []
    for s in stats[:n]:
        fr = s.traceback[0]
        rows.append({"where": f"{Path(fr.filename).name}:{fr.lineno}", "mb": round(s.size / MB, 1), "count": s.count,
                     "diff_mb": round(getattr(s, "size_diff", 0) / MB, 1)})
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True, choices=("control", "trace", "trim", "env", "lean", "lean2", "lean3"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--scale", type=float, default=1.0)
    a = ap.parse_args(argv)
    out = Path(a.out) / a.arm
    out.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("NEURA_WORLD_DIR", str(ROOT / "results" / "worlds"))
    from a0 import d36 as D36, d47
    doc = {"arm": a.arm, "platform": sys.platform, "env": {k: v for k, v in os.environ.items() if k.startswith("MALLOC_")},
           "stages": {"imports": rss()}, "calls": [], "phases": {}, "days": []}
    state = {"day": 0, "hooked": False, "prev": None, "phase": "build"}
    if a.arm == "trace":
        tracemalloc.start(1)
        try:
            from numba.core.runtime import _nrt_python
            _nrt_python.memsys_enable_stats()
        except Exception as e:  # noqa: BLE001  report-only
            doc["nrt_enable_error"] = repr(e)

    def note(day, tag, ms, r0, r1, hwm):
        p = doc["phases"].setdefault(f"{day}|{tag}", {"n": 0, "ms": 0.0, "first_rss": r0, "last_rss": r1, "sum_up": 0.0, "sum_down": 0.0, "hwm": hwm})
        d = r1 - r0
        p["n"] += 1
        p["ms"] += ms
        p["last_rss"] = r1
        p["hwm"] = max(p["hwm"], hwm)
        p["sum_up" if d > 0 else "sum_down"] += d
        if abs(d) >= 5.0 or ms >= 500.0:
            doc["calls"].append([day, tag, round(ms), round(r0, 1), round(r1, 1), round(hwm, 1)])

    class Probe(D36.D36Runner):
        def _hook(self):
            if state["hooked"]:
                return
            state["hooked"] = True
            c = self.c
            run0 = c.run

            def run(ms, *x, **kw):
                plastic = kw.get("plastic", x[0] if x else True)
                noise = kw.get("noise_mv", 0.0) or 0.0
                tag = ("plastic" if plastic else "probe") + ("_bins" if kw.get("bins") else "") + ("_rec" if kw.get("record") else "") + ("_noise" if noise else "")
                tag = f"{state['phase']}:{tag}"
                r0 = rss()[0]
                res = run0(ms, *x, **kw)
                r1, hwm, _ = rss()
                note(state["day"], tag, ms, r0, r1, hwm)
                if a.arm == "trim" and plastic:
                    trim()
                return res
            c.run = run

        def _visit(self, m):
            res = super()._visit(m)
            if a.arm == "lean":
                self.masks.clear()
                self.c.last_rec = self.c.keep_rec = None
                self.c.last_window = None
                self._d36_rec = None
            return res

        def _guard_cues(self, day):
            state["phase"] = "guard"
            r0 = rss()[0]
            res = super()._guard_cues(day)
            r1, hwm, _ = rss()
            note(day, "guard_total", 0.0, r0, r1, hwm)
            state["phase"] = "live"
            return res

        def _live_day(self, day, by_day):
            self._hook()
            state["day"], state["phase"] = day, "live"
            start = rss()
            res = super()._live_day(day, by_day)
            end = rss()
            row = {"day": day, "rss_start": round(start[0], 1), "rss_end": round(end[0], 1), "hwm": round(end[1], 1), "anon_end": round(end[2], 1),
                   "mallinfo": mallinfo(), "nrt": nrt_stats()}
            if a.arm == "trace":
                snap = tracemalloc.take_snapshot().filter_traces([tracemalloc.Filter(False, tracemalloc.__file__)])
                row["traced_mb"] = round(tracemalloc.get_traced_memory()[0] / MB, 1)
                row["top"] = stat_rows(snap.statistics("lineno"))
                if state["prev"] is not None:
                    row["growth"] = stat_rows(snap.compare_to(state["prev"], "lineno"))
                state["prev"] = snap
                row["attrs"] = top_attrs(self)
                unreachable = gc.collect()
                row["gc_unreachable"] = unreachable
                row["rss_after_gc"] = round(rss()[0], 1)
                row["mallinfo_after_gc"] = mallinfo()
            elif a.arm == "trim":
                trim()
                row["rss_after_trim"] = round(rss()[0], 1)
            doc["days"].append(row)
            (out / "mem.json").write_text(json.dumps(doc), encoding="utf-8")
            return res
    D36.D36Runner = Probe
    t0 = time.perf_counter()
    d47.job("r6a", 115, a.scale, out, trigger="d36a", cf="g66", world=1001, days=5, pc1=True, rp=True, iltd=True, tc="s3", lean=a.arm in ("lean2", "lean3"))
    doc["stages"]["end"] = rss()
    doc["wall_s"] = round(time.perf_counter() - t0)
    doc["mallinfo_end"] = mallinfo()
    doc["nrt_end"] = nrt_stats()
    (out / "mem.json").write_text(json.dumps(doc), encoding="utf-8")
    print(json.dumps({"arm": a.arm, "stages": doc["stages"], "wall_s": doc["wall_s"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
