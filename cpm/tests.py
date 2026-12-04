"""Test verdicts (TESTS_DECLARED.md section 5) from saved run results. Frozen with the generator and parameters before
any test world exists; nothing here is chosen after seeing test-world results.

Inputs: one result json per (world, circuit seed, condition) from cpm/run.py, and the world (rebuilt from its seed).
Every recall table carries the plasticity-off control's value beside it (owner rule 3).
"""
from __future__ import annotations

import math
from collections import defaultdict

import numpy as np

from cpm import world as W

DAY = W.DAY


def _pct99(vals):
    return float(np.percentile(vals, 99)) if len(vals) else float("inf")


def baselines(res):
    """Per day and event group: the 99th percentile of the 100 baseline cues."""
    by = defaultdict(lambda: defaultdict(list))
    for p in res["probes"]:
        if p["tag"] == "baseline":
            for g, v in enumerate(p["ev_hz"]):
                by[p["day"]][g].append(v)
    return {d: {g: _pct99(v) for g, v in gs.items()} for d, gs in by.items()}


def _thr(base, day, g):
    if day in base:
        return base[day][g]
    days = sorted(base)
    prev = [d for d in days if d <= day]
    return base[prev[-1] if prev else days[0]][g]


def unscored(world, place, g):
    """DEVIATIONS.md D7: (home, sleep) is never scored. cpm/run.py runs the home "sleep" moment as the sleep phase and
    never drives the sleep event cells, so the pair cannot be learned; it is neither a true nor a never-true pair."""
    return place == world["home"] and W.GROUPS[g] == "sleep"


def truth(world):
    """(place, group) -> sorted list of lived times it happened; (home, sleep) left out (D7)."""
    t = defaultdict(list)
    for m in world["moments"]:
        for e in m.events:
            if e in W.GROUPS and not unscored(world, m.place, W.GROUPS.index(e)):
                t[(m.place, W.GROUPS.index(e))].append(m.t)
    return {k: sorted(v) for k, v in t.items()}


def _age_days(tr, place, g, t_now):
    ts = [x for x in tr.get((place, g), []) if x <= t_now]
    return None if not ts else (t_now - ts[-1]) / DAY


def _corr(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.std() == 0 or b.std() == 0:
        return 0.0
    return float(np.corrcoef(a, b)[0, 1])


def _cos(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12))


def mcnemar(x, y):
    """Exact McNemar on paired binary vectors: two-sided binomial p on the discordant pairs."""
    x, y = np.asarray(x, bool), np.asarray(y, bool)
    b, c = int(np.sum(x & ~y)), int(np.sum(~x & y))
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * p)


# ---------------------------------------------------------------- per-run measures
def recall_by_place(world, res):
    """Test 1, 1b and lures: per held-out place probe and group, recalled or not, with truth and age."""
    base, tr = baselines(res), truth(world)
    rows = []
    for p in res["probes"]:
        if p["tag"] != "place" or p["day"] < W.HELD_OUT_FROM or p["place"] >= 24:
            continue
        for g in range(len(W.GROUPS)):
            if unscored(world, p["place"], g):                  # D7
                continue
            age = _age_days(tr, p["place"], g, p["t"])
            rows.append({"day": p["day"], "place": p["place"], "g": g, "age": age,
                         "rec": p["ev_hz"][g] > _thr(base, p["day"], g)})
    return rows


def t1(world, res):
    rows = recall_by_place(world, res)
    bins = {"0-2": (0, 2), "3-7": (2, 7), "8-14": (7, 14)}
    out = {}
    for k, (lo, hi) in bins.items():
        sel = [r["rec"] for r in rows if r["age"] is not None and lo <= r["age"] <= hi and (lo > 0 or r["age"] >= 0)]
        out[f"hit_{k}"] = float(np.mean(sel)) if sel else None
        out[f"n_{k}"] = len(sel)
    fal = [r["rec"] for r in rows if r["age"] is None]
    out["false_recall"] = float(np.mean(fal)) if fal else None
    h = [out[f"hit_{k}"] for k in bins]
    out["falls_with_age"] = all(a is not None and b is not None and a >= b for a, b in zip(h, h[1:]))
    out["pass"] = bool(h[0] is not None and h[0] >= 0.80 and out["falls_with_age"] and out["false_recall"] is not None
                       and out["false_recall"] <= 0.10)
    return out


def item_recall(world, res, tag, age):
    """Binary recall of each designed item of an arm at a given age (days), in item order."""
    base = baselines(res)
    items = world["items"][tag]
    got = {}
    for p in res["probes"]:
        if p["tag"] == f"item:{tag}" and p["age"] == age:
            it = items[p["item"]]
            g = W.GROUPS.index(it["event"])
            got[p["item"]] = (p["ev_hz"][g] > _thr(base, p["day"], g), p["ev_hz"][g])
    return [got.get(k, (False, 0.0)) for k in range(len(items))]


def t1b(world, res):
    r = [x[0] for x in item_recall(world, res, "oneshot", 1)]
    v = float(np.mean(r)) if r else None
    return {"next_day_hit": v, "n": len(r), "pass": bool(v is not None and v >= 0.60)}


def decode_ca1(ca1, tmpl):
    """DEVIATIONS.md D11 item 3: the CA1 place decoder with the no-answer rule. Returns the template place of highest
    Pearson correlation, or None (no answer) if the read vector has no spike, has zero variance, or its highest
    correlation is shared by two or more templates. (Before D11 an all-zero vector correlated 0 with every template
    and max() returned the first key.)"""
    v = np.asarray(ca1, float)
    if not tmpl or v.sum() == 0 or v.std() == 0:
        return None
    r = {pl: _corr(v, t) for pl, t in tmpl.items()}
    best = max(r.values())
    top = [pl for pl, x in r.items() if x == best]
    return top[0] if len(top) == 1 else None


def t2(world, res):
    tr = truth(world)
    tmpl = {int(k): v["v"] for k, v in res["templates_ca1"].items() if int(k) < 24}
    ok, chance, none = [], [], 0
    for p in res["probes"]:
        if p["tag"] != "event":
            continue
        g = p["groups"][0]
        true = [pl for pl in range(24) if (a := _age_days(tr, pl, g, p["t"])) is not None and a <= 14]
        if not true or not tmpl:
            continue
        dec = decode_ca1(p["ca1"], tmpl)                 # D11: no answer counts as not correct
        none += dec is None
        ok.append(dec is not None and dec in true)
        chance.append(len(true) / 24.0)
    acc = float(np.mean(ok)) if ok else None
    ch = float(np.mean(chance)) if chance else None
    return {"accuracy": acc, "chance": ch, "n": len(ok), "no_answer_frac": (none / len(ok)) if ok else None,
            "pass": bool(acc is not None and acc >= 0.70 and acc >= ch + 0.40)}


def _probe(res, tag, place, day, lesion=None):
    for p in res["probes"]:
        if p["tag"] == tag and p["place"] == place and p.get("day") == day and p.get("lesion") == lesion:
            return p
    return None


def t3(world, res, day=48):
    rel, pairs, rel_by_pair = [], [], []
    for a, b in world["pairs"]:
        ra = [_cos(_probe(res, "place", x, day)["ca3"], _probe(res, "pair_rep", x, day)["ca3"]) for x in (a, b)]
        rel += ra
        ov = _cos(_probe(res, "place", a, day)["ca3"], _probe(res, "place", b, day)["ca3"])
        pairs.append(ov)
        rel_by_pair.append(min(ra))
    ref = world["grad_ref"]
    grad = {}
    for g, target in zip(world["graded"], W.GRADED):
        grad[str(target)] = _cos(_probe(res, "graded", ref, day)["ca3"], _probe(res, "graded", g, day)["ca3"])
    out = {"same_place_overlap": float(np.mean(rel)), "pair_overlap_mean": float(np.mean(pairs)),
           "pair_overlaps": pairs, "graded_ca3": grad,
           "a_pass": bool(np.mean(rel) >= 0.80),
           "b_pass": bool(np.mean(pairs) <= 0.50 and all(o < r for o, r in zip(pairs, rel_by_pair))),
           "c_completion_side": bool(grad["0.95"] > 0.95), "c_separation_side": bool(grad["0.6"] < 0.60)}
    return out


def t4(world, res, day=48, lesion_tag="half"):
    tr_r, nv_r = [], []
    for p in res["probes"]:
        if p["tag"] != lesion_tag or p.get("day") != day:
            continue
        full = _probe(res, "place", p["place"], day) if p["place"] < 24 else None
        if full is None:
            # never-visited places have no full-cue place probe: compare with their own half cue is meaningless, so the
            # novel comparison uses the half-cue correlation with a fresh full cue recorded as 'half' partner below
            continue
        r = _corr(p["ca3"], full["ca3"])
        (tr_r if p.get("trained", True) else nv_r).append(r)
    novel = [_corr(p["ca3"], q["ca3"]) for p in res["probes"] for q in res["probes"]
             if p["tag"] == lesion_tag and q["tag"] == "novel_full" and p["place"] == q["place"] and p.get("day") == day
             and q.get("day") == day]
    m = float(np.mean(tr_r)) if tr_r else None
    mn = float(np.mean(novel)) if novel else None
    return {"trained_r": m, "novel_r": mn, "half_input_r": 0.71,
            "pass": bool(m is not None and m >= 0.80 and m >= 0.71 + 0.10 and mn is not None and m - mn >= 0.10)}


def _strength(world, res, tag):
    """Recall strength per item and age: the item group's rate relative to its first probe (age 0)."""
    out = {}
    for age in range(0, 15):
        out[age] = [v for _, v in item_recall(world, res, tag, age)]
    first = np.array(out[0], float)
    return {a: (np.array(v, float) / np.maximum(first, 1e-9)).tolist() for a, v in out.items()}


def t5(world, res):
    reh, unr = _strength(world, res, "t5_rehearsed"), _strength(world, res, "unrehearsed")
    r14, u14 = float(np.mean(reh[14])), float(np.mean(unr[14]))
    ages = np.arange(1, 15)
    curve = np.array([np.mean(unr[a]) for a in ages])
    fits = {}
    if np.all(curve > 0):
        y = np.log(curve)
        fits["exp_r2"] = float(np.corrcoef(ages, y)[0, 1] ** 2)
        fits["power_r2"] = float(np.corrcoef(np.log(ages), y)[0, 1] ** 2)
    return {"rehearsed_day14": r14, "unrehearsed_day14": u14, "unrehearsed_curve": curve.tolist(), "fits": fits,
            "pass": bool(u14 <= 0.70 and r14 >= 0.90 and r14 - u14 >= 0.30)}


def _rank_pair(world, a, b):
    """Pair two arms' items by start-time rank (equal ages by design)."""
    ia = np.argsort([it["t"] for it in world["items"][a]])
    ib = np.argsort([it["t"] for it in world["items"][b]])
    return ia, ib


def t5b(world, res):
    ia, ib = _rank_pair(world, "t5b_heavy", "unrehearsed")
    h = np.array([x[0] for x in item_recall(world, res, "t5b_heavy", 14)])[ia]
    l_ = np.array([x[0] for x in item_recall(world, res, "unrehearsed", 14)])[ib]
    d = float(l_.mean() - h.mean())
    p = mcnemar(l_, h)
    return {"light_day14": float(l_.mean()), "heavy_day14": float(h.mean()), "diff": d, "p": p,
            "later_added": [it.get("later_added", 0) for it in world["items"]["t5b_heavy"]],
            "pass": bool(d >= 0.15 and p < 0.05)}


def t5c(world, res):
    ia, ib = _rank_pair(world, "t5c_daily", "unrehearsed")
    out = {"shared_control": "the unrehearsed set is also the control of test 5 and the light arm of 5b (D1)"}
    ok = True
    for day, margin in ((7, 0.20), (14, 0.30)):
        r = np.array([x[0] for x in item_recall(world, res, "t5c_daily", day)])[ia]
        u = np.array([x[0] for x in item_recall(world, res, "unrehearsed", day)])[ib]
        d, p = float(r.mean() - u.mean()), mcnemar(r, u)
        out[f"day{day}"] = {"rehearsed": float(r.mean()), "unrehearsed": float(u.mean()), "diff": d, "p": p}
        ok = ok and d >= margin and p < 0.05
    out["pass"] = bool(ok)
    return out


def t6(world, res_sleep, res_none, res_dose):
    s = [x[0] for x in item_recall(world, res_sleep, "oneshot", 1)]
    n = [x[0] for x in item_recall(world, res_none, "oneshot", 1)]
    d = [x[0] for x in item_recall(world, res_dose, "oneshot", 1)]
    fs, fn = t1(world, res_sleep)["false_recall"], t1(world, res_none)["false_recall"]
    out = {"sleep": float(np.mean(s)), "none": float(np.mean(n)), "dose": float(np.mean(d)),
           "p_sleep_none": mcnemar(s, n), "p_sleep_dose": mcnemar(s, d), "false_sleep": fs, "false_none": fn,
           "n": len(s)}
    out["pass"] = bool(out["sleep"] - out["none"] >= 0.10 and out["p_sleep_none"] < 0.05 and
                       out["sleep"] - out["dose"] >= 0.05 and out["p_sleep_dose"] < 0.05 and
                       fs is not None and fn is not None and fs - fn <= 0.05)
    return out


def t6a(world, res, rng_seed=0, n_shuffle=1000, skip_first_s=0.0):
    """Decode each 100 ms sleep bin with >= 5 CA3 spikes to the visited place whose CA3 visit template correlates
    best; collapse repeats; score = fraction of consecutive decoded pairs that are consecutive visits of that day's
    route (either direction; passes collapsed, not errors); compare with 1,000 shuffles of the same decoded places."""
    tmpl = {int(k): np.array(v["v"]) for k, v in res["templates_ca3"].items() if int(k) < 24}
    rng = np.random.default_rng(rng_seed)
    hits, total, null = 0, 0, np.zeros(n_shuffle)
    for sl in res["sleep"]:
        visits = [p for p in sl["route"]]
        steps = set()
        for a, b in zip(visits, visits[1:]):
            if a != b:
                steps.add((a, b))
                steps.add((b, a))
        bins = np.array(sl["ca3_bins"])[int(skip_first_s * 10):]
        dec = []
        for v in bins:
            if v.sum() >= 5 and tmpl:
                pl = max(tmpl, key=lambda q: _corr(v, tmpl[q]))
                if not dec or dec[-1] != pl:
                    dec.append(pl)
        pairs = list(zip(dec, dec[1:]))
        if not pairs:
            continue
        hits += sum(p in steps for p in pairs)
        total += len(pairs)
        for k in range(n_shuffle):
            sh = list(rng.permutation(dec))
            null[k] += sum(p in steps for p in zip(sh, sh[1:]) if p[0] != p[1])
    if total == 0:
        return {"match": None, "pass": False, "n_pairs": 0}
    match = hits / total
    null_frac = null / total
    return {"match": match, "null_p95": float(np.percentile(null_frac, 95)), "n_pairs": total,
            "pass": bool(match > np.percentile(null_frac, 95))}


def lures(world, res, lesion=None, day=None):
    """6b and 8a: after an event at A, cue its similar place A' that never had it: false recall at A'."""
    base, tr = baselines(res), truth(world)
    hits = []
    for p in res["probes"]:
        if lesion is None and (p["tag"] != "place" or p["day"] < W.HELD_OUT_FROM):
            continue
        if lesion is not None and (p["tag"] != "pair_dg_lesion" or p.get("day") != day):
            continue
        if p["place"] >= 24:
            continue
        a = world["places"][p["place"]].similar_to
        if a < 0:
            continue
        for g in range(len(W.GROUPS)):
            if _age_days(tr, a, g, p["t"]) is not None and _age_days(tr, p["place"], g, p["t"]) is None:
                hits.append(p["ev_hz"][g] > _thr(base, p.get("day", 48), g))
    v = float(np.mean(hits)) if hits else None
    return {"lure_false_recall": v, "n": len(hits), "pass": bool(v is not None and v <= 0.25)}


def t7(world, res):
    bad = []
    for r in res["rates"]:
        for k in ("ca3", "ca1", "ev"):
            if not 0.05 <= r[k] <= 20:
                bad.append((r["day"], k, r[k]))
        if not 0.02 <= r["dg"] <= 2:
            bad.append((r["day"], "dg", r["dg"]))
        for k in ("dgi", "ca3i", "ca1i"):
            if not 1 <= r[k] <= 60:
                bad.append((r["day"], k, r[k]))
        if r["w_max_frac"] > 0.20:
            bad.append((r["day"], "w_max_frac", r["w_max_frac"]))
    act = defaultdict(list)
    for p in res["probes"]:
        if p["tag"] == "place" and p["place"] < 24:
            act["dg"].append(np.mean(np.array(p["dg"]) >= 1))
            act["ca3"].append(np.mean(np.array(p["ca3"]) >= 1))
    fr = {k: float(np.mean(v)) for k, v in act.items()}
    if fr and not 0.02 <= fr["dg"] <= 0.10:
        bad.append(("all", "dg_active", fr["dg"]))
    if fr and not 0.05 <= fr["ca3"] <= 0.30:
        bad.append(("all", "ca3_active", fr["ca3"]))
    return {"violations": bad[:50], "n_violations": len(bad), "active": fr, "pass": not bad}


def t8(world, res, res_8c=None):
    base3 = t3(world, res)
    les = []
    for a, b in world["pairs"]:
        les.append(_cos(_probe(res, "pair_dg_lesion", a, 48, "dg")["ca3"], _probe(res, "pair_dg_lesion", b, 48, "dg")["ca3"]))
    lure0 = lures(world, res)["lure_false_recall"] or 0.0
    lure1 = lures(world, res, lesion="dg", day=48)["lure_false_recall"] or 0.0
    a_ok = (np.mean(les) - base3["pair_overlap_mean"] >= 0.20 and np.mean(les) > 0.60 and lure1 - lure0 >= 0.15)
    full, lesr = t4(world, res)["trained_r"], t4(world, res, lesion_tag="half_rec_lesion")["trained_r"]
    b_ok = full is not None and lesr is not None and full - lesr >= 0.15 and lesr <= 0.71
    out = {"8a": {"pair_overlap": base3["pair_overlap_mean"], "pair_overlap_lesion": float(np.mean(les)),
                  "lure": lure0, "lure_lesion": lure1, "pass": bool(a_ok)},
           "8b": {"r": full, "r_lesion": lesr, "pass": bool(b_ok)}}
    if res_8c is not None:
        hit = t1b(world, res_8c)["next_day_hit"]
        fal = t1(world, res_8c)["false_recall"]
        out["8c"] = {"new_pair_hit": hit, "false_recall": fal, "place_code_kept": t3(world, res_8c)["a_pass"],
                     "pass": bool(hit is not None and fal is not None and hit <= fal + 0.10 and t3(world, res_8c)["a_pass"])}
    return out


def base_rate_predictor(world, res):
    """Non-spiking control: predicts the n most frequent event groups at every place, n chosen so its false recall
    is closest to the circuit's; returns its 0 to 2 day hit rate."""
    rows = recall_by_place(world, res)
    freq = np.bincount([g for (pl, g), ts in truth(world).items() for _ in ts], minlength=len(W.GROUPS))
    order = list(np.argsort(-freq))
    circ_false = t1(world, res)["false_recall"] or 0.0
    best = None
    for n in range(len(W.GROUPS) + 1):
        top = set(order[:n])
        fal = [r["g"] in top for r in rows if r["age"] is None]
        hit = [r["g"] in top for r in rows if r["age"] is not None and 0 <= r["age"] <= 2]
        f, h = (float(np.mean(fal)) if fal else 0.0), (float(np.mean(hit)) if hit else 0.0)
        if best is None or abs(f - circ_false) < abs(best[1] - circ_false):
            best = (n, f, h)
    return {"n_groups": best[0], "false_recall": best[1], "hit_0_2": best[2]}
