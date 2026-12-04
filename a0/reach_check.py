"""D15 (DEVIATIONS.md D15): planted reach check of BTSP-sized set-1 associations through the D14 route. Report-only;
licenses nothing under D11 and gates nothing. Never written as a D10 record: the record is
results/reach_check/<V>/reach_record.json and carries "report-only; licenses nothing (D11)".

    python -m a0.reach_check run --seeds 101 102 103 104 105            # one process (about 77 min)
    python -m a0.reach_check run --seeds 101 102 103 --no-evaluate      # two processes (3 and 2 seeds) ...
    python -m a0.reach_check run --seeds 104 105 --no-evaluate
    python -m a0.reach_check evaluate                                   # ... then the record
    python -m a0.reach_check run --seeds 101 --time-scale 0.01          # 1% dry run, NOT A RESULT

Per seed (D15 items 1 to 5): D14 plasticity-off days 1 to 5, freeze at L 5 (runner invariants; G1 reported, no stop);
D10's pair draws (a0/positive_control.choose_pairs, imported); per round 3 mapping cues each of P and P' (recorded);
four planted states (S1 = set-1 EC(P) -> ens(G) at 1.46, 1.61, 2.02, 2.41 x w0, D10's compensation, control pair
excluded) and one L0 state, each with its own hash, 100-cue baseline and G2 cue set, 10 cues of P and 10 of P'; in
the planted states also 10 loop-cut cues of P (group G's set-2 synapses disabled for the cue, restored, hash-checked).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import encoder as E, tests as T, world as W  # noqa: E402
from cpm.circuit import EV_CELLS  # noqa: E402
from a0 import d11 as D11, guards as G, positive_control as PC, route as RT, runner as A  # noqa: E402

LEVELS = (1.46, 1.61, 2.02, 2.41)
SEEDS = (101, 102, 103, 104, 105)
N_CUES, N_MAP = 10, 3
OUT_NAME = "reach_check"                  # D15s: a wrapper may set another results folder
BANNER = ["Stage A0. Mechanism only, synthetic data. Not a Stage A result.", "D15, report-only; licenses nothing (D11)"]


def plant_level(c, planted, protected, level) -> dict:
    """D15 item 2: planted synapses to level x w0, D10's compensation (one common factor on the unplanted, unprotected
    synapses of that set onto each planted cell, so its sum equals its start target; over-target fallback as D10)."""
    conflict = planted & protected
    planted = planted & ~protected
    idx = np.nonzero(planted)[0]
    c.w[idx] = level * c.w0[idx]
    over, devs = 0, []
    for p, s in sorted(set(zip(c.post[idx].tolist(), c.plastic[idx].tolist()))):
        q = c.pl_idx[c.pl_ptr[p]:c.pl_ptr[p + 1]]
        q = q[c.plastic[q] == s]
        Pq, Kq, Oq = q[planted[q]], q[protected[q]], q[~planted[q] & ~protected[q]]
        tgt = c.target[p, s]
        rem = tgt - c.w[Pq].sum() - c.w[Kq].sum()
        if rem < 0:
            over += 1
            c.w[Pq] = max(tgt - c.w[Kq].sum(), 0.0) / len(Pq)
            c.w[Oq] = 0.0
        elif c.w[Oq].sum() > 0:
            c.w[Oq] *= rem / c.w[Oq].sum()
        devs.append(abs(c.w[q].sum() - tgt))
    pm = c.plastic > 0
    chk = {"level": level, "n_planted": int(len(idx)), "n_conflict_kept_at_w0": int(conflict.sum()),
           "n_cells_over_target": over, "max_abs_sum_minus_target": float(max(devs) if devs else 0.0),
           "planted_at_level": bool(over > 0 or np.allclose(c.w[idx], level * c.w0[idx], rtol=0, atol=0)),
           "protected_at_w0": bool(np.array_equal(c.w[protected], c.w0[protected])),
           "set2_at_w0": bool(np.array_equal(c.w[c.plastic == 2], c.w0[c.plastic == 2])),
           "n_above_w_max_declared_exception": int(np.sum(c.w[pm] > c.wcap[pm] + 1e-12)),
           "frac_plastic_at_or_above_w_max": float(np.mean(c.w[pm] >= c.wcap[pm] - 1e-12))}
    chk["plant_checks_pass"] = bool(chk["max_abs_sum_minus_target"] <= 1e-9 and chk["protected_at_w0"]
                                    and chk["set2_at_w0"] and chk["planted_at_level"])
    if not chk["plant_checks_pass"]:
        raise A.HarnessFault(f"D15 plant checks failed: {chk}")
    return chk


class ReachRunner(RT.RouteRunner):
    def __init__(self, world, params, seed):
        super().__init__(world, params, seed, "plastoff")
        self.dry_ignore_g1 = True                    # D15 item 1: G1 reported, no stop

    def _enter_state(self, name, fn):
        c = self.c
        self._held = (c.w.copy(), c.v_rest.copy())
        info = fn()
        self.state = name
        self.expect = self.state_hash()
        self.out["d15"]["states"][name] = {"hash": self.expect, **(info or {})}

    def _leave_state(self):
        c = self.c
        c.w[:], c.v_rest[:] = self._held
        self.state = "intact"
        self.expect = self.frozen
        self._check("after leaving a D15 state", self.state_hash())

    def _cut_cue(self, place, g, extra):
        c = self.c
        v0 = c.sl["ev"][0]
        ens = np.asarray(c.ev_ca3[g])
        s2 = np.nonzero((c.plastic == 2) & np.isin(c.post, ens) & (c.pre >= v0 + g * EV_CELLS)
                        & (c.pre < v0 + (g + 1) * EV_CELLS))[0]
        keep = self.expect
        c.enabled[s2] = False
        self.expect = self.state_hash()
        try:
            self._probe(place=place, tag="armA_cut", extra=extra)
        finally:
            c.enabled[s2] = True
            self.expect = keep
        self._check("after a loop-cut cue", self.state_hash())

    def battery(self, L):
        c, w = self.c, self.w
        self.out["d15"] = {"L": L, "states": {}, "rounds": [], "frozen_hash": self.frozen}
        self.out["a0"]["states"] = []
        ens = [np.asarray(e) for e in c.ev_ca3]
        places_t = sorted(int(k) for k in self.out["templates_ca1"] if int(k) < 24)
        rounds, partial = PC.choose_pairs(self.circuit_seed, w, ens, places_t)
        if rounds is None:
            self.out["d15"].update({"no_valid_pair": True, "rounds": partial})
            return
        self.out["d15"]["rounds"] = rounds
        e0 = c.sl["ec"][0]
        for rd in rounds:
            r = rd["round"]
            for pl in (rd["P"], rd["Pc"]):
                for k in range(N_MAP):
                    self._probe(place=pl, tag="map", extra={"day": L, "round": r, "k": k})
            ecP = e0 + np.nonzero(self.R[rd["P"]] > E.REST_HZ)[0]
            ecPc = e0 + np.nonzero(self.R[rd["Pc"]] > E.REST_HZ)[0]
            planted = PC.syn_mask(c, 1, ecP, ens[rd["G"]])
            protected = PC.syn_mask(c, 1, ecPc, ens[rd["Gc"]])
            states = [(f"r{r}_x{lv}", lv) for lv in LEVELS] + [(f"r{r}_L0", None)]
            for name, lv in states:
                if lv is None:
                    def fn():
                        pm = c.plastic > 0
                        c.w[pm] = c.w0[pm]
                        if not np.array_equal(c.w, c.w0):
                            raise A.HarnessFault("D15 L0 did not restore w = w0")
                        return {"l0_equals_w0": True}
                else:
                    def fn(lv=lv):
                        return {"plant": plant_level(c, planted, protected, lv)}
                self._enter_state(name, fn)
                self.out["a0"]["states"].append(name)
                self._cues(L, events=False)
                ex = {"day": L, "round": r, "level": lv}
                for which, pl in (("P", rd["P"]), ("Pc", rd["Pc"])):
                    for k in range(N_CUES):
                        self._probe(place=pl, tag="armA", extra={**ex, "which": which, "k": k})
                if lv is not None:
                    for k in range(N_CUES):
                        self._cut_cue(rd["P"], rd["G"], {**ex, "which": "P", "k": k})
                self._leave_state()
        self._check("end of the D15 battery", self.state_hash())


def analyse_seed(res, world) -> dict:
    d15 = res.get("d15", {})
    out = {"seed": res["circuit_seed"], "status": res["a0"]["status"], "levels": {},
           "plant": {k: v.get("plant") for k, v in d15.get("states", {}).items() if v.get("plant")},
           "no_valid_pair": bool(d15.get("no_valid_pair"))}
    if out["no_valid_pair"] or not str(res["a0"]["status"]).startswith("complete"):
        return out
    rs = 0.3 * float(res["a0"].get("time_scale", 1.0))
    ens = [np.asarray(e) for e in res["ev_ensembles"]]
    by = {}
    for p in res["probes"]:
        by.setdefault(p.get("state"), []).append(p)
    for lv in LEVELS:
        rows = []
        for rd in d15["rounds"]:
            r = rd["round"]
            sp, s0 = by.get(f"r{r}_x{lv}", []), by.get(f"r{r}_L0", [])
            gp = G.g2_state(sp, world, True, "a0b")
            g0 = G.g2_state(s0, world, True, "d6f")
            tp, t0 = G.thresholds(sp), G.thresholds(s0)
            A_ = [p for p in sp if p["tag"] == "armA"]
            cut = [p for p in sp if p["tag"] == "armA_cut"]
            A0 = [p for p in s0 if p["tag"] == "armA"]
            hit = lambda p, g, t: bool(p["ev_hz"][g] > t[g])  # noqa: E731
            P_ = [p for p in A_ if p["which"] == "P"]
            Pc = [p for p in A_ if p["which"] == "Pc"]
            g_, gc = rd["G"], rd["Gc"]
            row = {"round": r, "counts": bool(gp["pass"] and g0["pass"]),
                   "g2": {"planted": gp["pass"], "L0": g0["pass"], "planted_violations": [v[0] for v in gp["violations"]],
                          "planted_gt100_max": gp["seizure"]["max_ca3_gt100"]},
                   "liveness": {"planted": D11.liveness(sp, world, res["templates_ca1"]),
                                "L0": D11.liveness(s0, world, res["templates_ca1"])},
                   "planted_hit": [hit(p, g_, tp) for p in P_], "control_false": [hit(p, gc, tp) for p in Pc],
                   "cross_P_read_Gc": [hit(p, gc, tp) for p in P_], "cross_Pc_read_G": [hit(p, g_, tp) for p in Pc],
                   "L0_hit": [hit(p, g_, t0) for p in A0 if p["which"] == "P"],
                   "open_loop_hit": [hit(p, g_, tp) for p in cut],
                   "ens_spikes_per_s_intact": [float(np.asarray(p["ca3"])[ens[g_]].sum() / rs) for p in P_],
                   "ens_spikes_per_s_cut": [float(np.asarray(p["ca3"])[ens[g_]].sum() / rs) for p in cut],
                   "ca1r_G_spikes": [float(np.sum(p["lay"]["ca1r_counts"][g_ * 12:(g_ + 1) * 12])) for p in P_],
                   "ec5_G_spikes": [float(np.sum(p["lay"]["ec5_counts"][g_ * 12:(g_ + 1) * 12])) for p in P_],
                   "event_group_spikes": [float(p["ev_hz"][g_] * rs * EV_CELLS) for p in P_],
                   "eci_hz": [p["lay"]["eci"] for p in P_], "p99_planted": tp[g_], "p99_L0": t0[g_]}
            rows.append(row)
        out["levels"][str(lv)] = rows
    return out


def evaluate(per) -> dict:
    out = {}
    for lv in LEVELS:
        def col(key):
            vals, pooled = [], []
            for s in per:
                v = [x for row in s["levels"].get(str(lv), []) if row["counts"] for x in row[key]]
                vals.append(float(np.mean(v)) if v else None)
                pooled += v
            return vals, pooled
        hit, ph = col("planted_hit")
        l0, p0 = col("L0_hit")
        cf, _ = col("control_false")
        x1, _ = col("cross_P_read_Gc")
        x2, _ = col("cross_Pc_read_G")
        ol, _ = col("open_loop_hit")
        ei, _ = col("ens_spikes_per_s_intact")
        ec, _ = col("ens_spikes_per_s_cut")
        mc = T.mcnemar(ph, p0) if ph and len(ph) == len(p0) else 1.0
        rule = {"A1_planted_hit": PC.rule(hit, lambda v: v >= 0.80),
                "A2_control_false": PC.rule(cf, lambda v: v <= 0.10),
                "A2_cross_P_read_Gc": PC.rule(x1, lambda v: v <= 0.10),
                "A2_cross_Pc_read_G": PC.rule(x2, lambda v: v <= 0.10),
                "A3_L0_hit": PC.rule(l0, lambda v: v <= 0.10),
                "A3_drop": PC.rule([None if (a is None or b is None) else a - b for a, b in zip(hit, l0)],
                                   lambda v: v >= 0.70),
                "A3_mcnemar": {"p": mc, "n_pairs": len(ph), "pass": bool(ph and mc < 0.05)}}
        out[str(lv)] = {"planted_hit_per_seed": hit, "planted_hit_pooled": [int(sum(ph)), len(ph),
                                                                           PC.clopper_pearson(int(sum(ph)), len(ph))],
                        "control_false_per_seed": cf, "cross_P_read_Gc": x1, "cross_Pc_read_G": x2, "L0_hit_per_seed": l0,
                        "open_loop_hit_per_seed": ol, "ens_spikes_per_s_intact": ei, "ens_spikes_per_s_cut": ec,
                        "d10_style_rule": {"label": "D10-style rule, report-only, not a D10 verdict", "items": rule,
                                           "all_hold": all(x["pass"] for x in rule.values())}}
    curve = []
    for s in per:
        for lv in LEVELS:
            for row in s["levels"].get(str(lv), []):
                curve += [{"level": lv, "open_loop_ens_spikes_per_s": r_, "open_loop_hit": h}
                          for r_, h in zip(row["ens_spikes_per_s_cut"], row["open_loop_hit"])]
    return {"levels": out, "hit_vs_open_loop_rate": curve}


def run_seed(seed, out_dir, scale):
    params, params_sha = RT.load_params()
    eci_to_event = params.get("eci_to_event")
    params = A.apply_time_scale(scale, params)
    world = W.build(1)
    r = ReachRunner(world, params, seed)
    r.out["a0"].update({"world": 1, "d13_version": RT.version(), "circuit_version": RT.version(), "time_scale": scale,
                        "params_sha256": params_sha, "eci_to_event": eci_to_event,
                        "n_dropped_eci_to_event": getattr(r.c, "n_dropped", None),
                        "dry_run": scale != 1.0, "label": " ".join(BANNER) + (" DRY RUN: NOT A RESULT." if scale != 1.0
                                                                              else "")})
    out = out_dir / f"w1_s{seed}_d15.json"
    if out.exists() and scale == 1.0:
        raise SystemExit(f"{out} exists: refusing to overwrite")
    res = r.run_a0(out)
    print(json.dumps({"seed": seed, "status": res["a0"]["status"], "sim_s": round(res["sim_s"], 1),
                      "wall_s": round(res["wall_s"], 1), "hash_checks": res["a0"]["n_hash_checks"]}), flush=True)


def build_record(out_dir, seeds, dry):
    world = W.build(1)
    per = []
    for s in seeds:
        res = json.loads((out_dir / f"w1_s{s}_d15.json").read_text(encoding="utf-8"))
        per.append(analyse_seed(res, world))
        del res
    rec = {"banner": BANNER, "status": "report-only; licenses nothing (D11)", "version": RT.version(),
           "dry_run": dry, "seeds": list(seeds), "per_seed": per, "evaluation": evaluate(per),
           "wording": "a planted pattern is 'detected' or 'not detected'; never recall"}
    (out_dir / "reach_record.json").write_text(json.dumps(rec, indent=1, default=str), encoding="utf-8")
    print(json.dumps({lv: {"hit": v["planted_hit_per_seed"], "rule": v["d10_style_rule"]["all_hold"]}
                      for lv, v in rec["evaluation"]["levels"].items()}, indent=1, default=str))


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    rp = sub.add_parser("run")
    rp.add_argument("--seeds", type=int, nargs="+", default=list(SEEDS))
    rp.add_argument("--time-scale", type=float, default=1.0)
    rp.add_argument("--no-evaluate", action="store_true")
    ep = sub.add_parser("evaluate")
    ep.add_argument("--seeds", type=int, nargs="+", default=list(SEEDS))
    ep.add_argument("--dry", action="store_true")
    a = ap.parse_args(argv)
    v = RT.version()
    dry = getattr(a, "time_scale", 1.0) != 1.0 or getattr(a, "dry", False)
    out_dir = ROOT / "results" / (OUT_NAME + "_dry" if dry else OUT_NAME) / v
    out_dir.mkdir(parents=True, exist_ok=True)
    if a.cmd == "evaluate":
        build_record(out_dir, a.seeds, dry)
        return 0
    from a0 import d13 as D
    if not dry and D.busy():
        raise SystemExit(f"{D.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    t0 = time.time()
    for s in a.seeds:
        run_seed(s, out_dir, a.time_scale)
    if not a.no_evaluate:
        build_record(out_dir, a.seeds, dry)
    print(json.dumps({"out_dir": str(out_dir), "wall_s": round(time.time() - t0, 1)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
