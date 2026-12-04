"""Saved trained state with exact resume (owner 2026-11-07, speed fix 3). Harness only, off unless an environment variable asks for it, no effect on results when off.
    NEURA_SAVE_STATE=<day>      save right after that lived day, before its guard probes, to <tag>_state_d<day>.pkl
    NEURA_LOAD_STATE=<file>     build and attach as usual, skip the saved days, load, and go on from that day's guard probes
Only for tests that do not change what happened before the saved point: the rule must not differ up to that day. A resumed job must give the same floats as the uninterrupted job (a0/ckpt_check.py).

The state is every piece of data reachable from the runner and from the wrapped Q6b update: attributes, dict items and closure cells, written as one pickle so that shared arrays stay shared.
Constant structure (network wiring, world, encoder) is rebuilt from the seed instead of saved.
"""
from __future__ import annotations

import os
import pickle
import types

import numpy as np

SKIP = {("r", "run_lived"), ("r", "w"), ("r", "R"), ("r", "enc"), ("c", "pre"), ("c", "post"), ("c", "ptr"), ("c", "pl_idx"), ("c", "pl_ptr"), ("c", "plastic"), ("c", "kind"), ("c", "p"), ("r", "cond")}
SCALAR = (bool, int, float, str, bytes, type(None), np.bool_, np.integer, np.floating)


def is_data(v, depth=0):
    if isinstance(v, (SCALAR, np.ndarray, np.random.Generator)) or type(v).__name__ == "SetConst":
        return True
    if depth > 12:
        return False
    if isinstance(v, (list, tuple, set)):
        return all(is_data(x, depth + 1) for x in v)
    if isinstance(v, dict):
        return all(is_data(k, depth + 1) and is_data(x, depth + 1) for k, x in v.items())
    return False


def owned(v):
    m = getattr(type(v), "__module__", "")
    return m.startswith(("cpm", "a0"))


def walk(obj, path, out, seen, tag=None):
    """Record data slots under obj. Non-data containers and owned objects are entered; everything else (numba functions, modules, classes) is left."""
    if id(obj) in seen:
        return
    seen.add(id(obj))
    if isinstance(obj, types.MethodType):
        return
    if isinstance(obj, types.FunctionType):
        for i, cell in enumerate(obj.__closure__ or ()):
            try:
                v = cell.cell_contents
            except ValueError:
                continue
            step(v, path + (("cell", i),), out, seen)
        return
    if isinstance(obj, dict):
        out[path + (("keys",),)] = list(obj.keys()) if all(is_data(k) for k in obj) else None
        for k, v in obj.items():
            if is_data(k):
                step(v, path + (("key", k),), out, seen)
        return
    if isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            step(v, path + (("item", i),), out, seen)
        return
    for k, v in vars(obj).items():
        if (tag, k) in SKIP:
            continue
        step(v, path + (("attr", k),), out, seen)


def step(v, path, out, seen):
    if is_data(v):
        out[path] = v
    elif isinstance(v, (dict, list, tuple, types.FunctionType)) or owned(v):
        walk(v, path, out, seen, "c" if type(v).__name__.startswith("Circuit") or type(v).__name__ == "D36Circuit" else None)


def roots(r):
    from a0 import q6b as QB
    return {"r": r, "qb_update": QB._update}


def gather(r):
    out, seen = {}, set()
    seen.add(id(r))
    for k, v in vars(r).items():
        if ("r", k) not in SKIP:
            step(v, (("root", "r"), ("attr", k)), out, seen)
    walk(roots(r)["qb_update"], (("root", "qb_update"),), out, seen)
    return out


def setv(r, path, val):
    obj = roots(r)[path[0][1]]
    for t in path[1:-1]:
        obj = getattr(obj, t[1]) if t[0] == "attr" else obj[t[1]] if t[0] in ("key", "item") else obj.__closure__[t[1]].cell_contents
    t = path[-1]
    try:
        now = getattr(obj, t[1]) if t[0] == "attr" else obj[t[1]] if t[0] in ("key", "item") else obj.__closure__[t[1]].cell_contents
    except (AttributeError, KeyError, IndexError, ValueError):
        now = None
    if isinstance(now, dict) and isinstance(val, dict):    # in place: the job holds other references to its record dicts and lists
        now.clear()
        now.update(val)
    elif isinstance(now, list) and isinstance(val, list):
        now[:] = val
    elif t[0] == "attr":
        setattr(obj, t[1], val)
    elif t[0] in ("key", "item"):
        obj[t[1]] = val
    elif t[0] == "cell":
        obj.__closure__[t[1]].cell_contents = val


def save(r, day, result, path):
    with open(path, "wb") as f:
        pickle.dump({"day": day, "result": result, "slots": gather(r)}, f, protocol=5)


def load(r, path):
    """Own files only: the state written by save() in this project's results folder."""
    with open(path, "rb") as f:
        st = pickle.load(f)  # noqa: S301
    miss, stale = [], []
    for p, v in st["slots"].items():                  # attributes made lazily during the run do not exist yet in the rebuilt run, and are simply set
        if p[-1][0] == "keys":
            continue
        try:
            setv(r, p, v)
        except (AttributeError, KeyError, IndexError, TypeError):
            # Item 13 line 8: the memory-level gate's per-window closure (q6b "gate_fn", a0/mg.py) is remade at every plateau window and is
            # not used outside one; a rebuilt run has none yet. Skipped here; run_lived refuses unless the resume is at the last lived day.
            (stale if ("key", "gate_fn") in p else miss).append(p)
    if miss:
        raise SystemExit(f"state has {len(miss)} slots with no place in the rebuilt run, e.g. {miss[:3]}")
    r._ckpt_stale_gate = len(stale)
    return st["day"], st["result"]


def arm(r, stem):
    day = os.environ.get("NEURA_SAVE_STATE")
    path = os.environ.get("NEURA_LOAD_STATE")
    if not (day or path):
        return
    save_day = int(day) if day else None

    def run_lived(out_path, days):
        """a0/d13.py run_lived with the two state steps added; d13.py is under a frozen version, so it stays untouched and this copy runs only when a state variable is set."""
        import json
        import time
        from a0 import d13 as D13
        by_day = {}
        for m in r.w["moments"]:
            by_day.setdefault(m.day, []).append(m)
        t0 = time.perf_counter()
        resume = load(r, path) if path else None
        if resume and getattr(r, "_ckpt_stale_gate", 0) and resume[0] != days:
            raise SystemExit("state holds a memory-gate window closure: resume only at the last lived day")
        for hook in getattr(r, "_post_load", ()):     # RCU (Item 13 line 8): harness wrappers installed only after the state is loaded; none in every other run
            hook()
        for d in range(1, days + 1):
            if resume and d < resume[0]:
                continue
            res = resume[1] if resume and d == resume[0] else r._live_day(d, by_day)
            if save_day == d:
                save(r, d, res, f"{stem}_state_d{d}.pkl")
            gp, gn = r._guard_cues(d)
            g1 = D13.G.g1_day(res, gp, gn, r.c)
            g1["day"] = d
            r.out["a0"]["g1"].append(g1)
            r._day_probes(d)
            dr = r.out["d13"]["daily"][-1]
            print(json.dumps({"day": d, "sim_s": round(r.sim_s, 1), "wall_s": round(time.perf_counter() - t0, 1), "ca3": round(res["ca3"], 4), "ca3i": round(res["ca3i"], 3), "cue_min": g1["ca3_cue_min"],
                              "cue_mean": round(g1["ca3_cue_mean"], 4), "ens_other": dr["ensemble_other_ratio"], "set4": dr.get("set4")}), flush=True)
        r.out["sim_s"], r.out["wall_s"] = r.sim_s, time.perf_counter() - t0
        r.out["peak_rss_mb"] = D13.R.peak_rss_mb()
        r.out["ev_ensembles"] = [(cells - r.c.sl["ca3"][0]).tolist() for cells in r.c.ev_ca3]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        tmp = out_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(r.out), encoding="utf-8")
        tmp.replace(out_path)
        return r.out
    r.run_lived = run_lived
