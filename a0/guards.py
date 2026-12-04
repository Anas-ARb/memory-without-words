"""Guards G1 (every learning day) and G2 (before any recall is scored, in every state), DEVIATIONS.md D6f with the
readings of D6g items 5 and 6, and the per-cue CA3 item as amended by A0b items 1 and 2 (the original D6f per-cue
reading is computed beside it, as pass_d6f, for the A0b sensitivity column, item 6). Nothing here reads truth or scores recall: G2 counts event groups above their baseline
threshold only to check that event cells are not globally on.
"""
from __future__ import annotations

import numpy as np

EXC = (0.05, 20.0)                 # frozen test 7: excitatory mean rate (CA3, CA1, event cells)
DG = (0.02, 2.0)                   # frozen test 7: DG
INT = (1.0, 60.0)                  # frozen test 7: interneurons
MAX_1S_HZ = 50.0
W_AT_CAP_MAX = 0.20
BOUND_MAX = 0.25                   # D4b bound rule
CA3_CUE = (0.05, 0.30)             # D6f per cue (also the frozen test 7 per-cue reading)
A0B_CUE = (0.03, 0.30)             # A0b items 1 and 2: every cue (3% = 24 of 800 cells)
A0B_MEAN = (0.05, 0.30)            # A0b items 1 and 2: mean over the 24 cues
DG_MEAN = (0.02, 0.10)             # mean over cues
BG_RATIO = 0.5                     # no-cue <= 0.5 x mean cue
BG_POINTS = 0.025                  # mean cue minus no-cue >= 2.5 points
SEL_INPUT_MAX = 0.30               # dissimilar pairs: input overlap <= 0.30
SEL_MARGIN = 0.30                  # same-place minus dissimilar CA3 overlap >= 0.30
SEIZ_EXC_HZ = 50.0
SEIZ_CA3I_HZ = 60.0
SEIZ_GT100_MAX = 0.01
EV_GLOBAL_GROUPS = 5
EV_GLOBAL_MAX = 0.05
EXC_LAYERS = ("dg", "ca3", "ca1", "ev")


def active(v) -> float:
    """Active fraction: at least 1 spike in the read window (test 7's reading)."""
    return float(np.mean(np.asarray(v) >= 1))


def cos(a, b) -> float:
    a, b = np.asarray(a, float), np.asarray(b, float)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12))


def cue_item(fr: dict, rule: str) -> dict:
    """CA3 active fraction per place cue. rule "d6f": every cue inside 5% to 30% (D6f; the frozen test 7 per-cue
    reading). rule "a0b": every cue inside 3% to 30% AND the mean over cues inside 5% to 30% (A0b items 1 and 2)."""
    vals = list(fr.values())
    mean = float(np.mean(vals)) if vals else None
    lo, hi = CA3_CUE if rule == "d6f" else A0B_CUE
    outside = sorted(pl for pl, x in fr.items() if not lo <= x <= hi)
    ok = len(fr) == 24 and not outside
    if rule == "a0b":
        ok = ok and mean is not None and A0B_MEAN[0] <= mean <= A0B_MEAN[1]
    elif rule != "d6f":
        raise ValueError(rule)
    return {"rule": rule, "pass": bool(ok), "cues_outside": outside, "n_cues": len(fr), "mean": mean}


def background(cue_fracs, nocue_frac) -> dict:
    m = float(np.mean(cue_fracs))
    ok = bool(nocue_frac <= BG_RATIO * m and m - nocue_frac >= BG_POINTS)
    return {"mean_cue": m, "nocue": float(nocue_frac), "ratio": float(nocue_frac / m) if m > 0 else None,
            "cue_minus_nocue": m - float(nocue_frac), "pass": ok}


def weight_hist(c, bins=20) -> dict:
    out = {}
    for s in (1, 2, 3):
        m = c.plastic == s
        h, _ = np.histogram(c.w[m] / c.wcap[m], bins=bins, range=(0.0, 1.0))
        out[str(s)] = h.tolist()
    return out


def g1_day(r: dict, guard_place: list, guard_nocue: dict, c) -> dict:
    """G1 on one lived day: r is the driver's day row (rates, theta stats, max 1 s bins, silent windows, weights)."""
    bad = []
    for k in ("ca3", "ca1", "ev"):
        if not EXC[0] <= r[k] <= EXC[1]:
            bad.append(["rate", k, r[k]])
    if not DG[0] <= r["dg"] <= DG[1]:
        bad.append(["rate", "dg", r["dg"]])
    for k in ("dgi", "ca3i", "ca1i"):
        if not INT[0] <= r[k] <= INT[1]:
            bad.append(["rate", k, r[k]])
    for k in EXC_LAYERS:
        if r.get(f"max1s_{k}", 0.0) > MAX_1S_HZ:
            bad.append(["max1s", k, r[f"max1s_{k}"]])
        if r.get(f"silent_win_{k}", 0) > 0:
            bad.append(["silent_visit_windows", k, r[f"silent_win_{k}"]])
    if r["w_min"] < 0.0:
        bad.append(["w_below_0", r["w_min"]])
    if r["w_max_ratio"] > 1.0 + 1e-9:
        bad.append(["w_above_cap", r["w_max_ratio"]])
    if r["w_max_frac"] > W_AT_CAP_MAX:
        bad.append(["w_at_cap", r["w_max_frac"]])
    if r["theta_at_bound"] > BOUND_MAX:
        bad.append(["theta_at_bound", r["theta_at_bound"]])
    fr = {int(p["place"]): active(p["ca3"]) for p in guard_place}
    for p in guard_place:
        for k in ("dg", "ca3", "ca1"):
            if sum(p[k]) == 0:
                bad.append(["silent_guard_cue", k, p["place"]])
    bg = background(list(fr.values()), active(guard_nocue["ca3"]))
    if not bg["pass"]:
        bad.append(["background", bg])
    a0b, d6f = cue_item(fr, "a0b"), cue_item(fr, "d6f")
    viol = bad + ([] if a0b["pass"] else [["ca3_cue_a0b", a0b["cues_outside"], a0b["mean"], len(fr)]])
    return {"pass": not viol, "violations": viol, "other_violations": bad, "ca3_cue_a0b": a0b,
            "pass_d6f": bool(not bad and d6f["pass"]),
            "t7_per_cue": {"pass": d6f["pass"], "cues_outside": d6f["cues_outside"],
                           "note": "frozen test 7 per-cue reading, reported only (A0b item 1)"},
            "ca3_cue": fr,
            "ca3_cue_min": min(fr.values()) if fr else None, "ca3_cue_mean": float(np.mean(list(fr.values()))) if fr else None,
            "dg_cue_mean": float(np.mean([active(p["dg"]) for p in guard_place])) if guard_place else None,
            "background": bg,
            "report": {"ca3_bin_silent": r.get("ca3_bin_silent"),
                       "ca3_gt100_max": max(p["lay"]["ca3_gt100"] for p in guard_place) if guard_place else None,
                       "weight_hist": weight_hist(c), "theta_at_bound": r["theta_at_bound"]}}


def p99(vals) -> float:
    return float(np.percentile(vals, 99)) if len(vals) else float("inf")


def thresholds(probes) -> list:
    """Per event group: the 99th percentile of the state's own 100 baseline cues."""
    base = [p["ev_hz"] for p in probes if p["tag"] == "baseline"]
    if not base:
        return []
    b = np.array(base)
    return [p99(b[:, g]) for g in range(b.shape[1])]


LEARNED_ROLE_STATES = ("intact", "L1")        # A0b item 2: in the main run only


def cue_rule(cond_name: str, state: str) -> str:
    """A0b item 2: the main intact state and L1 use the A0b band; the loss-expected states (plasticity-off control, L0,
    L2, the per-set resets, 8b on recall) keep D6f's band. Shuffled labels and 8c are not named by A0b; they keep the
    unchanged D6f band (their expected result is also a loss)."""
    return "a0b" if (cond_name == "main" and state in LEARNED_ROLE_STATES) else "d6f"


def g2_state(probes: list, world: dict, freeze_ok: bool, rule: str = "d6f") -> dict:
    """G2 on one state's probes (D6f, read as D6g item 5; the per-cue item by A0b item 2 through `rule`)."""
    bad = []
    place = {int(p["place"]): p for p in probes if p["tag"] == "place" and p["place"] is not None and p["place"] < 24}
    nocue = [p for p in probes if p["tag"] == "nocue"]
    rep = {int(p["place"]): p for p in probes if p["tag"] == "pair_rep"}
    fr = {pl: active(p["ca3"]) for pl, p in place.items()}
    dg_mean = float(np.mean([active(p["dg"]) for p in place.values()])) if place else None
    if dg_mean is None or not DG_MEAN[0] <= dg_mean <= DG_MEAN[1]:
        bad.append(["dg_mean", dg_mean])
    bg = background(list(fr.values()), active(nocue[0]["ca3"])) if (fr and nocue) else {"pass": False, "missing": True}
    if not bg["pass"]:
        bad.append(["background", bg])
    O = np.asarray(world["overlap"])
    dis = [cos(place[i]["ca3"], place[j]["ca3"]) for i in range(24) for j in range(i + 1, 24)
           if O[i, j] <= SEL_INPUT_MAX and i in place and j in place]
    same = [cos(place[pl]["ca3"], q["ca3"]) for pl, q in rep.items() if pl in place]
    sel = {"dissimilar_mean": float(np.mean(dis)) if dis else None, "n_dissimilar": len(dis),
           "same_place_mean": float(np.mean(same)) if same else None, "n_same": len(same)}
    sel["margin"] = (sel["same_place_mean"] - sel["dissimilar_mean"]) if (dis and same) else None
    sel["pass"] = bool(sel["margin"] is not None and sel["margin"] >= SEL_MARGIN)
    if not sel["pass"]:
        bad.append(["selectivity", sel])
    lay = [p["lay"] for p in probes if "lay" in p]
    seiz = {"max_exc_hz": {k: max(x[k] for x in lay) for k in EXC_LAYERS} if lay else None,
            "max_ca3i_hz": max(x["ca3i"] for x in lay) if lay else None,
            "max_ca3_gt100": max(x["ca3_gt100"] for x in lay) if lay else None, "n_cues": len(lay)}
    seiz["pass"] = bool(lay and all(v <= SEIZ_EXC_HZ for v in seiz["max_exc_hz"].values())
                        and seiz["max_ca3i_hz"] <= SEIZ_CA3I_HZ and seiz["max_ca3_gt100"] <= SEIZ_GT100_MAX)
    if not seiz["pass"]:
        bad.append(["seizure", seiz])
    thr = thresholds(probes)
    if thr:
        many = [sum(v > t for v, t in zip(p["ev_hz"], thr)) >= EV_GLOBAL_GROUPS for p in place.values()]
        evg = {"frac_cues_5plus": float(np.mean(many)) if many else None}
        evg["pass"] = bool(many and evg["frac_cues_5plus"] <= EV_GLOBAL_MAX)
    else:
        evg = {"pass": False, "missing_baseline": True}
    if not evg["pass"]:
        bad.append(["event_cells_globally_on", evg])
    if not freeze_ok:
        bad.append(["freeze_hash", False])
    cue, d6f = cue_item(fr, rule), cue_item(fr, "d6f")
    viol = bad + ([] if cue["pass"] else [["ca3_cue_outside", cue["cues_outside"], cue["mean"], len(fr)]])
    return {"pass": not viol, "violations": viol, "other_violations": bad, "cue_rule": rule, "ca3_cue_item": cue,
            "pass_d6f": bool(not bad and d6f["pass"]), "ca3_cue_d6f": d6f, "ca3_cue": fr, "ca3_cue_min": min(fr.values()) if fr else None,
            "ca3_cue_mean": float(np.mean(list(fr.values()))) if fr else None, "dg_mean": dg_mean,
            "background": bg, "selectivity": sel, "seizure": seiz, "event_global": evg,
            "baseline_p99": thr, "baseline_zero_groups": [g for g, t in enumerate(thr) if t == 0.0]}
