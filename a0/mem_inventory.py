"""RAM per brain, measurement only (owner 2026-11-05). PC, no server, no model change.

Builds seed 115's S10c circuit in the TC base-i job form (CF g66 + Q6c, RP, Q6b binary, IL, TC s3, HN1 and the PC1 probe
attachments), then:
1. inventories every numpy array reachable from the runner and circuit (by attribute path, de-duplicated by memory
   address), grouped into categories, with per-synapse bytes per set and the arithmetic estimate (count x itemsize);
2. measures process RSS (Windows working set) at each stage: imports, numba compile, build, attachments, after one
   plastic window with bins and record on (the per-window transient), and the peak;
3. tracemalloc peak during that window (numpy allocations are traced).
    python -m a0.mem_inventory
"""
from __future__ import annotations

import ctypes
import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
MB = 1024 * 1024


class _PMC(ctypes.Structure):
    _fields_ = [("cb", ctypes.c_ulong), ("PageFaultCount", ctypes.c_ulong), ("PeakWorkingSetSize", ctypes.c_size_t),
                ("WorkingSetSize", ctypes.c_size_t), ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPagedPoolUsage", ctypes.c_size_t), ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                ("QuotaNonPagedPoolUsage", ctypes.c_size_t), ("PagefileUsage", ctypes.c_size_t),
                ("PeakPagefileUsage", ctypes.c_size_t)]


if sys.platform == "win32":
    _k32, _psapi = ctypes.WinDLL("kernel32"), ctypes.WinDLL("psapi")
    _k32.GetCurrentProcess.restype = ctypes.c_void_p
    _psapi.GetProcessMemoryInfo.argtypes = [ctypes.c_void_p, ctypes.POINTER(_PMC), ctypes.c_ulong]
    _psapi.GetProcessMemoryInfo.restype = ctypes.c_int


def rss():
    c = _PMC()
    c.cb = ctypes.sizeof(c)
    ok = _psapi.GetProcessMemoryInfo(_k32.GetCurrentProcess(), ctypes.byref(c), c.cb)
    if not ok:
        raise OSError("GetProcessMemoryInfo failed")
    return {"ws_mb": c.WorkingSetSize / MB, "peak_ws_mb": c.PeakWorkingSetSize / MB, "private_mb": c.PagefileUsage / MB,
            "peak_private_mb": c.PeakPagefileUsage / MB}


def walk(obj, path, seen, out, depth=0):
    if depth > 4:
        return
    if isinstance(obj, np.ndarray):
        base = obj if obj.base is None else obj.base
        key = (id(base), obj.__array_interface__["data"][0], obj.nbytes)
        if obj.nbytes and key not in seen:
            seen.add(key)
            out.append((path, obj.nbytes, obj.dtype.str, obj.shape))
        return
    if isinstance(obj, dict):
        for k, v in list(obj.items())[:5000]:
            walk(v, f"{path}[{k!r}]", seen, out, depth + 1)
    elif isinstance(obj, (list, tuple)):
        if len(obj) and isinstance(obj[0], (np.ndarray, dict, list, tuple)):
            for i, v in enumerate(obj[:5000]):
                walk(v, f"{path}[{i}]", seen, out, depth + 1)
    elif hasattr(obj, "__dict__") and depth < 3 and type(obj).__module__.split(".")[0] in ("a0", "cpm"):
        for k, v in vars(obj).items():
            walk(v, f"{path}.{k}", seen, out, depth + 1)


def category(path, n_syn, shape, n_cells):
    if shape and shape[0] == n_syn:
        return "synapse arrays"
    if "rec" in path or "keep_rec" in path or "last_rec" in path or "last_window" in path:
        return "recordings (per-window copies)"
    if "hn1" in path or "percell" in path or "_wake" in path or "days" in path:
        return "per-cell counts (research)"
    if "q6b" in path or "iltd" in path or "tc" in path or "cx" in path or "rp" in path:
        return "rule bookkeeping (q6b/iltd/tc)"
    if "world" in path or ".w[" in path or "R[" in path or "templates" in path or ".R" in path:
        return "world / place inputs"
    if shape and shape[0] in n_cells:
        return "neuron state"
    return "other"


def main():
    stages = {"start": rss()}
    from a0.cx_pair_timing import build
    stages["imports"] = rss()
    t0 = time.perf_counter()
    r = build(115)
    stages["build"] = rss()
    from a0 import rp as RPM, iltd as IL, tc as TCM, pc1 as PC, q6b as QB
    from a0.d45 import hn1_attach
    RPM.install(r)
    QB.attach(r)
    r.q6b["binary"] = True
    IL.attach(r)
    TCM.attach(r, "s3")
    hn1 = hn1_attach(r)
    PC.attach(r, hn1, r.w, day=5)
    stages["attached"] = rss()
    c = r.c
    n_syn = len(c.w)
    n_cells = {c.N} | {b - a for a, b in c.sl.values()}
    arrs = []
    walk(r, "r", set(), arrs)
    by_cat, rows = {}, []
    for path, nb, dt, shape in arrs:
        cat = category(path, n_syn, shape, n_cells)
        by_cat[cat] = by_cat.get(cat, 0) + nb
        rows.append({"path": path, "mb": round(nb / MB, 2), "dtype": dt, "shape": list(shape), "cat": cat})
    rows.sort(key=lambda x: -x["mb"])
    syn = [x for x in rows if x["cat"] == "synapse arrays"]
    per_syn_bytes = sum(np.dtype(x["dtype"]).itemsize for x in syn)
    sets = {}
    for code in np.unique(c.plastic):
        n = int(np.sum(c.plastic == code))
        sets[f"plastic code {int(code)}"] = {"n_syn": n, "mb_at_per_syn_bytes": round(n * per_syn_bytes / MB, 1)}
    # set membership by population pair for the arithmetic table
    def pair_count(a, b):
        (a0, a1), (b0, b1) = c.sl[a], c.sl[b]
        return int(np.sum((c.pre >= a0) & (c.pre < a1) & (c.post >= b0) & (c.post < b1)))
    pairs = {f"{a}->{b}": pair_count(a, b) for a, b in (("ca3", "ca3"), ("ec", "ca3"), ("dg", "ca3"), ("ca3", "ca3i"),
                                                        ("ca3i", "ca3"), ("ec", "dg"), ("ca3", "ca1"), ("eli", "ca3"))}
    # one plastic window with bins and record on: the per-window transient
    w_ms = 8600.0
    tracemalloc.start()
    before = rss()
    try:
        r._advance(1.0) if hasattr(r, "_advance") else None
        c.plat_step[:] = -1
        res = c.run(w_ms, plastic=True, record=True, bins=True)
        tm_cur, tm_peak = tracemalloc.get_traced_memory()
        after = rss()
        rec = res[-1] if isinstance(res, tuple) else None
        win = {"window_ms": w_ms, "tracemalloc_peak_mb": round(tm_peak / MB, 1), "tracemalloc_kept_mb": round(tm_cur / MB, 1),
               "ws_before_mb": round(before["ws_mb"]), "ws_after_mb": round(after["ws_mb"]), "peak_ws_mb": round(after["peak_ws_mb"]),
               "raster_mb": round(rec.nbytes / MB, 1) if rec is not None else None,
               "keep_rec_mb": round(sum(v.nbytes for v in (getattr(c, "keep_rec", None) or {}).values() if isinstance(v, np.ndarray)) / MB, 1)}
    except Exception as e:  # noqa: BLE001  report-only
        win = {"error": repr(e)}
    tracemalloc.stop()
    stages["after_window"] = rss()
    # one PC1-type probe (it copies every circuit array, runs, restores): the probe-time transient
    try:
        p0 = rss()
        PC.probe(r, np.asarray(r.R[4], float), hn1=hn1)
        p1 = rss()
        win["pc1_probe"] = {"ws_before_mb": round(p0["ws_mb"]), "ws_after_mb": round(p1["ws_mb"]), "peak_ws_mb": round(p1["peak_ws_mb"])}
    except Exception as e:  # noqa: BLE001
        win["pc1_probe"] = {"error": repr(e)}
    stages["after_probe"] = rss()
    import gc
    del res
    gc.collect()
    stages["after_gc"] = rss()
    out = {"n_syn_total": n_syn, "per_synapse_bytes_all_synapse_arrays": per_syn_bytes,
           "synapse_arrays": [{k: x[k] for k in ("path", "mb", "dtype")} for x in syn],
           "by_category_mb": {k: round(v / MB, 1) for k, v in sorted(by_cat.items(), key=lambda kv: -kv[1])},
           "total_arrays_mb": round(sum(by_cat.values()) / MB, 1), "sets_by_plastic_code": sets, "pairs": pairs,
           "top_arrays": rows[:40], "stages_mb": {k: {kk: round(vv) for kk, vv in v.items()} for k, v in stages.items()},
           "plastic_window": win, "wall_s": round(time.perf_counter() - t0)}
    (ROOT / "results" / "mem_inventory.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("n_syn_total", "per_synapse_bytes_all_synapse_arrays", "by_category_mb", "total_arrays_mb",
                                          "sets_by_plastic_code", "pairs", "stages_mb", "plastic_window")}, indent=1))
    print("TOP", json.dumps(rows[:25], indent=0))
    return 0


if __name__ == "__main__":
    sys.exit(main())
