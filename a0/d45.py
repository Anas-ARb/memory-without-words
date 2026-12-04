"""D45 (DEVIATIONS.md D45): the set-4 Vogels rule removed from the base (q10_set4_static: istdp_eta 0 at construction).
Build checks C1 to C7 on the PC; re-checks R-a (S10c 4-day B01, seeds 111 to 114, gated) and R-b (seeds 101 to 104,
report-only, paired with D37 R6a) on neura-1. Outputs results/d45/.

    python -m a0.d45 checks
    python -m a0.d45 job --seed 111 [--scale 0.01]
    python -m a0.d45 evaluate [--r6a-dir results/d37_r6_cloud/results/d37_r6]
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import world_ship  # noqa: E402

world_ship.install()

from a0 import d13 as D13, d36 as D36, d42 as X, d43 as Z, d45_ref as REF, runner as A, s10c as S  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402

OUT = ROOT / "results" / "d45"
RA, RB = (111, 112, 113, 114), (101, 102, 103, 104)


def write(name, res):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    return res


# ---------------------------------------------------------------- C1 to C7
def checks():
    t0 = time.perf_counter()
    res = {}
    ref = json.loads((OUT / "c1_ref.json").read_text(encoding="utf-8"))
    r_off, h_off = REF.lived4(X.raw(**X.OFF))
    res["C1"] = {"ref_commit": ref["commit"], "equal_every_day": h_off == ref["days"], "pass": h_off == ref["days"]}
    snaps = {}

    def per_call(r):
        c = r.c
        live = r._live_day

        def spy(day, by_day):
            out = live(day, by_day)
            snaps[day] = {"w": c.w.copy(), "sets": X.set_dists(c, w_start), "n_sched": sum(len(x["scheduled"]) for x in r.sched_log)}
            return out
        r._live_day = spy
        w_start = c.w.copy()
    r_on, h_on = REF.lived4(X.raw(**X.OFF, q10_set4_static=True), per_call=per_call)
    c = r_on.c
    i4 = np.nonzero(c.inh4)[0]
    s2 = (c.plastic == 2) & (c.w0 > 0)
    s3 = c.plastic == 3
    moved = lambda m: float(np.mean(snaps[4]["w"][m] != snaps[2]["w"][m]))  # noqa: E731
    res["C2"] = {"set4_equal_build_every_call": bool(np.array_equal(c.w[i4], r_on._w4_build)), "q10_calls": r_on.q10_checks,
                 "set4_hash_by_day": [h["set4"] for h in h_on], "set2_frac_changed_days3_4": moved(s2),
                 "set3_frac_changed_days3_4": moved(s3), "plateau_cells_scheduled_by_day4_minus_day2":
                 snaps[4]["n_sched"] - snaps[2]["n_sched"]}
    res["C2"]["pass"] = bool(res["C2"]["set4_equal_build_every_call"] and len(set(res["C2"]["set4_hash_by_day"])) == 1
                             and res["C2"]["set2_frac_changed_days3_4"] > 0 and res["C2"]["set3_frac_changed_days3_4"] > 0)
    keys = ("state", "V", "n_spikes", "alpha", "set4")
    res["C3"] = {"days_1_2_equal": [{k: h_on[d][k] == h_off[d][k] for k in keys} for d in (0, 1)]}
    res["C3"]["pass"] = all(all(x.values()) for x in res["C3"]["days_1_2_equal"])
    s1 = np.nonzero(c.plastic == 1)[0]
    res["C4"] = {"d37_calls": [r_off.d37_checks, r_on.d37_checks],
                 "max_abs_wstep_set1": [float(np.max(np.abs(r_off.c.wstep[s1]))), float(np.max(np.abs(c.wstep[s1])))]}
    res["C4"]["pass"] = bool(min(res["C4"]["d37_calls"]) > 0 and max(res["C4"]["max_abs_wstep_set1"]) == 0.0)
    # C5: pkg_v2 with the switch on equals D43 seed 101 on S1 to S4
    pref = json.loads((ROOT / "results" / "d43" / "pilot_s101.json").read_text(encoding="utf-8"))
    orig = Z.v2_params
    Z.v2_params = lambda **o: orig(**dict(o, q10_set4_static=True))
    Z.OUT = OUT
    try:
        Z.pilot_one(101, maxd=4, tag="c5_pkgv2_q10_s101")
    finally:
        Z.v2_params = orig
    got = json.loads((OUT / "c5_pkgv2_q10_s101.json").read_text(encoding="utf-8"))
    res["C5"] = {k: got[k][:4] == pref[k][:4] for k in ("daily", "pkg_daily", "boundaries")}
    res["C5"]["pass"] = all(res["C5"].values())
    # C6: guards
    g = {}
    for nm, p in (("finite_tau_o1", lambda: X.base(new=True, q10_set4_static=True)),
                  ("pkg_o1_false_with_package", lambda: X.base(new=True, q10_set4_static=True, pkg_o1=False))):
        try:
            D36.RT.RouteCircuit = D36Circuit
            D36.D36Runner(W.build(1), p(), 101)
            g[nm] = "not refused"
        except SystemExit as e:
            g[nm] = f"refused: {e}"
    D36.RT.RouteCircuit = D36Circuit
    rb = D36.D36Runner(W.build(1), X.raw(**X.OFF, q10_set4_static=True), 101)
    rb.c.p["istdp_eta"] = 0.0616
    try:
        rb._run(1.0, plastic=False)
        g["eta_set_after_construction"] = "not refused"
    except A.HarnessFault as e:
        g["eta_set_after_construction"] = f"refused: {e}"
    g["L1_dropped"] = "L1" not in rb.lesion_states
    res["C6"] = {**g, "pass": all(str(v).startswith("refused") for k, v in g.items() if k != "L1_dropped") and g["L1_dropped"]}
    # C7: reports
    d37v = json.loads((D36.CHECKS / "d37_c.json").read_text(encoding="utf-8")).get("version")
    nonens = None
    if getattr(r_on, "r0", None) is not None:
        c0 = c.sl["ca3"][0]
        ens = np.zeros(len(r_on.r0), bool)
        ens[np.unique(np.concatenate([np.asarray(e) for e in c.ev_ca3])) - c0] = True
        nonens = {}
        for d in (3, 4):
            cnt, ms = r_on._wake[d]
            rate = cnt / (ms / 1000.0)
            ok = (~ens) & (r_on.r0 > 0)
            nonens[str(d)] = float(np.median(rate[ok] / r_on.r0[ok]))
    res["C7"] = {"set4_dists_by_day": {str(d): snaps[d]["sets"]["4"] for d in snaps}, "nonens_rate_over_r0_median": nonens,
                 "version_new": D36.version(), "version_d37": d37v}
    res["C7"]["pass"] = bool(all(v == [1.0, 1.0, 1.0] for v in res["C7"]["set4_dists_by_day"].values())
                             and nonens is not None and res["C7"]["version_new"] != d37v)
    res["wall_s"] = time.perf_counter() - t0
    res["pass"] = all(res[k]["pass"] for k in ("C1", "C2", "C3", "C4", "C5", "C6", "C7"))
    print(json.dumps({k: (v["pass"] if isinstance(v, dict) else v) for k, v in res.items()}))
    return write("checks", res)


# ---------------------------------------------------------------- R-a and R-b (a0/d37_r6.py r6a with the switch)
def mute_probe(r, place, cells, hn1=None):
    """B1R recall arm (owner 2026-11-03, harness only): the guard probe's cue (500 ms, 300 ms read, no event) at a place
    with the given CA3 cells held far below threshold; everything restored after (circuit snapshot, v_rest, the
    circuit and runner random states, counts, sim time, max 1-s rates); HN1 counting paused. Returns the read counts."""
    from cpm import run as Rn
    c = r.c
    cells = np.asarray(cells, dtype=np.int64)
    save = (c.rng.bit_generator.state, r.rng.bit_generator.state, c.counts.copy(), r.sim_s, c.max1s.copy(),
            c.v_rest[cells].copy())
    snap = c.snapshot()
    if hn1 is not None:
        hn1["paused"] = True
    try:
        c.set_place(r.R[place].copy())
        c.set_events([])
        if len(cells):
            c.v_rest[cells] = -1000.0
            c.V[cells] = -1000.0
        c.run(Rn.CUE_MS - Rn.READ_MS, plastic=False)
        if len(cells):
            c.V[cells] = -1000.0
        cnt = c.run(Rn.READ_MS, plastic=False)
        cnt = cnt[0] if isinstance(cnt, tuple) else cnt
        cnt = cnt.copy()
    finally:
        c.set_events([])
        c.set_place(None)
        c.v_rest[cells] = save[5]
        c.restore(snap)
        c.rng.bit_generator.state = save[0]
        r.rng.bit_generator.state = save[1]
        c.counts[:] = save[2]
        r.sim_s = save[3]
        c.max1s[:] = save[4]
        if hn1 is not None:
            hn1["paused"] = False
    return cnt


def attach_core_mute(r, hn1, test=False):
    """After each day's guard probes: for each memory (group, place) with D36a plateau cells so far, a core-muted probe
    and an unmuted twin at that place (owner 2026-11-03). test=True uses the first 5 ensemble cells of each group at
    place 0 as a stand-in core (1% smoke check of the no-effect property)."""
    from cpm import circuit as C, run as Rn
    rows = []
    gc = r._guard_cues
    ev0 = r.c.sl["ev"][0]
    G = len(W.GROUPS)

    def ev(cnt):
        return [float(cnt[ev0 + k * C.EV_CELLS: ev0 + (k + 1) * C.EV_CELLS].mean() / (Rn.READ_MS / 1000.0)) for k in range(G)]

    def ca1r(cnt, g):
        if "ca1r" not in r.c.sl:
            return None
        return float(cnt[slice(*r.c.sl["ca1r"])].reshape(G, -1)[g].mean())

    def cores():
        out = {}
        if test:
            for g, e in enumerate(r.c.ev_ca3):
                out[(g, 0)] = set(np.asarray(e)[:5].tolist())
            return out
        for rec in getattr(r, "sched_log", []):
            for grp in rec["groups"]:
                hit = np.asarray(grp["hit"], bool)
                if hit.any():
                    e = np.asarray(r.c.ev_ca3[grp["g"]])
                    out.setdefault((grp["g"], rec["place"]), set()).update(e[hit].tolist())
        return out

    def guard(day):
        res = gc(day)
        for (g, P), cells in sorted(cores().items()):
            cs = np.array(sorted(cells))
            m = mute_probe(r, P, cs, hn1)
            tw = mute_probe(r, P, [], hn1)
            rows.append({"day": day, "g": int(g), "place": int(P), "n_core": int(len(cs)), "ev_hz_muted": ev(m),
                         "ev_hz_twin": ev(tw), "core_spikes_muted": float(m[cs].sum()), "core_spikes_twin": float(tw[cs].sum()),
                         "ca1r_g_muted": ca1r(m, g), "ca1r_g_twin": ca1r(tw, g)})
        return res
    r._guard_cues = guard
    return rows


def run_job(seed, scale=1.0, extra=None, out_dir=None, tag_prefix="r6a_q10", freeze=None, freeze_from=2, mute_core=None):
    """extra and out_dir (D46): more parameter keys and another output folder; defaults are D45's.
    freeze (redistribution diagnostic, owner 2026-11-03; harness only): "btsp" stops new plateaus (c.trig_off) and the
    set-1 sum normalisation (part of the plasticity rule, owner 2026-10-29) from the start of day freeze_from; "all" also
    stops the forgetting decay, so every weight is fixed. Checked after every frozen day; a failure is a HarnessFault."""
    global OUT
    saved_out = OUT
    OUT = Path(out_dir) if out_dir else OUT
    try:
        return _run_job(seed, scale, extra or {}, tag_prefix, freeze, freeze_from, mute_core)
    finally:
        OUT = saved_out


def hn1_attach(r):
    """Harness note HN1 (DEVIATIONS.md, owner 2026-11-02): per-cell CA3 and CA3i spike counts per lived day in three
    buckets with their sim ms: wake (plastic calls, in_sleep false), sleep (in_sleep true), probe (plasticity-off calls).
    Wraps this job's circuit run on the instance (the main sleep replay calls c.run directly, cpm/run.py, so the
    runner's _run would miss it). Read-only on the return value; the model is not changed. Each day the sums over the
    live day are checked against the day's population row (counts exact, rate row recomputed, ms against sim_s)."""
    c = r.c
    sl = {k: slice(*c.sl[k]) for k in ("ca3", "ca3i")}
    st = {"days": {}, "tot": {k: np.zeros(s.stop - s.start, np.int64) for k, s in sl.items()}, "ms": 0.0,
          "mark": None, "check": [], "plat": {}, "plat_total": 0}
    run0 = c.run

    def run(ms, *a, **kw):
        res = run0(ms, *a, **kw)
        if st.get("paused"):                         # B1R core-mute probes: not counted (owner 2026-11-03)
            return res
        cnt = res[0] if isinstance(res, tuple) else res
        plastic = kw.get("plastic", a[0] if a else False)
        b = "sleep" if getattr(r, "in_sleep", False) else ("wake" if plastic else "probe")
        d = st["days"].setdefault(int(getattr(r, "cur_day", 0)), {})
        acc = d.setdefault(b, {"ca3": np.zeros(sl["ca3"].stop - sl["ca3"].start, np.int64),
                               "ca3i": np.zeros(sl["ca3i"].stop - sl["ca3i"].start, np.int64), "ms": 0.0})
        for k, s in sl.items():
            acc[k] += cnt[s]
            st["tot"][k] += cnt[s]
        acc["ms"] += float(ms)
        st["ms"] += float(ms)
        # owner 2026-11-03: plateau counter from the circuit's own per-window count (last_window["plat_n"], set only
        # on calls with plateaus allowed: plastic, visit bins, trig_off false); the D36a schedule log is empty in this base
        if plastic and kw.get("bins") and not getattr(c, "trig_off", False) and getattr(c, "last_window", None) is not None:
            pn = np.asarray(c.last_window["plat_n"])[sl["ca3"]]
            day = int(getattr(r, "cur_day", 0))
            pd = st["plat"].setdefault(day, np.zeros(sl["ca3"].stop - sl["ca3"].start, np.int64))
            pd += pn
            st["plat_total"] += int(pn.sum())
        return res
    c.run = run
    live, rates0 = r._live_day, r._rates

    def live_day(day, by_day):
        st["mark"] = ({k: v.copy() for k, v in st["tot"].items()}, st["ms"])
        return live(day, by_day)

    def rates(day, cnt_day, sim_s_day):
        out = rates0(day, cnt_day, sim_s_day)
        row = r.out["rates"][-1]
        tot0, ms0 = st["mark"]
        chk = {"day": day}
        for k, s in sl.items():
            dk = st["tot"][k] - tot0[k]
            chk[f"{k}_counts_equal"] = bool(np.array_equal(dk, cnt_day[s]))
            chk[f"{k}_rate_row"], chk[f"{k}_rate_percell"] = row[k], float(dk.mean() / max(sim_s_day, 1e-9))
            chk[f"{k}_rate_equal"] = chk[f"{k}_rate_row"] == chk[f"{k}_rate_percell"]
        chk["ms_percell"], chk["sim_ms_row"] = st["ms"] - ms0, sim_s_day * 1000.0
        chk["ms_rel_diff"] = abs(chk["ms_percell"] - chk["sim_ms_row"]) / max(chk["sim_ms_row"], 1e-9)
        chk["pass"] = all(chk[f"{k}_counts_equal"] and chk[f"{k}_rate_equal"] for k in sl) and chk["ms_rel_diff"] < 1e-9
        st["check"].append(chk)
        return out
    r._live_day, r._rates = live_day, rates
    return st


def hn1_save(st, path):
    days = sorted(st["days"])
    arr = {"days": np.array(days, np.int64)}
    mx = 0
    for b in ("wake", "sleep", "probe"):
        for k in ("ca3", "ca3i"):
            n = len(st["tot"][k])
            a = np.stack([st["days"][d].get(b, {}).get(k, np.zeros(n, np.int64)) for d in days]) if days else np.zeros((0, n))
            mx = max(mx, int(a.max()) if a.size else 0)
            arr[f"{k}_{b}"] = a.astype(np.float32)
        arr[f"ms_{b}"] = np.array([st["days"][d].get(b, {}).get("ms", 0.0) for d in days], np.float64)
    if mx >= 2 ** 24:
        raise A.HarnessFault(f"HN1: a per-cell day count {mx} is not exact in float32")
    nca3 = len(st["tot"]["ca3"])
    arr["ca3_plateaus"] = np.stack([st["plat"].get(d, np.zeros(nca3, np.int64)) for d in days]).astype(np.int32) if days else np.zeros((0, nca3), np.int32)
    np.savez_compressed(path, **arr)
    return {"file": Path(path).name, "days": days, "max_cell_day_count": mx,
            "plateaus_by_day": [int(st["plat"].get(d, np.zeros(1)).sum()) for d in days],
            "plateau_cells_by_day": [int(np.sum(st["plat"].get(d, np.zeros(1)) > 0)) for d in days],
            "ms_by_bucket": {b: arr[f"ms_{b}"].tolist() for b in ("wake", "sleep", "probe")},
            "row_check": st["check"], "pass": bool(st["check"]) and all(x["pass"] for x in st["check"])}


def _run_job(seed, scale, extra, tag_prefix, freeze=None, freeze_from=2, mute_core=None):
    t0 = time.perf_counter()
    D36.RT.RouteCircuit = D36Circuit
    p, _ = D36.R.load_cand()
    p = dict(p, d37_set1_pstdp_off=True, q10_set4_static=True, **extra)
    if p.get("cf"):                                    # CF diagnostic (DEVIATIONS CF): e 7%, Q6c, Q6b, salience gain
        from a0 import cf as CF
        p = CF.params(p, p["cf"])
        CF.install(p["cf"])
    if scale != 1.0:
        p = A.apply_time_scale(scale, p)
    world = W.build(int(p.get("world_id", 1)))            # CP (owner 2026-11-03): the repeat world is 1001
    if os.environ.get("NEURA_M2"):                     # Item 71 Stage 2 (a0/m2.py): M2 definition; control arm strips M2 events after day 5
        from a0 import m2 as M2
        M2.prepare(world, 1 if scale != 1.0 else int(p.get("days", 4)), os.environ["NEURA_M2"])
    r = D36.D36Runner(world, p, seed)
    if p.get("lean"):                                  # lean window memory (owner 2026-11-06): before every c.run wrapper
        from a0 import lean as LN
        LN.attach(r)
    if p.get("b1r"):                                   # B1R model change (DEVIATIONS B1R)
        from a0 import ca1btsp as CB
        CB.attach(r)
    if p.get("rp"):                                    # RP model change (DEVIATIONS RP): repeated own-memory plateaus
        from a0 import rp as RPM
        RPM.install(r)
    if p.get("q6b"):                                   # Q6b model change (DEVIATIONS Q6b)
        from a0 import q6b as QB
        QB.attach(r)
    if p.get("iltd"):                                  # IL model change (DEVIATIONS IL): coincidence iLTD at CA3i -> CA3
        from a0 import iltd as IL
        IL.attach(r)
    if p.get("cx"):                                    # CX harness diagnostic (DEVIATIONS CX): no decay for plateau-made changes
        from a0 import cx as CXM
        CXM.attach(r)
    if p.get("tc"):                                    # TC diagnostic (DEVIATIONS TC): two-population consolidation
        from a0 import tc as TCM
        TCM.attach(r, p["tc"])
    if p.get("dg_instruct"):                            # DGI (owner queue 2026-11-09 Item 19b): DG-instructed plateau choice, before the gates read the log
        from a0 import dgi as DGIM
        DGIM.install(r, p["dg_instruct"])
        if p.get("dg_gate"):                            # DGT (owner queue 2026-11-09 Item 20): label-free DG-tag gate, wraps the DGI schedule
            from a0 import dgt as DGTM
            DGTM.install(r, p["dg_gate"])
    if p.get("member_gate"):                            # diagnostic, owner 2026-11-07
        from a0 import mg as MGM
        MGM.install(r)
    if p.get("memory_gate"):                            # MM diagnostic, owner 2026-11-07
        from a0 import mg as MGM
        MGM.install(r, mode="memory")
    if p.get("branch_gate"):                            # BG diagnostic (owner queue 2026-11-08 Item 14b): branch gate with allocated ownership
        from a0 import bg as BGM
        BGM.install(r, p["branch_gate"])
    if p.get("s2_factor") or p.get("burst_thr"):        # S2L diagnostic, owner 2026-11-07
        from a0 import s2l as S2M
        S2M.install(r, p.get("s2_factor"), p.get("burst_thr"))
    if p.get("cellrec"):                               # CELLREC harness (owner 2026-11-04): per-cell plateau-window counts
        from a0 import cellrec as CRM
        CRM.attach(r)
    days = 1 if scale != 1.0 else int(p.get("days", 4))
    w_start = r.c.w.copy()
    dists, ratio = {}, {}
    live = r._live_day
    c0 = r.c.sl["ca3"][0]
    if freeze not in (None, "btsp", "all", "norm"):
        raise SystemExit(f"freeze {freeze!r}: use btsp, all or norm")
    frz = {"on": False, "checks": []}
    s1 = r.c.plastic == 1

    def n_sched():                                   # owner 2026-11-03: the circuit's plateau count (HN1 counter)
        return hn1["plat_total"]

    def spy(day, by_day):
        c = r.c
        if freeze and day >= freeze_from and not frz["on"]:
            frz["norm_calls_skipped"] = 0

            def no_norm():
                frz["norm_calls_skipped"] += 1
            if freeze != "norm":                         # owner 2026-11-03: "norm" keeps BTSP, stops only the sum normalisation
                c.trig_off = True
            c.homeostasis = no_norm
            if freeze == "all":
                c.decay = lambda lived_s: None
            frz.update(on=True, from_day=day, w=c.w.copy(), n_sched=n_sched())
        w_prev = c.w.copy() if frz["on"] else None       # read only by the freeze checks below
        rr = live(day, by_day)
        if frz["on"]:
            other_equal = bool(np.array_equal(c.w[~s1], w_prev[~s1]))
            ns = n_sched() - frz["n_sched"]
            if freeze == "all":
                ok = bool(np.array_equal(c.w, frz["w"]))
            elif freeze == "btsp":                       # decay only: every set-1 weight moves toward its w0
                ok = bool(np.all(np.abs(c.w[s1] - c.w0[s1]) <= np.abs(w_prev[s1] - c.w0[s1]) + 1e-12)) and other_equal
            else:                                        # norm: other sets static; the skipped normalisation was asked for
                ok = other_equal and frz["norm_calls_skipped"] > 0
            sums = c._plastic_sums()
            ca3 = slice(*c.sl["ca3"])
            rel = sums[ca3, 1] / np.where(c.target[ca3, 1] > 0, c.target[ca3, 1], np.nan)
            chk = {"day": day, "weights_ok": ok, "other_sets_equal": other_equal, "new_plateau_cells": ns,
                   "set1_max_abs_change": float(np.max(np.abs(c.w[s1] - w_prev[s1]))),
                   "norm_calls_skipped_total": frz["norm_calls_skipped"],
                   "set1_sum_over_target_p5_p50_p95": np.nanpercentile(rel, [5, 50, 95]).tolist()}
            chk["pass"] = ok and (ns == 0 if freeze != "norm" else True)
            frz["new_plateau_cells_total"] = frz.get("new_plateau_cells_total", 0) + ns
            frz["checks"].append(chk)
            if not chk["pass"]:
                raise A.HarnessFault(f"freeze {freeze}: check failed {chk}")
        d = {}
        for s_ in (1, 2, 3):
            m = (c.plastic == s_) & (w_start > 0)
            d[str(s_)] = np.percentile(c.w[m] / w_start[m], [5, 50, 95]).tolist()
        i4 = np.nonzero(c.inh4)[0]
        d["4"] = np.percentile(c.w[i4] / w_start[i4], [5, 50, 95]).tolist()
        dists[str(day)] = d
        if getattr(r, "r0", None) is not None and day >= 3 and day in r._wake:
            cnt, ms = r._wake[day]
            rate = cnt / (ms / 1000.0)
            ens = np.zeros(len(r.r0), bool)
            ens[np.unique(np.concatenate([np.asarray(e) for e in c.ev_ca3])) - c0] = True
            ok = r.r0 > 0
            ratio[str(day)] = {"nonens": np.percentile(rate[ok & ~ens] / r.r0[ok & ~ens], [5, 50, 95]).tolist(),
                               "ens": np.percentile(rate[ok & ens] / r.r0[ok & ens], [5, 50, 95]).tolist()}
        return rr
    r._live_day = spy
    hn1 = hn1_attach(r)
    if p.get("dg_instruct"):
        r._hn1 = hn1                                  # a0/dgi.py pauses the CA1 readout during its DG probe
    mute_rows = attach_core_mute(r, hn1, test=(mute_core == "test")) if mute_core else None
    cp = None
    if p.get("cp"):                                      # CP completion probe (harness only, DEVIATIONS CP)
        from a0 import cp_probe as CP
        cp = CP.attach(r, hn1, world)
    cp2 = None
    if p.get("s3_norm_off"):                             # CP2 arm (b): set-3 sum normalisation off (harness)
        from a0 import cp2 as C2
        C2.s3_norm_off(r)
    if p.get("hb"):                                      # Item 58: set-3 normalisation cut from unpaired inputs first (a0/hb.py)
        if p.get("s3_norm_off"):
            raise RuntimeError("--hb and s3_norm_off both replace homeostasis")
        from a0 import hb as HB
        HB.attach(r)
    if p.get("cp2"):                                     # CP2 completion test (harness only, DEVIATIONS CP2)
        from a0 import cp2 as C2
        cp2 = C2.attach(r, hn1, world, day=days)
    pc1 = None
    if p.get("pc1"):                                     # PC1 partial-cue test (harness only, DEVIATIONS PC1)
        from a0 import pc1 as PC
        pc1 = PC.attach(r, hn1, world, day=days)
    cue30 = None
    if p.get("cue30"):                                   # target cue test (owner 2026-11-06, harness only)
        from a0 import cue30 as C30
        cue30 = C30.attach(r, hn1, world, day=days)
    bs0 = None
    if p.get("bs0"):                                     # BS0 burst-cue test (harness only, DEVIATIONS BS0)
        from a0 import bs0 as BS
        bs0 = BS.attach(r, hn1, world, day=days)
    xd = None
    if p.get("xd"):                                      # XD 2x2 completion diagnostic (harness only, DEVIATIONS XD)
        from a0 import xd as XD
        xd = XD.attach(r, hn1, world, day=days, conds=p.get("xd_conds"))
    if p.get("rcu"):                                     # RCU (owner queue 2026-11-08 Item 13 line 8): recall with plasticity on; off by default, attached last so it runs first
        from a0 import rcu as RCU
        RCU.attach(r, hn1, day=days)
    tag = f"{tag_prefix}_s{seed}" + ("_smoke" if scale != 1.0 else "")
    ca1rec = None
    if cue30 is not None and os.environ.get("NEURA_CA1REC"):   # Item 35: read-only CA1 recorder, off unless asked by environment variable
        from a0 import ca1rec as CA1R
        ca1rec = CA1R.attach(r, hn1)
    ca1l = None
    if os.environ.get("NEURA_CA1LEARN"):                 # Item 36b: BTSP on CA3 -> CA1 (set 6), off unless asked by environment variable
        from a0 import ca1learn as CA1L
        ca1l = CA1L.attach(r)
    from a0 import keep as KP                           # owner 2026-11-07: everything kept, every run; read-only
    kept = KP.attach(r)
    from a0 import ckpt as CK                            # owner 2026-11-07: saved trained state, off unless asked by environment variable
    CK.arm(r, OUT / tag)
    if p.get("cortex_rest"):                             # Item 69: disinhibited rest replay on a copy after each night (a0/rest69.py)
        from a0 import rest69 as RS69
        RS69.attach(r, hn1)
    out = r.run_lived(OUT / f"{tag}_run.json", days)
    KP.save(r, kept, OUT / f"{tag}_keep")
    if p.get("cortex_rest"):
        RS69.save(r, OUT / f"{tag}_keep")
    OUT.mkdir(parents=True, exist_ok=True)
    if ca1rec is not None:
        CA1R.save(ca1rec, OUT / f"{tag}_ca1rec.json")
    if ca1l is not None:
        CA1L.save(r, OUT / f"{tag}_ca1learn.json")
    hn1_res = hn1_save(hn1, OUT / f"{tag}_percell.npz")
    crec = None
    if hasattr(r, "cellrec"):
        from a0 import cellrec as CRM
        cells = {}
        for nm, v in ((pc1 or {}).get("cells") or {}).items():
            for k, a in v.items():
                cells[f"pc1_{nm}_{k}"] = a
        crec = CRM.save(r, OUT / f"{tag}_cellrec.npz", cells)
    if not hn1_res["pass"]:
        raise A.HarnessFault(f"HN1: per-cell sums differ from the population rows: {hn1_res['row_check']}")
    n_ca3 = r.c.sl["ca3"][1] - r.c.sl["ca3"][0]
    early = dict(out, rates=[x for x in out["rates"] if x["day"] <= 2], probes=[x for x in out["probes"] if x.get("day", 0) <= 2])
    early["a0"] = dict(out["a0"], g1=[x for x in out["a0"]["g1"] if x["day"] <= 2])
    res = {"kind": "r6a_q10", "seed": seed, "days": days, "filters": S.filters(early, r.c, n_ca3),
           "filters_all_days_report": S.filters(out, r.c, n_ca3), "set_w_over_w_start_p5_p50_p95_by_day": dists,
           "rate_over_r0_by_day": ratio, "smoke_gate": D13.smoke_gates(out) if days == 4 else None,
           "rates": out.get("rates"), "cue_mean": {x["day"]: x["ca3_cue_mean"] for x in out["a0"]["g1"]},
           "cues_below_5pct": {x["day"]: sum(1 for v in x["ca3_cue"].values() if v < 0.05) for x in out["a0"]["g1"]},
           "ens_other": {x["day"]: x.get("ensemble_other_ratio") for x in out["d13"]["daily"]},
           "q10_calls": r.q10_checks, "d37_calls": r.d37_checks, "q5_calls": getattr(r, "q5_checks", 0),
           "lesion_states": list(r.lesion_states), "hn1_percell": hn1_res, "core_mute": mute_rows,
           "b1r": ({"plateaus": r.b1r["plateaus"], "n_set5": int(len(r.b1r["s5"])), "log": r.b1r["log"],
                    "W_p5_p50_p95_p99": np.percentile(r.c.w[r.b1r["s5"]] / r.b1r["w0"], [5, 50, 95, 99]).tolist(),
                    "frac_W_above_1_01": float(np.mean(r.c.w[r.b1r["s5"]] / r.b1r["w0"] > 1.01))} if hasattr(r, "b1r") else None),
           "q6b": (__import__("a0.q6b", fromlist=["summary"]).summary(r) if hasattr(r, "q6b") else None),
           "cf": (__import__("a0.cf", fromlist=["summary"]).summary(r) if p.get("cf") else None),
           "cp": cp, "world_id": int(p.get("world_id", 1)), "cp2": cp2, "pc1": pc1, "bs0": bs0, "cue30": cue30, "xd": xd, "rp_calls": (r.rp["calls"] if hasattr(r, "rp") else None),
           "iltd": (__import__("a0.iltd", fromlist=["summary"]).summary(r) if hasattr(r, "iltd") else None),
           "cx": (__import__("a0.cx", fromlist=["summary"]).summary(r) if hasattr(r, "cx") else None),
           "cellrec": crec,
           "tc": (__import__("a0.tc", fromlist=["summary"]).summary(r) if hasattr(r, "tc") else None),
           "s3_norm_off_calls": (r.s3_norm_off["calls"] if hasattr(r, "s3_norm_off") else None),
           "freeze": {"mode": freeze, "from_day": frz.get("from_day"), "checks": frz["checks"],
                      "new_plateau_cells_total": frz.get("new_plateau_cells_total"),
                      "btsp_fired": (frz.get("new_plateau_cells_total", 0) > 0) if freeze == "norm" else None} if freeze else None,
           "wall_s": time.perf_counter() - t0, "world_dir": os.environ.get("NEURA_WORLD_DIR")}
    return write(tag, res)


def evaluate(r6a_dir):
    r6a_dir = Path(r6a_dir)
    rows, gc = {}, 0
    for s in RA + RB:
        f = OUT / f"r6a_q10_s{s}.json"
        if not f.exists():
            continue
        x = json.loads(f.read_text(encoding="utf-8"))
        g = (x.get("smoke_gate") or {}).get("c_cue_mean_day4_vs_day2") or {}
        row = {"filters_days_1_2_pass": x["filters"]["pass"], "filters_all_4_days_pass": x["filters_all_days_report"]["pass"],
               "gate_c": g, "cue_mean": x["cue_mean"], "cues_below_5pct": x["cues_below_5pct"],
               "rates": [{k: y.get(k) for k in ("day", "ca3", "ca3i", "ca1", "eci", "ev")} for y in x["rates"]],
               "ens_other": x["ens_other"], "sets": x["set_w_over_w_start_p5_p50_p95_by_day"],
               "rate_over_r0": x["rate_over_r0_by_day"]}
        if s in RA and g.get("pass"):
            gc += 1
        if s in RB:
            ref = json.loads((r6a_dir / f"r6a_s{s}.json").read_text(encoding="utf-8"))
            row["identity_days_1_2"] = {
                "rates": [y for y in x["rates"] if y["day"] <= 2] == [y for y in ref["rates"] if y["day"] <= 2],
                "cue_mean": [x["cue_mean"].get(k) for k in ("1", "2")] == [ref["cue_mean"].get(k) for k in ("1", "2")],
                "sets_1_2_except_4": all(x["set_w_over_w_start_p5_p50_p95_by_day"][d][k] ==
                                         ref["set_w_over_w_start_p5_p50_p95_by_day"][d][k] for d in ("1", "2") for k in ("1", "2", "3"))}
            row["r6a_day4"] = {"ca3": [y["ca3"] for y in ref["rates"] if y["day"] == 4][0], "cue_mean": ref["cue_mean"].get("4")}
        rows[str(s)] = row
    ra_filters = all(rows[str(s)]["filters_days_1_2_pass"] for s in RA if str(s) in rows)
    res = {"label": "D45 R-a and R-b, build check, not a result", "rows": rows, "R_a_gate_c_pass_seeds": gc,
           "R_a_filters_days_1_2_all": ra_filters, "pass": bool(ra_filters and gc >= 3 and all(str(s) in rows for s in RA))}
    print(json.dumps({"R_a_gate_c_pass_seeds": gc, "R_a_filters": ra_filters, "pass": res["pass"]}))
    return write("evaluate", res)


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("checks")
    j = sub.add_parser("job")
    j.add_argument("--seed", type=int, required=True)
    j.add_argument("--scale", type=float, default=1.0)
    e = sub.add_parser("evaluate")
    e.add_argument("--r6a-dir", default=str(ROOT / "results" / "d37_r6_cloud" / "results" / "d37_r6"))
    a = ap.parse_args(argv)
    if a.cmd == "evaluate":
        return 0 if evaluate(a.r6a_dir)["pass"] else 1
    A.below_normal()
    if a.cmd == "checks":
        return 0 if checks()["pass"] else 1
    run_job(a.seed, a.scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
