"""D17 (DEVIATIONS.md D17): departure (c) as M3, the set-4 ceiling at its 3.0 mV start, measured in a two-arm aging
harness on D16 (77c57dc7, run-time substitution as a0/d15_on_d16.py; no version file is edited). Report-only toward
D11; licenses nothing.

Per (seed, arm): days 1 and 2 with sets 1 to 3 held at w0 (a_plus = a_minus = 0, sum conservation and lived decay off)
and set 4 at gain 0 (r0 measured); day 3 with set 4 on (arm C: istdp_wmax 3.0; arm N: 15.0); then per round, from a
copy of the end-of-day-3 state, S1 planted at 2.41 x w0 at the start of day 4, re-planted from w0 at every lived-time
advance at 1 + 1.41 x (1.02 / 1.41)^(age / 2 d), exactly 2.02 at the freeze (end of day 5), and read with D15's
battery for that round (aged state and its L0, set 4 kept).

    python -m a0.d17_harness run --seed 101 --arm C          # one job
    python -m a0.d17_harness run --seed 101 --arm C --time-scale 0.01   # 1% dry run, NOT A RESULT
    python -m a0.d17_harness evaluate
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d15_on_d16 as WR  # noqa: E402

WR.use_d16()
from a0 import reach_check as RC  # noqa: E402  (imported after the substitution, so it sees D16)
RC.RT = WR.RT
from a0 import guards as G, positive_control as PC, runner as A  # noqa: E402
from cpm import encoder as E, world as W  # noqa: E402

RT = WR.RT
V = WR.D16_VERSION
ARMS = {"C": 3.0, "N": 15.0}                   # item 1: istdp_wmax per arm
SEEDS = (101, 102, 103, 104, 105)
LV_FRESH, LV_AGED, AGE_D = 2.41, 2.02, 2.0
STOP_LOSS = (2.02 - 1.9) / 1.02                # item 3 (2): 11.8%
FIXED_DENOM_MV = 8.26                          # the draft's ESTIMATE denominator, reported beside the measured one
OUT = ROOT / "results" / "d17" / V
D15_DIR = ROOT / "results" / "reach_check" / V
D15S_DIR = ROOT / "results" / "reach_sweep" / V
BANNER = ["Stage A0. Mechanism only, synthetic data. Not a Stage A result.",
          "D17 (departure (c), M3), report-only; licenses nothing (D11)"]
A.CONDS["d17"] = {"sleep": "replay"}           # plasticity on; sets 1 to 3 held by zero amplitudes (item 2)


def level_at(age_d):
    return 1.0 + (LV_FRESH - 1.0) * ((LV_AGED - 1.0) / (LV_FRESH - 1.0)) ** (max(age_d, 0.0) / AGE_D)


class Harness(RC.ReachRunner):
    def __init__(self, world, params, seed):
        RT.RouteRunner.__init__(self, world, params, seed, "d17")
        self.dry_ignore_g1 = True
        c = self.c
        pm = c.plastic > 0
        c.homeostasis = lambda: None           # item 2: sum conservation off
        c.decay = lambda lived_s: None         # item 2: lived decay off (the plant schedule replaces it from day 4)
        c.wcap[pm] = np.maximum(c.wcap[pm], 3.0 * c.w0[pm])   # item 2: the frozen plant is not clipped
        self.plant = None

    # ---------------------------------------------------------------- lived days (run_a0's order, no stop)
    def live(self, days, by_day, t0):
        for day in days:
            r = self._live_day(day, by_day)
            gp, gn = self._guard_cues(day)
            g1 = G.g1_day(r, gp, gn, self.c)
            g1["day"] = day
            self.out["a0"]["g1"].append(g1)
            if day < A.FREEZE_DAY:
                self._day_probes(day)
            print(json.dumps({"day": day, "sim_s": round(self.sim_s, 1), "wall_s": round(time.perf_counter() - t0, 1),
                              "ca3": round(r["ca3"], 4), "ca3i": round(r["ca3i"], 3), "eci": r.get("eci"),
                              "set4": self.out["d13"]["daily"][-1].get("set4")}), flush=True)

    # ---------------------------------------------------------------- the plant and its schedule
    def set_plant(self, lv):
        c, p = self.c, self.plant
        pm = c.plastic > 0
        c.w[pm] = c.w0[pm]
        return RC.plant_level(c, p["planted"], p["protected"], lv)

    def start_plant(self, rd):
        c = self.c
        e0 = c.sl["ec"][0]
        ens = [np.asarray(e) for e in c.ev_ca3]
        ecP = e0 + np.nonzero(self.R[rd["P"]] > E.REST_HZ)[0]
        ecPc = e0 + np.nonzero(self.R[rd["Pc"]] > E.REST_HZ)[0]
        self.plant = {"rd": rd, "t0": (A.FREEZE_DAY - 2) * W.DAY, "cells": ens[rd["G"]],
                      "planted": PC.syn_mask(c, 1, ecP, ens[rd["G"]]),
                      "protected": PC.syn_mask(c, 1, ecPc, ens[rd["Gc"]]), "n_updates": 0}
        info = self.set_plant(LV_FRESH)
        self.plant["at_plant"] = {"info": info, "set4": self.set4_sums()}

        def schedule(lived_s, h=self):           # replaces lived decay: S1 re-planted at its age
            age = (h.t_last + lived_s - h.plant["t0"]) / 86400.0
            h.set_plant(level_at(age))
            h.plant["n_updates"] += 1
        c.decay = schedule

    def set4_sums(self):
        c = self.c
        out = []
        for cell in self.plant["cells"]:
            q = c.i4_idx[c.i4_ptr[cell]:c.i4_ptr[cell + 1]]
            out.append([float(c.w[q].sum()), int(len(q))])
        return out

    def increment_mv(self):
        """Item 3 (2) denominator: per ensemble cell, sum over its set-1 inputs of (w - w0) x the input's rate at P x
        tau_e (the weights at 2.02)."""
        c = self.c
        e0 = c.sl["ec"][0]
        rate = self.R[self.plant["rd"]["P"]]
        out = []
        for cell in self.plant["cells"]:
            q = c.pl_idx[c.pl_ptr[cell]:c.pl_ptr[cell + 1]]
            q = q[c.plastic[q] == 1]
            out.append(float(np.sum((c.w[q] - c.w0[q]) * rate[c.pre[q] - e0]) * c.p["tau_e"] / 1000.0))
        return out

    # ---------------------------------------------------------------- freeze and the round's battery
    def freeze_and_read(self, L):
        c = self.c
        c.decay = lambda lived_s: None
        info = self.set_plant(LV_AGED)
        ref = copy.deepcopy(c.w)
        pm = c.plastic > 0
        ref[pm] = c.w0[pm]
        c2 = type("W", (), {})()                 # check (ii): sets 1 to 3 equal plant_level(w0, 2.02) exactly
        for k in ("w", "w0", "post", "plastic", "pl_idx", "pl_ptr", "target", "wcap"):
            setattr(c2, k, getattr(c, k))
        c2.w = ref
        RC.plant_level(c2, self.plant["planted"], self.plant["protected"], LV_AGED)
        if not np.array_equal(c.w[pm], ref[pm]):
            raise A.HarnessFault("D17 check (ii): sets 1 to 3 at the freeze differ from plant_level(w0, 2.02)")
        frz = {"set4": self.set4_sums(), "increment_mv": self.increment_mv(), "info": info}
        self._freeze(L, False)
        rd = self.plant["rd"]
        r = rd["round"]
        self.out["d15"] = {"L": L, "states": {}, "rounds": [rd], "frozen_hash": self.frozen}
        self.out["a0"]["states"] = []
        for pl in (rd["P"], rd["Pc"]):
            for k in range(RC.N_MAP):
                self._probe(place=pl, tag="map", extra={"day": L, "round": r, "k": k})
        for name, lv in ((f"r{r}_x{LV_AGED}", LV_AGED), (f"r{r}_L0", None)):
            if lv is None:
                def fn():
                    c.w[pm] = c.w0[pm]
                    if not np.array_equal(c.w[pm], c.w0[pm]):
                        raise A.HarnessFault("D17 L0 did not restore sets 1 to 3 to w0")
                    return {"l0_sets123_equal_w0": True}
            else:
                def fn():
                    return {"plant": info, "aged": True}
            self._enter_state(name, fn)
            self.out["a0"]["states"].append(name)
            self._cues(L, events=False)
            ex = {"day": L, "round": r, "level": lv}
            for which, pl in (("P", rd["P"]), ("Pc", rd["Pc"])):
                for k in range(RC.N_CUES):
                    self._probe(place=pl, tag="armA", extra={**ex, "which": which, "k": k})
            if lv is not None:
                for k in range(RC.N_CUES):
                    self._cut_cue(rd["P"], rd["G"], {**ex, "which": "P", "k": k})
            self._leave_state()
        self._check("end of the D17 round battery", self.state_hash())
        return frz


def lost(at_plant, frz, r_i, tau_i):
    """Item 3 (2): per round, mean over ensemble cells of the set-4 change x r_CA3i x tau_i, over the mean increment."""
    d_mv = [(f[0] - a[0]) * r_i * tau_i / 1000.0 for a, f in zip(at_plant, frz["set4"])]
    ref_mv = [(f[0] - 3.0 * f[1]) * r_i * tau_i / 1000.0 for f in frz["set4"]]
    inc = float(np.mean(frz["increment_mv"]))
    return {"delta_inh_mv_per_cell": d_mv, "mean_delta_inh_mv": float(np.mean(d_mv)), "mean_increment_mv": inc,
            "lost_frac": float(np.mean(d_mv)) / inc, "lost_frac_fixed_8p26": float(np.mean(d_mv)) / FIXED_DENOM_MV,
            "vs_3mv_reference_mv": float(np.mean(ref_mv))}


def run_job(seed, arm, scale):
    params0, file_sha = RT.load_params()
    if params0.get("eci_to_event") is not False:
        raise SystemExit("D17 needs D16 (eci_to_event false): refusing")
    params = dict(params0, a_plus=0.0, a_minus=0.0, istdp_wmax=ARMS[arm])
    arm_sha = hashlib.sha256(A.canonical(params)).hexdigest()
    params = A.apply_time_scale(scale, params)
    dry = scale != 1.0
    out_dir = OUT.parent.parent / ("d17_dry" if dry else "d17") / V
    out_path = out_dir / f"w1_s{seed}_{arm}.json"
    if out_path.exists() and not dry:
        raise SystemExit(f"{out_path} exists: refusing to overwrite")
    world = W.build(1)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    t0 = time.perf_counter()
    h = Harness(world, dict(params, istdp_wmax=15.0), seed)   # days 1 and 2 identical in both arms (gain 0)
    h.live((1, 2), by_day, t0)
    rec = {"banner": BANNER, "dry_run": dry, "time_scale": scale, "seed": seed, "arm": arm, "version": V,
           "params_sha256": file_sha, "arm_params_sha256": arm_sha, "eci_to_event": params0.get("eci_to_event"),
           "n_dropped_eci_to_event": getattr(h.c, "n_dropped", None), "istdp_wmax": ARMS[arm], "checks": {}}
    if not dry:                                 # check (iii): days 1 and 2 equal the D15s run file's day rates
        ref = json.loads((D15S_DIR / f"w1_s{seed}_d15.json").read_text(encoding="utf-8"))["rates"][:2]
        keys = ("ca3", "ca3i", "ca1", "dg", "ev")
        mine = [{k: d.get(k) for k in keys} for d in h.out["rates"][:2]]
        theirs = [{k: d.get(k) for k in keys} for d in ref]
        rec["checks"]["iii_days12_equal_d15s"] = mine == theirs
        if mine != theirs:
            raise SystemExit(f"D17 check (iii) fault: days 1 and 2 {mine} differ from D15s {theirs}")
    h.c.p["istdp_wmax"] = ARMS[arm]
    h.live((3,), by_day, t0)
    ens = [np.asarray(e) for e in h.c.ev_ca3]
    places_t = sorted(int(k) for k in h.out["templates_ca1"] if int(k) < 24)
    day3_rounds, _ = PC.choose_pairs(seed, world, ens, places_t)      # D17a: reported only
    pick = lambda rs: [{k: x[k] for k in ("round", "P", "Pc", "G", "Gc")} for x in rs or []]  # noqa: E731
    rounds = json.loads((D15_DIR / f"w1_s{seed}_d15.json").read_text(encoding="utf-8"))["d15"]["rounds"]
    rec["rounds"] = pick(rounds)                                       # D17a: D15's own draw at L 5
    rec["day3_draw_reported_only"] = {"rounds": pick(day3_rounds), "places_t_day3": places_t,
                                      "equal_d15": pick(day3_rounds) == pick(rounds)}
    rec["r0"] = h.out["d13"].get("r0")
    rec["days_1_3"] = {"rates": h.out["rates"][:3], "set4": [d.get("set4") for d in h.out["d13"]["daily"]]}
    base = h
    rec["per_round"] = []
    for rd in rounds:
        rr = copy.deepcopy(base)
        rr.c.decay = lambda lived_s: None
        rr.start_plant(rd)
        rr.live((4, 5), by_day, t0)
        frz = rr.freeze_and_read(A.FREEZE_DAY)
        rates45 = rr.out["rates"][3:5]
        r_i = float(np.mean([d["ca3i"] for d in rates45]))
        rr.out["a0"]["status"] = "complete"
        rr.out["a0"]["time_scale"] = scale
        rr.out["ev_ensembles"] = [(cells - rr.c.sl["ca3"][0]).tolist() for cells in rr.c.ev_ca3]
        RC.LEVELS = (LV_AGED,)
        row = RC.analyse_seed(rr.out, world)["levels"][str(LV_AGED)][0]
        battery = [p for p in rr.out["probes"] if str(p.get("state", "")).startswith(f"r{rd['round']}_")]
        rec["per_round"].append({
            "round": rd, "plant_at_start": rr.plant["at_plant"], "n_schedule_updates": rr.plant["n_updates"],
            "freeze": frz, "rates_days_4_5": rates45, "r_ca3i_days_4_5": r_i,
            "set4_daily_days_4_5": [d.get("set4") for d in rr.out["d13"]["daily"][3:5]],
            "per_cell_days_4_5": [d.get("per_cell") for d in rr.out["d13"]["daily"][3:5]],
            "lost": lost(rr.plant["at_plant"]["set4"], frz, r_i, rr.c.p["tau_i"]),
            "row": row, "states": rr.out["d15"]["states"], "n_hash_checks": rr.n_hash_checks,
            "g1": rr.out["a0"]["g1"][3:5], "battery_probes": battery})
        print(json.dumps({"seed": seed, "arm": arm, "round": rd["round"], "hit": sum(row["planted_hit"]),
                          "lost_frac": round(rec["per_round"][-1]["lost"]["lost_frac"], 4),
                          "wall_s": round(time.perf_counter() - t0, 1)}), flush=True)
        del rr
    rec["wall_s"] = time.perf_counter() - t0
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec, default=str), encoding="utf-8")
    tmp.replace(out_path)
    print(json.dumps({"seed": seed, "arm": arm, "out": str(out_path), "wall_s": round(rec["wall_s"], 1)}), flush=True)


def mcnemar_one_sided(ref, new):
    """Item 3 (1): b = ref hit and new miss, c = ref miss and new hit; p = P(X >= b), X ~ Binomial(b + c, 0.5)."""
    b = sum(1 for x, y in zip(ref, new) if x and not y)
    c = sum(1 for x, y in zip(ref, new) if y and not x)
    n = b + c
    p = 1.0 if n == 0 else sum(math.comb(n, i) for i in range(b, n + 1)) / 2 ** n
    return {"b_ref_hit_new_miss": b, "c_ref_miss_new_hit": c, "p_one_sided": p, "n_pairs": len(ref)}


def evaluate(seeds=SEEDS, dry=False):
    d15 = json.loads((D15_DIR / "reach_record.json").read_text(encoding="utf-8"))
    ref = {(s["seed"], row["round"]): row for s in d15["per_seed"] for row in s["levels"][str(LV_AGED)]}
    out_dir = OUT.parent.parent / ("d17_dry" if dry else "d17") / V
    res = {"banner": BANNER, "version": V, "dry_run": dry, "arms": {}}
    for arm in ARMS:
        per_seed, pr, pn, losses, uncounted = [], [], [], [], []
        for s in seeds:
            f = out_dir / f"w1_s{s}_{arm}.json"
            if not f.exists():
                continue
            rec = json.loads(f.read_text(encoding="utf-8"))
            hits = []
            for x in rec["per_round"]:
                row, r = x["row"], x["round"]["round"]
                rrow = ref[(s, r)]
                losses.append(x["lost"])
                if not (row["counts"] and rrow["counts"]):
                    uncounted.append([s, r])
                    continue
                pr += rrow["planted_hit"]
                pn += row["planted_hit"]
                hits += row["planted_hit"]
            per_seed.append({"seed": s, "hit": float(np.mean(hits)) if hits else None,
                             "control_false": float(np.mean([v for x in rec["per_round"] for v in x["row"]["control_false"]])),
                             "L0_hit": float(np.mean([v for x in rec["per_round"] for v in x["row"]["L0_hit"]])),
                             "loop_gain": [float(np.mean(x["row"]["ens_spikes_per_s_intact"]) /
                                                 np.mean(x["row"]["ens_spikes_per_s_cut"])) for x in rec["per_round"]],
                             "eci_days_4_5": [[d.get("eci") for d in x["rates_days_4_5"]] for x in rec["per_round"]],
                             "lost_frac": [x["lost"]["lost_frac"] for x in rec["per_round"]]})
        mc = mcnemar_one_sided(pr, pn)
        lf = float(np.mean([x["lost_frac"] for x in losses])) if losses else None
        a1 = PC.rule([p["hit"] for p in per_seed], lambda v: v >= 0.80)
        res["arms"][arm] = {
            "per_seed": per_seed, "pooled_hit": [int(sum(pn)), len(pn)], "d15_pooled_hit_same_cues": [int(sum(pr)), len(pr)],
            "mcnemar": mc, "lost_frac_pooled_mean": lf,
            "lost_frac_fixed_8p26_pooled_mean": float(np.mean([x["lost_frac_fixed_8p26"] for x in losses])) if losses else None,
            "uncounted_rounds": uncounted, "A1_reported_not_gated": a1,
            "stop": {"1_mcnemar_not_worse": mc["p_one_sided"] >= 0.05, "2_lost_under_11.8pct": lf is not None and lf < STOP_LOSS,
                     "gated": arm == "C"}}
        res["arms"][arm]["stop"]["pass"] = (res["arms"][arm]["stop"]["1_mcnemar_not_worse"]
                                           and res["arms"][arm]["stop"]["2_lost_under_11.8pct"])
    (out_dir / "d17_record.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    for arm, v in res["arms"].items():
        print(arm, json.dumps({"pooled_hit": v["pooled_hit"], "mcnemar": v["mcnemar"], "lost": v["lost_frac_pooled_mean"],
                               "A1": v["A1_reported_not_gated"]["pass"], "stop": v["stop"]}))
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    rp = sub.add_parser("run")
    rp.add_argument("--seed", type=int, required=True)
    rp.add_argument("--arm", choices=sorted(ARMS), required=True)
    rp.add_argument("--time-scale", type=float, default=1.0)
    ep = sub.add_parser("evaluate")
    ep.add_argument("--dry", action="store_true")
    ep.add_argument("--seeds", type=int, nargs="+", default=list(SEEDS))
    a = ap.parse_args(argv)
    if a.cmd == "evaluate":
        evaluate(a.seeds, a.dry)
        return 0
    from a0 import d13 as D
    if a.time_scale == 1.0 and D.busy():
        raise SystemExit(f"{D.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    run_job(a.seed, a.arm, a.time_scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
