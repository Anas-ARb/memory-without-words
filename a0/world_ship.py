"""D38 (DEVIATIONS.md D38): worlds built once on the PC and shipped to neura-1 (a runner change; cpm/world.py unedited).

    python -m a0.world_ship build --seeds 1 9003       # PC: results/worlds/w<seed>.pkl and manifest.json
    python -m a0.world_ship guard --out <file>         # cloud: loaded choices == PC manifest (gated); own rebuild reported
    python -m a0.world_ship check-pc                   # PC build check: one 800-cell lived day equal with and without

With NEURA_WORLD_DIR set, install() replaces cpm.world.build in this process by a loader with a sha256 check.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import pickle
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import world as W  # noqa: E402

DIR = ROOT / "results" / "worlds"
_BUILD = W.build


def fingerprint(w):
    """sha256 of home, pairs, items, every moment (t, day, place, dwell, events) and the overlap matrix (float64)."""
    mom = [[m.t, m.day, m.place, m.dwell_min, list(m.events)] for m in w["moments"]]
    doc = {"home": w["home"], "pairs": w.get("pairs"), "items": w.get("items"), "moments": mom}
    h = hashlib.sha256(json.dumps(doc, sort_keys=True, default=str).encode("utf-8"))
    h.update(np.ascontiguousarray(np.asarray(w["overlap"], np.float64)).tobytes())
    return h.hexdigest()


def fsha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def build_files(seeds):
    DIR.mkdir(parents=True, exist_ok=True)
    mf = DIR / "manifest.json"
    man = json.loads(mf.read_text(encoding="utf-8")) if mf.exists() else {}
    for s in seeds:
        w = _BUILD(s)
        f = DIR / f"w{s}.pkl"
        f.write_bytes(pickle.dumps(w, protocol=4))
        man[str(s)] = {"sha256": fsha(f), "choices": fingerprint(w)}
    mf.write_text(json.dumps(man, indent=1, sort_keys=True), encoding="utf-8", newline="\n")
    print(json.dumps(man, indent=1))


def _loader(seed, *a, **k):
    d = Path(os.environ["NEURA_WORLD_DIR"])
    f = d / f"w{seed}.pkl"
    if not f.exists():
        return _BUILD(seed, *a, **k)
    man = json.loads((d / "manifest.json").read_text(encoding="utf-8"))
    if fsha(f) != man[str(seed)]["sha256"]:
        raise RuntimeError(f"D38: shipped world {seed} fails its sha256 check")
    # pickle is safe here: the file is one this project wrote on the PC (build_files) and its sha256 has just been
    # checked against the PC manifest; nothing from an outside source is ever loaded this way
    return pickle.loads(f.read_bytes())


def install():
    """Replace cpm.world.build in this process when NEURA_WORLD_DIR is set; otherwise do nothing."""
    if os.environ.get("NEURA_WORLD_DIR"):
        W.build = _loader
        return True
    return False


def guard(out_path):
    d = Path(os.environ["NEURA_WORLD_DIR"])
    man = json.loads((d / "manifest.json").read_text(encoding="utf-8"))
    rows, ok = {}, True
    for s in man:
        loaded = _loader(int(s))
        base = man[s].get("variant_of")                  # a PC-built variant (e.g. CP world 1001): no seed of its own;
        own = _BUILD(int(base) if base is not None else int(s))   # the own-rebuild report uses the base world
        if base is not None:
            rows[s] = {"loaded_equals_pc": fingerprint(loaded) == man[s]["choices"], "variant_of": base,
                       "own_rebuild": "not applicable (variant); base world rebuilt for the report",
                       "base_rebuild_equals_pc_fingerprint": fingerprint(own) == man[str(base)]["choices"] if str(base) in man else None}
            ok &= rows[s]["loaded_equals_pc"]
            continue
        o1, o2 = np.asarray(loaded["overlap"], float), np.asarray(own["overlap"], float)
        same = (loaded.get("pairs") == own.get("pairs") and loaded.get("items") == own.get("items")
                and [[m.t, m.place, list(m.events)] for m in loaded["moments"]]
                == [[m.t, m.place, list(m.events)] for m in own["moments"]])
        rows[s] = {"loaded_equals_pc": fingerprint(loaded) == man[s]["choices"],
                   "own_rebuild_equals_pc_fingerprint": fingerprint(own) == man[s]["choices"],
                   "own_rebuild_pairs_items_moments_equal": bool(same),
                   "own_rebuild_overlap_max_abs_diff": float(np.max(np.abs(o1 - o2)))}
        ok &= rows[s]["loaded_equals_pc"]
    res = {"label": "D38 guard", "rows": rows, "pass": bool(ok)}
    Path(out_path).write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps(res, default=str))
    return ok


def check_pc():
    """D38 item 5: one 800-cell lived day (D36a base, seed 101) is equal with and without the shipped world."""
    from a0 import d36 as D36
    from cpm.circuit_d36 import D36Circuit

    def day(use):
        if use:
            os.environ["NEURA_WORLD_DIR"] = str(DIR)
            install()
        else:
            os.environ.pop("NEURA_WORLD_DIR", None)
            W.build = _BUILD
        D36.RT.RouteCircuit = D36Circuit
        w = W.build(1)
        r = D36.D36Runner(w, D36.d36_params(), 101)
        r._live_day(1, D36.by_day_of(w))
        c = r.c
        return [r.state_hash(), hashlib.sha256(np.ascontiguousarray(c.V).tobytes()).hexdigest(), int(c.counts.sum())]
    a, b = day(False), day(True)
    W.build = _BUILD
    os.environ.pop("NEURA_WORLD_DIR", None)
    return D36.write_check("d38_pc", {"without": a, "with_shipped": b, "pass": a == b})


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--seeds", type=int, nargs="+", required=True)
    g = sub.add_parser("guard")
    g.add_argument("--out", required=True)
    sub.add_parser("check-pc")
    a = ap.parse_args(argv)
    if a.cmd == "build":
        build_files(a.seeds)
        return 0
    if a.cmd == "guard":
        return 0 if guard(a.out) else 1
    return 0 if check_pc()["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
