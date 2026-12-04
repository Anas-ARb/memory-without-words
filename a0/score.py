"""Stage A0 scorer (DEVIATIONS.md D6 to D6h, D7, A0b). Mechanism only, synthetic data. Not a Stage A result and not
progress on test 7.

Order inside every run: harness status, G1 (stored by the runner), G2 for every state; recall measures are computed
for a state only after its G2 has passed, otherwise they are "not shown". A0b: the per-cue CA3 item by state role
(items 1 and 2), the pipeline gate on core states (item 3), the L1 claim rule (item 4), pairing at the main run's L
(item 5) and the sensitivity column under the original D6f per-cue rule (item 6). World-1 (pipeline) recall goes to a
new sealed file under <results>/sealed/ that no report reads; attempt 1's sealed file is never opened (item 7).

    python -m a0.score pipeline                 # world 1: guards, counts, r-difference spread; recall sealed
    python -m a0.score determinism --log <w1_s101_main.log>   # A0b item 7: days 1 to 4 equal attempt 1's
    python -m a0.score report --worlds 12 14 18 19 22
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import tests as T, world as W  # noqa: E402
from a0 import guards as G, stats as S  # noqa: E402
from a0.count_items import counts_for, oneshot_items, MINIMUMS  # noqa: E402
from a0.paths import results_dir  # noqa: E402
from a0 import d11 as D11  # noqa: E402

RES = results_dir()
SEEDS = (101, 102, 103, 104, 105)
LABEL = "Stage A0. Mechanism only, synthetic data. Not a Stage A result and not progress on test 7."
ATTEMPT1 = ("A0 attempt 1 (as declared in D6 to D6h) STOPPED by D6f on the world-1 pipeline run (world 1, seed 101; G1 "
            "failed on day 5, weakest cue 4.625% < 5%; G2 failed in L1, cues 4, 8, 19 at 4.50%, 4.875%, 4.50%). This "
            "is A0b, attempt 2 (DEVIATIONS.md A0b).")
ATTEMPT1_DAYS = ROOT / "a0" / "attempt1_w1_days.json"
DET_FIELDS = ("sim_s", "ca3_cue_min", "bg", "theta_at_bound", "ca3", "ca3i")
CORE_STATES_PIPELINE = (("main", "intact"), ("plastoff", "intact"), ("main", "L0"), ("main", "L2"))   # A0b item 3


# ---------------------------------------------------------------- loading
def load(world, seed, cond, root=RES):
    p = root / f"w{world}_s{seed}_{cond}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def state_res(res, state):
    return {"probes": [p for p in res["probes"] if p.get("state") == state],
            "templates_ca1": res["templates_ca1"], "templates_ca3": res["templates_ca3"]}


def complete(res) -> bool:
    return res is not None and str(res["a0"]["status"]).startswith("complete")


def first_fail(days, key):
    for g in days:
        if not g.get(key, g["pass"]):
            return g["day"]
    return None


def guards(world, res) -> dict:
    """G1 summary (from the runner) and G2 for every state of a run (per-cue item by role, A0b item 2). No recall.
    Days after a paired control's L are reported only (A0b item 5)."""
    a0 = res["a0"]
    cond = a0.get("cond_name", "main")
    scored = [g for g in a0["g1"] if not g.get("reported_only")]
    out = {"cond": cond, "status": a0["status"], "L": a0.get("freeze", {}).get("L"),
           "fallback": a0.get("freeze", {}).get("fallback"), "pair_L": a0.get("pair_L"),
           "pair_L_matches": a0.get("pair_L_matches"),
           "g1_pass_days": [g["pass"] for g in scored], "g1_fail_day": a0.get("g1_fail_day"),
           "g1_pass_days_d6f": [g.get("pass_d6f", g["pass"]) for g in scored],
           "g1_first_fail_d6f": first_fail(scored, "pass_d6f"),
           "g1_reported_only": {g["day"]: g["pass"] for g in a0["g1"] if g.get("reported_only")},
           "g1_violations": {g["day"]: g["violations"] for g in a0["g1"] if not g["pass"]},
           "g1_ca3_cue_min": [g["ca3_cue_min"] for g in a0["g1"]],
           "g1_ca3_cue_mean": [g.get("ca3_cue_mean") for g in a0["g1"]],
           "t7_per_cue_outside": {g["day"]: g.get("t7_per_cue", {}).get("cues_outside") for g in a0["g1"]},
           "g1_background": [g["background"] for g in a0["g1"]], "g2": {}}
    if complete(res):
        for st in a0["states"]:
            pr = state_res(res, st)["probes"]
            out["g2"][st] = G.g2_state(pr, world, freeze_ok=True, rule=G.cue_rule(cond, st))
            out["g2"][st]["liveness"] = D11.liveness(pr, world, res["templates_ca1"])     # D11 item 4
    return out


def shown_run(g, gate) -> bool:
    """A run is shown if it completed. Under the D6f sensitivity gate it is shown only if D6f's per-cue G1 would have
    stopped it on the same day (or not at all): otherwise D6f would have frozen it at another L, whose battery was not
    run (A0b item 6)."""
    if g is None or not str(g["status"]).startswith("complete"):
        return False
    if gate == "a0b":
        return True
    return g["g1_first_fail_d6f"] == g["g1_fail_day"]


def shown_state(g, st, gate) -> bool:
    if not shown_run(g, gate) or st not in g["g2"]:
        return False
    return bool(g["g2"][st]["pass"] if gate == "a0b" else g["g2"][st]["pass_d6f"])


# ---------------------------------------------------------------- recall measures (called only after G2 passed)
def rows_at(world, sres, L):
    """Test 1 rows at the freeze (D6g item 10): 24 place cues x 9 groups, (home, sleep) dropped (D6d, D7)."""
    base, tr = T.baselines(sres), T.truth(world)
    rows = []
    for p in sres["probes"]:
        if p["tag"] != "place" or p.get("day") != L or p["place"] >= 24:
            continue
        for g in range(len(W.GROUPS)):
            if T.unscored(world, p["place"], g):
                continue
            rows.append({"place": p["place"], "g": g, "age": T._age_days(tr, p["place"], g, p["t"]),
                         "rec": bool(p["ev_hz"][g] > T._thr(base, L, g)), "hz": p["ev_hz"][g]})
    return rows


def t1_at(rows):
    def mean(sel):
        return float(np.mean(sel)) if sel else None
    a02 = {(r["place"], r["g"]): r["rec"] for r in rows if r["age"] is not None and 0 <= r["age"] <= 2}
    a37 = [r["rec"] for r in rows if r["age"] is not None and 2 <= r["age"] <= 7]
    fal = {(r["place"], r["g"]): r["rec"] for r in rows if r["age"] is None}
    every = {(r["place"], r["g"]): r["rec"] for r in rows if r["age"] is not None}
    out = {"hit_0-2": mean(list(a02.values())), "n_0-2": len(a02), "hit_3-7": mean(a37), "n_3-7": len(a37),
           "false_recall": mean(list(fal.values())), "n_never": len(fal), "hit_all_true": mean(list(every.values())),
           "items_0-2": {f"{k[0]}:{k[1]}": v for k, v in a02.items()},
           "items_all": {f"{k[0]}:{k[1]}": v for k, v in every.items()}}
    h = (out["hit_0-2"], out["hit_3-7"])
    out["falls_with_age"] = bool(h[0] is not None and h[1] is not None and h[0] >= h[1])
    return out


def t1b_at(world, sres, L):
    base = T.baselines(sres)
    cue = {p["place"]: p for p in sres["probes"] if p["tag"] == "place" and p.get("day") == L}
    got = {f"{tag}:{k}": bool(cue[pl]["ev_hz"][g] > T._thr(base, L, g))
           for tag, k, pl, g in oneshot_items(world, L) if pl in cue}
    return {"hit": float(np.mean(list(got.values()))) if got else None, "n": len(got), "items": got}


def t2_at(world, sres):
    """The frozen t2 rule with D11's no-answer rule (T.decode_ca1), per group cue (for the paired statistics)."""
    tr = T.truth(world)
    tmpl = {int(k): v["v"] for k, v in sres["templates_ca1"].items() if int(k) < 24}
    per, chance, none = {}, [], []
    for p in sres["probes"]:
        if p["tag"] != "event":
            continue
        g = p["groups"][0]
        true = [pl for pl in range(24) if (a := T._age_days(tr, pl, g, p["t"])) is not None and a <= 14]
        if not true or not tmpl:
            continue
        dec = T.decode_ca1(p["ca1"], tmpl)
        per[str(g)] = bool(dec is not None and dec in true)
        none.append(dec is None)
        chance.append(len(true) / 24.0)
    ref = T.t2(world, sres)
    acc = float(np.mean(list(per.values()))) if per else None
    assert acc == ref["accuracy"], "t2 per-group rule differs from the frozen t2"
    return {"accuracy": acc, "chance": float(np.mean(chance)) if chance else None, "n": len(per), "items": per,
            "no_answer_frac": float(np.mean(none)) if none else None}


def t4_at(world, sres, L, tag="half"):
    ref = T.t4(world, sres, day=L, lesion_tag=tag)
    per = {}
    for p in sres["probes"]:
        if p["tag"] == tag and p.get("day") == L and p["place"] < 24 and p.get("trained", True):
            full = T._probe(sres, "place", p["place"], L)
            if full is not None:
                per[str(p["place"])] = T._corr(p["ca3"], full["ca3"])
    tm = ref["trained_r"]
    return {"trained_r": tm, "novel_r": ref["novel_r"],
            "trained_minus_novel": (tm - ref["novel_r"]) if (tm is not None and ref["novel_r"] is not None) else None,
            "pass": ref["pass"], "per_place": per}


def lures_at(world, sres, L, tag="place", lesion=None):
    base, tr = T.baselines(sres), T.truth(world)
    hits = []
    for p in sres["probes"]:
        if p["tag"] != tag or p.get("day") != L or p["place"] >= 24 or p.get("lesion") != lesion:
            continue
        a = world["places"][p["place"]].similar_to
        if a < 0:
            continue
        for g in range(len(W.GROUPS)):
            if T._age_days(tr, a, g, p["t"]) is not None and T._age_days(tr, p["place"], g, p["t"]) is None:
                hits.append(p["ev_hz"][g] > T._thr(base, L, g))
    v = float(np.mean(hits)) if hits else None
    return {"lure_false_recall": v, "n": len(hits), "pass": bool(v is not None and v <= 0.25)}


def base_rate_at(world, rows, t_freeze):
    """D6g item 14: the frozen predictor, frequencies from the log up to the freeze only."""
    freq = np.bincount([g for (pl, g), ts in T.truth(world).items() for x in ts if x <= t_freeze],
                       minlength=len(W.GROUPS))
    order = list(np.argsort(-freq, kind="stable"))
    fal_c = [r["rec"] for r in rows if r["age"] is None]
    circ_false = float(np.mean(fal_c)) if fal_c else 0.0
    best = None
    for n in range(len(W.GROUPS) + 1):
        top = set(order[:n])
        fal = [r["g"] in top for r in rows if r["age"] is None]
        hit = [r["g"] in top for r in rows if r["age"] is not None and 0 <= r["age"] <= 2]
        f, h = (float(np.mean(fal)) if fal else 0.0), (float(np.mean(hit)) if hit else 0.0)
        if best is None or abs(f - circ_false) < abs(best[1] - circ_false):
            best = (n, f, h)
    return {"n_groups": best[0], "false_recall": best[1], "hit_0-2": best[2]}


def dead_everywhere(g2) -> dict:
    """D11 item 4: a readout dead in every state of a run where it applies fails the guard for that run."""
    out = {}
    for r in D11.ARMS:
        vals = [x["liveness"][r]["alive"] for x in g2.values() if "liveness" in x and x["liveness"][r]["alive"] is not None]
        out[r] = bool(vals) and not any(vals)
    return out


def readout_ok(lic, g2, st, cond, readout) -> tuple:
    """(ok, reason): licensed by the D10 record (D11 item 2); in the main intact state also alive (item 4); never dead
    in every state of the run (item 4)."""
    if not lic["readouts"].get(readout):
        return False, D11.NOT_SCORED
    if dead_everywhere(g2).get(readout):
        return False, "not shown (D11 liveness: dead in every state of the run)"
    if cond == "main" and st == "intact" and g2[st].get("liveness", {}).get(readout, {}).get("alive") is False:
        return False, "not shown (D11 liveness: dead in the main intact state)"
    return True, None


def recall_run(world, res, g2, gate="a0b", lic=None) -> dict:
    """Recall measures per state, for states whose G2 passed (under the gate's per-cue rule); others 'not shown'.
    D11: a measure is computed only if its readout is licensed by the D10 record and alive as item 4 says."""
    if lic is None:
        raise SystemExit("D11: recall_run needs the verified D10 licence (a0.d11.licensed)")
    D11.require_run_version(res, lic)                   # the run's own circuit version must be the record's
    L = res["a0"]["freeze"]["L"]
    t_freeze = res["a0"]["freeze"]["t"]
    cond = res["a0"].get("cond_name", "main")
    out = {"L": L}
    key = "pass" if gate == "a0b" else "pass_d6f"
    for st in res["a0"]["states"]:
        if not g2[st][key]:
            out[st] = "not shown (G2)"
            continue
        sr = state_res(res, st)
        okA, whyA = readout_ok(lic, g2, st, cond, "event_group")
        okB, whyB = readout_ok(lic, g2, st, cond, "ca1_decoder")
        okC, whyC = readout_ok(lic, g2, st, cond, "ca3_half")
        m = {"not_scored": {k: w for k, w in (("event_group", whyA), ("ca1_decoder", whyB), ("ca3_half", whyC)) if w}}
        rows = rows_at(world, sr, L) if okA else None
        if okA:
            m["t1"] = t1_at(rows)
        has_events = any(p["tag"] == "event" for p in sr["probes"])
        if has_events and okB:
            m["t2"] = t2_at(world, sr)
        if any(p["tag"] == "half" for p in sr["probes"]) and okC:
            m["t4"] = t4_at(world, sr, L)
        if st == "intact":
            m["t3"] = T.t3(world, sr, day=L)                    # not a recall readout (D11 item 1)
            les = [T._cos(T._probe(sr, "pair_dg_lesion", a, L, "dg")["ca3"], T._probe(sr, "pair_dg_lesion", b, L, "dg")["ca3"])
                   for a, b in world["pairs"]]
            m["t8a"] = {"pair_overlap": m["t3"]["pair_overlap_mean"], "pair_overlap_lesion": float(np.mean(les))}
            if okA:
                m["t1b"] = t1b_at(world, sr, L)
                m["t6b"] = lures_at(world, sr, L)
                lure1 = lures_at(world, sr, L, tag="pair_dg_lesion", lesion="dg")
                l0, l1 = m["t6b"]["lure_false_recall"] or 0.0, lure1["lure_false_recall"] or 0.0
                m["t8a"].update({"lure": l0, "lure_lesion": l1, "n_lure_lesion": lure1["n"],
                                 "pass": bool(np.mean(les) - m["t3"]["pair_overlap_mean"] >= 0.20 and np.mean(les) > 0.60
                                              and l1 - l0 >= 0.15)})
                m["base_rate"] = base_rate_at(world, rows, t_freeze)
            else:
                m["t8a"]["pass"] = D11.NOT_SCORED
            if okC:
                rl = t4_at(world, sr, L, tag="half_rec_lesion")
                full, lesr = m["t4"]["trained_r"], rl["trained_r"]
                m["t8b"] = {"r": full, "r_lesion": lesr, "per_place_lesion": rl["per_place"],
                            "pass": bool(full is not None and lesr is not None and full - lesr >= 0.15 and lesr <= 0.71)}
        out[st] = m
    return out


# ---------------------------------------------------------------- per world and pooled
def _get(rec, *path):
    for k in path:
        if not isinstance(rec, dict) or k not in rec:
            return None
        rec = rec[k]
    return rec


def world_mean(vals):
    """D6g item 7: a world's value is the mean over its seeds; not shown if any seed is not shown."""
    return None if (not vals or any(v is None for v in vals)) else float(np.mean(vals))


def not_shown_d6f_only(gd) -> dict:
    """A0b item 6: runs and states shown under A0b that the original D6f per-cue rule would not show."""
    out = {}
    for (s, c), g in gd.items():
        if g is None or not shown_run(g, "a0b"):
            continue
        if not shown_run(g, "d6f"):
            out[f"{s}_{c}"] = "run (D6f would have frozen it at another L)"
            continue
        sts = [st for st in g["g2"] if shown_state(g, st, "a0b") and not shown_state(g, st, "d6f")]
        if sts:
            out[f"{s}_{c}"] = sts
    return out


def score_world(world_id, root=RES, gate="a0b", cache=None, lic=None):
    wd = W.build(world_id)
    if cache is not None and world_id in cache:
        runs, gd = cache[world_id]
    else:
        runs = {(s, c): load(world_id, s, c, root) for s in SEEDS for c in ("main", "plastoff")}
        runs[(101, "shuffle")] = load(world_id, 101, "shuffle", root)
        runs[(101, "evoff1")] = load(world_id, 101, "evoff1", root)
        gd = {k: (guards(wd, r) if r is not None else None) for k, r in runs.items()}
        if cache is not None:
            cache[world_id] = (runs, gd)
    rc = {k: (recall_run(wd, runs[k], gd[k]["g2"], gate, lic) if shown_run(gd[k], gate) else None) for k in runs}
    out = {"world": world_id, "gate": gate, "counts": counts_for(wd, 5),
           "guards": {f"{s}_{c}": g for (s, c), g in gd.items()}, "not_shown_d6f_only": not_shown_d6f_only(gd)}
    early = [s for s in SEEDS if gd[(s, "main")] is None or (gd[(s, "main")]["g1_fail_day"] or 99) <= 2]
    out["seeds_stopped_before_day3"] = early
    out["world_fails_a0_g1"] = len(early) >= 2

    def mv(s, cond, state, *path):
        r = rc.get((s, cond))
        if r is None or not isinstance(r.get(state), dict):
            return None
        return _get(r[state], *path)

    def paired_ok(s):
        a, b = rc.get((s, "main")), rc.get((s, "plastoff"))
        return a is not None and b is not None and a["L"] == b["L"]

    MEASURE = {"event_group": "t1", "ca1_decoder": "t2", "ca3_half": "t4"}

    def main_live(s, readout):
        """D11 item 4: a control or lesion verdict for a readout counts only if the same seed's main intact state has
        that readout licensed and alive (the main run computed its measure)."""
        r = rc.get((s, "main"))
        return r is not None and isinstance(r.get("intact"), dict) and MEASURE[readout] in r["intact"]

    def mvc(readout):
        def f(s, cond, state, *path):
            return mv(s, cond, state, *path) if main_live(s, readout) else None
        return f
    mA, mB, mC = mvc("event_group"), mvc("ca1_decoder"), mvc("ca3_half")

    def items(s, cond, state, key):
        v = mv(s, cond, state, *key)
        return v if isinstance(v, dict) else None

    def pair_vecs(state, key, ctrl_state="intact", ctrl_cond="plastoff"):
        data, left = {}, 0
        for s in SEEDS:
            x, y = items(s, "main", state, key), items(s, ctrl_cond, ctrl_state, key)
            if x is None or y is None or not paired_ok(s):
                left += 1
                continue
            ks = sorted(set(x) & set(y))
            data[(world_id, s)] = ([float(x[k]) for k in ks], [float(y[k]) for k in ks])
        return data, left

    vals = {}
    per_seed = lambda f: [f(s) for s in SEEDS]  # noqa: E731

    def diff(a, b):
        return None if (a is None or b is None) else a - b

    vals["hit_0-2"] = per_seed(lambda s: mv(s, "main", "intact", "t1", "hit_0-2"))
    vals["false"] = per_seed(lambda s: mv(s, "main", "intact", "t1", "false_recall"))
    vals["hit_3-7"] = per_seed(lambda s: mv(s, "main", "intact", "t1", "hit_3-7"))
    vals["ctrl_hit_0-2"] = per_seed(lambda s: mA(s, "plastoff", "intact", "t1", "hit_0-2"))
    vals["ctrl_false"] = per_seed(lambda s: mA(s, "plastoff", "intact", "t1", "false_recall"))
    vals["learned_minus_ctrl"] = [diff(a, b) if paired_ok(s) else None
                                  for s, a, b in zip(SEEDS, vals["hit_0-2"], vals["ctrl_hit_0-2"])]
    vals["ctrl_hit_minus_false"] = [diff(a, b) for a, b in zip(vals["ctrl_hit_0-2"], vals["ctrl_false"])]
    vals["base_rate_hit"] = per_seed(lambda s: mv(s, "main", "intact", "base_rate", "hit_0-2"))
    vals["hit_minus_base_rate"] = [diff(a, b) for a, b in zip(vals["hit_0-2"], vals["base_rate_hit"])]
    vals["t1b"] = per_seed(lambda s: mv(s, "main", "intact", "t1b", "hit"))
    vals["ctrl_t1b"] = per_seed(lambda s: mA(s, "plastoff", "intact", "t1b", "hit"))
    vals["t2_acc"] = per_seed(lambda s: mv(s, "main", "intact", "t2", "accuracy"))
    vals["t2_chance"] = per_seed(lambda s: mv(s, "main", "intact", "t2", "chance"))
    vals["ctrl_t2_acc"] = per_seed(lambda s: mB(s, "plastoff", "intact", "t2", "accuracy"))
    vals["ctrl_t2_chance"] = per_seed(lambda s: mB(s, "plastoff", "intact", "t2", "chance"))
    vals["t2_no_answer"] = per_seed(lambda s: mv(s, "main", "intact", "t2", "no_answer_frac"))
    vals["ctrl_t2_no_answer"] = per_seed(lambda s: mB(s, "plastoff", "intact", "t2", "no_answer_frac"))
    vals["t4_r"] = per_seed(lambda s: mv(s, "main", "intact", "t4", "trained_r"))
    vals["t4_tmn"] = per_seed(lambda s: mv(s, "main", "intact", "t4", "trained_minus_novel"))
    vals["ctrl_t4_r"] = per_seed(lambda s: mC(s, "plastoff", "intact", "t4", "trained_r"))
    vals["ctrl_t4_tmn"] = per_seed(lambda s: mC(s, "plastoff", "intact", "t4", "trained_minus_novel"))
    vals["t8b_r_lesion"] = per_seed(lambda s: mv(s, "main", "intact", "t8b", "r_lesion"))
    vals["t8b_drop"] = [diff(a, b) for a, b in zip(vals["t4_r"], vals["t8b_r_lesion"])]
    for st in ("L0", "L2", "L1", "L0_s1", "L0_s2", "L0_s3", "rec8b"):
        vals[f"{st}_hit"] = per_seed(lambda s, st=st: mA(s, "main", st, "t1", "hit_0-2"))
        vals[f"{st}_hit_minus_ctrl"] = [diff(a, b) if paired_ok(s) else None
                                        for s, a, b in zip(SEEDS, vals[f"{st}_hit"], vals["ctrl_hit_0-2"])]
        if st != "rec8b":
            vals[f"{st}_t2"] = per_seed(lambda s, st=st: mB(s, "main", st, "t2", "accuracy"))
            vals[f"{st}_t2_minus_ctrl"] = [diff(a, b) if paired_ok(s) else None
                                           for s, a, b in zip(SEEDS, vals[f"{st}_t2"], vals["ctrl_t2_acc"])]
        if st in ("L0", "L1", "L2"):
            vals[f"{st}_t4_tmn"] = per_seed(lambda s, st=st: mC(s, "main", st, "t4", "trained_minus_novel"))
    out["per_seed"] = vals
    out["world"] = world_id
    out["value"] = {k: world_mean(v) for k, v in vals.items()}
    for k in ("t3", "t6b", "t8a"):
        out[k] = {str(s): mv(s, "main", "intact", k) for s in SEEDS}
        out[f"ctrl_{k}"] = {str(s): mv(s, "plastoff", "intact", k) for s in SEEDS}
    sh = rc.get((101, "shuffle"))
    if (sh is not None and isinstance(sh.get("intact"), dict) and "t1" in sh["intact"] and "t2" in sh["intact"]
            and main_live(101, "event_group") and main_live(101, "ca1_decoder")):
        s1, s2 = sh["intact"]["t1"], sh["intact"].get("t2", {})
        out["shuffle"] = {"hit_0-2": s1["hit_0-2"], "false": s1["false_recall"], "t2_acc": s2.get("accuracy"),
                          "t2_chance": s2.get("chance"),
                          "t1_at_chance": bool(s1["hit_0-2"] is not None and s1["false_recall"] is not None
                                               and s1["hit_0-2"] - s1["false_recall"] <= 0.10),
                          "t2_at_chance": bool(s2.get("accuracy") is not None and s2.get("chance") is not None
                                               and s2["accuracy"] <= s2["chance"] + 0.10)}
    else:
        out["shuffle"] = None
    ev = rc.get((101, "evoff1"))
    if ev is not None and isinstance(ev.get("intact"), dict) and "t1" in ev["intact"] and main_live(101, "event_group"):
        e = ev["intact"]
        hit, fal = e["t1"]["hit_all_true"], e["t1"]["false_recall"]
        out["t8c"] = {"new_pair_hit": hit, "false_recall": fal, "t1b": e["t1b"]["hit"],
                      "place_code_kept": e["t3"]["a_pass"],
                      "pass": bool(hit is not None and fal is not None and hit <= fal + 0.10 and e["t3"]["a_pass"]),
                      "note": "predicted to fail; a fail is a structural property of the D2/D4 wiring (D6e)"}
    else:
        out["t8c"] = None
    # paired vectors for the pooled statistics
    out["_paired"] = {
        "t1_learned_vs_ctrl": pair_vecs("intact", ("t1", "items_0-2")),
        "t1b_learned_vs_ctrl": pair_vecs("intact", ("t1b", "items")),
        "t2_learned_vs_ctrl": pair_vecs("intact", ("t2", "items")),
        "L0_t1_vs_ctrl": pair_vecs("L0", ("t1", "items_0-2")),
        "L2_t1_vs_ctrl": pair_vecs("L2", ("t1", "items_0-2")),
        "L0_t2_vs_ctrl": pair_vecs("L0", ("t2", "items")),
        "L2_t2_vs_ctrl": pair_vecs("L2", ("t2", "items")),
        "t4_learned_vs_ctrl": pair_vecs("intact", ("t4", "per_place")),
    }
    d8, left = {}, 0
    for s in SEEDS:
        a, b = items(s, "main", "intact", ("t4", "per_place")), items(s, "main", "intact", ("t8b", "per_place_lesion"))
        if a is None or b is None:
            left += 1
            continue
        ks = sorted(set(a) & set(b))
        d8[(world_id, s)] = ([a[k] for k in ks], [b[k] for k in ks])
    out["_paired"]["t8b_intact_vs_lesion"] = (d8, left)
    return out


def testable(counts) -> dict:
    return {"t1": counts["true_0_2"] >= MINIMUMS["true_0_2"] and counts["never_true"] >= MINIMUMS["never_true"],
            "t1b": counts["oneshot_1b"] >= MINIMUMS["oneshot_1b"], "t2": counts["groups_t2"] >= MINIMUMS["groups_t2"],
            "t4": counts["visited"] >= MINIMUMS["visited"], "lures": counts["lure_cases"] >= MINIMUMS["lure_cases"]}


def rule(worlds, key, ok, need="t1"):
    """Frozen pass rule: the threshold holds in at least 4 of the 5 worlds and on the mean over the worlds that have a
    value (D6g item 7). A world where the test is not testable or the value is not shown does not count as a pass."""
    per = []
    for w in worlds:
        v = w["value"].get(key) if isinstance(key, str) else key(w)
        tst = w["_testable"].get(need, True)
        per.append({"world": w["world"], "value": v, "pass": bool(tst and v is not None and ok(v)), "testable": tst})
    vs = [p["value"] for p in per if p["value"] is not None]
    mean = float(np.mean(vs)) if vs else None
    n_not_testable = sum(not p["testable"] for p in per)
    res = {"per_world": per, "mean": mean, "n_shown": len(vs), "n_pass": sum(p["pass"] for p in per),
           "mean_pass": bool(mean is not None and ok(mean))}
    res["pass"] = bool(res["n_pass"] >= 4 and res["mean_pass"] and n_not_testable < 2)
    res["status"] = "not testable" if n_not_testable >= 2 else ("pass" if res["pass"] else "fail")
    return res


def pooled(worlds, name, binary=True):
    data, left = {}, 0
    for w in worlds:
        d, lft = w["_paired"][name]
        data.update(d)
        left += lft
    r = S.paired(data, binary=binary)
    r["n_world_seed_pairs"] = len(data)
    r["n_left_out"] = left
    return r


RULE_READOUTS = {"A0-1a": ("event_group",), "A0-1b": ("event_group",), "A0-1c": ("event_group",),
                 "A0-1d": ("event_group",), "A0-1e": ("event_group",), "A0-1f": ("event_group",),
                 "A0-2a": ("ca1_decoder",), "A0-2b": ("ca1_decoder",), "A0-4a": ("ca3_half",), "A0-4b": ("ca3_half",),
                 "A0-L0": ("event_group", "ca1_decoder", "ca3_half"), "A0-L2": ("event_group", "ca1_decoder", "ca3_half"),
                 "A0-8b": ("ca3_half",), "shuffle_t1_at_chance": ("event_group",),
                 "shuffle_t2_at_chance": ("ca1_decoder",)}
CORE_READOUTS = {"test1": ("event_group",), "control_fails_test1": ("event_group",), "test2": ("ca1_decoder",),
                 "control_fails_test2": ("ca1_decoder",), "test4": ("ca3_half",), "control_fails_test4": ("ca3_half",),
                 "L0": ("event_group", "ca1_decoder", "ca3_half"), "L2": ("event_group", "ca1_decoder", "ca3_half"),
                 "8b": ("ca3_half",)}


def d11_gate(R_, core, lic):
    """D11 item 2: every rule and core item needing an unlicensed readout is replaced by the "not scored" text; no
    partial or provisional value is kept."""
    for k, rs in RULE_READOUTS.items():
        if k in R_ and not all(lic["readouts"][r] for r in rs):
            R_[k] = {"status": D11.NOT_SCORED, "pass": D11.NOT_SCORED, "readouts": list(rs)}
    for k, rs in CORE_READOUTS.items():
        if not all(lic["readouts"][r] for r in rs):
            core[k] = D11.NOT_SCORED
    core["core_pass"] = (D11.NOT_SCORED if any(v == D11.NOT_SCORED for k, v in core.items() if k != "core_pass")
                         else all(v is True for k, v in core.items() if k != "core_pass"))
    return R_, core


def evaluate(world_ids, root, gate, cache, lic):
    worlds = [score_world(w, root, gate, cache, lic) for w in world_ids]
    for w in worlds:
        w["_testable"] = testable(w["counts"])
    R_ = {}
    R_["A0-1a"] = rule(worlds, "hit_0-2", lambda v: v >= 0.80)
    R_["A0-1b"] = rule(worlds, "false", lambda v: v <= 0.10)
    R_["A0-1c"] = rule(worlds, "learned_minus_ctrl", lambda v: v >= 0.30)
    R_["A0-1c"]["pooled"] = pooled(worlds, "t1_learned_vs_ctrl")
    pc = R_["A0-1c"]["pooled"]
    R_["A0-1c"]["pooled_pass"] = bool(pc["sign_flip"]["p"] is not None and pc["sign_flip"]["p"] < 0.05
                                      and pc["bootstrap"].get("ci95", [-1])[0] >= 0.15)
    R_["A0-1c"]["pass"] = bool(R_["A0-1c"]["pass"] and R_["A0-1c"]["pooled_pass"])
    if R_["A0-1c"]["status"] != "not testable":
        R_["A0-1c"]["status"] = "pass" if R_["A0-1c"]["pass"] else "fail"
    R_["A0-1d"] = rule(worlds, "ctrl_hit_minus_false", lambda v: v <= 0.10)
    R_["A0-1e"] = rule(worlds, "hit_minus_base_rate", lambda v: v >= 0.20)
    R_["A0-1f"] = rule(worlds, "t1b", lambda v: v >= 0.60, need="t1b")
    R_["A0-1f"]["pooled"] = pooled(worlds, "t1b_learned_vs_ctrl")
    R_["A0-2a"] = rule(worlds, lambda w: None if w["value"]["t2_acc"] is None or w["value"]["t2_chance"] is None
                       else w["value"]["t2_acc"] - max(0.70, w["value"]["t2_chance"] + 0.40), lambda v: v >= 0.0,
                       need="t2")
    R_["A0-2a"]["pooled"] = pooled(worlds, "t2_learned_vs_ctrl")
    R_["A0-2b"] = rule(worlds, lambda w: None if w["value"]["ctrl_t2_acc"] is None else
                       w["value"]["ctrl_t2_acc"] - (w["value"]["ctrl_t2_chance"] + 0.10), lambda v: v <= 0.0, need="t2")
    R_["A0-4a"] = rule(worlds, lambda w: None if w["value"]["t4_r"] is None or w["value"]["t4_tmn"] is None
                       else min(w["value"]["t4_r"] - 0.81, w["value"]["t4_tmn"] - 0.10), lambda v: v >= 0.0, need="t4")
    R_["A0-4a"]["pooled_vs_ctrl"] = pooled(worlds, "t4_learned_vs_ctrl", binary=False)
    R_["A0-4b"] = rule(worlds, "ctrl_t4_tmn", lambda v: v < 0.10, need="t4")
    for st in ("L0", "L2"):
        a = rule(worlds, f"{st}_hit_minus_ctrl", lambda v: v <= 0.10)
        b = rule(worlds, f"{st}_t2_minus_ctrl", lambda v: v <= 0.10, need="t2")
        c = rule(worlds, f"{st}_t4_tmn", lambda v: v < 0.10, need="t4")
        p1, p2 = pooled(worlds, f"{st}_t1_vs_ctrl"), pooled(worlds, f"{st}_t2_vs_ctrl")
        ub = [p1["bootstrap"].get("upper95_one_sided"), p2["bootstrap"].get("upper95_one_sided")]
        R_[f"A0-{st}"] = {"t1_hit_minus_ctrl": a, "t2_minus_ctrl": b, "t4_trained_minus_novel": c,
                          "pooled_t1": p1, "pooled_t2": p2, "pooled_upper95": ub,
                          "pass": bool(a["n_pass"] >= 4 and b["n_pass"] >= 4 and c["pass"]
                                       and all(u is not None and u <= 0.10 for u in ub))}
    R_["A0-8b"] = rule(worlds, lambda w: None if w["value"]["t8b_drop"] is None else
                       min(w["value"]["t8b_drop"] - 0.15, 0.71 - w["value"]["t8b_r_lesion"]), lambda v: v >= 0.0,
                       need="t4")
    R_["A0-8b"]["pooled"] = pooled(worlds, "t8b_intact_vs_lesion", binary=False)
    shuf = [w["shuffle"] for w in worlds]
    R_["shuffle_t1_at_chance"] = sum(bool(s and s["t1_at_chance"]) for s in shuf) >= 4
    R_["shuffle_t2_at_chance"] = sum(bool(s and s["t2_at_chance"]) for s in shuf) >= 4
    guards_ok = all(not w["world_fails_a0_g1"] for w in worlds) and all(
        shown_state(g, "intact", gate)
        for w in worlds for k, g in w["guards"].items() if k.endswith("_main") or k.endswith("_plastoff"))
    core = {"guards_G1_G2": guards_ok,
            "test1": R_["A0-1a"]["pass"] and R_["A0-1b"]["pass"] and R_["A0-1c"]["pass"] and R_["A0-1e"]["pass"]
            and R_["shuffle_t1_at_chance"],
            "control_fails_test1": R_["A0-1d"]["pass"],
            "test2": R_["A0-2a"]["pass"] and R_["shuffle_t2_at_chance"], "control_fails_test2": R_["A0-2b"]["pass"],
            "test4": R_["A0-4a"]["pass"], "control_fails_test4": R_["A0-4b"]["pass"],
            "L0": R_["A0-L0"]["pass"], "L2": R_["A0-L2"]["pass"], "8b": R_["A0-8b"]["pass"]}
    core["core_pass"] = all(core.values())
    for w in worlds:
        w.pop("_paired")
    R_, core = d11_gate(R_, core, lic)
    return worlds, R_, core


def l1_claim(worlds) -> dict:
    """A0b item 4, per world: L1 shown (it has a world value) and intact hit minus L1 hit (0 to 2 day bin)."""
    per = []
    for w in worlds:
        h, l1 = w["value"].get("hit_0-2"), w["value"].get("L1_hit")
        per.append({"world": w["world"], "shown": l1 is not None and h is not None,
                    "intact_minus_L1": (h - l1) if (l1 is not None and h is not None) else None})
    shown = [p for p in per if p["shown"]]
    within = [p for p in shown if abs(p["intact_minus_L1"]) <= 0.10]
    falls = [p for p in shown if p["intact_minus_L1"] > 0.10]
    if len(per) - len(shown) >= 2:
        wording = "synapse strengths; the excitability share was not measured"
    elif len(within) >= 4:
        wording = "stored in synapse strengths"
    elif falls:
        wording = "synapses plus intrinsic excitability"
    else:
        wording = ("no declared wording: where L1 is shown it rose above intact by more than 0.10; for the "
                   "neuro-auditor")
    return {"per_world": per, "n_shown": len(shown), "n_within_0.10": len(within), "n_falls_over_0.10": len(falls),
            "wording": wording,
            "note": "a not-shown L1 is never reported as consistent with its prediction (A0b item 4)"}


def report(world_ids, root=RES, dry_check=False):
    for w in world_ids:
        if w in (2, 3, 4, 5, 6) or (w == 1 and not dry_check):
            raise SystemExit(f"world {w} is not an A0 report world (D6b; world 1 is sealed)")
    if dry_check:                                   # D11 item 2: dry runs only, output marked "not a result"
        lic = {"version": "dry", "record": None, "readouts": {r: True for r in D11.ARMS},
               "reason": "dry check bypass: NOT A RESULT"}
    else:
        lic = D11.licensed()                        # before any probe is read
    cache = {}
    worlds, R_, core = evaluate(world_ids, root, "a0b", cache, lic)
    _, R_d, core_d = evaluate(world_ids, root, "d6f", cache, lic)
    status_d = {}
    for k, r in R_d.items():
        status_d[k] = r.get("status", r.get("pass")) if isinstance(r, dict) else r
    sens = {"not_shown_under_d6f_only": {str(w["world"]): w["not_shown_d6f_only"] for w in worlds},
            "core_under_d6f": core_d, "rules_under_d6f": status_d,
            "verdicts_differ": core_d["core_pass"] != core["core_pass"]}
    sens["note"] = ("THE RESULT DEPENDS ON A0b: the core verdict differs under the original D6f per-cue rule"
                    if sens["verdicts_differ"] else "the core verdict is the same under the original D6f per-cue rule")
    out = {"label": LABEL + (" DRY CHECK: NOT A RESULT." if dry_check else ""), "attempt1": ATTEMPT1,
           "d11_licence": lic, "worlds": worlds, "rules": R_, "core": core,
           "l1_claim": (l1_claim(worlds) if lic["readouts"]["event_group"] else {"wording": D11.NOT_SCORED,
                                                                                    "n_shown": 0, "n_within_0.10": 0}),
           "sensitivity_d6f": sens}
    root.mkdir(parents=True, exist_ok=True)
    (root / "a0_report.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    md = write_md(out)
    (root / "a0_report.md").write_text(md, encoding="utf-8")
    if not dry_check:
        print(md)
    return out


def write_md(out):
    f = lambda v: "n/a" if v is None else (f"{v:.3f}" if isinstance(v, float) else str(v))  # noqa: E731
    sens = out["sensitivity_d6f"]
    lic = out.get("d11_licence", {})
    L = ["# Stage A0 results (A0b, attempt 2)", "", f"_{out['label']}_", "", out["attempt1"], "",
         f"D11 licence (version {str(lic.get('version'))[:12]}): {json.dumps(lic.get('readouts'))}; {lic.get('reason')}. "
         f"A readout without a passed D10 arm is \"{D11.NOT_SCORED}\".", "",
         "Every recall number has the plasticity-off control beside it. Neuro-auditor review pending before any claim.",
         "", "| World | T1 hit 0-2 (ctrl) | false (ctrl) | T1b (ctrl) | T2 acc (ctrl) / chance | T4 r (ctrl) | "
         "T4 trained-novel (ctrl) | L0 hit | L2 hit | L1 hit | 8b r lesion | not shown under the D6f per-cue rule |",
         "|" + "---|" * 12]
    for w in out["worlds"]:
        v = w["value"]
        ns = sens["not_shown_under_d6f_only"].get(str(w["world"])) or "none"
        L.append(f"| {w['world']} | {f(v['hit_0-2'])} ({f(v['ctrl_hit_0-2'])}) | {f(v['false'])} ({f(v['ctrl_false'])}) | "
                 f"{f(v['t1b'])} ({f(v['ctrl_t1b'])}) | {f(v['t2_acc'])} ({f(v['ctrl_t2_acc'])}) / {f(v['t2_chance'])} | "
                 f"{f(v['t4_r'])} ({f(v['ctrl_t4_r'])}) | {f(v['t4_tmn'])} ({f(v['ctrl_t4_tmn'])}) | {f(v['L0_hit'])} | "
                 f"{f(v['L2_hit'])} | {f(v['L1_hit'])} | {f(v['t8b_r_lesion'])} | {json.dumps(ns)} |")
    L += ["", "| Rule | status (A0b) | worlds passing | mean | status under the D6f per-cue rule |",
          "|---|---|---|---|---|"]
    for k, r in out["rules"].items():
        if isinstance(r, dict) and r.get("status") == D11.NOT_SCORED:
            L.append(f"| {k} | {D11.NOT_SCORED} | | | |")
        elif isinstance(r, dict) and "per_world" in r:
            L.append(f"| {k} | {r['status']} | {r['n_pass']} of "
                     f"{len(r['per_world'])} | {f(r['mean'])} | {sens['rules_under_d6f'].get(k)} |")
        elif isinstance(r, dict):
            L.append(f"| {k} | {'pass' if r['pass'] else 'fail'} | | upper95 {r.get('pooled_upper95')} | "
                     f"{sens['rules_under_d6f'].get(k)} |")
        else:
            L.append(f"| {k} | {r} | | | {sens['rules_under_d6f'].get(k)} |")
    L += ["", "Core verdict (D6e), A0b gate: " + json.dumps(out["core"])]
    if sens["verdicts_differ"]:
        L += ["Core verdict under the original D6f per-cue rule: " + json.dumps(sens["core_under_d6f"]),
              "THE RESULT DEPENDS ON A0b: the two core verdicts differ."]
    else:
        L += ["Core verdict under the original D6f per-cue rule: the same (core_pass "
              + str(sens["core_under_d6f"]["core_pass"]) + ")."]
    lc = out["l1_claim"]
    L += ["", f"L1 claim wording (A0b item 4): \"{lc['wording']}\" (L1 shown in {lc['n_shown']} worlds, within 0.10 "
          f"of intact in {lc['n_within_0.10']})", "", f"_{out['label']}_"]
    return "\n".join(L)


# ---------------------------------------------------------------- world 1 pipeline (sealed recall)
def pipeline_decision(gmain, gctrl, rule="a0b") -> dict:
    """The world-1 pipeline stop. rule "a0b" (A0b item 3): stop if G1 fails on any scored day in main or control, if a
    harness check fails (run missing, harness fault, no freeze, control L not equal to the main's L), or if G2 fails in
    the main intact state, the control intact state, L0 or L2; a G2 failure in L1, a per-set reset or 8b on recall is
    reported and makes only that state not shown. rule "d6f" (the original D6f sentence, for the sensitivity column):
    stop if G1 or G2 trips at all, with D6f's per-cue reading."""
    why, reported = [], []
    g = {"main": gmain, "plastoff": gctrl}
    for cond, x in g.items():
        if x is None or isinstance(x, str):
            why.append(f"{cond}: run missing")
            continue
        if not str(x["status"]).startswith("complete"):
            why.append(f"{cond}: status {x['status']}")
        days = x["g1_pass_days"] if rule == "a0b" else x["g1_pass_days_d6f"]
        if not all(days):
            why.append(f"{cond}: G1 failed on day(s) {[i + 1 for i, ok in enumerate(days) if not ok]}")
    if not why and gmain["L"] != gctrl["L"]:
        why.append(f"harness: control L {gctrl['L']} differs from the main run's L {gmain['L']} (A0b item 5)")
    for cond, x in g.items():
        if x is None or isinstance(x, str):
            continue
        for st, r in x["g2"].items():
            ok = r["pass"] if rule == "a0b" else r["pass_d6f"]
            if ok:
                continue
            if rule == "d6f" or (cond, st) in CORE_STATES_PIPELINE:
                kinds = [v[0] for v in (r["violations"] if rule == "a0b" else r.get("other_violations", []))]
                if rule == "d6f" and not r.get("ca3_cue_d6f", {}).get("pass", True):
                    kinds.append(f"ca3_cue_d6f {r['ca3_cue_d6f']['cues_outside']}")
                why.append(f"{cond} {st}: G2 failed ({kinds})")
            else:
                reported.append(f"{cond} {st}: G2 failed, that state not shown (A0b item 3)")
    return {"rule": rule, "stop": bool(why), "reasons": why, "reported_not_shown": reported}


def pipeline(root=RES):
    lic = D11.licensed()                            # D11 item 2, before any probe is read
    wd = W.build(1)
    out = {"label": LABEL, "attempt1": ATTEMPT1, "world": 1, "counts": counts_for(wd, 5), "runs": {}}
    sealed = {"world": 1, "attempt": "A0b attempt 2",
              "note": "SEALED: opened only with the A0 results (D6g item 19, A0b item 7)", "runs": {}}
    gs = {}
    for cond in ("main", "plastoff"):
        res = load(1, 101, cond, root)
        if res is None:
            out["runs"][cond] = "missing"
            gs[cond] = None
            continue
        g = guards(wd, res)
        out["runs"][cond] = g
        gs[cond] = g
        if complete(res):
            sealed["runs"][cond] = recall_run(wd, res, g["g2"], "a0b", lic)
    dec = pipeline_decision(gs["main"], gs["plastoff"], "a0b")
    out["decision_a0b"] = dec
    out["d11_licence"] = lic
    out["decision_under_d6f"] = pipeline_decision(gs["main"], gs["plastoff"], "d6f")
    if isinstance(sealed["runs"].get("main"), dict) and isinstance(sealed["runs"].get("plastoff"), dict):
        a = _get(sealed["runs"]["main"], "intact", "t4", "per_place")
        b = _get(sealed["runs"]["plastoff"], "intact", "t4", "per_place")
        if isinstance(a, dict) and isinstance(b, dict):
            ks = sorted(set(a) & set(b))
            d = np.array([a[k] - b[k] for k in ks])
            out["t4_per_place_r_difference_sd"] = float(d.std(ddof=1)) if len(d) > 1 else None
            out["t4_per_place_n"] = len(d)
    sealed_dir = root / "sealed"
    sealed_dir.mkdir(parents=True, exist_ok=True)
    sf = sealed_dir / "w1_recall_a0b.sealed.json"
    if sf.exists():
        raise SystemExit(f"{sf} exists: a sealed file is never overwritten (A0b item 7)")
    blob = json.dumps(sealed, indent=1, default=str).encode("utf-8")
    sf.write_bytes(blob)
    sha = hashlib.sha256(blob).hexdigest()
    (sealed_dir / "w1_recall_a0b.sealed.sha256").write_text(sha + "\n", encoding="utf-8")
    out["sealed_sha256"] = sha
    out["stop_before_a0_worlds"] = dec["stop"]
    root.mkdir(parents=True, exist_ok=True)
    (root / "w1_pipeline_guards.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    brief = {"stop_before_a0_worlds": dec["stop"], "reasons": dec["reasons"], "reported": dec["reported_not_shown"],
             "would_stop_under_d6f": out["decision_under_d6f"]["stop"], "sealed_sha256": sha,
             "runs": {k: (v if isinstance(v, str) else {"status": v["status"], "L": v["L"], "g1": v["g1_pass_days"],
                                                        "g1_d6f": v["g1_pass_days_d6f"],
                                                        "g2": {s: x["pass"] for s, x in v["g2"].items()}})
                      for k, v in out["runs"].items()},
             "t4_r_difference_sd": out.get("t4_per_place_r_difference_sd")}
    print(json.dumps(brief, indent=1))
    return out


def day_records(log_path: Path, days=(1, 2, 3, 4)) -> dict:
    """The runner's per-day guard lines of a run log, the determinism fields only (no pass flag: attempt 1 used the old
    G1 rule)."""
    out = {}
    for line in Path(log_path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        r = json.loads(line)
        if r.get("day") in days:
            out[str(r["day"])] = {k: r[k] for k in DET_FIELDS}
    return out


def determinism(log_path: Path, ref: Path = ATTEMPT1_DAYS) -> dict:
    """A0b item 7: the rerun's days 1 to 4 G1 records equal attempt 1's exactly (measured numbers, not pass flags)."""
    want = json.loads(ref.read_text(encoding="utf-8"))["days"]
    got = day_records(log_path)
    bad = [(d, k, want[d][k], got.get(d, {}).get(k)) for d in want for k in DET_FIELDS
           if got.get(d, {}).get(k) != want[d][k]]
    return {"equal": not bad and set(got) == set(want), "mismatches": bad, "days": sorted(want)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("pipeline")
    dp = sub.add_parser("determinism")
    dp.add_argument("--log", required=True)
    rp = sub.add_parser("report")
    rp.add_argument("--worlds", type=int, nargs="+", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "pipeline":
        out = pipeline()
        return 2 if out["stop_before_a0_worlds"] else 0
    if a.cmd == "determinism":
        r = determinism(Path(a.log))
        print(json.dumps(r, indent=1))
        return 0 if r["equal"] else 3
    report(a.worlds)
    return 0


if __name__ == "__main__":
    sys.exit(main())
