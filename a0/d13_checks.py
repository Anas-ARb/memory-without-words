"""D13 build checks (plan section 5, step 3), PC only, Below Normal. No recall score. Reads only the rates of the D4b
48-day run file and only the G1 records of the A0b file w12_s101_plastoff.json.

    python -m a0.d13_checks [a b c d e f]
"""
from __future__ import annotations

import json
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import circuit as C, run as R, world as W  # noqa: E402
from cpm.circuit_d13 import D13Circuit, _kernel_d13  # noqa: E402
from a0 import d13 as D, runner as A  # noqa: E402

D4B_RUN = Path(__file__).resolve().parents[1] / ("results/pipeline_check/w1_s101_main_d4b.json")
A0B_PLASTOFF = Path(__file__).resolve().parents[1] / ("results/a0b_cloud/results/a0b/w12_s101_plastoff.json")
RESULTS, SPEED = [], []


def check(name, ok, **info):
    RESULTS.append({"check": name, "pass": bool(ok), **info})
    print(("PASS " if ok else "FAIL ") + name + ("  " + json.dumps(info, default=str) if info else ""), flush=True)


def d4b_rates(days):
    d = json.loads(D4B_RUN.read_text(encoding="utf-8"))
    return d["rates"][:days]


class LoopRunner(R.Runner):
    """cpm/run.py's own Runner (D4b's run loop, as tune/d4_stability.py ran it) on the D13 circuit."""
    def __init__(self, world, params, seed):
        super().__init__(world, params, seed, {"sleep": "replay"})
        self.c = D13Circuit(self.enc.n, len(W.GROUPS), params, seed=seed)


def check_a(world):
    t0 = time.time()
    r = LoopRunner(world, C.default_params(), 101)
    out = r.run(Path(tempfile.mkdtemp()) / "a.json", days=2)
    SPEED.append(("switch off, D4b loop days 1-2", out["sim_s"], time.time() - t0))
    ref = d4b_rates(2)
    same = out["rates"] == ref
    check("(a) switch off: cpm/run.py's loop on the D13 circuit reproduces D4b days 1 and 2 bit for bit (every rate "
          "field)", same and not r.c.d13,
          ca3=[x["ca3"] for x in out["rates"]], ca3i=[x["ca3i"] for x in out["rates"]],
          d4b_ca3=[x["ca3"] for x in ref], d4b_ca3i=[x["ca3i"] for x in ref])


def check_c(world, params13):
    t0 = time.time()
    r = LoopRunner(world, params13, 101)
    out = r.run(Path(tempfile.mkdtemp()) / "c.json", days=1)
    SPEED.append(("switch on, day 1", out["sim_s"], time.time() - t0))
    ref = d4b_rates(1)
    theta_keys = {"theta_mean", "theta_sd", "theta_min", "theta_max", "theta_at_lo", "theta_at_hi", "theta_at_bound"}
    strip = lambda row: {k: v for k, v in row.items() if k not in theta_keys}  # noqa: E731
    check("(c) switch on: day 1 equals D4b day 1 bit for bit (every rate, weight, bin and 1 s field; the theta "
          "fields, written after the end-of-day update, are 0 because theta is retired)",
          strip(out["rates"][0]) == strip(ref[0]) and r.c.d13 and not np.any(r.c.theta)
          and np.array_equal(r.c.w[r.c.inh4], r.c.w0[r.c.inh4]),
          ca3=out["rates"][0]["ca3"], ca3i=out["rates"][0]["ca3i"], n_set4=int(r.c.inh4.sum()))


def check_b(params13):
    world = W.build(12)
    from a0.worlds import check_hash
    check_hash(12, world)
    t0 = time.time()
    r = D.D13Runner(world, params13, 101, "plastoff")
    r.battery = lambda L: None                           # G1 records only
    res = r.run_a0(Path(tempfile.mkdtemp()) / "b.json")
    SPEED.append(("switch on, plasticity off, days 1-5", res["sim_s"], time.time() - t0))
    ref = json.loads(A0B_PLASTOFF.read_text(encoding="utf-8"))["a0"]["g1"]
    mine = json.loads(json.dumps(res["a0"]["g1"]))       # same JSON round trip as the stored file
    diff = [g["day"] for g, h in zip(mine, ref) if g != h]
    check("(b) plasticity off with the switch on: the days 1 to 5 G1 records equal A0b w12_s101_plastoff exactly",
          len(mine) == len(ref) == 5 and not diff and np.array_equal(r.c.w, r.c.w0), days_differing=diff,
          ca3_cue_min=[g["ca3_cue_min"] for g in mine])


def harness(r_i, r, r0, T_s, w_start=3.0, wmin=-1e9, wmax=1e9, seed=5):
    """Two Poisson cells: cell 0 (the CA3i role, pre) at r_i Hz, cell 1 (the CA3 role, post) at r Hz, one set-4
    synapse 0 -> 1; returns the weight change."""
    N = 2
    n = int(round(T_s * 1000.0 / C.DT))
    V, Ie, Ii, ref = np.zeros(N), np.zeros(N), np.zeros(N), np.zeros(N)
    tau, ref_t = np.full(N, 20.0), np.zeros(N)
    inhib, is_input = np.zeros(N, np.bool_), np.ones(N, np.bool_)
    rates = np.array([r_i, r], float)
    ev = np.zeros(N)
    ptr = np.array([0, 1, 1], np.int64)
    post, pre = np.array([1], np.int32), np.array([0], np.int32)
    w = np.array([w_start])
    kind, plastic, enabled = np.array([1], np.int8), np.array([0], np.int8), np.ones(1, np.bool_)
    pl_ptr, pl_idx = np.zeros(N + 1, np.int64), np.zeros(0, np.int64)
    xpre, ypost, counts = np.zeros(N), np.zeros(N), np.zeros(N, np.int64)
    inh4 = np.ones(1, np.bool_)
    i4_ptr, i4_idx = np.array([0, 0, 1], np.int64), np.array([0], np.int64)
    alpha = np.array([0.0, 2 * r0 * 0.020])
    _kernel_d13(n, V, Ie, Ii, ref, tau, ref_t, inhib, is_input, rates, ev, ptr, post, w, kind, plastic, enabled,
                pl_ptr, pl_idx, pre, xpre, ypost, counts, np.zeros(N), -50.0, -62.0, 5.0, 8.0, 0.0, C.DT,
                True, 0.02, 0.021, 20.0, 20.0, np.array([6.0]), 1.0, seed, np.zeros((0, 0), np.bool_), 10, 80.0,
                np.full(N, -1, np.int8), np.zeros((0, 4), np.int64), 4000, np.zeros(0, np.int64),
                np.zeros(0, np.int64), 1200, 0, inh4, i4_ptr, i4_idx, alpha, 0.0616, wmin, wmax)
    return float(w[0] - w_start), counts / T_s


def check_d():
    eta, tau = 0.0616, 0.020
    rows = []
    ok = True
    for r_i, r, r0 in ((10.0, 5.0, 3.0), (10.0, 1.0, 3.0), (20.0, 3.0, 3.0), (5.0, 8.0, 2.0)):
        dw, rates = harness(r_i, r, r0, 400.0)
        pred = 2 * eta * rates[0] * tau * (rates[1] - r0) * 400.0         # with the realised rates
        pred_nom = 2 * eta * r_i * tau * (r - r0) * 400.0
        sd = 2 * eta * np.sqrt(r_i * r * 400.0 * 2 * tau) + 1e-9           # rough noise scale of the drift
        good = abs(dw - pred) <= max(0.05 * abs(pred), 4 * sd)
        if r != r0:
            good = good and np.sign(dw) == np.sign(r - r0)
        ok = ok and good
        rows.append({"r_I": r_i, "r": r, "r0": r0, "dw_400s_mV": round(dw, 3), "predicted": round(pred, 3),
                     "predicted_nominal": round(pred_nom, 3)})
    check("(d) 2-cell harness: the Vogels drift has the sign of (r - r0) and the size 2 eta r_I tau (r - r0)", ok,
          rows=rows)


def check_e_f(params13):
    world = W.build(1)
    t0 = time.time()
    r = D.D13Runner(world, params13, 101, "main")
    snaps = []
    real_sleep = r._sleep

    def sleep_spy(day):
        before = r.c.w[r.c.inh4].copy()
        out = real_sleep(day)
        snaps.append((day, before, r.c.w[r.c.inh4].copy()))
        return out
    r._sleep = sleep_spy
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    w4_days = []
    for day in (1, 2, 3):
        s_start = r.sim_s
        r._live_day(day, by_day)
        r._guard_cues(day)
        r._day_probes(day)
        w4_days.append(r.c.w[r.c.inh4].copy())
        if day == 2:
            total_ms = r.sim_s * 1000.0
    SPEED.append(("switch on, main, days 1-3 (set 4 active on day 3)", r.sim_s, time.time() - t0))
    w0_4 = r.c.w0[r.c.inh4]
    sleep_unchanged = all(np.array_equal(b, a) for _, b, a in snaps)
    d12_unchanged = np.array_equal(w4_days[0], w0_4) and np.array_equal(w4_days[1], w0_4)
    d3_changed = int(np.sum(w4_days[2] != w0_4))
    w4 = r.c.w[r.c.inh4]
    check("(e) set 4: unchanged on days 1 and 2 and in every sleep (gain 0), changed in day 3 waking time, inside "
          "[0, 15] mV", sleep_unchanged and d12_unchanged and d3_changed > 0 and w4.min() >= 0.0 and w4.max() <= 15.0,
          n_sleeps=len(snaps), n_changed_day3=d3_changed, n_set4=int(len(w4)), w4_mean=round(float(w4.mean()), 4),
          w4_min=round(float(w4.min()), 4), w4_max=round(float(w4.max()), 4))
    r0 = r.out["d13"]["r0"]
    expected = total_ms - 2 * (1000.0 + R.SLEEP_MS) - 2 * 25 * R.CUE_MS          # days 1 and 2 have no day probes
    check("(e) r0 covers only waking plastic time: days 1 and 2 total minus 2 sleeps (1 s settle + 20 s) minus the "
          "50 guard cues equals the r0 window", abs(r0["waking_ms_days_1_2"] - expected) < 1e-6
          and r0["sleep_ms_days_1_2"] == 2000.0,
          waking_ms=r0["waking_ms_days_1_2"], expected_ms=expected, r0_mean_hz=round(r0["mean_hz"], 4),
          r0_frac_zero=round(r0["frac_zero"], 4))
    # bounds in the harness
    up, _ = harness(10.0, 20.0, 0.5, 200.0, w_start=14.9, wmin=0.0, wmax=15.0)
    dn, _ = harness(10.0, 0.0, 5.0, 200.0, w_start=0.1, wmin=0.0, wmax=15.0)
    check("(e) set-4 clip: a weight driven up stops exactly at 15 mV, driven down stops exactly at 0",
          abs(14.9 + up - 15.0) < 1e-12 and abs(0.1 + dn) < 1e-12, end_up=14.9 + up, end_down=0.1 + dn)
    # sum conservation of sets 1 to 3 within 1e-9 in a D13 window
    c = r.c
    rec = {}
    real_h = c.homeostasis

    def spy():
        before = c._plastic_sums().copy()
        real_h()
        rec["before"], rec["after"] = before, c._plastic_sums().copy()
    c.homeostasis = spy
    c.set4_gain = 1.0
    c.set_place(r.R[3])
    c.run(2000.0, plastic=True)
    c.set_place(None)
    c.homeostasis = real_h
    b, a, tg = rec["before"], rec["after"], c.target
    m = tg > 0
    pm = c.plastic > 0
    lo = np.zeros_like(tg, bool)
    np.logical_or.at(lo, (c.post[pm], c.plastic[pm]), (c.w[pm] <= 0.0) | (c.w[pm] >= c.wcap[pm] - 1e-12))
    free = m & ~lo
    want = b + 0.5 * (tg - b)
    dev = float(np.max(np.abs(a[free] - want[free])))
    check("(e) sum conservation of sets 1 to 3 unchanged by D13: after a plastic window every unclipped (cell, set) "
          "sum is halfway to its start target within 1e-9; set 4 is outside sets 1 to 3",
          dev <= 1e-9 and not np.any(c.plastic[c.inh4]), max_dev=dev, n_cell_sets=int(free.sum()))
    # probe hashes and L1 (freeze the day-3 state)
    r._freeze(3, False)
    w_fz = c.w.copy()
    r._probe(place=2, tag="chk", extra={"day": 3})
    r._probe(groups=[1], tag="chk", extra={"day": 3})
    check("(e) probe hashes unchanged (the hash includes set 4, alpha and the gain)",
          r.state_hash() == r.frozen and np.array_equal(c.w, w_fz))
    r._enter("L1")
    l1 = np.array_equal(c.w[c.inh4], c.w0[c.inh4]) and np.all(c.w[c.inh4] == 3.0) and \
        np.array_equal(c.w[~c.inh4], w_fz[~c.inh4]) and not np.any(c.theta)
    h_l1 = r.expect
    r._leave("L1")
    r._enter("L0")
    l0 = np.array_equal(c.w[c.plastic > 0], c.w0[c.plastic > 0]) and np.array_equal(c.w[c.inh4], w_fz[c.inh4])
    r._leave("L0")
    check("(f) L1 resets set 4 to exactly 3.0 mV and nothing else; L0 resets sets 1 to 3 and keeps set 4; leaving "
          "restores the frozen hash", l1 and l0 and h_l1 != r.frozen and r.state_hash() == r.frozen
          and np.array_equal(c.w, w_fz), n_set4_moved_before_L1=int(np.sum(w_fz[c.inh4] != 3.0)))


D13_SMOKE = ROOT / "results" / "d13" / "d8b96d7205117171c08145e6f4058045b4fd4405c0235ff996eed627d5948c31"
A0B_MAIN = Path(__file__).resolve().parents[1] / ("results/a0b_cloud/results/a0b/w12_s101_main.json")


def check_g(params13):
    """D13b: seed 101, days 1 to 4, run with the edited a0/d13.py, equals the D13 smoke in every stored field. The D13
    smoke files store no per-day state hash, so the comparison is every field they do store (each day's rates, every
    probe record with its CA3, CA1, DG and event vectors, templates, sleep records, ensembles, G1 records, r0 summary,
    the item-6 daily reports); the new per-cell fields are D13b's additions."""
    ref = json.loads((D13_SMOKE / "smoke_w1_s101.json").read_text(encoding="utf-8"))
    t0 = time.time()
    r = D.D13Runner(W.build(1), params13, 101, "main")
    new = json.loads(json.dumps(r.run_lived(Path(tempfile.mkdtemp()) / "g.json", 4)))
    SPEED.append(("D13b smoke path, seed 101, days 1-4", new["sim_s"], time.time() - t0))
    diff = [k for k in ("rates", "probes", "templates_ca1", "templates_ca3", "sleep", "ev_ensembles")
            if new.get(k) != ref.get(k)]
    if new["a0"]["g1"] != ref["a0"]["g1"]:
        diff.append("a0.g1")
    if new["d13"].get("r0") != ref["d13"].get("r0"):
        diff.append("d13.r0")
    strip = lambda d: {k: v for k, v in d.items() if k != "per_cell"}  # noqa: E731
    if [strip(x) for x in new["d13"]["daily"]] != ref["d13"]["daily"]:
        diff.append("d13.daily")
    pc = new["d13"]["daily"][3]["per_cell"]
    gates = D.smoke_gates(new)
    check("(g) D13b reproduction: seed 101, days 1 to 4, every stored field equals the D13 smoke (rates, all probe "
          "records, templates, sleep, ensembles, G1, r0, daily reports); per-cell fields present",
          not diff and len(pc["r0_hz"]) == 800 and len(pc["waking_rate_hz"]) == 800
          and len(pc["set4_mean_per_post"]) == 800 and new["d13"]["daily"][0]["per_cell"]["r0_hz"] is None,
          fields_differing=diff, n_probes=len(new["probes"]), ca3=[x["ca3"] for x in new["rates"]],
          ca3i=[x["ca3i"] for x in new["rates"]], d13b_gate_seed101=gates["pass"],
          gate_parts={"a": gates["a_rates_days_3_4"]["pass"], "b": gates["b_day4"],
                      "c": gates["c_cue_mean_day4_vs_day2"]})


def check_h():
    """2373c65 blocker: the scorer takes V from the run file and refuses unless it equals the D10 record's V."""
    from a0 import d11 as D11
    lic = D11.licensed()
    smoke = json.loads((D13_SMOKE / "smoke_w1_s101.json").read_text(encoding="utf-8"))
    try:
        D11.require_run_version(smoke, lic)
        refused = False
    except SystemExit as e:
        refused, msg = True, str(e)
    a0b = json.loads(A0B_MAIN.read_text(encoding="utf-8"))
    try:
        D11.require_run_version(a0b, lic)
        a0b_ok = True
    except SystemExit:
        a0b_ok = False
    check("(h) scorer version check: a D13 run file is refused under the 697c5a79 D10 record; an A0b run file of "
          "that version is accepted", refused and a0b_ok and lic["version"].startswith("697c5a79")
          and lic["readouts"]["ca3_half"], record_version=lic["version"][:12], licensed=lic["readouts"],
          d13_run_version=D11.run_version(smoke)[:12], a0b_run_version=D11.run_version(a0b)[:12],
          refusal=msg if refused else None)


def main(argv=None):
    which = set(argv or sys.argv[1:]) or set("abcdefgh")
    A.below_normal()
    params13, sha = D.load_params()
    print(json.dumps({"d13_params_sha256": sha, "d13_version": D.version()}), flush=True)
    if "d" in which:
        check_d()
    if "a" in which:
        check_a(W.build(1))
    if "c" in which:
        check_c(W.build(1), params13)
    if "e" in which or "f" in which:
        check_e_f(params13)
    if "b" in which:
        check_b(params13)
    if "h" in which:
        check_h()
    if "g" in which:
        check_g(params13)
    for name, sim, wall in SPEED:
        print(f"speed {name}: {sim:.1f} simulated s in {wall:.1f} wall s = {wall / sim:.3f} wall s per simulated s")
    n_fail = sum(not x["pass"] for x in RESULTS)
    print(f"{len(RESULTS) - n_fail} of {len(RESULTS)} D13 checks pass")
    return 1 if n_fail else 0


if __name__ == "__main__":
    sys.exit(main())
