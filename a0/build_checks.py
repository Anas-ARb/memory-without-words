"""A0 build checks on the PC (plan 5.3 step 4). No recall score is read: the checks look at weights, hashes, guard
verdicts and code paths only. Runs on world 1 (the tuning world) at 1% durations where a circuit is needed.

    python -m a0.build_checks
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import tests as T, world as W  # noqa: E402
from a0 import guards as G, runner as A, stats as S  # noqa: E402

RESULTS = []


def check(name, ok, **info):
    RESULTS.append({"check": name, "pass": bool(ok), **info})
    print(("PASS " if ok else "FAIL ") + name + ("  " + json.dumps(info, default=str) if info else ""), flush=True)


def small_runner(world, cond="main", days=2):
    params, _ = A.load_params()
    params = A.apply_time_scale(0.01, params)
    r = A.A0Runner(world, params, 101, cond, freeze_day=days)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    for d in range(1, days + 1):
        r._live_day(d, by_day)
        r._save(d)
    return r


def checks_params():
    p, sha = A.load_params()
    check("D6a parameter file hash and equality with default_params()", sha == A.PARAMS_SHA256, sha256=sha)


def checks_freeze_and_lesions(world):
    r = small_runner(world, "main", days=2)
    c = r.c
    pm = c.plastic > 0
    moved = int(np.sum(c.w[pm] != c.w0[pm]))
    check("learning changed plastic weights (precondition)", moved > 0, n_changed=moved)
    r._freeze(2, False)
    w_frozen, th_frozen = c.w.copy(), c.theta.copy()
    h = r.frozen
    for pid in (0, 5, 11):
        r._probe(place=pid, tag="chk", extra={"day": 2})
    r._probe(place=3, half=1, tag="chk_half", extra={"day": 2})
    r._probe(place=3, lesion="rec", tag="chk_rec", extra={"day": 2})
    r._probe(place=3, lesion="dg", tag="chk_dg", extra={"day": 2})
    r._probe(groups=[2], tag="chk_ev", extra={"day": 2})
    r._baseline(2)
    check("freeze: probes leave weights, theta and hash unchanged",
          np.array_equal(c.w, w_frozen) and np.array_equal(c.theta, th_frozen) and r.state_hash() == h,
          hash_checks=r.n_hash_checks)
    # the hash catches a change
    c.w[np.nonzero(pm)[0][0]] += 1e-9
    try:
        r._probe(place=1, tag="chk_fault")
        caught = False
    except A.HarnessFault:
        caught = True
    c.w[:] = w_frozen
    check("freeze hash: a 1e-9 change of one plastic weight stops the run as a harness fault", caught)
    # L0
    r._enter("L0")
    ok0 = np.array_equal(c.w[pm], c.w0[pm]) and np.array_equal(c.w[~pm], w_frozen[~pm]) and \
        np.array_equal(c.theta, th_frozen) and np.array_equal(c.v_rest, r._held[1])
    r._leave("L0")
    check("L0 resets every plastic weight exactly to w0, keeps fixed weights and theta; leaving restores the frozen hash",
          ok0 and np.array_equal(c.w, w_frozen) and r.state_hash() == h)
    # L2
    r._enter("L2")
    ok2, info = True, {}
    for s in (1, 2, 3):
        m = c.plastic == s
        same_hist = np.array_equal(np.sort(c.w[m]), np.sort(w_frozen[m]))
        same_sum = bool(np.isclose(c.w[m].sum(), w_frozen[m].sum(), rtol=0, atol=1e-9 * m.sum()))
        n_moved = int(np.sum(c.w[m] != w_frozen[m]))
        ok2 = ok2 and same_hist and same_sum and n_moved > 0
        info[f"set{s}"] = {"sorted_equal": bool(same_hist), "sum_equal": same_sum, "n_moved": n_moved,
                           "n": int(m.sum())}
    ok2 = ok2 and np.array_equal(c.w[~pm], w_frozen[~pm]) and np.array_equal(c.theta, th_frozen)
    r._leave("L2")
    check("L2 is a within-set shuffle (each set's histogram and sum kept, fixed weights and theta kept)",
          ok2 and r.state_hash() == h, **info)
    # per-set resets
    okps = True
    for s in (1, 2, 3):
        r._enter(f"L0_s{s}")
        m = c.plastic == s
        okps = okps and np.array_equal(c.w[m], c.w0[m]) and np.array_equal(c.w[~m], w_frozen[~m])
        r._leave(f"L0_s{s}")
    check("L0 per set resets exactly that set", okps and r.state_hash() == h)
    # L1
    r._enter("L1")
    c0, c1 = c.sl["ca3"]
    ok1 = np.array_equal(c.v_rest[c0:c1], c.v_rest0[c0:c1]) and np.array_equal(c.theta, th_frozen) and \
        np.array_equal(c.w, w_frozen)
    r._leave("L1")
    check("L1 sets every CA3 resting level to its base (theta 0 in effect), weights kept; leave restores",
          ok1 and r.state_hash() == h, theta_abs_mean=float(np.abs(th_frozen).mean()))
    r._enter("rec8b")
    okr = not c.enabled[c.rec_ca3].any()
    r._leave("rec8b")
    check("8b on recall: recurrent synapses off in the state, back on after", okr and c.enabled.all())
    # fallback restore
    r2 = small_runner(world, "main", days=2)
    s1 = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in r2.saved.items()}
    r2._live_day(3, {d: [m for m in world["moments"] if m.day == d] for d in (3,)})
    changed = not np.array_equal(r2.c.w, s1["w"])
    r2.saved = s1
    r2._restore_saved()
    check("stop rule: the saved end-of-day state is restored exactly (weights, theta, clock)",
          changed and np.array_equal(r2.c.w, s1["w"]) and np.array_equal(r2.c.theta, s1["theta"])
          and r2.t_last == s1["t_last"])


def checks_plastoff(world):
    r = small_runner(world, "plastoff", days=2)
    r._freeze(2, False)
    a = r.out["a0"]["freeze"]
    check("plasticity-off control: weights equal w0 and theta is 0 at the freeze", a["w_equals_w0"] and a["theta_all_zero"])


def d5_day2_probes():
    """D5 arm A day 2 (results/d5_cloud2/results/d5/arm_A.json, days[1]): every place cue 18.025% CA3 active (one
    clique of 1442 of 8000 PCs; one cue 18.0375%), no cue 18.025%, BC 232.9 Hz, PC 14.99 Hz, clique at about 167 Hz."""
    n = 8000
    cue = [0.18025] * 20 + [0.180375] + [0.18025] * 3
    clique = np.arange(1442)
    probes = []
    for pl, f in enumerate(cue):
        v = np.zeros(n, int)
        v[: int(round(f * n))] = 50                      # 167 Hz x 0.3 s = 50 spikes, the clique
        probes.append({"tag": "place", "place": pl, "ca3": v.tolist(), "dg": [1] * 50 + [0] * 1550,
                       "ev_hz": [0.0] * 9, "lay": {"dg": 0.1, "ca3": 30.19, "ca1": 1.0, "ev": 1.0, "ca3i": 232.9,
                                                    "ca3_gt100": float(np.mean(v / 0.3 > 100))}})
    nc = np.zeros(n, int)
    nc[clique] = 50
    probes.append({"tag": "nocue", "place": None, "ca3": nc.tolist(), "dg": [0] * 1600, "ev_hz": [0.0] * 9,
                   "lay": {"dg": 0.1, "ca3": 30.19, "ca1": 1.0, "ev": 1.0, "ca3i": 232.9, "ca3_gt100": 0.18025}})
    for pl in range(12):
        probes.append(dict(probes[pl], tag="pair_rep"))
    for k in range(100):
        probes.append({"tag": "baseline", "ev_hz": [0.0] * 9, "lay": probes[0]["lay"]})
    return probes, cue


def checks_guards(world):
    probes, cue = d5_day2_probes()
    g2 = G.g2_state(probes, world, freeze_ok=True)
    kinds = sorted({v[0] for v in g2["violations"]})
    check("G2 refuses D5's day-2 state", not g2["pass"], violations=kinds,
          background=g2["background"], selectivity_margin=g2["selectivity"]["margin"])
    check("G2 on D5 day 2: background rule fails (ratio about 1.0, cue minus no-cue about 0 points)",
          not g2["background"]["pass"])
    check("G2 on D5 day 2: selectivity fails (every cue alike)", not g2["selectivity"]["pass"])
    check("G2 on D5 day 2: seizure item fails (BC 232.9 Hz, clique above 100 Hz)", not g2["seizure"]["pass"])
    row = {"dg": 0.1, "dgi": 5.0, "ca3": 14.99, "ca3i": 232.9, "ca1": 1.0, "ca1i": 5.0, "ev": 1.0,
           "max1s_dg": 0.1, "max1s_ca3": 30.226, "max1s_ca1": 1.0, "max1s_ev": 1.0, "silent_win_dg": 0,
           "silent_win_ca3": 0, "silent_win_ca1": 0, "silent_win_ev": 0, "w_min": 0.06, "w_max_ratio": 1.0,
           "w_max_frac": 0.0333, "theta_at_bound": 0.0, "ca3_bin_silent": 0.0}

    class FakeC:
        plastic = np.array([1, 2, 3])
        w = np.array([1.0, 1.0, 1.0])
        wcap = np.array([2.0, 2.0, 2.0])
    gp = [p for p in probes if p["tag"] == "place"]
    gp = [dict(p, ca1=[1]) for p in gp]
    g1 = G.g1_day(row, gp, probes[24], FakeC())
    check("G1 refuses D5's day-2 numbers", not g1["pass"], violations=sorted({str(v[0]) + ":" + str(v[1])
                                                                              if len(v) > 1 and isinstance(v[1], str)
                                                                              else str(v[0]) for v in g1["violations"]}))
    # a healthy D4b-like state must pass G2 (the guard is not refusing everything)
    rng = np.random.default_rng(0)
    ok_probes = []
    for pl in range(24):
        v = np.zeros(800, int)
        v[rng.choice(800, 64, replace=False)] = 2
        ok_probes.append({"tag": "place", "place": pl, "ca3": v.tolist(), "dg": ([1] * 48 + [0] * 1552),
                          "ev_hz": list(rng.random(9)), "lay": {"dg": 0.1, "ca3": 0.8, "ca1": 1.0, "ev": 1.0,
                                                                   "ca3i": 10.0, "ca3_gt100": 0.0}})
    nc = np.zeros(800, int)
    nc[:8] = 1
    ok_probes.append({"tag": "nocue", "place": None, "ca3": nc.tolist(), "dg": [0] * 1600, "ev_hz": [0.0] * 9,
                      "lay": ok_probes[0]["lay"]})
    for pl in range(12):
        ok_probes.append(dict(ok_probes[pl], tag="pair_rep"))
    for k in range(100):
        ok_probes.append({"tag": "baseline", "ev_hz": list(rng.random(9) + 0.5), "lay": ok_probes[0]["lay"]})
    g2ok = G.g2_state(ok_probes, world, freeze_ok=True)
    check("G2 passes a sparse, selective, cue-driven synthetic state", g2ok["pass"], violations=g2ok["violations"])
    check("G2 refuses when the freeze hash is not ok", not G.g2_state(ok_probes, world, freeze_ok=False)["pass"])


def checks_scorer_fix(world):
    tr = T.truth(world)
    home = world["home"]
    gs = W.GROUPS.index("sleep")
    home_sleep_in_log = sum(1 for m in world["moments"] if m.place == home and "sleep" in m.events)
    other_sleep = sorted({m.place for m in world["moments"] if "sleep" in m.events and m.place != home})
    ok = (home, gs) not in tr and all((pl, gs) in tr for pl in other_sleep)
    fake = {"probes": [{"tag": "place", "day": 40, "place": pl, "t": 40 * W.DAY, "ev_hz": [0.0] * 9} for pl in range(24)]
            + [{"tag": "baseline", "day": 40, "ev_hz": [0.0] * 9}]}
    rows = T.recall_by_place(world, fake)
    no_row = not any(r["place"] == home and r["g"] == gs for r in rows)
    check("D7: truth() leaves out (home, sleep) and keeps designed sleep items elsewhere; no scored row for it",
          ok and no_row and len(rows) == 24 * 9 - 1, home_sleep_moments_in_log=home_sleep_in_log,
          designed_sleep_places_elsewhere=other_sleep, n_rows=len(rows))


def checks_stats():
    rng = np.random.default_rng(1)
    same = {(w, s): (list(x), list(x)) for w in range(5) for s in range(5)
            for x in [rng.integers(0, 2, 19)]}
    sf = S.sign_flip(same, n=2000)
    big = {(w, s): (list(np.ones(19)), list((rng.random(19) < 0.1).astype(float))) for w in range(5) for s in range(5)}
    sb, bb = S.sign_flip(big, n=2000), S.hier_boot(big, n=2000)
    check("statistics: identical vectors give T 0 and p 1; a large effect gives p < 0.001 and a CI around T",
          sf["T"] == 0.0 and sf["p"] == 1.0 and sb["p"] < 0.001 and bb["ci95"][0] <= sb["T"] <= bb["ci95"][1],
          big_T=round(sb["T"], 3), big_ci=[round(x, 3) for x in bb["ci95"]])
    mc = S.mcnemar_by_world(big)
    check("statistics: exact McNemar per world runs on item x seed pairs", all(v["p"] < 1e-6 for v in mc.values()),
          n_pairs=mc["0"]["n_pairs"])


def dry_scorer(dry_dir: Path):
    """Code-path check of the scorer on the 1% dry-run outputs (3 ms read windows: their numbers mean nothing and are
    not printed). Copies seed 101's files to seeds 102 to 105 in a fresh scratch folder, runs the world-1 pipeline
    scorer (real G2: it must stop), then the full report with G2 forced to pass so that every recall, statistics and
    sensitivity path runs (pass_d6f is left as measured, so the D6f column differs)."""
    import shutil
    import time as _t
    from a0 import score as SC
    root = dry_dir / f"score_check_{int(_t.time())}"
    root.mkdir(parents=True, exist_ok=False)
    for cond in ("main", "plastoff"):
        for s in (101, 102, 103, 104, 105):
            shutil.copyfile(dry_dir / f"w1_s101_{cond}.json", root / f"w1_s{s}_{cond}.json")
    for cond in ("shuffle", "evoff1"):
        shutil.copyfile(dry_dir / f"w1_s101_{cond}.json", root / f"w1_s101_{cond}.json")
    pipe = SC.pipeline(root)
    sd = root / "sealed"
    sealed = (sd / "w1_recall_a0b.sealed.json").exists() and (sd / "w1_recall_a0b.sealed.sha256").exists()
    check("dry scorer: world-1 pipeline runs, G2 refuses the 3 ms dry windows, stop flag set, recall sealed in the new "
          "A0b file", pipe["stop_before_a0_worlds"] and sealed,
          g2_main={k: v["pass"] for k, v in pipe["runs"]["main"]["g2"].items()})
    try:
        SC.pipeline(root)
        refused = False
    except SystemExit:
        refused = True
    check("A0b item 7: a sealed file is never overwritten (a second pipeline scoring is refused)", refused)
    real = G.g2_state

    def forced(probes, world, freeze_ok, rule="d6f"):
        g = real(probes, world, freeze_ok, rule)
        g["pass"] = True
        return g
    G.g2_state = forced
    from a0 import d11 as D11
    real_live = D11.liveness

    def forced_live(probes, world, templates=None):         # 3 ms dry readouts are dead; force them alive here
        lv = real_live(probes, world, templates)
        for x in lv.values():
            if x["alive"] is not None:
                x["alive"] = True
        return lv
    D11.liveness = forced_live
    try:
        rep = SC.report([1], root, dry_check=True)
    finally:
        G.g2_state = real
        D11.liveness = real_live
    need = {"A0-1a", "A0-1b", "A0-1c", "A0-1d", "A0-1e", "A0-1f", "A0-2a", "A0-2b", "A0-4a", "A0-4b", "A0-L0", "A0-L2",
            "A0-8b"}
    pooled_ok = rep["rules"]["A0-1c"]["pooled"]["sign_flip"]["n_draws"] == S.N_DRAWS and \
        "ci95" in rep["rules"]["A0-1c"]["pooled"]["bootstrap"]
    w = rep["worlds"][0]
    check("dry scorer: the full report runs every rule, the pooled statistics (10,000 draws) and the core verdict",
          need <= set(rep["rules"]) and pooled_ok and "core_pass" in rep["core"] and w["t8c"] is not None
          and w["shuffle"] is not None, n_rules=len(rep["rules"]), n_values=len(w["value"]))
    md = (root / "a0_report.md").read_text(encoding="utf-8")
    sens = rep["sensitivity_d6f"]
    check("A0b item 6: the report carries the D6f column, the D6f core verdict and the attempt-1 record",
          "not shown under the D6f per-cue rule" in md and "core_under_d6f" in sens and SC.ATTEMPT1 in md
          and ("THE RESULT DEPENDS ON A0b" in md) == sens["verdicts_differ"] and "L1 claim wording" in md,
          verdicts_differ=sens["verdicts_differ"],
          n_states_not_shown_under_d6f_only=sum(len(v) if isinstance(v, list) else 1
                                                for v in sens["not_shown_under_d6f_only"]["1"].values()))


def checks_pairing(dry_dir: Path):
    """A0b item 5 on the dry runs: a main frozen at L 4 (forced day-5 G1 failure) and its plasticity-off control run
    with --pair-with; a control without --pair-with is refused in a non-dry run; an unstable main has no pair."""
    m = json.loads((dry_dir / "fallback_w1_s101_main.json").read_text(encoding="utf-8"))["a0"]
    c = json.loads((dry_dir / "fallback_w1_s101_plastoff.json").read_text(encoding="utf-8"))["a0"]
    days_c = {g["day"]: g.get("reported_only", False) for g in c["g1"]}
    check("A0b item 5: control frozen at its main's fallback L from its saved end-of-day L state; later days reported only",
          m["freeze"]["L"] == 4 and m["status"] == "complete_fallback_L4" and c["freeze"]["L"] == 4
          and c["status"] == "complete_paired_L4" and c["pair_L_matches"] and days_c == {1: False, 2: False, 3: False,
                                                                                        4: False, 5: True},
          main=m["status"], control=c["status"], control_days_reported_only=days_c)
    for cond in ("shuffle", "evoff1"):
        x = json.loads((dry_dir / f"fallback_w1_s101_{cond}.json").read_text(encoding="utf-8"))["a0"]
        check(f"A0b item 5: {cond} follows the main run's L", x["freeze"]["L"] == 4 and x["pair_L_matches"],
              status=x["status"])
    try:
        A.main(["--world", "1", "--seed", "101", "--cond", "plastoff", "--out", str(dry_dir / "never.json")])
        refused = False
    except SystemExit as e:
        refused = "pair-with" in str(e)
    check("A0b item 5: a non-dry control run without --pair-with is refused", refused)
    bad = dry_dir / "unstable_main_stub.json"
    bad.write_text(json.dumps({"a0": {"cond_name": "main", "world": 1, "circuit_seed": 101,
                                      "status": "unstable_during_learning_day2"}}), encoding="utf-8")
    try:
        A.paired_main_L(bad, 1, 101)
        ok = False
    except SystemExit:
        ok = True
    check("A0b item 5: a control whose main stopped as unstable is not run", ok)


def checks_a0b_rules(world):
    """A0b items 1, 2, 3, 4 and 6 on synthetic and attempt-1 guard data (guard records only, no recall field)."""
    from a0 import score as SC

    def fr(vals):
        return {i: v for i, v in enumerate(vals)}
    ok1 = G.cue_item(fr([0.04] + [0.072] * 23), "a0b")["pass"] and not G.cue_item(fr([0.04] + [0.072] * 23), "d6f")["pass"]
    ok2 = not G.cue_item(fr([0.029] + [0.08] * 23), "a0b")["pass"]
    ok3 = not G.cue_item(fr([0.031] * 12 + [0.068] * 12), "a0b")["pass"]       # mean 4.95% < 5%
    ok4 = not G.cue_item(fr([0.31] + [0.08] * 23), "a0b")["pass"]
    check("A0b item 1: per-cue band 3% to 30% with the mean 5% to 30% (4% cue with mean 7% passes; 2.9% cue, mean "
          "4.95% or a 31% cue fail); D6f's 5% floor refuses the 4% cue", ok1 and ok2 and ok3 and ok4)
    gp = []
    for pl in range(24):
        v = np.zeros(800, int)
        v[: (32 if pl == 0 else 58)] = 1                                        # cue 0 at 4.0%, the rest 7.25%
        gp.append({"tag": "guard_place", "place": pl, "ca3": v.tolist(), "dg": [1] * 40 + [0] * 1560, "ca1": [1],
                   "lay": {"ca3_gt100": 0.0}})
    nc = {"tag": "guard_nocue", "place": None, "ca3": [0] * 800}
    row = {"dg": 0.1, "dgi": 2.0, "ca3": 0.5, "ca3i": 10.0, "ca1": 0.7, "ca1i": 10.0, "ev": 1.0, "max1s_dg": 0.2,
           "max1s_ca3": 1.0, "max1s_ca1": 1.0, "max1s_ev": 5.0, "silent_win_dg": 0, "silent_win_ca3": 0,
           "silent_win_ca1": 0, "silent_win_ev": 0, "w_min": 0.0, "w_max_ratio": 1.0, "w_max_frac": 0.0,
           "theta_at_bound": 0.0, "ca3_bin_silent": 0.1}

    class FakeC:
        plastic = np.array([1, 2, 3])
        w = np.array([1.0, 1.0, 1.0])
        wcap = np.array([2.0, 2.0, 2.0])
    g1 = G.g1_day(row, gp, nc, FakeC())
    check("A0b item 1: G1 passes a day whose weakest cue is 4.0% (mean 7.1%); the frozen test 7 per-cue reading is "
          "reported with that cue outside, and D6f's reading fails",
          g1["pass"] and not g1["pass_d6f"] and g1["t7_per_cue"]["cues_outside"] == [0],
          t7_outside=g1["t7_per_cue"]["cues_outside"], mean=round(g1["ca3_cue_mean"], 4))
    roles = {(c, s): G.cue_rule(c, s) for c, s in [("main", "intact"), ("main", "L1"), ("main", "L0"), ("main", "L2"),
                                                     ("main", "L0_s1"), ("main", "L0_s2"), ("main", "L0_s3"),
                                                     ("main", "rec8b"), ("plastoff", "intact"), ("shuffle", "intact"),
                                                     ("evoff1", "intact")]}
    want = {k: ("a0b" if k in (("main", "intact"), ("main", "L1")) else "d6f") for k in roles}
    check("A0b item 2: main intact and L1 use the 3% band with the 5% mean; control, L0, L2, per-set resets and 8b "
          "keep D6f's band (shuffle and 8c also D6f, not named by A0b)", roles == want)

    # item 3 on attempt 1's world-1 guard data (A0 attempt 1, cloud): guard records only
    a1 = Path(__file__).resolve().parents[1] / ("results/a0_cloud/results/a0")
    gj = json.loads((a1 / "w1_pipeline_guards.json").read_text(encoding="utf-8"))
    g1rec = {c: json.loads((a1 / f"w1_s101_{c}.json").read_text(encoding="utf-8"))["a0"]["g1"]
             for c in ("main", "plastoff")}

    def rebuilt(cond, rule_mode):
        old = gj["runs"][cond]
        days = []
        for g in g1rec[cond]:
            other = [v for v in g["violations"] if v[0] != "ca3_cue_outside"]
            a0b = G.cue_item(g["ca3_cue"], "a0b")
            days.append({"day": g["day"], "pass": (not other and a0b["pass"]), "pass_d6f": g["pass"]})
        g2 = {}
        for st, r in old["g2"].items():
            other = [v for v in r["violations"] if v[0] != "ca3_cue_outside"]
            cue = G.cue_item(r["ca3_cue"], G.cue_rule(cond, st))
            g2[st] = {"pass": not other and cue["pass"], "pass_d6f": r["pass"], "violations": other,
                      "other_violations": other, "ca3_cue_d6f": G.cue_item(r["ca3_cue"], "d6f")}
        fail = SC.first_fail(days, "pass")
        L = old["L"] if rule_mode == "d6f" else (5 if fail is None else fail - 1)
        return {"status": "complete", "L": L, "g1_pass_days": [d["pass"] for d in days],
                "g1_pass_days_d6f": [d["pass_d6f"] for d in days], "g2": g2}
    da = SC.pipeline_decision(rebuilt("main", "a0b"), rebuilt("plastoff", "a0b"), "a0b")
    dd = SC.pipeline_decision(rebuilt("main", "d6f"), rebuilt("plastoff", "d6f"), "d6f")
    check("A0b item 3 on attempt 1's world-1 guard data: the pipeline does NOT stop under A0b (L1 reported as not "
          "shown only if it failed) and DOES stop under the original D6f rule",
          (not da["stop"]) and dd["stop"], a0b_reasons=da["reasons"], a0b_reported=da["reported_not_shown"],
          d6f_reasons=dd["reasons"])
    gm = rebuilt("main", "a0b")
    gm["g2"]["L1"]["pass"] = False
    gm["g2"]["rec8b"]["pass"] = False
    d2 = SC.pipeline_decision(gm, rebuilt("plastoff", "a0b"), "a0b")
    gm2 = rebuilt("main", "a0b")
    gm2["g2"]["L2"]["pass"] = False
    d3 = SC.pipeline_decision(gm2, rebuilt("plastoff", "a0b"), "a0b")
    gc = rebuilt("plastoff", "a0b")
    gc["g1_pass_days"][4] = False
    d4 = SC.pipeline_decision(rebuilt("main", "a0b"), gc, "a0b")
    gc2 = rebuilt("plastoff", "a0b")
    gc2["L"] = 4
    d5 = SC.pipeline_decision(rebuilt("main", "a0b"), gc2, "a0b")
    check("A0b item 3: G2 failing in L1 or 8b is reported, not a stop; G2 failing in L2, a control G1 failure or a "
          "control L unequal to the main's stops", (not d2["stop"]) and len(d2["reported_not_shown"]) == 2
          and d3["stop"] and d4["stop"] and d5["stop"])
    # item 6 helpers
    g = {"status": "complete", "g1_fail_day": None, "g1_first_fail_d6f": None,
         "g2": {"intact": {"pass": True, "pass_d6f": True}, "L1": {"pass": True, "pass_d6f": False}}}
    g_run = dict(g, g1_first_fail_d6f=5)
    ns = SC.not_shown_d6f_only({(101, "main"): g, (102, "main"): g_run})
    check("A0b item 6: a state shown under A0b but refused by D6f's per-cue rule, and a run D6f would have frozen at "
          "another L, are listed as not shown under D6f", ns == {"101_main": ["L1"], "102_main":
                                                                    "run (D6f would have frozen it at another L)"},
          listed=ns)
    # item 4 wordings

    def wv(pairs):
        return [{"world": i, "value": {"hit_0-2": h, "L1_hit": l}} for i, (h, l) in enumerate(pairs)]
    w1 = SC.l1_claim(wv([(0.9, 0.85)] * 4 + [(0.9, None)]))["wording"]
    w2 = SC.l1_claim(wv([(0.9, 0.85)] * 3 + [(0.9, 0.7), (0.9, 0.6)]))["wording"]
    w3 = SC.l1_claim(wv([(0.9, 0.85)] * 3 + [(0.9, None), (None, None)]))["wording"]
    check("A0b item 4: the three L1 claim wordings exactly as declared",
          w1 == "stored in synapse strengths" and w2 == "synapses plus intrinsic excitability"
          and w3 == "synapse strengths; the excitability share was not measured", wordings=[w1, w2, w3])
    # item 7 determinism
    log = a1 / "w1_s101_main.log"
    r_ok = SC.determinism(log)
    tmp = ROOT / "results" / "a0_checks" / "w1_log_mutated.log"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    lines = log.read_text(encoding="utf-8").splitlines()
    tmp.write_text("\n".join(x.replace('"ca3": 0.5739208595843913', '"ca3": 0.5739208595843914') for x in lines),
                   encoding="utf-8")
    r_bad = SC.determinism(tmp)
    check("A0b item 7: the determinism check accepts attempt 1's own log and refuses a one-ulp change on day 4",
          r_ok["equal"] and not r_bad["equal"], mismatches=r_bad["mismatches"])
    try:
        import os
        os.environ["A0_RESULTS"] = "results/a0"
        from a0 import paths
        paths.results_dir()
        refused = False
    except SystemExit:
        refused = True
    finally:
        os.environ.pop("A0_RESULTS", None)
    check("A0b item 7: results/a0 (attempt 1) is refused as an output folder", refused)


def checks_d10_d11(world):
    """D10 and D11 build checks (DEVIATIONS.md D10 items 3 and 4, D11 items 1 to 4). Full-duration probes on a fresh
    world-1 circuit at start weights (exactly the plasticity-off frozen weights); no learning; no recall score."""
    import glob
    import tempfile
    from a0 import d11 as D11, positive_control as PC, score as SC
    params, _ = A.load_params()
    r = PC.D10Runner(world, params, 101)
    c = r.c
    c.set_place(None)
    c.set_events([])
    c.run(1000.0, plastic=False)
    r._freeze(5, False)
    r.out["d10"] = {"states": {}}
    ens = [np.asarray(e) for e in c.ev_ca3]
    pa, _ = PC.choose_pairs(101, world, ens, list(range(24)))
    pb, _ = PC.choose_pairs(101, world, ens, list(range(24)))
    O = np.asarray(world["overlap"])
    used_g = [g for rd in pa for g in (rd["G"], rd["Gc"])]
    used_p = [p for rd in pa for p in (rd["P"], rd["Pc"], rd["Q"], rd["Qc"])]
    check("D10 item 4: pair choice by default_rng(30030 + seed) is reproducible, 3 rounds, groups and places unused "
          "before, ensembles disjoint, overlaps at most 0.30",
          pa == pb and len(pa) == 3 and len(set(used_g)) == 6 and len(set(used_p)) == 12
          and all(not set(ens[rd["G"]].tolist()) & set(ens[rd["Gc"]].tolist()) and O[rd["P"], rd["Pc"]] <= 0.30
                  and O[rd["Q"], rd["Qc"]] <= 0.30 for rd in pa),
          rounds=[{k: rd[k] for k in ("G", "Gc", "P", "Pc", "Q", "Qc", "draws")} for rd in pa])
    rd = pa[0]
    maps = {}
    for pl in (rd["P"], rd["Pc"], rd["Q"], rd["Qc"]):
        hits = np.zeros(800, int)
        for k in range(3):
            hits += np.asarray(r._probe(place=pl, tag="map", extra={"day": 5, "k": k})["ca3"]) >= 1
        maps[pl] = np.nonzero(hits >= 2)[0]
    planted, protected, cnt, planted_c, protected_c, cnt_c = r.round_sets(rd, maps)
    w0, wcap, pm = c.w0.copy(), c.wcap, c.plastic > 0
    frozen = r.frozen

    def sums(wv):
        out = np.zeros((c.N, 4))
        np.add.at(out, (c.post[pm], c.plastic[pm]), wv[pm])
        return out

    def plant_check(name, pmask, kmask, counts):
        before = c.w.copy()
        r._enter_state(name, lambda: {"plant": PC.plant(c, pmask, kmask)})
        info = r.out["d10"]["states"][name]["plant"]
        eff = pmask & ~kmask
        touched = np.zeros((c.N, 4), bool)
        touched[c.post[eff], c.plastic[eff]] = True
        syn_touched = touched[c.post, c.plastic] & pm
        s_now, s_tgt = sums(c.w), c.target
        dev = float(np.max(np.abs(s_now[touched] - s_tgt[touched]))) if touched.any() else 0.0
        ok = (np.all(c.w[eff] == wcap[eff]) and np.array_equal(c.w[kmask], w0[kmask])
              and np.array_equal(c.w[c.plastic == 2], w0[c.plastic == 2]) and dev <= 1e-9
              and np.array_equal(c.w[~syn_touched], before[~syn_touched])
              and np.array_equal(c.w[~pm], w0[~pm]) and info["frac_plastic_at_cap"] <= 0.20
              and r.expect != frozen and info["n_cells_over_target"] == 0)
        h0 = r.expect
        r._probe(place=rd["P"], tag="chk", extra={"day": 5})
        ok_hash = r.state_hash() == h0
        r._leave_state()
        ok_leave = np.array_equal(c.w, w0) and r.state_hash() == frozen
        check(f"D10 item 3: {name} plant exact (planted at cap, each touched cell's set sum at its start target, "
              "untouched synapses unchanged, control and set 2 at w0, at most 20% at cap); own hash, unchanged by a "
              "probe; leaving restores w0 and the frozen hash", ok and ok_hash and ok_leave,
              **counts, n_planted=info["n_planted"], conflicts_kept_at_w0=info["n_conflict_kept_at_w0"],
              n_cells_set_touched=info["n_cells_set_touched"], max_sum_dev=dev,
              frac_at_cap=round(info["frac_plastic_at_cap"], 6))
    plant_check("chk_AB", planted, protected, cnt)
    plant_check("chk_C", planted_c, protected_c, cnt_c)
    r._enter_state("chk_AB_L0", lambda: (PC.plant(c, planted, protected), c.w.__setitem__(pm, c.w0[pm]),
                                         {"l0": True})[-1])
    ok_l0 = np.array_equal(c.w, c.w0)
    h_l0 = r.expect
    r._leave_state()
    check("D10 item 3: L0 restores every weight to w0 exactly; its own hash (equal to the frozen hash, as the frozen "
          "plasticity-off state is w0)", ok_l0 and h_l0 == frozen, l0_hash=h_l0[:12])
    # D11 item 3: no-answer rule
    tm = {0: [1, 0, 0, 2, 0], 1: [0, 3, 1, 0, 0], 2: [1, 0, 0, 2, 0]}
    na = [T.decode_ca1([0] * 5, tm), T.decode_ca1([2] * 5, tm), T.decode_ca1([1, 0, 0, 2, 0], tm),
          T.decode_ca1([0, 3, 1, 0, 0], tm)]
    fake = {"templates_ca1": {str(k): {"v": v} for k, v in tm.items()},
            "probes": [{"tag": "event", "groups": [2], "t": 3 * W.DAY, "ca1": v}
                       for v in ([0] * 5, [2] * 5, [1, 0, 0, 2, 0], [0, 3, 1, 0, 0])]}
    t2 = T.t2(world, fake)
    check("D11 item 3: an all-zero CA1 vector, a zero-variance vector and a tie give no answer (counted wrong); a "
          "unique best gives its place", na == [None, None, None, 1] and t2["no_answer_frac"] == 0.75,
          decoded=na, t2_no_answer=t2["no_answer_frac"])
    # D11 items 1 and 2: the licence
    v = D11.version()
    lic0 = D11.licensed(v, Path(tempfile.mkdtemp(prefix="d11_none_")))   # explicitly no record
    base = Path(tempfile.mkdtemp(prefix="d11chk_"))
    (base / v).mkdir()
    (base / v / "d10_record.json").write_text("{not json", encoding="utf-8")
    try:
        D11.licensed(v, base)
        bad_exits = False
    except SystemExit:
        bad_exits = True

    def rec(**kw):
        (base / v / "d10_record.json").write_text(json.dumps({"version": v, "dry_run": False, "arms": {
            "A": {"verdict": "PASS"}, "B": {"verdict": "FAIL"}, "C": {"verdict": "PASS"}}, **kw}), encoding="utf-8")
        return D11.licensed(v, base)
    l_ok = rec()
    l_other = rec(version="0" * 64)
    l_dry = rec(dry_run=True)
    check("D11 items 1 and 2: version hash; no record licenses nothing; a malformed record stops the scorer; another "
          "version or a dry record licenses nothing; a passed arm licenses only its readout",
          not any(lic0["readouts"].values()) and bad_exits and l_ok["readouts"] == {"event_group": True,
                                                                                   "ca1_decoder": False,
                                                                                   "ca3_half": True}
          and not any(l_other["readouts"].values()) and not any(l_dry["readouts"].values()),
          version=v[:12], no_record_reason=lic0["reason"])
    roots = sorted(glob.glob(str(ROOT / "results" / "a0b_dry" / "w12_report_*")))
    if roots:
        real_lic = D11.licensed                   # a D10 record may exist by now: test the no-record case explicitly
        empty = Path(tempfile.mkdtemp(prefix="d11_norecord_"))
        D11.licensed = lambda v=None, base=None: real_lic(v, empty)
        try:
            rep = SC.report([12], Path(roots[-1]), dry_check=False)
        finally:
            D11.licensed = real_lic
        recall_keys = ("hit_0-2", "false", "t2_acc", "t4_r", "L0_hit", "ctrl_hit_0-2", "t1b")
        no_numbers = all(w["value"].get(k) is None for w in rep["worlds"] for k in recall_keys)
        statuses = {k: (r_.get("status") if isinstance(r_, dict) else r_) for k, r_ in rep["rules"].items()}
        check("D11 item 2: without a D10 record the scorer writes the exact \"not scored\" text for every gated rule "
              "and the core verdict, and computes no recall number",
              all(s_ == D11.NOT_SCORED for s_ in statuses.values()) and no_numbers
              and rep["core"]["core_pass"] == D11.NOT_SCORED and rep["core"]["test1"] == D11.NOT_SCORED,
              text=D11.NOT_SCORED, guards_still_computed=rep["core"]["guards_G1_G2"] in (True, False))
    else:
        check("D11 item 2 scorer refusal (needs the A0b dry folder)", False, missing="results/a0b_dry/w12_report_*")
    # D11 item 4 on A0b data (guard records and probe readouts of the A0b runs; no sealed file)
    a0b = Path(__file__).resolve().parents[1] / ("results/a0b_cloud/results/a0b")
    live = {}
    for wd_ in (12, 14, 18, 19, 22):
        for cond in ("main", "plastoff"):
            res = json.loads((a0b / f"w{wd_}_s101_{cond}.json").read_text(encoding="utf-8"))
            wld = W.build(wd_)
            pr = [p for p in res["probes"] if p.get("state") == "intact"]
            lv = D11.liveness(pr, wld, res["templates_ca1"])
            live[f"w{wd_}_{cond}"] = {k: (x["alive"], x.get("n_above", x.get("n_answers", x.get("n_half"))))
                                      for k, x in lv.items()}
            del res
    check("D11 item 4 on A0b's data (seed 101, every world, main and control, intact): the event-group and CA1 "
          "readouts are dead, the CA3 half-cue readout alive",
          all(not v_["event_group"][0] and not v_["ca1_decoder"][0] and v_["ca3_half"][0] for v_ in live.values()),
          liveness=live)


def main():
    if len(sys.argv) > 2 and sys.argv[1] == "--dry-dir":
        d = Path(sys.argv[2])
        dry_scorer(d)
        if (d / "fallback_w1_s101_main.json").exists():
            checks_pairing(d)
        n_fail = sum(not r["pass"] for r in RESULTS)
        print(f"{len(RESULTS) - n_fail} of {len(RESULTS)} dry checks pass")
        return 1 if n_fail else 0
    world = W.build(1)
    checks_params()
    checks_scorer_fix(world)
    checks_guards(world)
    checks_stats()
    checks_d10_d11(world)                 # full-duration probes: before any 1% time scaling in this process
    checks_freeze_and_lesions(world)
    checks_plastoff(world)
    checks_a0b_rules(world)
    n_fail = sum(not r["pass"] for r in RESULTS)
    out = ROOT / "results" / "a0_checks" / "build_checks.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(RESULTS, indent=1, default=str), encoding="utf-8")
    print(f"{len(RESULTS) - n_fail} of {len(RESULTS)} build checks pass")
    return 1 if n_fail else 0


if __name__ == "__main__":
    sys.exit(main())
