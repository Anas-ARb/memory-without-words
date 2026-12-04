"""S10c re-tune (DEVIATIONS.md D23, D24, D24a): build check, grid files, two-day grid runs, hard filters and scores,
mechanical selection, four-day confirmation. Tuning, world 1, days 1 to 4 only: no recall probe is read and no truth
label is joined; A1, hits and D10/D15/D21 numbers are never used. Outputs are marked "tuning, world 1, not a result".

    python -m a0.s10c check-build                    # D24 item 7: S10cCircuit at D16 sizes == D21Circuit (seed 101, day 1)
    python -m a0.s10c make-grid --stage A            # write a0/s10c_grid/<id>.json and log their sha256
    python -m a0.s10c run --cand A01 --seed 101 --days 2
    python -m a0.s10c select --stage A
    python -m a0.s10c run --cand <winner> --seed 101 --days 4 --confirm
    python -m a0.s10c confirm --cand <winner>
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d18 as D18, d21 as D21  # noqa: E402  (applies the D16 substitution)
from a0 import d13 as D13, guards as G, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit_d21 import D21Circuit  # noqa: E402
from cpm.circuit_s10c import S10cCircuit, SIZE_KEYS  # noqa: E402

RT = D18.RT
GRID = ROOT / "a0" / "s10c_grid"
BASE = ROOT / "a0" / "params_s10c_base.json"
OUT = ROOT / "results" / "s10c_retune"
LABEL = "S10c re-tune: tuning, world 1, not a result"
D16_SIZES = {"n_ca3": 800, "n_ca3i": 100, "ev_ens": 12, "reg": 12, "n_eci": 36}
STAGE_A = [(pi, wi, pr) for (pi, wi) in ((0.08, 4.0), (0.12, 4.0), (0.04, 8.0), (0.06, 8.0)) for pr in (0.060, 0.120, 0.240)]  # D24a-rev item 5
STAGE_B = [(w31, wii) for w31 in (0.9, 2.85, 9.0) for wii in (1.2, 3.6)]


def sha(p: dict) -> str:
    return hashlib.sha256(A.canonical(p)).hexdigest()


class S10cRunner(D18.D18Runner):
    """D18's runner on the S10c circuit. The base circuits the parent constructors build first are at the frozen
    module sizes; every slice the A0 runner caches from them is re-derived from the S10c circuit here."""

    def __init__(self, world, params, seed, cond="main"):
        if cond == "main":
            super().__init__(world, params, seed)
        else:
            RT.RouteRunner.__init__(self, world, params, seed, cond, lesion_states=())
            self.dry_ignore_g1 = True
            self.windows = []
            self.ens = [np.asarray(e) for e in self.c.ev_ca3]
            self.e0 = self.c.sl["ec"][0]
        c0, c1 = self.c.sl["ca3"]
        self._ca3 = slice(c0, c1)
        self._pm = self.c.plastic > 0
        self.early_stop = True

    def _run(self, ms, **kw):
        res = super()._run(ms, **kw)
        if self.early_stop and int(round(ms / 0.25)) >= 4000:     # D24b: a whole 1 s window was recorded
            for li, k in enumerate(("dg", "ca3", "ca1", "ev", "ca1r", "ec5")):
                if li < len(self.c.max1s) and self.c.max1s[li] > G.MAX_1S_HZ:
                    raise RunawayStop({"layer": k, "max1s_hz": float(self.c.max1s[li]), "day": self.cur_day,
                                       "sim_s": self.sim_s})
        return res


class RunawayStop(RuntimeError):
    pass


def check_build():
    """D24 item 7.2: S10cCircuit with the size fields at D16 sizes and p_ca1r_ca1i = p_ca1_ca1i equals D21Circuit."""
    p21, _, _, _ = D21.load_params()
    world = W.build(1)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    hs = {}
    for name, cls, params in (("D21Circuit", D21Circuit, dict(p21)),
                              ("S10cCircuit_at_D16_sizes", S10cCircuit,
                               dict(p21, **D16_SIZES, p_ca1r_ca1i=p21["p_ca1_ca1i"]))):
        RT.RouteCircuit = cls
        r = S10cRunner(world, params, 101)
        r._live_day(1, by_day)
        r._guard_cues(1)
        hs[name] = [r.state_hash(), hashlib.sha256(np.ascontiguousarray(r.c.V).tobytes()).hexdigest(),
                    int(r.c.counts.sum()), int(len(r.c.w))]
    ok = hs["D21Circuit"] == hs["S10cCircuit_at_D16_sizes"]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "check_build.json").write_text(json.dumps({"hashes": hs, "pass": ok}, indent=1), encoding="utf-8")
    print(json.dumps({"hashes": hs, "pass": ok}))
    return ok


def make_grid(stage, winner_a=None):
    base = json.loads(BASE.read_text(encoding="utf-8"))
    GRID.mkdir(parents=True, exist_ok=True)
    rows = []
    if stage == "A":
        for k, (pi, wi, pr) in enumerate(STAGE_A, 1):
            p = dict(base, p_ca3_ca3i=pi, w_ca3_ca3i=wi, p_ca3i_ca3=pr)
            rows.append((f"A{k:02d}", p))
    else:
        wa = json.loads((GRID / f"{winner_a}.json").read_text(encoding="utf-8"))
        for k, (w31, wii) in enumerate(STAGE_B, 1):
            rows.append((f"B{k:02d}", dict(wa, w_ca3_ca1=w31, w_ca1i_ca1=wii)))
    log = {}
    for cid, p in rows:
        f = GRID / f"{cid}.json"
        f.write_text(json.dumps(p, indent=1, sort_keys=True), encoding="utf-8", newline="\n")
        log[cid] = sha(p)
    (GRID / f"sha256_stage_{stage}.json").write_text(json.dumps(log, indent=1), encoding="utf-8")
    print(json.dumps(log, indent=1))


# ---------------------------------------------------------------- one run and its filters (D24 items 4 and 5)
EXC6 = ("dg", "ca3", "ca1", "ev", "ca1r", "ec5")


def filters(res, c, n_ca3):
    out = {}
    h1, h2, h3, h4 = [], [], [], []
    g1 = {x["day"]: x for x in res["a0"]["g1"]}
    for r in res["rates"]:
        d = r["day"]
        for k in ("ca3", "ca1", "ca1r", "ec5", "ev"):
            if not 0.05 <= r[k] <= 20:
                h1.append([d, k, r[k]])
        if not 0.02 <= r["dg"] <= 2:
            h1.append([d, "dg", r["dg"]])
        for k in ("ca3i", "ca1i", "dgi", "eci"):
            if not 1 <= r[k] <= 60:
                h1.append([d, k, r[k]])
        for k in EXC6:
            if r.get(f"max1s_{k}", 0.0) > G.MAX_1S_HZ:
                h2.append([d, "max1s", k, r[f"max1s_{k}"]])
            if r.get(f"silent_win_{k}", 0) > 0:
                h2.append([d, "silent", k, r[f"silent_win_{k}"]])
        fr = g1[d]["ca3_cue"]
        vals = list(fr.values())
        if max(vals) > 0.30:
            h3.append([d, "cue_above_30pct", max(vals)])
        if float(np.mean(vals)) < 0.05:
            h3.append([d, "cue_mean_below_5pct", float(np.mean(vals))])
        n_low = sum(1 for v in vals if v < 0.05)
        if n_low > 5:
            h3.append([d, "cues_below_5pct", n_low])
        if any(v[0] == "background" for v in g1[d]["other_violations"]):
            h3.append([d, "background"])
    for p in res["probes"]:
        if p.get("tag") == "guard_place":
            n100 = p["lay"]["ca3_gt100"] * n_ca3
            if n100 > 80 + 1e-9:
                h4.append([p.get("day"), p.get("place"), "ca3_gt100_cells", n100])
            if p["lay"]["ca3i"] > 60.0:
                h4.append([p.get("day"), p.get("place"), "ca3i", p["lay"]["ca3i"]])
    h5 = []
    for s in (1, 2, 3):
        m = c.plastic == s
        if np.any(c.w[m] < 0) or np.any(c.w[m] > c.wcap[m] + 1e-9):
            h5.append([s, "outside [0, cap]"])
        fc = float(np.mean(c.w[m] >= c.wcap[m] - 1e-9))
        if fc > 0.20:
            h5.append([s, "frac_at_cap", fc])
    out = {"H1": h1, "H2": h2, "H3": h3, "H4": h4, "H5": h5}
    out["pass"] = all(not v for v in out.values())
    return out


def run_cand(cid, seed, days, confirm=False, scale=1.0):
    p = json.loads((GRID / f"{cid}.json").read_text(encoding="utf-8"))
    psha = sha(p)
    p = A.apply_time_scale(scale, p)
    if any(k not in p for k in SIZE_KEYS):
        raise SystemExit("S10c candidate lacks the size fields: refusing")
    RT.RouteCircuit = S10cCircuit
    world = W.build(1)
    sub = ("confirm" if confirm else "grid") + ("_dry" if scale != 1.0 else "")
    out_path = OUT / sub / f"{cid}_s{seed}_d{days}.json"
    if out_path.exists():
        raise SystemExit(f"{out_path} exists: refusing to overwrite")
    t0 = time.perf_counter()
    r = S10cRunner(world, p, seed)
    r.out["a0"].update({"label": LABEL + (" DRY RUN: NOT A RESULT" if scale != 1.0 else ""), "time_scale": scale, "cand": cid, "params_sha256": psha, "sizes": r.c.sizes, "n_cells": r.c.n_cells,
                        "eci_to_event": p.get("eci_to_event"), "n_dropped_eci_to_event": getattr(r.c, "n_dropped", None)})
    status, fault = "complete", None
    stop = None
    try:
        res = r.run_lived(out_path, days)
    except RunawayStop as e:                                 # D24b: the first certain H2 failure ends the run
        status, stop = "stopped_H2", e.args[0]
        res = r.out
    except Exception as e:                                   # H6: any fault or traceback fails the run
        status, fault = "fault", repr(e)
        res = r.out
    n_ca3 = r.c.sl["ca3"][1] - r.c.sl["ca3"][0]
    summ = {"cand": cid, "seed": seed, "days": days, "params_sha256": psha, "status": status, "fault": fault,
            "wall_s": time.perf_counter() - t0, "sim_s": r.sim_s, "wall_per_sim_s": (time.perf_counter() - t0) / max(r.sim_s, 1e-9),
            "peak_rss_mb": A.R.peak_rss_mb(), "rates": res.get("rates", []),
            "cue_mean": {x["day"]: x["ca3_cue_mean"] for x in res["a0"]["g1"]},
            "cues_below_5pct": {x["day"]: sum(1 for v in x["ca3_cue"].values() if v < 0.05) for x in res["a0"]["g1"]}}
    if status == "complete":
        summ["filters"] = filters(res, r.c, n_ca3)
        summ["ens_other"] = {x["day"]: x.get("ensemble_other_ratio") for x in res["d13"]["daily"]}
        if confirm:
            summ["d13b_smoke_gate"] = D13.smoke_gates(res)
    elif status == "stopped_H2":
        summ["filters"] = {"pass": False, "H2": [["stopped", stop]]}
        summ["stop"] = stop
    else:
        summ["filters"] = {"pass": False, "H6": [fault]}
    out_path.parent.mkdir(parents=True, exist_ok=True)
    (out_path.with_name(out_path.stem + "_summary.json")).write_text(json.dumps(summ, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: summ[k] for k in ("cand", "seed", "status", "fault", "wall_s", "wall_per_sim_s", "peak_rss_mb")}
                     | {"pass": summ["filters"]["pass"]}, default=str), flush=True)


def score_A(ss):
    ca3 = np.mean([r["ca3"] for s in ss for r in s["rates"]])
    ca3i = np.mean([r["ca3i"] for s in ss for r in s["rates"]])
    cue = np.mean([v for s in ss for v in s["cue_mean"].values()]) * 100.0
    return float(abs(ca3 - 0.50) / 0.10 + abs(ca3i - 9.5) / 2.5 + abs(cue - 7.5) / 1.0), \
        {"ca3": float(ca3), "ca3i": float(ca3i), "cue_mean_pct": float(cue)}


def score_B(ss):
    sa, m = score_A(ss)
    ca1 = np.mean([r["ca1"] for s in ss for r in s["rates"]])
    ca1i = np.mean([r["ca1i"] for s in ss for r in s["rates"]])
    m.update({"ca1": float(ca1), "ca1i": float(ca1i)})
    return float(sa + abs(ca1 - 0.55) / 0.15 + abs(ca1i - 12.9) / 2.5), m


def select(stage, sub="grid"):
    ids = [f"{stage}{k:02d}" for k in range(1, (len(STAGE_A) if stage == "A" else len(STAGE_B)) + 1)]
    table = []
    for cid in ids:
        ss = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((OUT / sub).glob(f"{cid}_s*_d2_summary.json"))]
        passing = len(ss) == 2 and all(s["filters"]["pass"] for s in ss)
        sc, m = (score_A if stage == "A" else score_B)(ss) if ss and all(s["status"] == "complete" for s in ss) else (None, {})
        n_syn = None
        table.append({"cand": cid, "n_seeds": len(ss), "pass_both": passing, "score": sc, "means": m,
                      "fails": {s["seed"]: {k: v for k, v in s["filters"].items() if k != "pass" and v} for s in ss}})
    ok = sorted([t for t in table if t["pass_both"]], key=lambda t: t["score"])
    winner = ok[0]["cand"] if ok else None
    tie = None
    if len(ok) > 1 and ok[1]["score"] - ok[0]["score"] <= 0.10:
        tie = [ok[0]["cand"], ok[1]["cand"]]          # D24 item 6: fewer synapses wins; resolved from the run files
    res = {"stage": stage, "table": table, "winner": winner, "tie_within_0.10": tie, "ranked": [t["cand"] for t in ok],
           "rule": "lowest score among candidates passing H1 to H6 on both seeds; A1 and recall numbers never used"}
    (OUT / f"select_stage_{stage}{'' if sub == 'grid' else '_' + sub}.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    for t in table:
        print(json.dumps({k: t[k] for k in ("cand", "pass_both", "score", "means")}, default=str))
    print(json.dumps({"winner": winner, "tie": tie, "ranked": res["ranked"]}))


def confirm(cid):
    ss = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((OUT / "confirm").glob(f"{cid}_s*_d4_summary.json"))]
    res = {"cand": cid, "n": len(ss), "per_seed": [{"seed": s["seed"], "status": s["status"],
                                                   "gate": s.get("d13b_smoke_gate", {}).get("pass")} for s in ss]}
    res["pass"] = len(ss) == 4 and all(x["gate"] for x in res["per_seed"])
    (OUT / f"confirm_{cid}.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps(res))


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check-build")
    mg = sub.add_parser("make-grid")
    mg.add_argument("--stage", choices=("A", "B"), required=True)
    mg.add_argument("--winner-a")
    rp = sub.add_parser("run")
    rp.add_argument("--cand", required=True)
    rp.add_argument("--seed", type=int, required=True)
    rp.add_argument("--days", type=int, default=2)
    rp.add_argument("--confirm", action="store_true")
    rp.add_argument("--time-scale", type=float, default=1.0)
    sp = sub.add_parser("select")
    sp.add_argument("--stage", choices=("A", "B"), required=True)
    sp.add_argument("--sub", default="grid")
    cp = sub.add_parser("confirm")
    cp.add_argument("--cand", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "make-grid":
        make_grid(a.stage, a.winner_a)
        return 0
    if a.cmd == "select":
        select(a.stage, a.sub)
        return 0
    if a.cmd == "confirm":
        confirm(a.cand)
        return 0
    if a.cmd == "run" and a.time_scale == 1.0 and D13.busy() or a.cmd == "check-build" and D13.busy():
        raise SystemExit(f"{D13.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    if a.cmd == "check-build":
        return 0 if check_build() else 1
    run_cand(a.cand, a.seed, a.days, a.confirm, a.time_scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
