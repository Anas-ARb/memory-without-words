"""D18 (DEVIATIONS.md D18): the shortest end-to-end learning test. BTSP on set 1 at cap 3 (option (i), one plateau per
cell per visit window) on D16, world 1, lived day 1 learned, read fresh on day 2 at 06:00 with D15's battery, against a
BTSP-off twin (D16's code path). Report-only; licenses nothing under D11; a lived pairing is "detected" or "not
detected", never recall.

    python -m a0.d18 check-2cell                     # build check: the kernel's update helper against a fine integration
    python -m a0.d18 check-identity                  # build check: switch off == D16 (seed 101, day 1 state hash)
    python -m a0.d18 run --seed 101 --arm B          # B: BTSP; T: BTSP-off twin
    python -m a0.d18 run --seed 101 --arm B --time-scale 0.01      # 1% dry run, NOT A RESULT
    python -m a0.d18 evaluate
"""
from __future__ import annotations

import argparse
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
from a0 import d11 as D11, d16 as D16, guards as G, positive_control as PC, runner as A  # noqa: E402
from cpm import encoder as E, world as W  # noqa: E402
from cpm.circuit_d16 import D16Circuit  # noqa: E402
from cpm.circuit_d18 import D18Circuit, btsp_dw  # noqa: E402

RT = WR.RT
PARAMS_FILE = ROOT / "a0" / "params_d18.json"
PAIRS_FILE = ROOT / "a0" / "d18_day1_pairs.json"
VERSION_FILES = D16.VERSION_FILES + ("cpm/circuit_d18.py", "a0/d18.py")
SEEDS = (101, 102, 103, 104, 105)
N_CUES, N_MAP, N_EXTRA = 10, 3, 10
READ_T = W.DAY + 6 * 3600.0                     # item 3: day 2, 06:00
BANNER = ["Stage A0. Mechanism only, synthetic data. Not a Stage A result.",
          "D18 (BTSP end to end), report-only; licenses nothing (D11)"]
BTSP_KEYS = ("btsp", "btsp_wmax", "btsp_trig_frac", "btsp_trig_ms", "btsp_plateau_ms", "btsp_tau_et_s", "btsp_tau_is_s",
             "btsp_et_full_hz", "btsp_kp", "btsp_km", "btsp_ap", "btsp_bp", "btsp_am", "btsp_bm")


def load_params():
    p = json.loads(PARAMS_FILE.read_text(encoding="utf-8"))
    sha = hashlib.sha256(A.canonical(p)).hexdigest()
    p16, sha16 = RT.load_params()               # D16's loader (use_d16)
    if {k: v for k, v in p.items() if k not in BTSP_KEYS} != p16 or p.get("btsp") is not True:
        raise SystemExit("D18 parameter file is not params_d16 plus the BTSP keys")
    return p, sha, p16, sha16


def version() -> str:
    _, sha, _, _ = load_params()

    def fsha(f):
        return hashlib.sha256((ROOT / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    text = "".join(f"{f} {fsha(f)}\n" for f in VERSION_FILES) + f"params {sha}\n"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- pairs (item 2)
def choose_rounds(seed, world, ens):
    pl = json.loads(PAIRS_FILE.read_text(encoding="utf-8"))
    pres = {int(k): set(v) for k, v in pl["groups_presented_by_place_day1"].items()}
    visited = pl["visited_places_day1"]
    O = np.asarray(world["overlap"])
    rng = np.random.default_rng(PC.PAIR_SEED + seed)
    order = rng.permutation(len(pl["pairs"]))
    rounds, usedG = [], []
    for j in order:
        P, Gp = pl["pairs"][j]["P"], pl["pairs"][j]["G"]
        eg = set(ens[Gp].tolist())
        if any(eg & set(ens[g].tolist()) for g in usedG):
            continue
        gcs = [g for g in range(len(W.GROUPS)) if g != Gp and not (eg & set(ens[g].tolist()))
               and g not in pres.get(P, set())]
        if not gcs:
            continue
        Gc = int(rng.choice(gcs))
        pcs = [q for q in visited if q != P and O[P, q] <= PC.OVERLAP_MAX
               and Gp not in pres.get(q, set()) and Gc not in pres.get(q, set())]
        if not pcs:
            continue
        Pc = int(rng.choice(pcs))
        usedG.append(Gp)
        rounds.append({"round": len(rounds) + 1, "P": int(P), "G": int(Gp), "Pc": Pc, "Gc": Gc,
                       "overlap_P_Pc": float(O[P, Pc])})
    if not rounds:
        raise A.HarnessFault("D18: no eligible day-1 pair")
    return rounds


def extras_for(world, P):
    """Item 2: P's similar partner and the place passed just before P's day-1 visit (cued once if the same)."""
    sim = world["places"][P].similar_to
    day1 = [m for m in world["moments"] if m.day == 1]
    i = next(k for k, m in enumerate(day1) if m.place == P and m.dwell_min >= W.MIN_VISIT_MIN)
    prev = day1[i - 1].place if i > 0 else -1
    out = {}
    if sim >= 0:
        out[int(sim)] = ["similar"]
    if prev >= 0:
        out.setdefault(int(prev), []).append("route_prev")
    return out


# ---------------------------------------------------------------- the runner
class D18Runner(RC.ReachRunner):
    def __init__(self, world, params, seed):
        RT.RouteRunner.__init__(self, world, params, seed, "main", lesion_states=())
        self.dry_ignore_g1 = True
        self.windows = []
        e0 = self.c.sl["ec"][0]
        self.ens = [np.asarray(e) for e in self.c.ev_ca3]
        self.e0 = e0

    def syn_p_g(self, P, g):
        ecP = self.e0 + np.nonzero(self.R[P] > E.REST_HZ)[0]
        return np.nonzero(PC.syn_mask(self.c, 1, ecP, self.ens[g]))[0]

    def _visit(self, m):
        groups = self._groups(m.events)
        super()._visit(m)
        c = self.c
        lw = getattr(c, "last_window", None)
        c.last_window = None
        rec = {"day": m.day, "t": m.t, "place": m.place, "groups": groups, "dwell_min": m.dwell_min, "per_group": {}}
        if lw is not None:
            c0 = c.sl["ca3"][0]
            plat = np.nonzero(lw["plat_n"][c0:c.sl["ca3"][1]] > 0)[0] + c0
            ens_all = set(np.concatenate([self.ens[g] for g in groups]).tolist()) if groups else set()
            rec["n_plateau_cells"] = int(len(plat))
            rec["n_plateau_non_ensemble"] = int(sum(1 for x in plat.tolist() if x not in ens_all))
            rec["max_plateaus_per_cell"] = int(lw["plat_n"].max())
        for g in groups:
            idx = self.syn_p_g(m.place, g)
            d = {"n_syn": int(len(idx)), "W_post_scale": float(np.mean(c.w[idx] / c.w0[idx])) if len(idx) else None}
            if lw is not None:
                pos = np.searchsorted(c.s1_idx, idx)
                d["W_pre_scale"] = float(np.mean(lw["w_pre_scale"][pos] / c.w0[idx])) if len(idx) else None
                d["frac_ens_plateau"] = float(np.mean(lw["plat_n"][self.ens[g]] > 0))
            rec["per_group"][str(g)] = d
        self.windows.append(rec)

    def read_level(self, rd):
        """Item 2: the D15 plant level whose mean ens(G) set-1 drive at P equals the lived one (bisection)."""
        c = self.c
        e0 = self.e0
        rate = self.R[rd["P"]]
        cells = self.ens[rd["G"]]
        qs = []
        for cell in cells:
            q = c.pl_idx[c.pl_ptr[cell]:c.pl_ptr[cell + 1]]
            qs.append(q[c.plastic[q] == 1])
        drive = lambda w: float(np.mean([np.sum(w[q] * rate[c.pre[q] - e0]) for q in qs]))  # noqa: E731
        lived = drive(c.w)
        ecP = e0 + np.nonzero(self.R[rd["P"]] > E.REST_HZ)[0]
        ecPc = e0 + np.nonzero(self.R[rd["Pc"]] > E.REST_HZ)[0]
        planted = PC.syn_mask(c, 1, ecP, cells)
        protected = PC.syn_mask(c, 1, ecPc, self.ens[rd["Gc"]])
        c2 = type("Wc", (), {})()
        for k in ("w0", "post", "plastic", "pl_idx", "pl_ptr", "target"):
            setattr(c2, k, getattr(c, k))
        c2.wcap = c.w0 * 2.0

        def d15(lv):
            c2.w = c.w0.copy()
            RC.plant_level(c2, planted, protected, lv)
            return drive(c2.w)
        lo, hi = 0.2, 3.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if d15(mid) < lived else (lo, mid)
        idx = self.syn_p_g(rd["P"], rd["G"])
        return {"read_level": 0.5 * (lo + hi), "lived_drive": lived, "w0_drive": d15(1.0),
                "W_freeze": float(np.mean(c.w[idx] / c.w0[idx]))}

    def battery_d18(self, L, rounds, arm, world):
        c = self.c
        pm = c.plastic > 0
        self.out["d15"] = {"L": L, "states": {}, "rounds": rounds, "frozen_hash": self.frozen}
        self.out["a0"]["states"] = []
        if arm == "B":
            for rd in rounds:
                for pl in (rd["P"], rd["Pc"]):
                    for k in range(N_MAP):
                        self._probe(place=pl, tag="map", extra={"day": L, "round": rd["round"], "k": k})
        states = [("learned", None)] + ([("L0", "l0")] if arm == "B" else [])
        for name, kind in states:
            if kind == "l0":
                def fn():
                    c.w[pm] = c.w0[pm]
                    return {"l0_sets123_equal_w0": bool(np.array_equal(c.w[pm], c.w0[pm]))}
            else:
                def fn():
                    return {}
            self._enter_state(name, fn)
            self.out["a0"]["states"].append(name)
            self._cues(L, events=False)
            for rd in rounds:
                ex = {"day": L, "round": rd["round"]}
                for which, pl in (("P", rd["P"]), ("Pc", rd["Pc"])):
                    for k in range(N_CUES):
                        self._probe(place=pl, tag="armA", extra={**ex, "which": which, "k": k})
                if name == "learned":
                    for k in range(N_CUES):
                        self._cut_cue(rd["P"], rd["G"], {**ex, "which": "P", "k": k})
                    if arm == "B":
                        for pl, kinds in extras_for(world, rd["P"]).items():
                            for k in range(N_EXTRA):
                                self._probe(place=pl, tag="extra", extra={**ex, "which": "extra", "kinds": kinds,
                                                                          "k": k})
            self._leave_state()
        self._check("end of the D18 battery", self.state_hash())


def run_seed(seed, arm, scale):
    p18, sha18, p16, sha16 = load_params()
    V = version()
    params, sha = (p18, sha18) if arm == "B" else (p16, sha16)
    if params.get("eci_to_event") is not False:
        raise SystemExit("D18 needs D16 (eci_to_event false): refusing")
    params = A.apply_time_scale(scale, params)
    dry = scale != 1.0
    out_dir = ROOT / "results" / ("d18_dry" if dry else "d18") / V
    out_path = out_dir / f"w1_s{seed}_{arm}.json"
    if out_path.exists() and not dry:
        raise SystemExit(f"{out_path} exists: refusing to overwrite")
    RT.RouteCircuit = D18Circuit
    world = W.build(1)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    t0 = time.perf_counter()
    r = D18Runner(world, params, seed)
    a0 = r.out["a0"]
    a0.update({"world": 1, "circuit_version": V, "d16_version": WR.D16_VERSION, "time_scale": scale, "dry_run": dry,
               "arm": arm, "params_sha256": sha, "eci_to_event": params.get("eci_to_event"),
               "n_dropped_eci_to_event": getattr(r.c, "n_dropped", None), "btsp": bool(r.c.btsp),
               "label": " ".join(BANNER) + (" DRY RUN: NOT A RESULT." if dry else "")})
    rounds = choose_rounds(seed, world, r.ens)
    try:
        day = 1
        rr = r._live_day(day, by_day)
        gp, gn = r._guard_cues(day)
        g1 = G.g1_day(rr, gp, gn, r.c)
        g1["day"] = day
        a0["g1"].append(g1)
        r._day_probes(day)
        print(json.dumps({"seed": seed, "arm": arm, "day": 1, "wall_s": round(time.perf_counter() - t0, 1),
                          "ca3": round(rr["ca3"], 4), "ca3i": round(rr["ca3i"], 3), "eci": rr.get("eci")}), flush=True)
        r._advance(READ_T)
        c = r.c
        set4_ok = bool(np.all(c.w[c.inh4] == 3.0))
        s1 = c.plastic == 1
        max_w1 = float(np.max(c.w[s1] / c.w0[s1]))
        levels = [{**rd, **r.read_level(rd)} for rd in rounds]
        r.out["d18"] = {"rounds": rounds, "levels": levels, "windows": r.windows, "set4_all_3mV_at_freeze": set4_ok,
                        "max_set1_W_at_freeze": max_w1, "day1_rates": rr}
        if not set4_ok:
            raise A.HarnessFault("D18 gate: set 4 is not exactly 3.0 mV at the freeze")
        if max_w1 > params.get("btsp_wmax", 2.0) + 1e-9:
            raise A.HarnessFault(f"D18 gate: a set-1 weight is above the cap ({max_w1:.4f} x w0)")
        r._freeze(1, False)
        tb = time.perf_counter()
        r.battery_d18(1, rounds, arm, world)
        a0["battery_wall_s"] = time.perf_counter() - tb
        a0["status"] = "complete"
    except A.HarnessFault as e:
        a0["status"] = "harness_fault"
        a0["fault"] = str(e)
    a0["n_hash_checks"] = r.n_hash_checks
    r.out["sim_s"], r.out["wall_s"] = r.sim_s, time.perf_counter() - t0
    r.out["ev_ensembles"] = [(cells - r.c.sl["ca3"][0]).tolist() for cells in r.c.ev_ca3]
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(".tmp")
    tmp.write_text(json.dumps(r.out, default=str), encoding="utf-8")
    tmp.replace(out_path)
    print(json.dumps({"seed": seed, "arm": arm, "status": a0["status"], "fault": a0.get("fault"),
                      "levels": [{k: (round(v, 4) if isinstance(v, float) else v) for k, v in lv.items()
                                  if k in ("round", "P", "G", "read_level", "W_freeze")} for lv in
                                 r.out.get("d18", {}).get("levels", [])],
                      "wall_s": round(r.out["wall_s"], 1), "out": str(out_path)}), flush=True)


# ---------------------------------------------------------------- build checks
def check_2cell():
    """Item 5: one plateau at ET 1; the kernel's Euler helper at DT 0.25 ms against a fine integration (DT 0.005 ms)."""
    p, _, _, _ = load_params()
    lam_is = 1.0 / (1.0 - math.exp(-p["btsp_plateau_ms"] / (p["btsp_tau_is_s"] * 1000.0)))
    args = (p["btsp_wmax"], p["btsp_kp"], p["btsp_km"], p["btsp_ap"], p["btsp_bp"], p["btsp_am"], p["btsp_bm"])

    def integ(dt_ms, T_ms=10000.0):
        w, isg, t = 1.0, 0.0, 0.0
        tau = p["btsp_tau_is_s"] * 1000.0
        for _ in range(int(round(T_ms / dt_ms))):
            drive = lam_is if t < p["btsp_plateau_ms"] else 0.0
            isg += dt_ms / tau * (drive - isg)
            w += btsp_dw(w, 1.0, 1.0 * isg, dt_ms / 1000.0, *args)
            t += dt_ms
        return w
    coarse, fine = integ(0.25), integ(0.005)
    ok = abs(coarse - fine) / fine < 0.01
    print(json.dumps({"W_kernel_dt_0.25ms": coarse, "W_fine_dt_0.005ms": fine, "rel_diff": abs(coarse - fine) / fine,
                      "plan_value_et_saturated": 2.14, "pass": ok}))
    return 0 if ok else 1


def check_identity():
    """Item 5: seed 101, lived day 1 with the D18 circuit and the switch off, against D16's circuit: equal state hash."""
    _, _, p16, _ = load_params()
    world = W.build(1)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    hs = {}
    for name, cls in (("D16Circuit", D16Circuit), ("D18Circuit_switch_off", D18Circuit)):
        RT.RouteCircuit = cls
        r = D18Runner(world, dict(p16), 101)
        r._live_day(1, by_day)
        r._guard_cues(1)
        hs[name] = [r.state_hash(), hashlib.sha256(np.ascontiguousarray(r.c.V).tobytes()).hexdigest(),
                    int(r.c.counts.sum())]
    ok = hs["D16Circuit"] == hs["D18Circuit_switch_off"]
    print(json.dumps({"hashes": hs, "pass": ok}))
    return 0 if ok else 1


# ---------------------------------------------------------------- evaluation
def row_for(res, world, rd, state, thr_state):
    sp = [p for p in res["probes"] if p.get("state") == state]
    tp = G.thresholds(sp)
    g, gc = rd["G"], rd["Gc"]
    rs = 0.3 * float(res["a0"].get("time_scale", 1.0))
    ens = [np.asarray(e) for e in res["ev_ensembles"]]
    mine = [p for p in sp if p.get("round") == rd["round"]]
    P_ = [p for p in mine if p["tag"] == "armA" and p["which"] == "P"]
    Pc = [p for p in mine if p["tag"] == "armA" and p["which"] == "Pc"]
    cut = [p for p in mine if p["tag"] == "armA_cut"]
    ext = [p for p in mine if p["tag"] == "extra"]
    hit = lambda p, gg: bool(p["ev_hz"][gg] > tp[gg])  # noqa: E731
    g2 = G.g2_state(sp, world, True, thr_state)
    return {"g2_pass": g2["pass"], "g2_violations": [v[0] for v in g2["violations"]], "p99": tp[g],
            "hit": [hit(p, g) for p in P_], "control_false": [hit(p, gc) for p in Pc],
            "cross_P_read_Gc": [hit(p, gc) for p in P_], "cross_Pc_read_G": [hit(p, g) for p in Pc],
            "open_loop_hit": [hit(p, g) for p in cut],
            "ens_intact": [float(np.asarray(p["ca3"])[ens[g]].sum() / rs) for p in P_],
            "ens_cut": [float(np.asarray(p["ca3"])[ens[g]].sum() / rs) for p in cut],
            "ca3i_read": [p["lay"]["ca3i"] for p in P_], "eci_read": [p["lay"]["eci"] for p in P_],
            "extras": [{"place": p["place"], "kinds": p["kinds"], "hit_G": hit(p, g)} for p in ext],
            "liveness": D11.liveness(sp, world, res["templates_ca1"])}


def mcnemar_one_sided(x_new, x_ref):
    c = sum(1 for a, b in zip(x_new, x_ref) if a and not b)
    b = sum(1 for a, b2 in zip(x_new, x_ref) if b2 and not a)
    n = b + c
    p = 1.0 if n == 0 else sum(math.comb(n, i) for i in range(c, n + 1)) / 2 ** n
    return {"c_btsp_hit_twin_miss": c, "b_twin_hit_btsp_miss": b, "p_one_sided": p, "n_pairs": len(x_new)}


def evaluate(seeds=SEEDS, dry=False):
    V = version()
    out_dir = ROOT / "results" / ("d18_dry" if dry else "d18") / V
    world = W.build(1)
    per, pooled_b, pooled_t, gates = [], [], [], []
    for s in seeds:
        fb, ft = out_dir / f"w1_s{s}_B.json", out_dir / f"w1_s{s}_T.json"
        if not (fb.exists() and ft.exists()):
            continue
        B = json.loads(fb.read_text(encoding="utf-8"))
        T = json.loads(ft.read_text(encoding="utf-8"))
        rows = []
        for lv in B["d18"]["levels"]:
            rd = {k: lv[k] for k in ("round", "P", "G", "Pc", "Gc")}
            rb = row_for(B, world, rd, "learned", "a0b")
            r0 = row_for(B, world, rd, "L0", "d6f")
            rt = row_for(T, world, rd, "learned", "a0b")
            counts = bool(rb["g2_pass"] and r0["g2_pass"] and rt["g2_pass"])
            lvt = next(x for x in T["d18"]["levels"] if x["round"] == rd["round"])
            gain = float(np.mean(rb["ens_intact"]) / np.mean(rb["ens_cut"])) if np.mean(rb["ens_cut"]) > 0 else None
            gain_t = float(np.mean(rt["ens_intact"]) / np.mean(rt["ens_cut"])) if np.mean(rt["ens_cut"]) > 0 else None
            win = [w for w in B["d18"]["windows"] if w["place"] == rd["P"] and str(rd["G"]) in w["per_group"]]
            rows.append({"round": rd, "counts": counts, "btsp": rb, "L0_hit": [bool(p) for p in
                         [x for x in r0["hit"]]], "twin": rt, "level": lv, "twin_level": lvt,
                         "window": win[0] if win else None, "loop_gain": gain, "loop_gain_twin": gain_t})
            if counts:
                pooled_b += rb["hit"]
                pooled_t += rt["hit"]
        hb = [x for r_ in rows if r_["counts"] for x in r_["btsp"]["hit"]]
        ht = [x for r_ in rows if r_["counts"] for x in r_["twin"]["hit"]]
        dr_b, dr_t = B["d18"]["day1_rates"], T["d18"]["day1_rates"]
        g = {"seed": s, "status_B": B["a0"]["status"], "status_T": T["a0"]["status"],
             "eci_day1_B": dr_b.get("eci"), "eci_day1_T": dr_t.get("eci"),
             "ca3i_day1_B": dr_b["ca3i"], "ca3i_day1_T": dr_t["ca3i"],
             "eci_ok": max(dr_b.get("eci", 0), dr_t.get("eci", 0)) <= 60.0,
             "ca3i_ok": max(dr_b["ca3i"], dr_t["ca3i"]) <= 60.0,
             "loop_gain_ok": all(x is not None and x <= 2.0 for r_ in rows for x in (r_["loop_gain"], r_["loop_gain_twin"])),
             "fields_ok": all(F["a0"].get(k) is not None for F in (B, T)
                              for k in ("params_sha256", "eci_to_event", "n_dropped_eci_to_event"))
             and B["a0"]["eci_to_event"] is False and T["a0"]["eci_to_event"] is False,
             "set4_ok": bool(B["d18"]["set4_all_3mV_at_freeze"] and T["d18"]["set4_all_3mV_at_freeze"]),
             "cap_ok": B["d18"]["max_set1_W_at_freeze"] <= 3.0 + 1e-9}
        g["pass"] = all(v for k, v in g.items() if k.endswith("_ok")) and g["status_B"] == g["status_T"] == "complete"
        gates.append(g)
        per.append({"seed": s, "hit": float(np.mean(hb)) if hb else None, "twin_hit": float(np.mean(ht)) if ht else None,
                    "rows": rows})
    a1 = PC.rule([p["hit"] for p in per], lambda v: v >= 0.80)
    res = {"banner": BANNER, "version": V, "dry_run": dry, "seeds": [p["seed"] for p in per],
           "primary_mcnemar_btsp_vs_twin": mcnemar_one_sided(pooled_b, pooled_t),
           "pooled_hit_btsp": [int(sum(pooled_b)), len(pooled_b)], "pooled_hit_twin": [int(sum(pooled_t)), len(pooled_t)],
           "A1_reported_readability_bar": a1, "gates": gates, "gates_all_pass": all(g["pass"] for g in gates),
           "per_seed": per, "wording": "a lived pairing is 'detected' or 'not detected'; never recall"}
    res["primary_verdict"] = ("detected above the twin" if res["primary_mcnemar_btsp_vs_twin"]["p_one_sided"] < 0.05
                              else "not detected above the twin")
    (out_dir / "d18_record.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("primary_mcnemar_btsp_vs_twin", "primary_verdict", "pooled_hit_btsp",
                                          "pooled_hit_twin", "gates_all_pass")}, default=str))
    print(json.dumps({"A1": {k: a1[k] for k in ("per_seed", "mean", "n_seeds_ok", "pass")}}, default=str))
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check-2cell")
    sub.add_parser("check-identity")
    sub.add_parser("version")
    rp = sub.add_parser("run")
    rp.add_argument("--seed", type=int, required=True)
    rp.add_argument("--arm", choices=("B", "T"), required=True)
    rp.add_argument("--time-scale", type=float, default=1.0)
    ep = sub.add_parser("evaluate")
    ep.add_argument("--dry", action="store_true")
    ep.add_argument("--seeds", type=int, nargs="+", default=list(SEEDS))
    a = ap.parse_args(argv)
    if a.cmd == "version":
        print(version())
        return 0
    if a.cmd == "check-2cell":
        return check_2cell()
    if a.cmd == "evaluate":
        evaluate(a.seeds, a.dry)
        return 0
    from a0 import d13 as D
    if getattr(a, "time_scale", 1.0) == 1.0 and D.busy():
        raise SystemExit(f"{D.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    if a.cmd == "check-identity":
        return check_identity()
    run_seed(a.seed, a.arm, a.time_scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
