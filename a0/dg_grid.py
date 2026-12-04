"""DG_GRID (Item 42a, audits/2026-11-11_item42a_declared.md). Log-only E3 event-drive grid on the UNTRAINED circuit.

Builds the Item 38 L1 runner exactly as a0.d47 job would (patched a0.d45._run_job, stopped before the lived run), with one
construction override: w_ev_dg (event to granule cell weight; drive per chosen group = 1,000 x p 0.2 x 2.5 Hz x w). Plasticity off,
every probe weight- and state-restored. No shipped code is changed by this tool.
Per job:
  1. Replays the job's lived visits of days 1 to 5 (the world's moments with dwell >= MIN_VISIT_MIN, sleep at home skipped, the same
     order as the lived run; checked against the Item 38 _keep.json visit list): place input R[place], the visit's event groups,
     window_ms(dwell) read. Records GC and CA3 counts per visit.
  2. Event addressability: for each event group g with a lived visit, at the place P of its first such visit, 4 probes with that
     visit's window: place only; place + full g; place + half g (a fixed random half of g's 1,000 event cells silenced, own generator
     [seed, 42, g]); half g without place (reported only).
Saves results/dg42/<job>_w<w>.npz; `score` mode applies a0.dg_sep (Item 41 measures) plus the Item 42a lines.
    python -m a0.dg_grid run <world> <seed> <w_ev_dg> [keep_dir]
    python -m a0.dg_grid plan <world> <seed>              (counts visits and simulated seconds; no simulation)
    python -m a0.dg_grid score <out json>
"""
from __future__ import annotations

import glob
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
OUT = Path(__import__("os").environ.get("DG_GRID_DIR") or ROOT / "results" / "dg42")   # score mode reads the fetched cloud copy via DG_GRID_DIR
KEEP = ROOT / "results" / "i38_cloud" / "results" / "i38"
JOBS = [(1001, s) for s in (119, 125, 126, 127, 128)] + [(1170, s) for s in (116, 117, 119, 120)]
GRID = (4.5, 3.84, 3.0, 2.0)                              # drive per chosen group 2,250 / 1,920 / 1,500 / 1,000


def jobname(wid, seed):
    return f"L1_{seed}" if wid == 1001 else f"L1w_{seed}"


def build(wid, seed, w_ev_dg):
    from a0 import d36 as D36, d45 as D45, d47 as D47
    from cpm import world as W
    from cpm.circuit_d36 import D36Circuit
    got = {}

    def grab(seed_, scale, extra, tag_prefix, *a, **k):
        D36.RT.RouteCircuit = D36Circuit
        p, _ = D36.R.load_cand()
        p = dict(p, d37_set1_pstdp_off=True, q10_set4_static=True, **extra)
        if p.get("cf"):
            from a0 import cf as CF
            p = CF.params(p, p["cf"])
            CF.install(p["cf"])
        p["w_ev_dg"] = float(w_ev_dg)
        r = D36.D36Runner(W.build(int(p.get("world_id", 1))), p, seed_)
        if p.get("lean"):
            from a0 import lean as LN
            LN.attach(r)
        got["r"], got["p"] = r, p
        raise StopIteration

    orig = D45._run_job
    D45._run_job = grab
    try:
        D47.job("r6a", seed, trigger="d36a", cap=12, world=wid, days=5, rp=True, iltd=True, tc="s3", pc1=True, cue30=True, dg_e3=True,
                cf="g66d50", dg_instruct="core:1.7", dg_gate="hard:p5:g6", w_ca3i_ca3=6.0, out=str(OUT / "tmp"))
    except StopIteration:
        pass
    finally:
        D45._run_job = orig
    return got["r"], got["p"]


def lived_visits(world, days=5):
    from cpm import world as W
    vs = []
    for m in world["moments"]:
        if m.day > days:
            continue
        if "sleep" in m.events and m.place == world["home"]:
            continue
        if m.dwell_min >= W.MIN_VISIT_MIN:
            vs.append(m)
    return sorted(vs, key=lambda m: m.t)


def probe(r, place, groups, ms, half_mask=None):
    c = r.c
    snap = c.snapshot()
    orig = None
    if half_mask is not None:                             # silence a fixed half of the event cells: drop their raster spikes
        orig = c._eli_raster

        def raster(n, _o=orig):
            on, ptr, cell = _o(n)
            if not on:
                return on, ptr, cell
            steps = np.repeat(np.arange(n), np.diff(ptr))
            keep = ~half_mask[cell]
            cell, steps = cell[keep], steps[keep]
            return True, np.searchsorted(steps, np.arange(n + 1)).astype(np.int64), cell
        c._eli_raster = raster
    try:
        c.set_place(r.R[place] if place is not None else None)
        c.set_events(list(groups))
        cnt = r._run(ms, plastic=False)
    finally:
        if orig is not None:
            del c._eli_raster
        c.set_events([])
        c.set_place(None)
        c.restore(snap)
    return (cnt[slice(*c.sl["dg"])].astype(np.int16), cnt[slice(*c.sl["ca3"])].astype(np.int16))


def run(wid, seed, w_ev_dg, keep_dir=None):
    from cpm import run as Rn
    t0 = time.perf_counter()
    r, p = build(wid, seed, w_ev_dg)
    t_build = time.perf_counter() - t0
    c = r.c
    vs = lived_visits(r.w)
    visits = [{"place": int(m.place), "groups": [int(g) for g in r._groups(m.events)], "day": int(m.day), "ms": Rn.window_ms(m.dwell_min)}
              for m in vs]
    kd = Path(keep_dir) if keep_dir else KEEP / jobname(wid, seed)
    kj = glob.glob(str(kd / "*_keep.json"))
    match = None
    if kj:
        kv = json.load(open(kj[0]))["visits"]
        match = len(kv) == len(visits) and all(a["place"] == b["place"] and sorted(a["groups"]) == sorted(b["groups"]) and a["day"] == b["day"]
                                               for a, b in zip(kv, visits))
    smoke = int(__import__("os").environ.get("DG_GRID_SMOKE", "0"))   # smoke: first N visits, 1 EA group, output under smoke/
    gc, ca3 = [], []
    for v in (visits[:smoke] if smoke else visits):
        g_, c_ = probe(r, v["place"], v["groups"], v["ms"])
        gc.append(g_)
        ca3.append(c_)
    own = np.asarray(c.ev_dg_own)                         # (9, n_gc)
    e0 = c.sl["eli"][0]
    n_in = int(p["n_eli"])
    n_all = int(c.sl["eli"][1])
    ea = []
    for g in range(own.shape[0]):
        first = next((v for v in visits if g in v["groups"]), None)
        if first is None:
            continue
        rk = np.random.default_rng([seed, 42, g])
        mask = np.zeros(n_all, bool)
        mask[e0 + g * n_in + rk.choice(n_in, n_in // 2, replace=False)] = True
        P, ms = first["place"], first["ms"]
        rec = {"g": g, "place": P, "ms": ms}
        for k, (pl, grp, hm) in {"place_only": (P, [], None), "full": (P, [g], None), "half": (P, [g], mask),
                                 "half_no_place": (None, [g], mask)}.items():
            rec[k] = probe(r, pl, grp, ms, hm)[0]
        ea.append(rec)
        if smoke:
            break
    od = OUT / "smoke" if smoke else OUT
    od.mkdir(parents=True, exist_ok=True)
    fn = od / f"{jobname(wid, seed)}_w{w_ev_dg:g}.npz"
    np.savez_compressed(fn, gc=np.stack(gc), ca3=np.stack(ca3), own=own,
                        ea_g=np.array([e["g"] for e in ea]), ea_place=np.array([e["place"] for e in ea]),
                        **{f"ea_{k}": np.stack([e[k] for e in ea]) for k in ("place_only", "full", "half", "half_no_place")},
                        meta=json.dumps({"world": wid, "seed": seed, "w_ev_dg": w_ev_dg, "drive_per_group": 1000 * float(p["p_ev_dg"]) * 2.5 * w_ev_dg,
                                         "visits": visits, "keep_match": match, "n_ev_dg": int(getattr(c, "ev_dg_n", 0)),
                                         "build_s": round(t_build, 1), "wall_s": round(time.perf_counter() - t0, 1)}))
    print(json.dumps({"job": jobname(wid, seed), "w": w_ev_dg, "keep_match": match, "n_visits": len(visits), "n_ea": len(ea),
                      "n_ev_dg": int(getattr(c, "ev_dg_n", 0)), "act_median": float(np.median((np.stack(gc) > 0).mean(1))),
                      "build_s": round(t_build, 1), "wall_s": round(time.perf_counter() - t0, 1)}))


def plan(wid, seed):
    from a0 import world_ship
    world_ship.install()
    from cpm import run as Rn, world as W
    vs = lived_visits(W.build(wid))
    ms = [Rn.window_ms(m.dwell_min) for m in vs]
    print(json.dumps({"world": wid, "n_visits": len(vs), "sim_s_visits": round(sum(ms) / 1000, 1), "mean_ms": round(float(np.mean(ms)))}))


# ------------------------------------------------------------------ scoring
def ea_job(z):
    own, gs = z["own"], z["ea_g"]
    a = {k: z[f"ea_{k}"] > 0 for k in ("place_only", "full", "half", "half_no_place")}
    ratio, share, share_full, recall = [], [], [], []
    for i, g in enumerate(gs):
        o = own[g]
        gain_full = int((a["full"][i] & o).sum()) - int((a["place_only"][i] & o).sum())
        gain_half = int((a["half"][i] & o).sum()) - int((a["place_only"][i] & o).sum())
        if gain_full > 0:
            ratio.append(gain_half / gain_full)
        new_h = a["half"][i] & ~a["place_only"][i]
        new_f = a["full"][i] & ~a["place_only"][i]
        if new_h.sum():
            share.append(float((new_h & o).sum() / new_h.sum()))
        if new_f.sum():
            share_full.append(float((new_f & o).sum() / new_f.sum()))
            recall.append(float((new_h & new_f).sum() / new_f.sum()))
    hn = [int((a["half_no_place"][i] & own[g]).sum()) for i, g in enumerate(gs)]
    f = lambda x: float(np.mean(x)) if len(x) else None  # noqa: E731
    return {"ea_ratio": f(ratio), "ea_share": f(share), "ea_share_full": f(share_full), "ea_recall_newset": f(recall), "n_ea": int(len(gs)),
            "ea_full_gain": f([int((a["full"][i] & own[g]).sum()) - int((a["place_only"][i] & own[g]).sum()) for i, g in enumerate(gs)]),
            "ea_half_no_place_own": f(hn)}


def extra_pairs(R, visits, gc, ca3):
    from a0 import dg_sep as S
    n = len(visits)
    iu = np.triu_indices(n, 1)
    rin = S.pearson_rows(S.inputs(R, visits))[iu]
    rg, r3 = S.pearson_rows(gc)[iu], S.pearson_rows(ca3)[iu]
    sp = [v["place"] for v in visits]
    gr = [tuple(sorted(v["groups"])) for v in visits]
    dedp = np.array([[sp[i] != sp[j] and gr[i] != gr[j] and len(gr[i]) > 0 and len(gr[j]) > 0 for j in range(n)] for i in range(n)])[iu]
    sedp = np.array([[sp[i] != sp[j] and gr[i] == gr[j] and len(gr[i]) > 0 for j in range(n)] for i in range(n)])[iu]

    def m(x, k):
        x = x[k & np.isfinite(x)]
        return float(x.mean()) if len(x) else None
    return {"dedp_n": int(dedp.sum()), "dedp_r_in": m(rin, dedp), "dedp_r_gc": m(rg, dedp), "dedp_r_ca3": m(r3, dedp),
            "sedp_n": int(sedp.sum()), "sedp_r_in": m(rin, sedp), "sedp_r_gc": m(rg, sedp), "sedp_r_ca3": m(r3, sedp)}


def score(outp):
    from a0 import dg_sep as S
    res = {"points": {}}
    Rs = {}
    for w in GRID:
        jobs, ctrl = {}, {}
        for wid, seed in JOBS:
            fn = OUT / f"{jobname(wid, seed)}_w{w:g}.npz"
            if not fn.exists():
                continue
            z = np.load(fn)
            meta = json.loads(str(z["meta"]))
            visits = meta["visits"]
            R = Rs.setdefault(wid, S.place_rates(wid))
            gc, ca3 = z["gc"], z["ca3"]
            jobs[jobname(wid, seed)] = {"world": wid, "keep_match": meta["keep_match"], "wall_s": meta["wall_s"],
                                        **S.score_job(R, visits, gc, ca3), **extra_pairs(R, visits, gc, ca3), **ea_job(z)}
            ctrl[jobname(wid, seed)] = S.score_job(R, visits, gc, ca3, rng=np.random.default_rng([42, seed, wid]))
        if not jobs:
            continue
        pt = {"drive_per_group": 1000 * 0.2 * 2.5 * w, "jobs": jobs, "control": ctrl, "summary": {}}
        for wsel, lab in ((None, "all"), (1001, "w1001"), (1170, "w1170")):
            names = [k for k, v in jobs.items() if wsel is None or v["world"] == wsel]
            if not names:
                continue
            L = S.lines([jobs[k] for k in names])
            L["control"] = S.lines([ctrl[k] for k in names])
            js = [jobs[k] for k in names]
            for k in ("sedp_r_in", "sedp_r_gc", "sedp_r_ca3", "dedp_r_gc", "dedp_r_ca3", "ea_ratio", "ea_share", "ea_share_full",
                      "ea_recall_newset", "ea_full_gain", "ea_half_no_place_own"):
                L[k] = S.ms([j[k] for j in js])
            L["sedp_minus_dedp_gc"] = S.ms([j["sedp_r_gc"] - j["dedp_r_gc"] for j in js if j["sedp_r_gc"] is not None and j["dedp_r_gc"] is not None])
            L["sedp_gc_minus_in"] = S.ms([j["sedp_r_gc"] - j["sedp_r_in"] for j in js if j["sedp_r_gc"] is not None])
            q, sd = L["sedp_gc_minus_in"], L["sedp_minus_dedp_gc"]
            L["SEDP"] = bool(q and q[0] + 2 * q[1] <= 0.2 and sd and sd[0] > 2 * sd[1])
            e, s = L["ea_ratio"], L["ea_share"]
            L["EA"] = bool(e and e[0] - 2 * e[1] >= 0.5 and s and s[0] - 2 * s[1] >= 0.5)
            L["D8"] = bool(not L["control"]["D2b"] and not L["control"]["D4"])
            pt["summary"][lab] = L
        sm = pt["summary"]
        if "w1001" in sm and "w1170" in sm:
            sm["all"]["D7"] = all(sm["w1170"][k] == sm["w1001"][k] for k in ("D1", "D2", "D3", "D4", "D5")) and sm["w1170"]["D1"] and sm["w1170"]["D5"]
            a = sm["all"]
            a["n_pass_D1_D7"] = int(sum(bool(a[k]) for k in ("D1", "D2", "D3", "D4", "D5", "D6", "D7")))
            a["GATE_42b"] = bool(a["D1"] and a["D5"] and a["D2"] and a["D3"] and a["D4"] and a["D6"] and a["EA"] and a["D7"] and a["D8"])
        res["points"][f"{w:g}"] = pt
    passing = [w for w in GRID if f"{w:g}" in res["points"] and w != GRID[0] and res["points"][f"{w:g}"]["summary"]["all"].get("GATE_42b")]
    res["best"] = f"{max(passing):g}" if passing else None   # declared: the passing point with the highest drive (smallest change)
    Path(outp).write_text(json.dumps(res, indent=1), encoding="utf-8")
    for w, pt in res["points"].items():
        a = pt["summary"].get("all", {})
        print(w, pt["drive_per_group"], {k: a.get(k) for k in ("D1", "D2", "D2b", "D3", "D4", "D5", "D6", "D7", "D8", "SEDP", "EA", "GATE_42b", "n_pass_D1_D7")})
        print("   act", a.get("act_median"), "sim in/gc", a.get("sim_r_in"), a.get("sim_r_gc"), "rep/unrel/chance", a.get("rep_j_gc"), a.get("unrel_j_gc"),
              a.get("unrel_chance_j"), "sedp gc/ca3", a.get("sedp_r_gc"), a.get("sedp_r_ca3"), "dedp gc", a.get("dedp_r_gc"), "ea", a.get("ea_ratio"), a.get("ea_share"))
    print("best", res["best"])


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "run":
        run(int(a[1]), int(a[2]), float(a[3]), a[4] if len(a) > 4 else None)
    elif a[0] == "plan":
        plan(int(a[1]), int(a[2]))
    elif a[0] == "score":
        score(a[1])
