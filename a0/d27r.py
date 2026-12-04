"""D27r (DEVIATIONS.md D27r and its builder's amendment): a report-only D21-style one-day learning test on the unfrozen
S10c candidate A08 + B01 (a0/s10c_grid/B01.json). D21's rule unchanged (BTSP cap 3, one plateau per cell per visit
window, the onset gate), arms B and T, seeds 101 to 105, read at day 2 06:00 with D15's battery. Licenses nothing
(D11); not D27; a lived pairing is "detected" or "not detected", never recall. Seed 105 is reported separately.

    python -m a0.d27r identity-d16 --arm B           # item 3.1.3: D16 sizes reproduce the committed D21 run file
    python -m a0.d27r t-vs-off --mode t              # item 3.1.5: arm T day 1 at S10c == BTSP-off (--mode off)
    python -m a0.d27r run --seed 101 --arm B         # the counted runs
    python -m a0.d27r evaluate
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

from a0 import d18 as D18, d20 as D20, d21 as D21, s10c as S  # noqa: E402
from a0 import guards as G, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm.circuit_s10c import S10cCircuit  # noqa: E402

RT = D18.RT
CAND = ROOT / "a0" / "s10c_grid" / "B01.json"
CAND_SHA = "139aab392d97c8401b8a80bd3d211cca4edc3fde720e506d48c59b10bc8739fc"
D21_DIR = next((ROOT / "results" / "d21").glob("*"))
OUT = ROOT / "results" / "d27r"
VERSION_FILES = D21.VERSION_FILES + ("cpm/circuit_s10c.py", "a0/s10c.py", "a0/d27r.py")
LABEL = "D27r, report-only on the unfrozen S10c candidate B01 (A08 + B01); licenses nothing (D11); not D27"
SEEDS = (101, 102, 103, 104, 105)


def version(cand_sha=CAND_SHA) -> str:
    def fsha(f):
        return hashlib.sha256((ROOT / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    text = "".join(f"{f} {fsha(f)}\n" for f in VERSION_FILES) + f"params {cand_sha}\n"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_cand():
    p = json.loads(CAND.read_text(encoding="utf-8"))
    sha = hashlib.sha256(A.canonical(p)).hexdigest()
    if sha != CAND_SHA:
        raise SystemExit(f"D27r: B01.json sha256 {sha[:8]} is not the server's {CAND_SHA[:8]}: refusing")
    if p.get("eci_to_event") is not False:
        raise SystemExit("D27r needs eci_to_event false: refusing")
    return p, sha


def choose_rounds(seed, world, ens, limit):
    """D18.choose_rounds with item 2.2's F1: ensembles count as disjoint if they share at most `limit` cells (0 at 12
    cells, which is D18's rule; floor(0.05 x 120) = 6 at S10c). The shared counts are returned per round."""
    pl = json.loads(D18.PAIRS_FILE.read_text(encoding="utf-8"))
    pres = {int(k): set(v) for k, v in pl["groups_presented_by_place_day1"].items()}
    visited = pl["visited_places_day1"]
    O = np.asarray(world["overlap"])
    rng = np.random.default_rng(D18.PC.PAIR_SEED + seed)
    order = rng.permutation(len(pl["pairs"]))
    rounds, usedG, shared = [], [], []
    for j in order:
        P, Gp = pl["pairs"][j]["P"], pl["pairs"][j]["G"]
        eg = set(ens[Gp].tolist())
        if any(len(eg & set(ens[g].tolist())) > limit for g in usedG):
            continue
        gcs = [g for g in range(len(W.GROUPS)) if g != Gp and len(eg & set(ens[g].tolist())) <= limit
               and g not in pres.get(P, set())]
        if not gcs:
            continue
        Gc = int(rng.choice(gcs))
        pcs = [q for q in visited if q != P and O[P, q] <= D18.PC.OVERLAP_MAX
               and Gp not in pres.get(q, set()) and Gc not in pres.get(q, set())]
        if not pcs:
            continue
        Pc = int(rng.choice(pcs))
        usedG.append(Gp)
        rounds.append({"round": len(rounds) + 1, "P": int(P), "G": int(Gp), "Pc": Pc, "Gc": Gc,
                       "overlap_P_Pc": float(O[P, Pc])})
        shared.append({"round": len(rounds), "shared_with_Gc": len(eg & set(ens[Gc].tolist())),
                       "shared_with_earlier_G": [len(eg & set(ens[g].tolist())) for g in usedG[:-1]]})
    if not rounds:
        raise A.HarnessFault("D27r: no eligible day-1 pair")
    return rounds, shared


class RunawayStop(RuntimeError):
    pass


class D27rRunner(D21.D21Runner):
    def __init__(self, world, params, seed):
        super().__init__(world, params, seed)
        c0, c1 = self.c.sl["ca3"]
        self._ca3 = slice(c0, c1)                      # S10cRunner's slice re-derivation (D24 runner fix)
        self._pm = self.c.plastic > 0
        self.l4 = []

    def _run(self, ms, **kw):
        res = super()._run(ms, **kw)
        if self.frozen is None and int(round(ms / 0.25)) >= 4000:     # D24b form, lived only
            for li, k in enumerate(("dg", "ca3", "ca1", "ev", "ca1r", "ec5")):
                if li < len(self.c.max1s) and self.c.max1s[li] > G.MAX_1S_HZ:
                    raise RunawayStop({"layer": k, "max1s_hz": float(self.c.max1s[li]), "sim_s": self.sim_s})
        if kw.get("bins") and self.frozen is None:                     # L4 with the owner's per-ensemble count
            v0, v1 = self.c.sl["ev"]
            if np.any(self.c.ev_drive[v0:v1] > self.c.p["ev_off_hz"]):
                cnt = res[0]
                c0, c1 = self.c.sl["ca3"]
                r = cnt[c0:c1] / (ms / 1000.0)
                over = r > 100.0
                per = [int(np.sum(over[np.asarray(e) - c0])) for e in self.c.ev_ca3]
                self.l4.append({"t": self.t_last, "n_cells_over_100hz": int(over.sum()), "per_ensemble": per,
                                "max_per_ensemble": int(max(per)), "ms": ms})
        return res


def d16_params():
    p21, _, _, _ = D21.load_params()
    return dict(p21, **S.D16_SIZES, p_ca1r_ca1i=p21["p_ca1_ca1i"])


def run_seed(seed, arm, scale=1.0, mode="s10c"):
    """mode s10c: the counted D27r run on B01; mode d16: D16 sizes with params_d21 (item 3.1.3 identity)."""
    if mode == "d16":
        params, sha = d16_params(), "d16_identity"
        limit = 0
    else:
        params, sha = load_cand()
        limit = int(0.05 * params["ev_ens"])
    if arm == "T":
        params = dict(params, btsp_wmax=2.0, d20_trig_off=True)
    params = A.apply_time_scale(scale, params)
    V = version()
    sub = "d27r" + ("_dry" if scale != 1.0 else "") + ("_d16id" if mode == "d16" else "")
    out_dir = ROOT / "results" / sub / V
    out_path = out_dir / f"w1_s{seed}_{arm}.json"
    if out_path.exists() and scale == 1.0:
        raise SystemExit(f"{out_path} exists: refusing to overwrite")
    RT.RouteCircuit = S10cCircuit
    world = W.build(1)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    t0 = time.perf_counter()
    r = D27rRunner(world, params, seed)
    a0 = r.out["a0"]
    a0.update({"world": 1, "circuit_version": V, "time_scale": scale, "dry_run": scale != 1.0, "arm": arm,
               "cand": "B01" if mode == "s10c" else "D16-size identity", "params_sha256": sha, "label": LABEL,
               "eci_to_event": params.get("eci_to_event"), "n_dropped_eci_to_event": getattr(r.c, "n_dropped", None),
               "sizes": r.c.sizes, "n_cells": r.c.n_cells, "d21_gate": bool(getattr(r.c, "gate", False)),
               "pair_shared_limit": limit})
    rounds, shared = choose_rounds(seed, world, r.ens, limit)
    try:
        rr = r._live_day(1, by_day)
        gp, gn = r._guard_cues(1)
        g1 = G.g1_day(rr, gp, gn, r.c)
        g1["day"] = 1
        a0["g1"].append(g1)
        r._day_probes(1)
        r._advance(D18.READ_T)
        c = r.c
        set4_ok = bool(np.all(c.w[c.inh4] == 3.0))
        s1 = c.plastic == 1
        max_w1 = float(np.max(c.w[s1] / c.w0[s1]))
        levels = [{**rd, **r.read_level(rd)} for rd in rounds]
        r.out["d18"] = {"rounds": rounds, "levels": levels, "windows": r.windows, "set4_all_3mV_at_freeze": set4_ok,
                        "max_set1_W_at_freeze": max_w1, "day1_rates": rr}
        r.out["d27r"] = {"l4": r.l4, "lived_l4_max_cells": r.lived.get("l4_max_cells_over_100hz"), "shared": shared}
        if not set4_ok:
            raise A.HarnessFault("D27r gate: set 4 is not exactly 3.0 mV at the freeze")
        if max_w1 > params.get("btsp_wmax", 2.0) + 1e-9:
            raise A.HarnessFault(f"D27r gate: a set-1 weight is above the cap ({max_w1:.4f} x w0)")
        r._freeze(1, False)
        r.battery_d18(1, rounds, "B" if arm == "B" else "T", world)
        a0["status"] = "complete"
    except RunawayStop as e:
        a0["status"], a0["stop"] = "stopped_H2", e.args[0]
    except A.HarnessFault as e:
        a0["status"], a0["fault"] = "harness_fault", str(e)
    a0["n_hash_checks"] = r.n_hash_checks
    r.out["sim_s"], r.out["wall_s"] = r.sim_s, time.perf_counter() - t0
    r.out["peak_rss_mb"] = A.R.peak_rss_mb()
    r.out["ev_ensembles"] = [(cells - r.c.sl["ca3"][0]).tolist() for cells in r.c.ev_ca3]
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(".tmp")
    tmp.write_text(json.dumps(r.out, default=str), encoding="utf-8")
    tmp.replace(out_path)
    print(json.dumps({"seed": seed, "arm": arm, "mode": mode, "status": a0["status"], "fault": a0.get("fault"),
                      "stop": a0.get("stop"), "wall_s": round(r.out["wall_s"], 1), "peak_rss_mb": r.out["peak_rss_mb"],
                      "levels": [round(x["read_level"], 3) for x in r.out.get("d18", {}).get("levels", [])]}), flush=True)
    return out_path


def identity_d16(arm):
    """Item 3.1.3: D27r's harness at D16 sizes (params_d21, F1 limit 0) reproduces the committed D21 run file."""
    new = json.loads(run_seed(101, arm, mode="d16").read_text(encoding="utf-8"))
    old = json.loads((D21_DIR / f"w1_s101_{arm}.json").read_text(encoding="utf-8"))
    res = D20.c1(new, old)
    print(json.dumps({"identity_d16_arm": arm, **res}))
    (OUT / f"identity_d16_{arm}.json").parent.mkdir(parents=True, exist_ok=True)
    (OUT / f"identity_d16_{arm}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return res["pass"]


def t_vs_off(mode):
    """Item 3.1.5: seed 101 lived day 1 at S10c, arm T (BTSP inert) against S10cCircuit with btsp false."""
    p, _ = load_cand()
    params = dict(p, btsp_wmax=2.0, d20_trig_off=True) if mode == "t" else {k: v for k, v in p.items()
                                                                           if not k.startswith("btsp") and k != "d21_gate"}
    RT.RouteCircuit = S10cCircuit
    world = W.build(1)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    r = D27rRunner(world, params, 101)
    r._live_day(1, by_day)
    out = {"mode": mode, "state_hash": r.state_hash(), "V_hash": hashlib.sha256(np.ascontiguousarray(r.c.V).tobytes()).hexdigest(),
           "n_spikes": int(r.c.counts.sum())}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"t_vs_off_{mode}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out))


def evaluate(seeds=SEEDS):
    V = version()
    out_dir = ROOT / "results" / "d27r" / V
    world = W.build(1)
    per = []
    for s in seeds:
        fb, ft = out_dir / f"w1_s{s}_B.json", out_dir / f"w1_s{s}_T.json"
        if not (fb.exists() and ft.exists()):
            continue
        B = json.loads(fb.read_text(encoding="utf-8"))
        T = json.loads(ft.read_text(encoding="utf-8"))
        ent = {"seed": s, "status": [B["a0"]["status"], T["a0"]["status"]], "rows": []}
        if ent["status"] != ["complete", "complete"]:
            ent["stop_or_fault"] = [B["a0"].get("stop") or B["a0"].get("fault"), T["a0"].get("stop") or T["a0"].get("fault")]
            per.append(ent)
            continue
        eci_det = []
        for lv in B["d18"]["levels"]:
            rd = {k: lv[k] for k in ("round", "P", "G", "Pc", "Gc")}
            rb = D18.row_for(B, world, rd, "learned", "a0b")
            r0 = D18.row_for(B, world, rd, "L0", "d6f")
            rt = D18.row_for(T, world, rd, "learned", "a0b")
            counts = bool(rb["g2_pass"] and r0["g2_pass"] and rt["g2_pass"])
            gain = float(np.mean(rb["ens_intact"]) / np.mean(rb["ens_cut"])) if np.mean(rb["ens_cut"]) > 0 else None
            gain_t = float(np.mean(rt["ens_intact"]) / np.mean(rt["ens_cut"])) if np.mean(rt["ens_cut"]) > 0 else None
            eci_det += [e for e, h in zip(rb["eci_read"], rb["hit"]) if h]
            ent["rows"].append({"round": rd, "shared": next((x for x in B["d27r"]["shared"] if x["round"] == rd["round"]), None),
                                "counts": counts, "hit": rb["hit"], "twin_hit": rt["hit"], "L0_hit": r0["hit"],
                                "control_false": rb["control_false"], "cross1": rb["cross_P_read_Gc"],
                                "cross2": rb["cross_Pc_read_G"], "extras": rb["extras"], "read_level": lv["read_level"],
                                "W_freeze": lv["W_freeze"], "loop_gain": gain, "loop_gain_twin": gain_t,
                                "g2_violations": [rb["g2_violations"], r0["g2_violations"], rt["g2_violations"]]})
        drb, drt = B["d18"]["day1_rates"], T["d18"]["day1_rates"]
        l4b = B["d27r"]["l4"] + T["d27r"]["l4"]
        ent.update({
            "gates": {"eci_day1": max(drb["eci"], drt["eci"]) <= 60.0, "ca3i_day1": max(drb["ca3i"], drt["ca3i"]) <= 60.0,
                      "loop_gain": all(x is not None and x <= 2.0 for r_ in ent["rows"] for x in (r_["loop_gain"], r_["loop_gain_twin"])),
                      "l4": all(x["n_cells_over_100hz"] <= 80 for x in l4b),
                      "set4": B["d18"]["set4_all_3mV_at_freeze"] and T["d18"]["set4_all_3mV_at_freeze"],
                      "cap": B["d18"]["max_set1_W_at_freeze"] <= 3.0 + 1e-9 and T["d18"]["max_set1_W_at_freeze"] <= 2.0 + 1e-9,
                      "fields": all(F["a0"].get(k) is not None for F in (B, T) for k in
                                    ("circuit_version", "params_sha256", "eci_to_event", "n_dropped_eci_to_event", "sizes",
                                     "n_cells"))},
            "l4": {"max_cells_over_100hz": max([x["n_cells_over_100hz"] for x in l4b] or [0]),
                   "max_per_ensemble": max([x["max_per_ensemble"] for x in l4b] or [0])},
            "day1": {"B": {k: drb.get(k) for k in ("ca3", "ca3i", "ca1", "eci", "ca1r", "ec5")},
                     "T": {k: drt.get(k) for k in ("ca3", "ca3i", "ca1", "eci", "ca1r", "ec5")}},
            "eci_read_detected": {"max": float(np.max(eci_det)) if eci_det else None,
                                  "mean": float(np.mean(eci_det)) if eci_det else None,
                                  "n_above_60": int(np.sum(np.array(eci_det) > 60)), "n": len(eci_det)},
            "windows": [{k: w.get(k) for k in ("place", "groups", "n_plateau_cells", "n_plateau_non_ensemble",
                                               "max_plateaus_per_cell", "per_group")} for w in B["d18"]["windows"] if w["groups"]]})
        ent["gates"]["pass"] = all(ent["gates"].values())
        cf = ROOT / "results" / "s10c_retune" / "cloud" / f"B01_s{s}_d4_summary.json"      # item 3.1.4
        if cf.exists():
            ref = json.loads(cf.read_text(encoding="utf-8"))["rates"][0]
            keys = ("ca3", "ca3i", "ca1", "dg", "ev", "eci", "ca1r", "ec5")
            ent["day1_equal_confirmation_run"] = all(drb.get(k) == ref.get(k) for k in keys)
        else:
            ent["day1_equal_confirmation_run"] = "not evaluated (no confirmation summary for this seed)"
        hb = [x for r_ in ent["rows"] if r_["counts"] for x in r_["hit"]]
        ht = [x for r_ in ent["rows"] if r_["counts"] for x in r_["twin_hit"]]
        ent["hit"] = float(np.mean(hb)) if hb else None
        ent["twin_hit"] = float(np.mean(ht)) if ht else None
        per.append(ent)

    def pooled(sel):
        pb = [x for p in per if p["seed"] in sel and p.get("rows") for r_ in p["rows"] if r_["counts"] for x in r_["hit"]]
        pt = [x for p in per if p["seed"] in sel and p.get("rows") for r_ in p["rows"] if r_["counts"] for x in r_["twin_hit"]]
        mc = D18.mcnemar_one_sided(pb, pt)
        return {"mcnemar": mc, "verdict": "detected above the twin" if mc["p_one_sided"] < 0.05 else "not detected above the twin",
                "pooled_hit": [int(sum(pb)), len(pb)], "pooled_twin": [int(sum(pt)), len(pt)]}
    allp = pooled(set(seeds))
    no105 = pooled(set(seeds) - {105})
    a1 = D18.PC.rule([p.get("hit") for p in per], lambda v: v >= 0.80)
    res = {"label": LABEL, "version": V, "primary_all_seeds": allp, "primary_without_105": no105,
           "seed_105": next((p for p in per if p["seed"] == 105), None), "A1_reported": a1,
           "gates_all_pass": all(p.get("gates", {}).get("pass", False) for p in per), "per_seed": per,
           "amendment": "turn-on co-measure not run (D27r builder's amendment); hit table read without its row selector",
           "wording": "a lived pairing is 'detected' or 'not detected'; never recall"}
    (out_dir / "d27r_record.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("primary_all_seeds", "primary_without_105", "gates_all_pass")}, default=str))
    print(json.dumps({"A1": {k: a1[k] for k in ("per_seed", "mean", "n_seeds_ok", "pass")}}, default=str))
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    ip = sub.add_parser("identity-d16")
    ip.add_argument("--arm", choices=("B", "T"), required=True)
    tp = sub.add_parser("t-vs-off")
    tp.add_argument("--mode", choices=("t", "off"), required=True)
    rp = sub.add_parser("run")
    rp.add_argument("--seed", type=int, required=True)
    rp.add_argument("--arm", choices=("B", "T"), required=True)
    rp.add_argument("--time-scale", type=float, default=1.0)
    sub.add_parser("evaluate")
    sub.add_parser("version")
    a = ap.parse_args(argv)
    if a.cmd == "version":
        print(version())
        return 0
    if a.cmd == "evaluate":
        evaluate()
        return 0
    if not (D21.check_c0() and D20.check_c0()):
        raise SystemExit("D27r: C0 failed: refusing")
    A.below_normal()
    if a.cmd == "identity-d16":
        return 0 if identity_d16(a.arm) else 1
    if a.cmd == "t-vs-off":
        t_vs_off(a.mode)
        return 0
    run_seed(a.seed, a.arm, a.time_scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
