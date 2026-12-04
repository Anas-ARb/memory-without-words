"""D20 (DEVIATIONS.md D20): D18 exactly as run, through a recording copy of the kernel (cpm/circuit_d20.py), to split
the set-1 increments inside each event window into BTSP and pair STDP and to record plateau onset, ET and CA3i at onset,
route-neighbour and similar-partner W. Report-only; changes no D18 number; licenses nothing (D11). A pairing stays
"detected" or "not detected"; never recall.

    python -m a0.d20 check-c0                        # text identity of _kernel_d20 against _kernel_d18
    python -m a0.d20 bench --n 1                     # resource rule 2: day-1 timing of n parallel copies
    python -m a0.d20 run --seed 101 --arm B          # B-rec; T-rec (twin through the recording kernel, BTSP inert)
    python -m a0.d20 evaluate
"""
from __future__ import annotations

import argparse
import hashlib
import inspect
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d18 as D18  # noqa: E402  (applies the D16 substitution)
from a0 import guards as G, runner as A  # noqa: E402
from cpm import encoder as E, world as W  # noqa: E402
from cpm import circuit_d18 as C18, circuit_d20 as C20  # noqa: E402
from cpm.run import Runner as RunBase  # noqa: E402

RT, PC = D18.RT, D18.PC
D18_VERSION = "b208875fe074f9097bc7fcdee79330d3cb2c02ef316dd7adee32f47c6f09894a"
D18_DIR = ROOT / "results" / "d18" / D18_VERSION
VERSION_FILES = D18.VERSION_FILES + ("cpm/circuit_d20.py", "a0/d20.py")
CLASSES = ("EC(P)", "EC(route_prev)-EC(P)", "EC(similar)-EC(P)", "EC(D3 path)-EC(P)", "other EC", "EC(P)->non-ens CA3")
BANNER = ["Stage A0. Mechanism only, synthetic data. Not a Stage A result.",
          "D20 (recording arm on D18), report-only; changes no D18 number; licenses nothing (D11)"]
ECI_LINE = ("ECi during detected read cues reached 107 Hz (max 106.9, mean 38.5, 22 of 150 above 60 Hz) in D18")


def version() -> str:
    _, sha, _, _ = D18.load_params()

    def fsha(f):
        return hashlib.sha256((ROOT / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    text = "".join(f"{f} {fsha(f)}\n" for f in VERSION_FILES) + f"params {sha}\n"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def check_c0() -> bool:
    a = inspect.getsource(C20._kernel_d20.py_func).splitlines()
    b = inspect.getsource(C18._kernel_d18.py_func).splitlines()
    a = [ln for ln in a if not ln.endswith("# D20 rec")]
    a = [ln.replace("_kernel_d20", "_kernel_d18") for ln in a]
    a = [ln[:-1] + "):" if ln.endswith("ap, bp, am, bm,") else ln for ln in a]
    return a == b


class D20Runner(D18.D18Runner):
    def __init__(self, world, params, seed):
        super().__init__(world, params, seed)
        c = self.c
        c0, c1 = c.sl["ca3"]
        self.ens_all = set(np.concatenate(self.ens).tolist())
        self.day_moments = {}
        for m in world["moments"]:
            self.day_moments.setdefault(m.day, []).append(m)
        self.masks = {}

    def ec(self, place):
        return self.e0 + np.nonzero(self.R[place] > E.REST_HZ)[0]

    def class_masks(self, m, g):
        c = self.c
        P = m.place
        day = self.day_moments[m.day]
        i = next(k for k, x in enumerate(day) if x is m)
        prev = day[i - 1].place if i > 0 else -1
        sim = self.w["places"][P].similar_to
        path = [q for q in (self.walk + [P])[-RunBase.D3_K:] if q != P]
        ecP = set(self.ec(P).tolist())
        s1 = c.plastic == 1
        ens_g = self.ens[g]
        post_g = np.isin(c.post, ens_g)
        pre_in = lambda cells: np.isin(c.pre, np.asarray(sorted(cells), dtype=np.int64))  # noqa: E731
        sets = {"prev": set(self.ec(prev).tolist()) - ecP if prev >= 0 else set(),
                "sim": set(self.ec(sim).tolist()) - ecP if sim >= 0 else set(),
                "path": set().union(*[set(self.ec(q).tolist()) for q in path]) - ecP if path else set()}
        taken = np.zeros(len(c.w), bool)
        out = {}
        for name, cells, posts in (("EC(P)", ecP, post_g), ("EC(route_prev)-EC(P)", sets["prev"], post_g),
                                   ("EC(similar)-EC(P)", sets["sim"], post_g), ("EC(D3 path)-EC(P)", sets["path"], post_g),
                                   ("other EC", None, post_g),
                                   ("EC(P)->non-ens CA3", ecP, np.isin(c.post, np.arange(*c.sl["ca3"]))
                                    & ~np.isin(c.post, np.asarray(sorted(self.ens_all))))):
            pre_ok = (c.pre >= c.sl["ec"][0]) & (c.pre < c.sl["ec"][1]) if cells is None else pre_in(cells)
            msk = s1 & posts & pre_ok & ~taken
            if name != "EC(P)->non-ens CA3":
                taken |= msk
            out[name] = msk
        return out, {"prev": int(prev), "sim": int(sim), "path": path}

    def _visit(self, m):
        c = self.c
        groups = self._groups(m.events)
        info = None
        if groups:
            g = groups[0]
            masks, info = self.class_masks(m, g)
            c.cls[:] = -1
            for j, nm in enumerate(CLASSES):
                c.cls[masks[nm]] = j
            c.grp[:] = -1
            c0, c1 = c.sl["ca3"]
            c.grp[c0:c1] = 1
            c.grp[self.ens[g]] = 0
            c.grp[slice(*c.sl["ca3i"])] = 2
            c.grp[slice(*c.sl["eci"])] = 3
        c.last_rec = None
        super()._visit(m)
        rec = c.last_rec
        c.last_rec = None
        if not groups or rec is None:
            return
        g = groups[0]
        self.masks[(m.place, g)] = masks
        ww = self.windows[-1]
        w0 = c.w0
        pm = c.plastic > 0
        tot = rec["acc_ltd"] + rec["acc_ltp"] + rec["acc_btsp"]
        acct = float(np.max(np.abs((rec["w_end_pre"][pm] - rec["w_start"][pm]) - tot[pm]) / w0[pm]))
        btsp_outside = int(np.sum((rec["acc_btsp"] != 0) & (c.plastic != 1)))
        plat_cells = set(np.nonzero(rec["plat_n"] > 0)[0].tolist())
        nonplat = np.array([p_ not in plat_cells for p_ in c.post.tolist()])
        btsp_nonplat = int(np.sum((rec["acc_btsp"] != 0) & nonplat))
        cls = {}
        for nm in CLASSES:
            msk = masks[nm]
            if not msk.any():
                cls[nm] = {"n": 0}
                continue
            f = lambda a: float(np.mean(a[msk] / w0[msk]))  # noqa: E731
            cls[nm] = {"n": int(msk.sum()), "ltd": f(rec["acc_ltd"]), "ltp": f(rec["acc_ltp"]), "btsp": f(rec["acc_btsp"]),
                       "W_start": f(rec["w_start"]), "W_end_pre": f(rec["w_end_pre"]), "W_end_post": f(rec["w_end_post"])}
        ens_g = self.ens[g]
        on = rec["onset"][ens_g]
        n_in = np.array([int(np.sum(masks["EC(P)"] & (c.post == cell))) for cell in ens_g])
        et_on = [float(rec["et_on"][cell] / k) if k else None for cell, k in zip(ens_g, n_in)]
        sc = rec["sc"]
        n_ca3i = c.sl["ca3i"][1] - c.sl["ca3i"][0]
        ca3i_pre, ca3i_plat = [], []
        for o in on.tolist():
            if o < 0:
                ca3i_pre.append(None)
                ca3i_plat.append(None)
                continue
            b = o // 40
            ca3i_pre.append(float(sc[max(b - 5, 0):b, 2].sum() / (n_ca3i * 0.05)) if b > 0 else None)
            ca3i_plat.append(float(sc[b:b + 30, 2].sum() / (n_ca3i * 0.3)))
        tc = rec["tc"]
        first_on = int(on[on >= 0].min()) if np.any(on >= 0) else None
        stdp_tc = tc[:, 0, 0] + tc[:, 0, 1]
        share_after = None
        if first_on is not None and abs(stdp_tc.sum()) > 0:
            share_after = float(stdp_tc[first_on // 400:].sum() / stdp_tc.sum())
        sizes = {0: len(ens_g), 1: (c.sl["ca3"][1] - c.sl["ca3"][0]) - len(ens_g), 2: n_ca3i,
                 3: c.sl["eci"][1] - c.sl["eci"][0]}
        nb = sc.shape[0] // 10
        rate100 = {str(k): [float(sc[j * 10:(j + 1) * 10, k].sum() / (sizes[k] * 0.1)) for j in range(nb)] for k in sizes}
        ww["d20"] = {"P": m.place, "G": g, "neighbours": info, "classes": cls, "accounting_max_abs": acct,
                     "btsp_outside_set1": btsp_outside, "btsp_on_non_plateau_cells": btsp_nonplat,
                     "onset_ms": [float(o * C20.DT) if o >= 0 else None for o in on.tolist()], "et_on": et_on,
                     "cnt_on": rec["cnt_on"][ens_g].tolist(), "ca3i_50ms_before_onset_hz": ca3i_pre,
                     "ca3i_during_plateau_hz": ca3i_plat, "stdp_share_after_first_onset": share_after,
                     "tc100_EC_P": {"ltd": (tc[:, 0, 0] / 1.0).tolist(), "ltp": tc[:, 0, 1].tolist(),
                                    "btsp": tc[:, 0, 2].tolist()},
                     "rate100_hz": rate100, "group_key": {"0": "ens(G)", "1": "other CA3", "2": "CA3i", "3": "ECi"}}


def run_seed(seed, arm, scale):
    p18, sha18, p16, sha16 = D18.load_params()
    V = version()
    if arm == "B":
        params, sha = p18, sha18
    else:                                               # T-rec: the recording kernel with BTSP inert (D20 item 3)
        params = dict(p18, btsp_wmax=2.0, d20_trig_off=True)
        sha = hashlib.sha256(A.canonical(params)).hexdigest()
    if params.get("eci_to_event") is not False:
        raise SystemExit("D20 needs D16 (eci_to_event false): refusing")
    params = A.apply_time_scale(scale, params)
    dry = scale != 1.0
    out_dir = ROOT / "results" / ("d20_dry" if dry else "d20") / V
    out_path = out_dir / f"w1_s{seed}_{arm}.json"
    if out_path.exists() and not dry:
        raise SystemExit(f"{out_path} exists: refusing to overwrite")
    RT.RouteCircuit = C20.D20Circuit
    world = W.build(1)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    t0 = time.perf_counter()
    r = D20Runner(world, params, seed)
    a0 = r.out["a0"]
    a0.update({"world": 1, "circuit_version": V, "d18_version": D18_VERSION, "time_scale": scale, "dry_run": dry,
               "arm": arm, "params_sha256": sha, "eci_to_event": params.get("eci_to_event"),
               "n_dropped_eci_to_event": getattr(r.c, "n_dropped", None), "btsp": bool(r.c.btsp),
               "label": " ".join(BANNER) + (" DRY RUN: NOT A RESULT." if dry else "")})
    rounds = D18.choose_rounds(seed, world, r.ens)
    try:
        rr = r._live_day(1, by_day)
        gp, gn = r._guard_cues(1)
        g1 = G.g1_day(rr, gp, gn, r.c)
        g1["day"] = 1
        a0["g1"].append(g1)
        r._day_probes(1)
        print(json.dumps({"seed": seed, "arm": arm, "day": 1, "wall_s": round(time.perf_counter() - t0, 1),
                          "peak_rss_mb": A.R.peak_rss_mb()}), flush=True)
        r._advance(D18.READ_T)
        c = r.c
        set4_ok = bool(np.all(c.w[c.inh4] == 3.0))
        s1 = c.plastic == 1
        max_w1 = float(np.max(c.w[s1] / c.w0[s1]))
        levels = [{**rd, **r.read_level(rd)} for rd in rounds]
        freeze_cls = {}
        for rd in rounds:
            mk = r.masks.get((rd["P"], rd["G"]))
            if mk:
                freeze_cls[str(rd["round"])] = {nm: (float(np.mean(c.w[v] / c.w0[v])) if v.any() else None)
                                               for nm, v in mk.items()}
        r.out["d18"] = {"rounds": rounds, "levels": levels, "windows": r.windows, "set4_all_3mV_at_freeze": set4_ok,
                        "max_set1_W_at_freeze": max_w1, "day1_rates": rr}
        r.out["d20"] = {"W_freeze_by_class": freeze_cls}
        r._freeze(1, False)
        r.battery_d18(1, rounds, "B" if arm == "B" else "T", world)
        a0["status"] = "complete"
    except A.HarnessFault as e:
        a0["status"] = "harness_fault"
        a0["fault"] = str(e)
    a0["n_hash_checks"] = r.n_hash_checks
    r.out["sim_s"], r.out["wall_s"] = r.sim_s, time.perf_counter() - t0
    r.out["peak_rss_mb"] = A.R.peak_rss_mb()
    r.out["ev_ensembles"] = [(cells - r.c.sl["ca3"][0]).tolist() for cells in r.c.ev_ca3]
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(".tmp")
    tmp.write_text(json.dumps(r.out, default=str), encoding="utf-8")
    tmp.replace(out_path)
    print(json.dumps({"seed": seed, "arm": arm, "status": a0["status"], "fault": a0.get("fault"),
                      "wall_s": round(r.out["wall_s"], 1), "peak_rss_mb": r.out["peak_rss_mb"]}), flush=True)


def bench(n_label):
    """Resource rule 2: one lived day of the D18 twin (seed 101) with the D16 code path; prints wall time."""
    _, _, p16, _ = D18.load_params()
    RT.RouteCircuit = C18.D18Circuit
    world = W.build(1)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    t0 = time.perf_counter()
    r = D18.D18Runner(world, dict(p16), 101)
    r._live_day(1, by_day)
    print(json.dumps({"bench_n": n_label, "wall_s": round(time.perf_counter() - t0, 2), "state_hash": r.state_hash(),
                      "peak_rss_mb": A.R.peak_rss_mb()}), flush=True)


# ---------------------------------------------------------------- evaluation
def same_probe(a, b):
    return all(a.get(k) == b.get(k) for k in ("ca3", "ca1", "dg", "ev_hz", "lay", "state", "tag"))


def c1(new, old):
    out = {"frozen_hash": new["d15"]["frozen_hash"] == old["d15"]["frozen_hash"],
           "levels": new["d18"]["levels"] == old["d18"]["levels"],
           "day1_rates": new["d18"]["day1_rates"] == old["d18"]["day1_rates"]}
    keys = ("W_pre_scale", "W_post_scale", "n_plateau_cells", "max_plateaus_per_cell", "frac_ens_plateau")
    wn, wo = new["d18"]["windows"], old["d18"]["windows"]
    out["windows"] = len(wn) == len(wo) and all(
        {k: x.get(k) for k in ("place", "groups", "n_plateau_cells", "max_plateaus_per_cell")} ==
        {k: y.get(k) for k in ("place", "groups", "n_plateau_cells", "max_plateaus_per_cell")}
        and all({kk: v.get(kk) for kk in keys} == {kk: y["per_group"].get(g, {}).get(kk) for kk in keys}
                for g, v in x["per_group"].items()) for x, y in zip(wn, wo))
    pn, po = new["probes"], old["probes"]
    out["n_probes"] = [len(pn), len(po)]
    out["probes"] = len(pn) == len(po) and all(same_probe(a, b) for a, b in zip(pn, po))
    out["pass"] = all(v for k, v in out.items() if k != "n_probes")
    return out


def evaluate(seeds=D18.SEEDS):
    V = version()
    out_dir = ROOT / "results" / "d20" / V
    world = W.build(1)
    res = {"banner": BANNER, "version": V, "d18_version": D18_VERSION, "eci_at_read": ECI_LINE, "per_seed": [],
           "c0_text_identity": check_c0()}
    rounds_all = []
    for s in seeds:
        fb = out_dir / f"w1_s{s}_B.json"
        if not fb.exists():
            continue
        B = json.loads(fb.read_text(encoding="utf-8"))
        ob = json.loads((D18_DIR / f"w1_s{s}_B.json").read_text(encoding="utf-8"))
        ent = {"seed": s, "C1_B": c1(B, ob)}
        ft = out_dir / f"w1_s{s}_T.json"
        T = json.loads(ft.read_text(encoding="utf-8")) if ft.exists() else None
        if T is not None:
            ot = json.loads((D18_DIR / f"w1_s{s}_T.json").read_text(encoding="utf-8"))
            ent["C1_T"] = c1(T, ot)
        tw = {(w["d20"]["P"], w["d20"]["G"]): w["d20"] for w in (T["d18"]["windows"] if T else []) if "d20" in w}
        acct, outside, nonplat = 0.0, 0, 0
        for w in B["d18"]["windows"]:
            d = w.get("d20")
            if not d:
                continue
            acct = max(acct, d["accounting_max_abs"])
            outside += d["btsp_outside_set1"]
            nonplat += d["btsp_on_non_plateau_cells"]
            cP = d["classes"]["EC(P)"]
            t = tw.get((d["P"], d["G"]))
            stdp_b = cP["ltp"] + cP["ltd"]
            stdp_t = (t["classes"]["EC(P)"]["ltp"] + t["classes"]["EC(P)"]["ltd"]) if t else None
            nb = d["neighbours"]
            rp = d["classes"]["EC(route_prev)-EC(P)"]
            rounds_all.append({
                "seed": s, "P": d["P"], "G": d["G"], "btsp_inc": cP["btsp"], "stdp_net": stdp_b, "ltp": cP["ltp"],
                "ltd": cP["ltd"], "scaling": cP["W_end_post"] - cP["W_end_pre"], "W_start": cP["W_start"],
                "W_end_pre": cP["W_end_pre"], "W_end_post": cP["W_end_post"], "stdp_twin": stdp_t,
                "stdp_ratio_B_over_T": (stdp_b / stdp_t) if stdp_t else None,
                "share_after_onset": d["stdp_share_after_first_onset"],
                "onset_ms": d["onset_ms"], "et_on": d["et_on"], "ca3i_pre": d["ca3i_50ms_before_onset_hz"],
                "route_prev": nb["prev"], "similar": nb["sim"],
                "route_btsp": rp.get("btsp"), "route_stdp": (rp["ltp"] + rp["ltd"]) if rp.get("n") else None,
                "route_W_ratio": (rp["W_end_pre"] / rp["W_start"]) if rp.get("n") else None,
                "path": d["classes"]["EC(D3 path)-EC(P)"], "similar_cls": d["classes"]["EC(similar)-EC(P)"],
                "nonens": d["classes"]["EC(P)->non-ens CA3"], "W_freeze_by_class": B["d20"]["W_freeze_by_class"]})
        ent.update({"C3_accounting_max_abs": acct, "C3_btsp_outside_set1": outside, "C3_btsp_on_non_plateau": nonplat,
                    "C3_pass": acct <= 1e-9 and outside == 0 and nonplat == 0})
        eci_det, eci_all = [], []
        rows = []
        for lv in B["d18"]["levels"]:
            rd = {k: lv[k] for k in ("round", "P", "G", "Pc", "Gc")}
            rb = D18.row_for(B, world, rd, "learned", "a0b")
            eci_all += rb["eci_read"]
            eci_det += [e for e, h in zip(rb["eci_read"], rb["hit"]) if h]
            rows.append(rb)
        ent["eci_read_detected"] = {"mean": float(np.mean(eci_det)) if eci_det else None,
                                    "max": float(np.max(eci_det)) if eci_det else None,
                                    "n_above_60": int(np.sum(np.array(eci_det) > 60)), "n": len(eci_det)}
        ent["eci_read_all_P"] = {"mean": float(np.mean(eci_all)), "max": float(np.max(eci_all))}
        res["per_seed"].append(ent)
    res["rounds"] = rounds_all

    def rng(vals):
        v = [x for x in vals if x is not None]
        return [float(min(v)), float(max(v))] if v else None
    R_ = rounds_all
    flat = lambda key: [x for r_ in R_ for x in (r_[key] or [])]  # noqa: E731
    pred = [
        ("BTSP increment, EC(P) (x w0)", rng([r_["btsp_inc"] for r_ in R_]), "<= 1.14; narrower 0.60 to 0.98",
         lambda v: v[1] <= 1.14),
        ("BTSP increment narrower range", rng([r_["btsp_inc"] for r_ in R_]), "0.60 to 0.98", lambda v: v[0] >= 0.60 and v[1] <= 0.98),
        ("pair-STDP net, EC(P) (x w0)", rng([r_["stdp_net"] for r_ in R_]), "0.28 to 0.67", lambda v: v[0] >= 0.28 and v[1] <= 0.67),
        ("STDP share after first onset", rng([r_["share_after_onset"] for r_ in R_]), ">= 0.8", lambda v: v[0] >= 0.8),
        ("STDP net B over T", rng([r_["stdp_ratio_B_over_T"] for r_ in R_]), "1.8 to 3.0", lambda v: v[0] >= 1.8 and v[1] <= 3.0),
        ("plateau onset (ms after window start)", rng(flat("onset_ms")), "25 to 100", lambda v: v[0] >= 25 and v[1] <= 100),
        ("ET at onset", rng(flat("et_on")), "0.15 to 0.25", lambda v: v[0] >= 0.15 and v[1] <= 0.25),
        ("CA3i 50 ms before onset (Hz)", rng(flat("ca3i_pre")), "5 to 30", lambda v: v[0] >= 5 and v[1] <= 30),
        ("route neighbours BTSP (x w0)", rng([r_["route_btsp"] for r_ in R_]), "-0.01 to +0.01",
         lambda v: v[0] >= -0.01 and v[1] <= 0.01),
        ("route neighbours STDP net (x w0)", rng([r_["route_stdp"] for r_ in R_]), "-0.10 to +0.05",
         lambda v: v[0] >= -0.10 and v[1] <= 0.05),
        ("route neighbours W end pre / start", rng([r_["route_W_ratio"] for r_ in R_]), "0.90 to 1.05",
         lambda v: v[0] >= 0.90 and v[1] <= 1.05),
        ("BTSP on EC(P) into non-ensemble CA3", rng([r_["nonens"].get("btsp") for r_ in R_]), "exactly 0",
         lambda v: v[0] == 0 and v[1] == 0),
        ("scaling term (x w0)", rng([r_["scaling"] for r_ in R_]), "-0.11 to -0.08", lambda v: v[0] >= -0.11 and v[1] <= -0.08),
        ("ECi at read, detected P cues, max (Hz)", rng([p["eci_read_detected"]["max"] for p in res["per_seed"]]),
         "identical to D18: 106.9", lambda v: abs(v[1] - 106.9) < 0.05)]
    res["predictions"] = [{"quantity": q, "value": v, "prediction": t, "scored": ("MATCHED" if (v and f(v)) else "MISSED")
                           if v is not None else "NOT MEASURED"} for q, v, t, f in pred]
    res["gates"] = {"C0": res["c0_text_identity"], "C1_B_all": all(p["C1_B"]["pass"] for p in res["per_seed"]),
                    "C1_T_all": all(p.get("C1_T", {}).get("pass", False) for p in res["per_seed"]),
                    "C3_all": all(p["C3_pass"] for p in res["per_seed"])}
    (out_dir / "d20_record.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps(res["gates"]))
    for p in res["predictions"]:
        print(json.dumps(p, default=str))
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check-c0")
    sub.add_parser("version")
    bp = sub.add_parser("bench")
    bp.add_argument("--n", type=int, default=1)
    rp = sub.add_parser("run")
    rp.add_argument("--seed", type=int, required=True)
    rp.add_argument("--arm", choices=("B", "T"), required=True)
    rp.add_argument("--time-scale", type=float, default=1.0)
    sub.add_parser("evaluate")
    a = ap.parse_args(argv)
    if a.cmd == "check-c0":
        ok = check_c0()
        print(json.dumps({"C0_text_identity": ok, "d18_version": D18.version()}))
        return 0 if ok else 1
    if a.cmd == "version":
        print(version())
        return 0
    if a.cmd == "evaluate":
        evaluate()
        return 0
    if D18.version() != D18_VERSION:
        raise SystemExit("D20: D18 version changed: refusing")
    from a0 import d13 as D
    if getattr(a, "time_scale", 1.0) == 1.0 and D.busy():
        raise SystemExit(f"{D.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    if a.cmd == "bench":
        bench(a.n)
        return 0
    if not check_c0():
        raise SystemExit("D20 C0 failed: refusing")
    run_seed(a.seed, a.arm, a.time_scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
