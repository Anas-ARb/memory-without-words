"""D14 (DEVIATIONS.md D14): driver, version and build checks for the return route on D13 (cpm/circuit_route.py).
No recall score; no truth label is joined to any probe. Outputs of the checks go to results/d14_checks/, marked
"build check, not a result".

    python -m a0.route checks a          # (a) switch off reproduces D13 (seed 101, days 1 to 4)
    python -m a0.route checks b          # (b) plasticity off, then (c) turn-on, loop and after-discharge probes
    python -m a0.route checks d          # (d) new-group rates, lived loop and after-discharge forms, scorer refusal

The run file field a0.d13_version carries the run's circuit version (the field name D11's run_version reads), so a
D14 file is refused under any other version's D10 record.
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

from cpm import circuit as C, world as W  # noqa: E402
from cpm.circuit import EV_CELLS  # noqa: E402
from cpm.circuit_d13 import D13Circuit  # noqa: E402
from cpm.circuit_route import RouteCircuit, LAYERS6  # noqa: E402
from a0 import d13 as D, guards as G, runner as A  # noqa: E402

PARAMS_FILE = ROOT / "a0" / "params_d14.json"
PARAMS_SHA256 = "793fcee07288b1290f24f1868f5053cb4057bea35784a908c112607d74169cfc"
VERSION_FILES = D.VERSION_FILES + ("cpm/circuit_route.py", "a0/route.py")
OUT = ROOT / "results" / "d14_checks"
SMOKE_D13B = ROOT / "results" / "d13" / "80c1c1fa44d820842d13d451916d834f78c1cfe545e550807dfb4360df584a1e" / \
    "smoke_w1_s101.json"
D10_S101 = ROOT / "results" / "positive_control" / "697c5a79e032f7871ff2d9478592bea5a74177a93d3ec2a45023dd70a8ea8742" / \
    "w1_s101_d10.json"
LEVELS_HZ = (0.0, 3.0, 5.0, 7.5, 9.0, 11.0, 15.0)
LABEL = "D14 build check, not a result. Stage A0. Mechanism only, synthetic data. Not a Stage A result."


def load_params():
    p = json.loads(PARAMS_FILE.read_text(encoding="utf-8"))
    sha = hashlib.sha256(A.canonical(p)).hexdigest()
    if sha != PARAMS_SHA256:
        raise SystemExit(f"D14 parameter file sha256 {sha} is not {PARAMS_SHA256}")
    p13, _ = D.load_params()
    if {k: v for k, v in p.items() if k in p13} != p13:
        raise SystemExit("D14 parameter file is not params_d13 plus the route values")
    return p, sha


def version() -> str:
    def fsha(f):
        return hashlib.sha256((ROOT / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    text = "".join(f"{f} {fsha(f)}\n" for f in VERSION_FILES) + f"params {PARAMS_SHA256}\n"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class RouteRunner(D.D13Runner):
    def __init__(self, world, params, seed, cond, **kw):
        super().__init__(world, params, seed, cond, **kw)
        self.c = RouteCircuit(self.enc.n, len(W.GROUPS), params, seed=seed)
        self._pm = self.c.plastic > 0
        self.d13 = self.c.d13
        self.has_route = self.c.route
        self.V_init = self.c.V.copy()
        self._last_groups = []
        self.lived = {"l4_max_cells_over_100hz": 0, "l4_windows": 0, "d3_after_event": [], "d3_after_free": []}
        self.silent_route = {"ca1r": 0, "ec5": 0}

    def _summary(self, cnt):
        lay = super()._summary(cnt)
        if self.has_route:
            rd = A.R.READ_MS / 1000.0
            for k in ("ca1r", "ec5", "eci"):
                s = slice(*self.c.sl[k])
                lay[k] = float(cnt[s].mean() / rd)
                lay[f"{k}_counts"] = cnt[s].tolist()
        return lay

    def _run(self, ms, **kw):
        res = super()._run(ms, **kw)
        if self.has_route and kw.get("bins"):                   # visit windows: silent new layers, L4 on event windows
            cnt = res[0]
            for k in ("ca1r", "ec5"):
                if cnt[slice(*self.c.sl[k])].sum() == 0:
                    self.silent_route[k] += 1
            v0, v1 = self.c.sl["ev"]
            if np.any(self.c.ev_drive[v0:v1] > self.c.p["ev_off_hz"]):
                r = cnt[slice(*self.c.sl["ca3"])] / (ms / 1000.0)
                n = int(np.sum(r > 100.0))
                self.lived["l4_windows"] += 1
                self.lived["l4_max_cells_over_100hz"] = max(self.lived["l4_max_cells_over_100hz"], n)
        return res

    def _visit(self, m):
        super()._visit(m)
        self._last_groups = self._groups(m.events)

    def _d3(self, arrival):
        """Lived after-discharge form: the D3 slots (event cells off) that follow a visit."""
        c0, s0 = self.c.counts.copy(), self.sim_s
        super()._d3(arrival)
        dur = self.sim_s - s0
        if not self.has_route or dur <= 0:
            return
        d = self.c.counts - c0
        v0 = self.c.sl["ev"][0]
        rec = {}
        for g in range(len(W.GROUPS)):
            ev = d[v0 + g * EV_CELLS: v0 + (g + 1) * EV_CELLS].mean() / dur
            en = d[self.c.ev_ca3[g]].mean() / dur
            rec[g] = (float(ev), float(en))
        (self.lived["d3_after_event"] if self._last_groups else self.lived["d3_after_free"]).append(
            {"groups": list(self._last_groups), "rates": rec, "dur_s": dur})

    def _live_day(self, day, by_day):
        c0, s0 = self.c.counts.copy(), self.sim_s
        self.silent_route = {"ca1r": 0, "ec5": 0}
        r = super()._live_day(day, by_day)
        if self.has_route:
            dt = max(self.sim_s - s0, 1e-9)
            d = self.c.counts - c0
            for k in ("ca1r", "ec5", "eci"):
                r[k] = float(d[slice(*self.c.sl[k])].mean() / dt)
            r["max1s_ca1r"], r["max1s_ec5"] = float(self.c.max1s[4]), float(self.c.max1s[5])
            r["silent_win_ca1r"], r["silent_win_ec5"] = self.silent_route["ca1r"], self.silent_route["ec5"]
        return r


def make_runner(world, params, seed, cond):
    r = RouteRunner(world, params, seed, cond)
    r.out["a0"].update({"world": 1, "d13_version": version(), "circuit_version": version(), "label": LABEL,
                        "params_sha256": PARAMS_SHA256 if params.get("route") else D.PARAMS_SHA256})
    return r


def day_hashes(runner, days):
    by_day = {}
    for m in runner.w["moments"]:
        by_day.setdefault(m.day, []).append(m)
    out = []
    for day in range(1, days + 1):
        r = runner._live_day(day, by_day)
        gp, gn = runner._guard_cues(day)
        g1 = G.g1_day(r, gp, gn, runner.c)
        g1["day"] = day
        runner.out["a0"]["g1"].append(g1)
        runner._day_probes(day)
        out.append(runner.state_hash())
    return out


# ---------------------------------------------------------------- (a)
def check_a(report):
    params13, _ = D.load_params()
    world = W.build(1)
    t0 = time.time()
    ra = RouteRunner(world, params13, 101, "main")            # switch off: params_d13 has no "route"
    ha = day_hashes(ra, 4)
    rb = D.D13Runner(world, params13, 101, "main")
    hb = day_hashes(rb, 4)
    a13 = D13Circuit(ra.enc.n, len(W.GROUPS), params13, seed=101)
    arrays = all(np.array_equal(getattr(ra.c, k), getattr(a13, k)) for k in ("pre", "post", "w0", "kind", "plastic"))
    ref = json.loads(SMOKE_D13B.read_text(encoding="utf-8")) if SMOKE_D13B.exists() else None
    rt = lambda x: json.loads(json.dumps(x))  # noqa: E731
    same_ref = ref is not None and rt(ra.out["rates"]) == ref["rates"] and rt(ra.out["a0"]["g1"]) == ref["a0"]["g1"]
    ok = ha == hb and arrays and ra.c.N == a13.N and not ra.has_route
    report["a"] = {"pass": bool(ok), "hashes_route_off": ha, "hashes_d13": hb, "synapse_arrays_equal": bool(arrays),
                   "n_cells": [ra.c.N, a13.N], "rates_and_g1_equal_d13b_resmoke_file": bool(same_ref),
                   "wall_s": round(time.time() - t0, 1), "sim_s": ra.sim_s + rb.sim_s}
    return ok


# ---------------------------------------------------------------- (b) and (c)
class CheckRunner(RouteRunner):
    """Plasticity off, frozen at L 5; its battery is check (c) with the loop and after-discharge probes."""

    def battery(self, L):
        self.out["check_c"] = turn_on(self, L)


def check_b(report, params14):
    world = W.build(1)
    params13, _ = D.load_params()
    t0 = time.time()
    r = CheckRunner(world, params14, 101, "plastoff")
    r.out["a0"]["d13_version"] = version()
    res = r.run_a0(OUT / "b_w1_s101_plastoff.json")
    c = r.c
    a13 = D13Circuit(r.enc.n, len(W.GROUPS), params13, seed=101)
    c0, c1 = a13.sl["ca3"]
    v0, v1 = a13.sl["ev"]
    removed = (a13.pre >= c0) & (a13.pre < c1) & (a13.post >= v0) & (a13.post < v1) & (a13.plastic == 0) & (a13.kind == 0)
    old = ~c.is_route
    b1 = all(np.array_equal(getattr(c, k)[old], getattr(a13, k)[~removed]) for k in ("pre", "post", "w0", "kind", "plastic")) \
        and all(np.array_equal(x, y) for x, y in zip(c.ev_ca3, a13.ev_ca3)) and int(removed.sum()) == 2160
    b2 = bool(np.array_equal(r.V_init[:a13.N], a13.V))
    fz = res["a0"].get("freeze", {})
    b3 = bool(fz.get("w_equals_w0") and np.all(c.w[c.inh4] == 3.0) and not np.any(c.alpha) and not np.any(c.theta))
    h_new = hashlib.sha256(np.ascontiguousarray(c.w[old]).tobytes()).hexdigest()
    h_d13 = hashlib.sha256(np.ascontiguousarray(a13.w0[~removed]).tobytes()).hexdigest()
    b4 = h_new == h_d13
    diffs = {}
    if D10_S101.exists():
        ref = json.loads(D10_S101.read_text(encoding="utf-8"))
        rg = {g["day"]: g for g in ref["a0"]["g1"]}
        diffs = {d: {"ca3_cue_mean": [g["ca3_cue_mean"], rg[d]["ca3_cue_mean"]],
                     "ca3_cue_min": [g["ca3_cue_min"], rg[d]["ca3_cue_min"]]} for d, g in
                 ((g["day"], g) for g in res["a0"]["g1"]) if d in rg}
        for x, y in zip(res["rates"], ref["rates"]):
            diffs.setdefault(x["day"], {}).update({"ca1i": [x["ca1i"], y["ca1i"]], "ev": [x["ev"], y["ev"]],
                                                   "ca1": [x["ca1"], y["ca1"]]})
    ok = bool(b1 and b2 and b3 and b4 and res["a0"]["status"].startswith("complete"))
    report["b"] = {"pass": ok, "b1_old_wiring_identical": bool(b1), "b2_initial_V_identical": b2, "b3_freeze_invariants": b3,
                   "b4_old_weight_hash": [h_new, h_d13], "status": res["a0"]["status"],
                   "differences_vs_d10_seed101_days_1_5 (new, D10)": diffs, "sim_s": res["sim_s"],
                   "wall_s": round(time.time() - t0, 1)}
    report["c"] = res.get("check_c")
    return ok, res


def turn_on(r, L):
    c = r.c
    rr = np.random.default_rng(14014 + r.circuit_seed)
    places_t = sorted(int(k) for k in r.out["templates_ca1"] if int(k) < 24)
    places = {g: [int(x) for x in rr.choice(places_t, 2, replace=False)] for g in range(len(W.GROUPS))}
    r._baseline(L)
    base = [p for p in r.out["probes"] if p["tag"] == "baseline" and p.get("state") == r.state]
    thr = G.thresholds(base)
    nocue = [r._probe(place=None, tag="d14_nocue", extra={"day": L}) for _ in range(10)]
    v0 = c.sl["ev"][0]
    ens = [np.asarray(e) for e in c.ev_ca3]
    set2 = [np.nonzero((c.plastic == 2) & np.isin(c.post, ens[g]) & (c.pre >= v0 + g * EV_CELLS)
                       & (c.pre < v0 + (g + 1) * EV_CELLS))[0] for g in range(len(W.GROUPS))]

    def cells(g):
        return {"ens": ens[g], "ev": np.arange(v0 + g * EV_CELLS, v0 + (g + 1) * EV_CELLS),
                "ca1r": np.arange(c.sl["ca1r"][0] + g * 12, c.sl["ca1r"][0] + (g + 1) * 12),
                "ec5": np.arange(c.sl["ec5"][0] + g * 12, c.sl["ec5"][0] + (g + 1) * 12)}

    def cue(place, g, drive, cut):
        h0 = r.state_hash()
        snap = c.snapshot()
        if cut:
            c.enabled[set2[g]] = False
        c.set_place(None if place is None else r.R[place])
        c.set_events([])
        c.ev_drive[ens[g]] = drive
        segs = {}
        for name, ms in (("pre", 200.0), ("read", 300.0)):
            segs[name] = c.run(ms, plastic=False)
        c.set_place(None)
        c.ev_drive[ens[g]] = 0.0
        for name, ms in (("tail1", 300.0), ("tail2", 700.0)):
            segs[name] = c.run(ms, plastic=False)
        c.enabled[set2[g]] = True
        c.restore(snap)
        c.set_events([])
        c.set_place(None)
        if r.state_hash() != h0:
            raise A.HarnessFault("check (c): a cue changed the state")
        return segs
    # the no-cue rate per cell over a 1 s window after a 500 ms no-cue (same segment lengths as the tails)
    nc_seg = []
    for k in range(10):
        s = cue(None, 0, 0.0, False)
        nc_seg.append(s["tail2"])
    nc_mean = np.mean(nc_seg, 0) / 0.7
    rows, loop_rows, ad_rows, l1_max, l3_max = [], [], [], 0, {k: 0.0 for k in LAYERS6}
    sizes = {k: c.sl[k][1] - c.sl[k][0] for k in LAYERS6}

    def layer_means(segs):
        for name, ms in (("pre", 0.2), ("read", 0.3), ("tail1", 0.3), ("tail2", 0.7)):
            for k in LAYERS6:
                l3_max[k] = max(l3_max[k], float(segs[name][slice(*c.sl[k])].sum() / sizes[k] / ms))
    for lev in LEVELS_HZ:
        for cut in (True, False):
            hits, ens_rate = [], []
            for g in range(len(W.GROUPS)):
                for pl in places[g]:
                    s = cue(pl, g, lev, cut)
                    cl = cells(g)
                    evhz = s["read"][cl["ev"]].mean() / 0.3
                    hits.append(bool(evhz > thr[g]))
                    ens_rate.append(float(s["read"][cl["ens"]].sum() / 0.3))
                    layer_means(s)
                    if not cut:
                        n100 = max(int(np.sum(s[seg][slice(*c.sl["ca3"])] / dur > 100.0))
                                   for seg, dur in (("read", 0.3), ("tail1", 0.3), ("tail2", 0.7)))
                        l1_max = max(l1_max, n100)
                        ad = {k: (float(s["tail2"][v].mean() / 0.7), float(max(2 * nc_mean[v].mean(), 1.0)))
                              for k, v in cl.items()}
                        ad_rows.append({"group": g, "place": pl, "level_hz": lev, **{k: list(v) for k, v in ad.items()},
                                        "pass": all(a <= b for a, b in ad.values())})
            rows.append({"level_hz": lev, "loop_cut": cut, "hit": float(np.mean(hits)),
                         "ensemble_spikes_per_s": float(np.mean(ens_rate)), "n": len(hits)})
    # event cues without place input at the 11 Hz level, loop intact
    ev_hits = []
    for g in range(len(W.GROUPS)):
        for k in range(2):
            s = cue(None, g, 11.0, False)
            ev_hits.append(bool(s["read"][cells(g)["ev"]].mean() / 0.3 > thr[g]))
            layer_means(s)
    cutrows = sorted([x for x in rows if x["loop_cut"]], key=lambda x: x["level_hz"])
    turn = None
    for a_, b_ in zip(cutrows, cutrows[1:]):
        if a_["hit"] < 0.80 <= b_["hit"]:
            turn = a_["ensemble_spikes_per_s"] + (0.80 - a_["hit"]) / (b_["hit"] - a_["hit"]) * \
                (b_["ensemble_spikes_per_s"] - a_["ensemble_spikes_per_s"])
            break
    if turn is None and cutrows and cutrows[0]["hit"] >= 0.80:
        turn = cutrows[0]["ensemble_spikes_per_s"]
    c1 = cutrows[0]["hit"] <= 0.10
    c2 = turn is not None and 40.0 <= turn <= 180.0
    c3 = float(np.mean(ev_hits)) <= 0.10
    amp = []
    for lev in LEVELS_HZ:
        cu = next(x for x in rows if x["level_hz"] == lev and x["loop_cut"])
        it = next(x for x in rows if x["level_hz"] == lev and not x["loop_cut"])
        amp.append({"level_hz": lev, "intact_over_cut": (it["ensemble_spikes_per_s"] / cu["ensemble_spikes_per_s"])
                    if cu["ensemble_spikes_per_s"] > 0 else None,
                    "pass": it["ensemble_spikes_per_s"] <= 2.0 * cu["ensemble_spikes_per_s"] + 1e-9})
    loop = {"L1_max_ca3_cells_over_100hz_in_a_read": l1_max, "L1_pass": l1_max <= 8, "L2_amplification": amp,
            "L2_pass": all(x["pass"] for x in amp), "L3_max_layer_mean_hz": l3_max,
            "L3_pass": all(v <= 50.0 for v in l3_max.values()),
            "L3_reading": "per-segment means (0.2, 0.3, 0.3, 0.7 s windows; shorter than 1 s, so stricter)"}
    after = {"n": len(ad_rows), "n_fail": sum(not x["pass"] for x in ad_rows), "pass": all(x["pass"] for x in ad_rows),
             "worst": sorted(ad_rows, key=lambda x: -max(v[0] / v[1] for k, v in x.items()
                                                         if isinstance(v, list)))[:3]}
    return {"label": LABEL, "places": places, "baseline_p99": thr, "rows": rows, "event_cues_hit": float(np.mean(ev_hits)),
            "turn_on_spikes_per_s": turn, "c1_pass": bool(c1), "c2_pass": bool(c2), "c3_pass": bool(c3),
            "loop": loop, "after_discharge": after,
            "pass": bool(c1 and c2 and c3 and loop["L1_pass"] and loop["L2_pass"] and loop["L3_pass"] and after["pass"])}


# ---------------------------------------------------------------- (d)
def check_d(report, params14):
    world = W.build(1)
    t0 = time.time()
    r = make_runner(world, params14, 101, "main")
    out = r.run_lived(OUT / "d_w1_s101_main.json", 2)
    rows = out["rates"]
    ceiling, floor = [], []
    for x in rows:
        for k in ("ca3", "ca1", "ev", "ca1r", "ec5"):
            if x[k] > 20:
                ceiling.append([x["day"], k, x[k]])
        for k in ("dgi", "ca3i", "ca1i", "eci"):
            if x[k] > 60:
                ceiling.append([x["day"], k, x[k]])
        for k in ("max1s_dg", "max1s_ca3", "max1s_ca1", "max1s_ev", "max1s_ca1r", "max1s_ec5"):
            if x.get(k, 0) > 50:
                ceiling.append([x["day"], k, x[k]])
        for k in ("silent_win_ca1r", "silent_win_ec5"):
            if x.get(k, 0) > 0:
                ceiling.append([x["day"], k, x[k]])
        if x["ec5"] < 0.05:
            floor.append([x["day"], "ec5", x["ec5"]])
        if x["eci"] < 1.0:
            floor.append([x["day"], "eci", x["eci"]])
        if x["ca1r"] < 0.05:
            floor.append([x["day"], "ca1r", x["ca1r"]])
    lv = r.lived
    base = {}
    for rec in lv["d3_after_free"]:
        for g, (e, n) in rec["rates"].items():
            base.setdefault(g, []).append((e, n))
    base = {g: (np.mean([x[0] for x in v]), np.mean([x[1] for x in v])) for g, v in base.items()}
    ad_fail = []
    for rec in lv["d3_after_event"]:
        for g in rec["groups"]:
            e, n = rec["rates"][g]
            be, bn = base.get(g, (0.0, 0.0))
            if e > max(2 * be, 1.0) or n > max(2 * bn, 1.0):
                ad_fail.append({"group": g, "ev_hz": e, "ens_hz": n, "limit_ev": max(2 * be, 1.0),
                                "limit_ens": max(2 * bn, 1.0)})
    ref = json.loads(SMOKE_D13B.read_text(encoding="utf-8")) if SMOKE_D13B.exists() else None
    beside = {}
    if ref:
        for d in (1, 2):
            g_new = next(g for g in out["a0"]["g1"] if g["day"] == d)
            g_old = next(g for g in ref["a0"]["g1"] if g["day"] == d)
            r_new = next(x for x in rows if x["day"] == d)
            r_old = next(x for x in ref["rates"] if x["day"] == d)
            ca1_new = np.mean([np.mean(np.asarray(p["ca1"]) >= 1) for p in out["probes"] if p["tag"] == "guard_place" and p["day"] == d])
            ca1_old = np.mean([np.mean(np.asarray(p["ca1"]) >= 1) for p in ref["probes"] if p["tag"] == "guard_place" and p["day"] == d])
            h_new = next(x for x in out["d13"]["daily"] if x["day"] == d)["hist"]["2"]
            h_old = next(x for x in ref["d13"]["daily"] if x["day"] == d)["hist"]["2"]
            beside[d] = {"ca3_cue_mean": [g_new["ca3_cue_mean"], g_old["ca3_cue_mean"]],
                         "ca3_cue_min": [g_new["ca3_cue_min"], g_old["ca3_cue_min"]],
                         "ca1_active_guard": [float(ca1_new), float(ca1_old)], "ca1i": [r_new["ca1i"], r_old["ca1i"]],
                         "ev": [r_new["ev"], r_old["ev"]],
                         "set2_frac_ge_075cap": [sum(h_new[15:]) / sum(h_new), sum(h_old[15:]) / sum(h_old)]}
    l4 = lv["l4_max_cells_over_100hz"] <= 8
    report["d"] = {"rates": [{k: x[k] for k in ("day", "dg", "dgi", "ca3", "ca3i", "ca1", "ca1i", "ev", "ca1r", "ec5", "eci",
                                                 "max1s_ca1r", "max1s_ec5", "silent_win_ca1r", "silent_win_ec5")}
                             for x in rows],
                   "ceiling_breaches": ceiling, "floor_misses": floor, "beside_d13 (new, D13)": beside,
                   "L4_lived": {"windows": lv["l4_windows"], "max_ca3_cells_over_100hz": lv["l4_max_cells_over_100hz"],
                                "pass": l4},
                   "after_discharge_lived": {"n_after_event": len(lv["d3_after_event"]), "n_fail": len(ad_fail),
                                             "fails": ad_fail[:10], "pass": not ad_fail},
                   "guard_cue_route_counts_mean": {k: float(np.mean([p["lay"][k] for p in out["probes"]
                                                                       if p["tag"] == "guard_place"]))
                                                   for k in ("ca1r", "ec5", "eci")},
                   "sim_s": out["sim_s"], "wall_s": round(time.time() - t0, 1)}
    # scorer refusal under the 697c5a79 and 80c1c1fa records
    from a0 import d11 as D11
    ref_out = []
    for v in ("697c5a79e032f7871ff2d9478592bea5a74177a93d3ec2a45023dd70a8ea8742", D.version()):
        try:
            D11.require_run_version(out, {"version": v})
            ref_out.append(False)
        except SystemExit:
            ref_out.append(True)
    report["scorer_refusal"] = {"refused_under_697c5a79": ref_out[0], "refused_under_80c1c1fa": ref_out[1],
                                "run_version": D11.run_version(out), "pass": all(ref_out)}
    report["d"]["stop"] = bool(ceiling) or not l4 or bool(ad_fail)
    return not report["d"]["stop"]


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    cp = sub.add_parser("checks")
    cp.add_argument("which", choices=("a", "b", "d"))
    a = ap.parse_args(argv)
    if D.busy():
        raise SystemExit(f"{D.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    OUT.mkdir(parents=True, exist_ok=True)
    params14, sha = load_params()
    rep = {"label": LABEL, "version": version(), "params_sha256": sha}
    if a.which == "a":
        ok = check_a(rep)
    elif a.which == "b":
        ok, _ = check_b(rep, params14)
        ok = ok and bool(rep.get("c", {}).get("pass"))
    else:
        ok = check_d(rep, params14) and rep["scorer_refusal"]["pass"]
    (OUT / f"check_{a.which}.json").write_text(json.dumps(rep, indent=1, default=str), encoding="utf-8")
    brief = json.dumps(rep, default=str)
    print(brief[:6000])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
