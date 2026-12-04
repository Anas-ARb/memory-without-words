"""D10: positive control of the recall readouts on D4b at ab6f156 (DEVIATIONS.md D10; audits/2026-10-31_positive_control_
declaration.md section 2). No learning; no recall of lived experience is scored. It scores whether each declared
readout detects one hand-planted place-event association (arms A and B) or one planted place (arm C), and whether L0
removes it. The record it writes is what D11 checks before any recall score.

    python -m a0.positive_control run --seeds 101 102 103 104 105            # the D10 run (PC, Below Normal)
    python -m a0.positive_control run --seeds 101 --time-scale 0.01          # 1% dry run, NOT A RESULT
    python -m a0.positive_control evaluate --dir results/positive_control/<V>

Per circuit seed (item 1): the A0 runner's plasticity-off condition lives world 1 days 1 to 5 (G1 computed and
reported, it does not stop D10), freezes at L 5 (the runner checks w = w0 and theta 0). Then (items 3 to 5): 3 rounds
of pair choice by default_rng(30030 + seed); the place assemblies A(.) from 3 weight-restored full cues per place;
per round four states (planted AB, its L0, planted C, its L0), each with its own hash, its own 100-cue baseline and
the G2 cue set (24 place cues, no-cue, 12 repeat cues), and the arm cues. Readouts and pass criteria: items 6 and 7.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import encoder as E, run as R, tests as T, world as W  # noqa: E402
from a0 import d11 as D11, guards as G, runner as A, stats as S  # noqa: E402

WORLD = 1
SEEDS = (101, 102, 103, 104, 105)
ROUNDS = 3
PAIR_SEED = 30030
MAX_DRAWS = 1000
OVERLAP_MAX = 0.30
N_CUES = 10
N_MAP = 3
CHANCE = 1.0 / 24.0
A0B_REF = Path(__file__).resolve().parents[1] / ("results/a0b_cloud/results/a0b/w1_s101_plastoff.json")
LABEL = ("D10 positive control of the readouts (DEVIATIONS.md D10). Detection of a planted weight pattern; not a recall "
         "score of anything lived; no claim about memory.")


class PlantFault(A.HarnessFault):
    """A plant check failed: the run stops as a harness fault (D10 item 3)."""


# ---------------------------------------------------------------- pair choice (item 4)
def choose_pairs(seed: int, world: dict, ens: list, places_t: list, n_rounds: int = ROUNDS):
    rng = np.random.default_rng(PAIR_SEED + seed)
    O = np.asarray(world["overlap"])
    usedG, usedP, rounds = set(), set(), []
    for r in range(n_rounds):
        for draw in range(1, MAX_DRAWS + 1):
            gs = [g for g in range(len(W.GROUPS)) if g not in usedG]
            ps = [p for p in places_t if p not in usedP]
            if len(gs) < 2 or len(ps) < 4:
                return None, rounds
            Gp, Gc = (int(x) for x in rng.choice(gs, 2, replace=False))
            Pp, Pc = (int(x) for x in rng.choice(ps, 2, replace=False))
            qs = [q for q in ps if q not in (Pp, Pc)]
            Qp, Qc = (int(x) for x in rng.choice(qs, 2, replace=False))
            if (not set(ens[Gp].tolist()) & set(ens[Gc].tolist()) and O[Pp, Pc] <= OVERLAP_MAX
                    and O[Qp, Qc] <= OVERLAP_MAX):
                break
        else:
            return None, rounds
        usedG |= {Gp, Gc}
        usedP |= {Pp, Pc, Qp, Qc}
        rounds.append({"round": r + 1, "G": Gp, "Gc": Gc, "P": Pp, "Pc": Pc, "Q": Qp, "Qc": Qc, "draws": draw,
                       "overlap_P_Pc": float(O[Pp, Pc]), "overlap_Q_Qc": float(O[Qp, Qc])})
    return rounds, rounds


# ---------------------------------------------------------------- the plant (items 2 and 3)
def plant(c, planted: np.ndarray, protected: np.ndarray) -> dict:
    """Planted synapses to cap; for each planted (post cell, set), the unplanted, unprotected synapses of that set onto
    that cell are scaled by one common factor so the cell's incoming sum equals its start target. Protected (control)
    synapses stay at their current value (w0 here) and are never planted: a synapse in both sets stays protected."""
    conflict = planted & protected
    planted = planted & ~protected
    idx_p = np.nonzero(planted)[0]
    c.w[idx_p] = c.wcap[idx_p]
    over, under, devs, not_cap = 0, 0, [], 0
    touched = sorted(set(zip(c.post[idx_p].tolist(), c.plastic[idx_p].tolist())))
    for p, s in touched:
        q = c.pl_idx[c.pl_ptr[p]:c.pl_ptr[p + 1]]
        q = q[c.plastic[q] == s]
        Pq, Kq = q[planted[q]], q[protected[q]]
        Oq = q[~planted[q] & ~protected[q]]
        tgt = c.target[p, s]
        rem = tgt - c.w[Pq].sum() - c.w[Kq].sum()
        if rem < 0:
            over += 1
            c.w[Pq] = max(tgt - c.w[Kq].sum(), 0.0) / len(Pq)
            c.w[Oq] = 0.0
            not_cap += len(Pq)
        elif c.w[Oq].sum() > 0:
            c.w[Oq] *= rem / c.w[Oq].sum()
        else:
            under += 1
        devs.append(abs(c.w[q].sum() - tgt))
    pm = c.plastic > 0
    return {"n_planted": int(len(idx_p)), "n_conflict_kept_at_w0": int(conflict.sum()), "n_cells_set_touched": len(touched),
            "n_cells_over_target": over, "n_cells_not_compensable": under, "n_planted_not_at_cap": not_cap,
            "max_abs_sum_minus_target": float(max(devs) if devs else 0.0),
            "planted_at_cap": bool(np.all(c.w[idx_p] == c.wcap[idx_p])) if over == 0 else False,
            "protected_at_w0": bool(np.array_equal(c.w[protected], c.w0[protected])),
            "set2_at_w0": bool(np.array_equal(c.w[c.plastic == 2], c.w0[c.plastic == 2])),
            "frac_plastic_at_cap": float(np.mean(c.w[pm] >= c.wcap[pm] - 1e-12))}


def syn_mask(c, sset, pre_cells, post_cells):
    return (c.plastic == sset) & np.isin(c.pre, pre_cells) & np.isin(c.post, post_cells)


class D10Runner(A.A0Runner):
    def __init__(self, world, params, seed, rounds=ROUNDS):
        super().__init__(world, params, seed, "plastoff", freeze_day=A.FREEZE_DAY, lesion_states=())
        self.dry_ignore_g1 = True                    # D10 item 1: G1 computed and reported; it does not stop D10
        self.n_rounds = rounds

    def _ec_cells(self, place):
        e0 = self.c.sl["ec"][0]
        return e0 + np.nonzero(self.R[place] > E.REST_HZ)[0]

    def _enter_state(self, name, apply):
        c = self.c
        self._held = (c.w.copy(), c.v_rest.copy())
        info = apply()
        self.state = name
        self.expect = self.state_hash()
        self.out["d10"]["states"][name] = {"hash": self.expect, **(info or {})}

    def _leave_state(self):
        c = self.c
        c.w[:], c.v_rest[:] = self._held
        self.state = "intact"
        self.expect = self.frozen
        self._check("after leaving a D10 state", self.state_hash())

    def round_sets(self, rd, maps):
        """Item 3: the synapse sets of one round, as boolean masks over all synapses. maps: place -> CA3 cells (0 to
        799) of its assembly A(place)."""
        c = self.c
        c3 = c.sl["ca3"][0]
        ens = [np.asarray(e) for e in c.ev_ca3]
        Aab = lambda pl: np.asarray(maps[pl], int) + c3  # noqa: E731
        ensG, ensGc = ens[rd["G"]], ens[rd["Gc"]]
        AP, APc = Aab(rd["P"]), Aab(rd["Pc"])
        ecP, ecPc = self._ec_cells(rd["P"]), self._ec_cells(rd["Pc"])

        def ab_sets(ecX, AX, ensY):
            return (syn_mask(c, 1, ecX, ensY), syn_mask(c, 3, AX, ensY), syn_mask(c, 3, ensY, np.setdiff1d(AX, ensY)))

        s1, s3f, s3b = ab_sets(ecP, AP, ensG)
        k1, k3f, k3b = ab_sets(ecPc, APc, ensGc)
        counts = {"S1": int(s1.sum()), "S3f": int(s3f.sum()), "S3b": int(s3b.sum()),
                  "control_S1": int(k1.sum()), "control_S3f": int(k3f.sum()), "control_S3b": int(k3b.sum()),
                  "A_P": int(len(AP)), "A_Pc": int(len(APc))}
        AQ, AQc = Aab(rd["Q"]), Aab(rd["Qc"])
        ecQ, ecQc = self._ec_cells(rd["Q"]), self._ec_cells(rd["Qc"])
        c1, c3m = syn_mask(c, 1, ecQ, AQ), syn_mask(c, 3, AQ, AQ)
        kc1, kc3 = syn_mask(c, 1, ecQc, AQc), syn_mask(c, 3, AQc, AQc)
        counts_c = {"C_S1": int(c1.sum()), "C_S3": int(c3m.sum()), "control_C_S1": int(kc1.sum()),
                    "control_C_S3": int(kc3.sum()), "A_Q": int(len(AQ)), "A_Qc": int(len(AQc))}
        return s1 | s3f | s3b, k1 | k3f | k3b, counts, c1 | c3m, kc1 | kc3, counts_c

    def _g2_cues(self, L):
        self._cues(L, events=False)                  # 100 baseline, 24 place, no-cue, 12 repeat cues

    def battery(self, L):
        """Replaces the A0 battery: the D10 states and cues (items 3 to 5)."""
        c, w = self.c, self.w
        d10 = self.out["d10"] = {"L": L, "states": {}, "rounds": [], "frozen_hash": self.frozen}
        self.out["a0"]["states"] = []
        ens = [np.asarray(e) for e in c.ev_ca3]
        places_t = sorted(int(k) for k in self.out["templates_ca1"] if int(k) < 24)
        rounds, partial = choose_pairs(self.circuit_seed, w, ens, places_t, self.n_rounds)
        d10["places_with_template"] = places_t
        if rounds is None:
            d10["no_valid_pair"] = True
            d10["rounds"] = partial
            return
        d10["rounds"] = rounds
        # place assemblies in the frozen unplanted state (item 3)
        maps = {}
        for rd in rounds:
            for pl in (rd["P"], rd["Pc"], rd["Q"], rd["Qc"]):
                if pl in maps:
                    continue
                hits = np.zeros(800, int)
                for k in range(N_MAP):
                    pr = self._probe(place=pl, tag="map", extra={"day": L, "k": k})
                    hits += np.asarray(pr["ca3"]) >= 1
                maps[pl] = np.nonzero(hits >= 2)[0]
        c3 = c.sl["ca3"][0]
        d10["assemblies"] = {str(k): v.tolist() for k, v in maps.items()}
        for rd in rounds:
            r = rd["round"]
            planted_ab, protected_ab, counts, planted_c, protected_c, counts_c = self.round_sets(rd, maps)

            def do_plant(planted, protected, cnt):
                def f():
                    chk = plant(c, planted, protected)
                    chk.update(cnt)
                    ok = (chk["max_abs_sum_minus_target"] <= 1e-9 and chk["protected_at_w0"] and chk["set2_at_w0"]
                          and chk["frac_plastic_at_cap"] <= 0.20 and chk["n_cells_not_compensable"] == 0
                          and (chk["planted_at_cap"] or chk["n_cells_over_target"] > 0))
                    chk["plant_checks_pass"] = bool(ok)
                    if not ok:
                        raise PlantFault(f"plant checks failed: {chk}")
                    return {"plant": chk}
                return f

            def do_l0(planted, protected):
                def f():
                    plant(c, planted, protected)             # the planted state, then L0 restores w = w0
                    pm = c.plastic > 0
                    c.w[pm] = c.w0[pm]
                    if not np.array_equal(c.w, c.w0):
                        raise PlantFault("L0 did not restore w = w0")
                    return {"l0_equals_w0": True}
                return f
            for name, fn, kind in ((f"r{r}_AB", do_plant(planted_ab, protected_ab, counts), "AB"),
                                   (f"r{r}_AB_L0", do_l0(planted_ab, protected_ab), "AB"),
                                   (f"r{r}_C", do_plant(planted_c, protected_c, counts_c), "C"),
                                   (f"r{r}_C_L0", do_l0(planted_c, protected_c), "C")):
                self._enter_state(name, fn)
                self.out["a0"]["states"].append(name)
                self._g2_cues(L)
                ex = {"day": L, "round": r}
                if kind == "AB":
                    for which, pl in (("P", rd["P"]), ("Pc", rd["Pc"])):
                        for k in range(N_CUES):
                            self._probe(place=pl, tag="armA", extra={**ex, "which": which, "k": k})
                    for which, g in (("G", rd["G"]), ("Gc", rd["Gc"])):
                        for k in range(N_CUES):
                            self._probe(groups=[g], tag="armB", extra={**ex, "which": which, "k": k})
                else:
                    for which, pl in (("Q", rd["Q"]), ("Qc", rd["Qc"])):
                        self._probe(place=pl, tag="armC_full", extra={**ex, "which": which})
                        for k in range(N_CUES):
                            self._probe(place=pl, half=1, tag="armC_half", extra={**ex, "which": which, "k": k})
                self._leave_state()
        self._check("end of the D10 battery", self.state_hash())


# ---------------------------------------------------------------- readouts per seed (items 5 and 6)
def analyse_seed(res: dict, world: dict) -> dict:
    d10 = res.get("d10", {})
    out = {"seed": res["circuit_seed"], "status": res["a0"]["status"], "no_valid_pair": bool(d10.get("no_valid_pair")),
           "rounds": [], "plant": {k: v.get("plant") for k, v in d10.get("states", {}).items() if v.get("plant")}}
    if out["no_valid_pair"] or not str(res["a0"]["status"]).startswith("complete"):
        return out
    rd_s = READ_S(res)
    tmpl = {int(k): v["v"] for k, v in res["templates_ca1"].items() if int(k) < 24}
    ens = [np.asarray(e) for e in res["ev_ensembles"]]
    by_state = {}
    for p in res["probes"]:
        by_state.setdefault(p.get("state"), []).append(p)
    for rd in d10["rounds"]:
        r = rd["round"]
        names = {"AB": f"r{r}_AB", "AB_L0": f"r{r}_AB_L0", "C": f"r{r}_C", "C_L0": f"r{r}_C_L0"}
        st = {k: by_state.get(v, []) for k, v in names.items()}
        g2 = {k: G.g2_state(v, world, freeze_ok=True, rule=("a0b" if not k.endswith("L0") else "d6f"))
              for k, v in st.items()}
        live = {k: D11.liveness(v, world, res["templates_ca1"]) for k, v in st.items()}
        row = {"round": r, "pair": rd, "g2": {k: {"pass": x["pass"], "violations": [v[0] for v in x["violations"]]}
                                              for k, x in g2.items()},
               "liveness": live,
               "armA_counts": bool(g2["AB"]["pass"] and g2["AB_L0"]["pass"]),
               "armB_counts": bool(g2["AB"]["pass"] and g2["AB_L0"]["pass"]),
               "armC_counts": bool(g2["C"]["pass"] and g2["C_L0"]["pass"])}
        for k in ("AB", "AB_L0"):
            thr = G.thresholds(st[k])
            A_ = sorted([p for p in st[k] if p["tag"] == "armA"], key=lambda p: (p["which"], p["k"]))
            B_ = sorted([p for p in st[k] if p["tag"] == "armB"], key=lambda p: (p["which"], p["k"]))
            hit = lambda p, g: bool(p["ev_hz"][g] > thr[g])  # noqa: E731
            aP = [p for p in A_ if p["which"] == "P"]
            aPc = [p for p in A_ if p["which"] == "Pc"]
            bG = [p for p in B_ if p["which"] == "G"]
            bGc = [p for p in B_ if p["which"] == "Gc"]
            dec = lambda p: T.decode_ca1(p["ca1"], tmpl)  # noqa: E731
            row[k] = {
                "A_planted_hit": [hit(p, rd["G"]) for p in aP],
                "A_control_false": [hit(p, rd["Gc"]) for p in aPc],
                "A_cross_false_P_read_Gc": [hit(p, rd["Gc"]) for p in aP],
                "A_cross_false_Pc_read_G": [hit(p, rd["G"]) for p in aPc],
                "B_planted_correct": [dec(p) == rd["P"] for p in bG],
                "B_control_false": [dec(p) == rd["Pc"] for p in bGc],
                "B_cross_false": [dec(p) == rd["Pc"] for p in bG],
                "B_no_answer_frac": float(np.mean([dec(p) is None for p in bG + bGc])) if (bG + bGc) else None,
                "report": {
                    "planted_ens_spikes_per_P_cue": float(np.mean([np.asarray(p["ca3"])[ens[rd["G"]]].sum() for p in aP])),
                    "planted_ens_spikes_per_G_cue": float(np.mean([np.asarray(p["ca3"])[ens[rd["G"]]].sum() for p in bG])),
                    "event_cell_spikes_per_group_per_P_cue": [float(np.mean([p["ev_hz"][g] * rd_s * 20 for p in aP]))
                                                             for g in range(9)],
                    "ca1_spikes_per_event_cue": float(np.mean([np.sum(p["ca1"]) for p in bG + bGc])),
                    "ca3i_hz_per_cue": float(np.mean([p["lay"]["ca3i"] for p in A_ + B_])),
                    "baseline_p99": thr}}
        for k in ("C", "C_L0"):
            full = {p["which"]: p for p in st[k] if p["tag"] == "armC_full"}
            half = [p for p in st[k] if p["tag"] == "armC_half"]
            rq = [T._corr(p["ca3"], full["Q"]["ca3"]) for p in half if p["which"] == "Q"]
            rqc = [T._corr(p["ca3"], full["Qc"]["ca3"]) for p in half if p["which"] == "Qc"]
            row[k] = {"r_Q": rq, "r_Qc": rqc, "diff": float(np.mean(rq) - np.mean(rqc)),
                      "mean_r_Q": float(np.mean(rq)), "mean_r_Qc": float(np.mean(rqc)),
                      "ca3i_hz_per_cue": float(np.mean([p["lay"]["ca3i"] for p in half]))}
        out["rounds"].append(row)
    return out


def READ_S(res):
    return 0.3 * float(res["a0"].get("time_scale", 1.0))


# ---------------------------------------------------------------- pass criteria (item 7)
def clopper_pearson(k, n, alpha=0.05):
    if n == 0:
        return [None, None]

    def cdf(x, p):
        return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, x + 1))

    def solve(f):
        lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2
            if f(mid):
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
    lower = 0.0 if k == 0 else solve(lambda p: 1 - cdf(k - 1, p) < alpha / 2)
    upper = 1.0 if k == n else solve(lambda p: cdf(k, p) > alpha / 2)
    return [lower, upper]


def seed_value(s, key, state, arm):
    """Pooled over the seed's counted rounds (30 cues per reading if all 3 count); None if no round counts."""
    vals = []
    for row in s["rounds"]:
        if row[f"arm{arm}_counts"]:
            vals += row[state][key]
    return (float(np.mean(vals)) if vals else None), vals


def rule(per_seed, ok):
    vals = [v for v in per_seed if v is not None]
    mean = float(np.mean(vals)) if vals else None
    n_ok = sum(1 for v in per_seed if v is not None and ok(v))
    return {"per_seed": per_seed, "mean": mean, "n_seeds_ok": n_ok,
            "pass": bool(mean is not None and ok(mean) and n_ok >= 4)}


def evaluate(seeds: list) -> dict:
    arms = {}
    # arm A
    def col(key, state, arm):
        return [seed_value(s, key, state, arm)[0] for s in seeds]

    def pooled(key, state, arm):
        out = []
        for s in seeds:
            out += seed_value(s, key, state, arm)[1]
        return out
    hitA, hitA0 = col("A_planted_hit", "AB", "A"), col("A_planted_hit", "AB_L0", "A")
    pA, pA0 = pooled("A_planted_hit", "AB", "A"), pooled("A_planted_hit", "AB_L0", "A")
    itA = {"A1_planted_hit": rule(hitA, lambda v: v >= 0.80),
           "A2_control_false": rule(col("A_control_false", "AB", "A"), lambda v: v <= 0.10),
           "A2_cross_false_P_read_Gc": rule(col("A_cross_false_P_read_Gc", "AB", "A"), lambda v: v <= 0.10),
           "A2_cross_false_Pc_read_G": rule(col("A_cross_false_Pc_read_G", "AB", "A"), lambda v: v <= 0.10),
           "A3_L0_hit": rule(hitA0, lambda v: v <= 0.10),
           "A3_hit_minus_L0": rule([None if (a is None or b is None) else a - b for a, b in zip(hitA, hitA0)],
                                   lambda v: v >= 0.70)}
    mcA = T.mcnemar(pA, pA0) if len(pA) == len(pA0) and pA else 1.0
    itA["A3_mcnemar"] = {"p": mcA, "n_pairs": len(pA), "pass": bool(pA and mcA < 0.05)}
    arms["A"] = {"items": itA, "pooled": {"planted_hit": [int(sum(pA)), len(pA), clopper_pearson(int(sum(pA)), len(pA))],
                                          "L0_hit": [int(sum(pA0)), len(pA0), clopper_pearson(int(sum(pA0)), len(pA0))]}}
    # arm B
    cB, cB0 = col("B_planted_correct", "AB", "B"), col("B_planted_correct", "AB_L0", "B")
    pB, pB0 = pooled("B_planted_correct", "AB", "B"), pooled("B_planted_correct", "AB_L0", "B")
    itB = {"B1_planted_correct": rule(cB, lambda v: v >= 0.70 and v >= CHANCE + 0.40),
           "B2_control_false": rule(col("B_control_false", "AB", "B"), lambda v: v <= CHANCE + 0.10),
           "B2_cross_false": rule(col("B_cross_false", "AB", "B"), lambda v: v <= CHANCE + 0.10),
           "B3_L0_correct": rule(cB0, lambda v: v <= CHANCE + 0.10)}
    mcB = T.mcnemar(pB, pB0) if len(pB) == len(pB0) and pB else 1.0
    itB["B3_mcnemar"] = {"p": mcB, "n_pairs": len(pB), "pass": bool(pB and mcB < 0.05)}
    nans = {st: [float(np.mean([r[st]["B_no_answer_frac"] for r in s["rounds"]])) if s["rounds"] else None
                 for s in seeds] for st in ("AB", "AB_L0")}
    arms["B"] = {"items": itB, "no_answer_frac_per_seed": nans,
                 "pooled": {"planted_correct": [int(sum(pB)), len(pB), clopper_pearson(int(sum(pB)), len(pB))],
                            "L0_correct": [int(sum(pB0)), len(pB0), clopper_pearson(int(sum(pB0)), len(pB0))]}}
    # arm C
    def cdiff(state):
        out = []
        for s in seeds:
            rq = [x for row in s["rounds"] if row["armC_counts"] for x in row[state]["r_Q"]]
            rqc = [x for row in s["rounds"] if row["armC_counts"] for x in row[state]["r_Qc"]]
            out.append(float(np.mean(rq) - np.mean(rqc)) if rq and rqc else None)
        return out
    dC, dC0 = cdiff("C"), cdiff("C_L0")
    data = {(s["seed"], row["round"]): ([row["C"]["diff"]], [row["C_L0"]["diff"]])
            for s in seeds for row in s["rounds"] if row["armC_counts"]}
    sf = S.sign_flip(data) if data else {"T": None, "p": None}
    itC = {"C1_planted_difference": rule(dC, lambda v: v >= 0.10), "C2_L0_difference": rule(dC0, lambda v: v < 0.10),
           "C3_signflip": {**sf, "n_round_values": len(data),
                           "pass": bool(sf["T"] is not None and sf["T"] > 0 and sf["p"] is not None and sf["p"] < 0.05)}}
    arms["C"] = {"items": itC, "abs_r_report": {
        "planted_mean_r_Q": [float(np.mean([row["C"]["mean_r_Q"] for row in s["rounds"]])) if s["rounds"] else None
                             for s in seeds], "against": "test 4's 0.80 and 0.81 (reported, not a D10 item)"}}
    for a in arms.values():
        a["verdict"] = "PASS" if all(it["pass"] for it in a["items"].values()) else "FAIL"
    return arms


# ---------------------------------------------------------------- driver
def g1_compare(res, ref: Path) -> dict:
    """Item 1: seed 101's days 1 to 5 G1 record against the A0b file w1_s101_plastoff.json (reported, not a fault)."""
    if not ref.exists():
        return {"available": False, "ref": str(ref)}
    a = json.loads(ref.read_text(encoding="utf-8"))["a0"]["g1"]
    b = res["a0"]["g1"]
    keys = ("ca3_cue", "ca3_cue_min", "ca3_cue_mean", "background", "dg_cue_mean")
    mism = []
    for x, y in zip(a, b):
        for k in keys:
            xv = {str(kk): vv for kk, vv in x[k].items()} if isinstance(x.get(k), dict) and k == "ca3_cue" else x.get(k)
            yv = {str(kk): vv for kk, vv in y[k].items()} if isinstance(y.get(k), dict) and k == "ca3_cue" else y.get(k)
            if xv != yv:
                mism.append([x["day"], k])
    return {"available": True, "ref": str(ref), "equal": not mism and len(a) == len(b), "mismatches": mism[:20]}


def run_seed(seed: int, out_dir: Path, scale: float, rounds: int = ROUNDS, timing_only: bool = False) -> Path:
    params, _ = A.load_params()
    params = A.apply_time_scale(scale, params)
    world = W.build(WORLD)
    run = D10Runner(world, params, seed, rounds=rounds)
    run.timing_only = timing_only              # timing pilot: every probe record is dropped before the file is written
    run.out["a0"].update({"world": WORLD, "time_scale": scale, "dry_run": scale != 1.0 or rounds != ROUNDS,
                          "label": LABEL, "code_sha256": A.code_hashes()})
    out = out_dir / f"w1_s{seed}_d10.json"
    if out.exists() and scale == 1.0:
        raise SystemExit(f"{out} exists: refusing to overwrite")
    res = run.run_a0(out)
    print(json.dumps({"seed": seed, "status": res["a0"]["status"], "sim_s": round(res["sim_s"], 1),
                      "wall_s": round(res["wall_s"], 1), "wall_per_sim": round(res["wall_s"] / max(res["sim_s"], 1e-9), 4),
                      "hash_checks": res["a0"]["n_hash_checks"], "peak_mb": round(res["peak_rss_mb"])}), flush=True)
    return out


def commit_info():
    try:
        h = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(ROOT), "status", "--short", "--untracked-files=no"],
                               capture_output=True, text=True).stdout.strip()
        return {"commit": h or "unknown", "tracked_changes": dirty.splitlines()}
    except Exception as e:                                           # noqa: BLE001
        return {"commit": f"unknown ({e})"}


def build_record(out_dir: Path, seeds, dry: bool, ref: Path = A0B_REF) -> dict:
    world = W.build(WORLD)
    per, timing = [], []
    g1cmp = None
    for s in seeds:
        res = json.loads((out_dir / f"w1_s{s}_d10.json").read_text(encoding="utf-8"))
        per.append(analyse_seed(res, world))
        timing.append({"seed": s, "sim_s": res["sim_s"], "wall_s": res["wall_s"]})
        if s == 101:
            g1cmp = g1_compare(res, ref)
        per[-1]["g1_pass_days"] = [g["pass"] for g in res["a0"]["g1"]]
        del res
    arms = evaluate(per)
    rec = {"label": LABEL + (" DRY RUN: NOT A RESULT." if dry else ""), "dry_run": dry, "version": D11.version(),
           "version_files": {f: D11.file_sha(f) for f in D11.VERSION_FILES}, "params_sha256": A.PARAMS_SHA256,
           "commit": commit_info(), "seeds": list(seeds), "arms": arms,
           "verdicts": {k: v["verdict"] for k, v in arms.items()},
           "licenses": {"A": "event-group hit rule", "B": "CA1 place decoder", "C": "CA3 half-cue correlation"},
           "g1_compare_seed101_vs_a0b": g1cmp, "per_seed": per, "timing": timing,
           "prediction_declared": "B FAILS; A most likely FAILS on A1 (A2, A3 pass); C most likely PASSES (D10 item 8)"}
    (out_dir / "d10_record.json").write_text(json.dumps(rec, indent=1, default=str), encoding="utf-8")
    print(json.dumps({"verdicts": rec["verdicts"], "version": rec["version"][:12], "dry_run": dry}, indent=1))
    return rec


def busy() -> list:
    if sys.platform != "win32":
        return []
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "Get-Process -Name AION2,UnrealEditor,UE4Editor,UnrealEditor-Cmd -ErrorAction SilentlyContinue"
                        " | Select-Object -ExpandProperty Name"], capture_output=True, text=True)
    return [x for x in r.stdout.split() if x]


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    rp = sub.add_parser("run")
    rp.add_argument("--seeds", type=int, nargs="+", default=list(SEEDS))
    rp.add_argument("--time-scale", type=float, default=1.0, help="dry runs only (output marked NOT A RESULT)")
    rp.add_argument("--rounds", type=int, default=ROUNDS, help="dry runs or timing pilots only")
    rp.add_argument("--no-evaluate", action="store_true")
    rp.add_argument("--timing-only", action="store_true",
                    help="timing pilot (dry): no probe record kept, no evaluation, no readout looked at")
    rp.add_argument("--out-dir", default=None)
    ep = sub.add_parser("evaluate")
    ep.add_argument("--dir", required=True)
    ep.add_argument("--seeds", type=int, nargs="+", default=list(SEEDS))
    ep.add_argument("--dry", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "evaluate":
        build_record(Path(a.dir), a.seeds, a.dry)
        return 0
    dry = a.time_scale != 1.0 or a.rounds != ROUNDS or a.timing_only
    if a.timing_only:
        a.no_evaluate = True
    if not dry:
        if busy():
            raise SystemExit(f"D10 item 9: {busy()} running; close AION2 and Unreal first")
        if sorted(a.seeds) != list(SEEDS) and not a.no_evaluate:
            raise SystemExit("the D10 record needs circuit seeds 101 to 105")
    A.below_normal()
    v = D11.version()
    out_dir = Path(a.out_dir) if a.out_dir else ROOT / "results" / ("positive_control_dry" if dry else "positive_control") / v
    out_dir.mkdir(parents=True, exist_ok=True)
    if not dry and (out_dir / "d10_record.json").exists():
        raise SystemExit(f"{out_dir / 'd10_record.json'} exists: a D10 record is never overwritten")
    t0 = time.time()
    for s in a.seeds:
        run_seed(s, out_dir, a.time_scale, a.rounds, a.timing_only)
    if not a.no_evaluate:
        build_record(out_dir, a.seeds, dry)
    print(json.dumps({"out_dir": str(out_dir), "wall_s": round(time.time() - t0, 1)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
