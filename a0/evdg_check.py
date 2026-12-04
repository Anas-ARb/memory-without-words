"""EVDG build checks (owner queue 2026-11-08 Item 7, brake 3; audits/2026-11-08_item7_event_dg_declared.md). Build check, not a result.

DG probes on the untrained circuit (DG paths are fixed), plasticity off, weight-restored (cpm.run _probe):
for event places of world 1001, place with event g (twice) and with each other event h. Reports DG rate in the read,
active fraction per probe, Jaccard same place same event (repeat) vs same place different event, and the flag-off
baseline on the same probes. Also counts the new synapses and checks the by-pre order.
    python -m a0.evdg_check s10c [seed]     # full scale, the job's own parameters (patched _run_job)
    python -m a0.evdg_check 800 [seed]      # 800-cell base (a0.d36.d36_params("800"))
Extra key=value args override parameters (one calibration round: w_ev_dgi=5.0 or p_ev_dg=0.10).
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import d36 as D36, d45 as D45, d47 as D47  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402

OUT = ROOT / "results" / "evdg"


def jac(a, b):
    u = np.sum(a | b)
    return float(np.sum(a & b) / u) if u else float("nan")


def probes(r, n_places=6):
    pids = list(range(min(n_places, len(r.R))))
    G = len(W.GROUPS)
    res = []
    for pl in pids:
        base = r._probe(place=pl, groups=(), tag="evdg_none")
        a0 = np.asarray(base["dg"]) > 0
        row = {"place": pl, "none_frac": float(a0.mean()), "same": [], "diff": [], "frac_ev": [], "rate_ev": []}
        sets = {}
        for g in range(G):
            x1 = np.asarray(r._probe(place=pl, groups=(g,), tag="evdg_g")["dg"])
            x2 = np.asarray(r._probe(place=pl, groups=(g,), tag="evdg_g2")["dg"])
            sets[g] = (x1 > 0, x2 > 0)
            row["same"].append(jac(x1 > 0, x2 > 0))
            row["frac_ev"].append(float((x1 > 0).mean()))
            row["rate_ev"].append(float(x1.mean() / (__import__("cpm.run", fromlist=["READ_MS"]).READ_MS / 1000.0)))
        for g in range(G):
            for h in range(g + 1, G):
                row["diff"].append(jac(sets[g][0], sets[h][0]))
        res.append(row)
    r.out["probes"] = [p for p in r.out["probes"] if not str(p.get("tag", "")).startswith("evdg")]
    return res


def summarise(res):
    same = np.nanmean([np.nanmean(x["same"]) for x in res])
    diff = np.nanmean([np.nanmean(x["diff"]) for x in res])
    return {"jac_same_event": round(float(same), 3), "jac_diff_event": round(float(diff), 3), "separation": round(float(same - diff), 3),
            "active_frac_none": round(float(np.mean([x["none_frac"] for x in res])), 4),
            "active_frac_event": round(float(np.mean([np.mean(x["frac_ev"]) for x in res])), 4),
            "dg_rate_read_event_hz": round(float(np.mean([np.mean(x["rate_ev"]) for x in res])), 3)}


def build_runner(mode, seed, over):
    if mode == "800":
        D36.RT.RouteCircuit = D36Circuit
        p = D36.d36_params("800", **over)
        return D36.D36Runner(W.build(1001), p, seed)
    got = {}

    def grab(seed_, scale, extra, tag_prefix, *a, **k):
        D36.RT.RouteCircuit = D36Circuit
        p, _ = D36.R.load_cand()
        p = dict(p, d37_set1_pstdp_off=True, q10_set4_static=True, **extra)
        if p.get("cf"):
            from a0 import cf as CF
            p = CF.params(p, p["cf"])
            CF.install(p["cf"])
        p.update(over)
        got["r"] = D36.D36Runner(W.build(int(p.get("world_id", 1))), p, seed_)
        raise StopIteration

    orig = D45._run_job
    D45._run_job = grab
    try:
        D47.job("r6a", seed, trigger="d36a", cf="g66", cap=12, world=1001, days=5, rp=True, iltd=True, tc="s3", pc1=True, cue30=True, noise="zig",
                ev_dg=bool(over.pop("_ev", True)), out=str(OUT / "tmp"))
    except StopIteration:
        pass
    finally:
        D45._run_job = orig
    return got["r"]


def one(mode, seed, over, ev):
    t0 = time.perf_counter()
    o = dict(over)
    read_ms = o.pop("read_ms", None)                 # Item 17a: probe read length (visit window); restored after the probes
    if mode == "800":
        if ev:
            o = dict(D47.EVDG, **o)
    else:
        o["_ev"] = ev
    r = build_runner(mode, seed, o)
    c = r.c
    pre_sorted = bool(np.all(np.diff(c.pre) >= 0))
    out = {"mode": mode, "seed": seed, "ev_dg": ev, "over": {k: v for k, v in over.items()}, "n_syn": int(len(c.w)),
           "n_ev_dg": int(getattr(c, "ev_dg_n", 0)), "n_set2": int(len(c.eli_set2)), "pre_sorted": pre_sorted,
           "set2_all_plastic2": bool(np.all(c.plastic[c.eli_set2] == 2))}
    from cpm import run as Rn
    old = (Rn.CUE_MS, Rn.READ_MS)
    if read_ms:
        Rn.CUE_MS, Rn.READ_MS = float(read_ms) + 200.0, float(read_ms)
    try:
        res = probes(r)
    finally:
        Rn.CUE_MS, Rn.READ_MS = old
    out["read_ms"] = float(read_ms) if read_ms else 300.0
    out.update(summarise(res))
    out["per_place"] = res
    out["wall_s"] = round(time.perf_counter() - t0, 1)
    return out


def main(argv):
    mode = argv[0]
    seed = int(argv[1]) if len(argv) > 1 and "=" not in argv[1] else 115
    over = {a.split("=")[0]: float(a.split("=")[1]) for a in argv[1:] if "=" in a}
    OUT.mkdir(parents=True, exist_ok=True)
    only_ev = bool(over.pop("only_ev", 0))
    res = ([] if only_ev else [one(mode, seed, over, False)]) + [one(mode, seed, over, True)]
    sfx = "".join(f"_{k}{v:g}" for k, v in over.items())
    (OUT / f"check_{mode}_s{seed}{sfx}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for x in res:
        print({k: v for k, v in x.items() if k != "per_place"})


if __name__ == "__main__":
    main(sys.argv[1:])
