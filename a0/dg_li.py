"""DG_LI (Item 43a, audits/2026-11-11_item43a_declared.md). Log-only GC lateral-inhibition grid on the UNTRAINED circuit.

Same runner, visits, probes and measures as a0/dg_grid.py (Item 42a), with one construction override: the granule cell to DG basket
cell weight w_dg_dgi is multiplied by K (the GC -> basket leg of the GC -> basket -> GC loop; the basket -> GC weight, which also carries
the EC feedforward inhibition, is unchanged). The event drive stays at the shipped value (w_ev_dg as built, 2,250 per group).
K = 1 builds exactly the 42a reference circuit, so its arrays must equal results/dg42 *_w4.5.npz bit for bit (identity check).
Added per visit: DGI spike counts; CA3 theta-bin active fraction (whole 300 ms bins, the model's own D4b bins, fraction of CA3 cells
with >= 1 spike in a bin, averaged over the visit's bins: the CA3 population pattern of one theta cycle).
At K = 1 only: every visit again with the DG -> CA3 mossy synapses switched off (c.lesion("dg")), CA3 counts recorded (the EC and event
drive onto CA3 without the DG; the DG grid does not change it, so it is run once).
No shipped code is changed by this tool.
    python -m a0.dg_li run <world> <seed> <K> [keep_dir]
    python -m a0.dg_li score <out json>
"""
from __future__ import annotations

import glob
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import dg_grid as G  # noqa: E402

OUT = Path(os.environ.get("DG_LI_DIR") or ROOT / "results" / "dg43")
GRID = (1.0, 1.5, 2.5, 4.0)
P_REC_CA3 = 0.057                                         # g66d50 recurrent probability (a0/cf.py P_REC)


def build(wid, seed, k):
    from a0 import d36 as D36, d45 as D45, d47 as D47
    from cpm import world as W
    from cpm.circuit_d36 import D36Circuit
    got = {}

    def grab(seed_, scale, extra, tag_prefix, *a, **kw):
        D36.RT.RouteCircuit = D36Circuit
        p, _ = D36.R.load_cand()
        p = dict(p, d37_set1_pstdp_off=True, q10_set4_static=True, **extra)
        if p.get("cf"):
            from a0 import cf as CF
            p = CF.params(p, p["cf"])
            CF.install(p["cf"])
        got["w_dg_dgi_base"] = float(p["w_dg_dgi"])
        if k != 1.0:
            p["w_dg_dgi"] = float(p["w_dg_dgi"]) * float(k)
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
    return got["r"], got["p"], got["w_dg_dgi_base"]


def probe(r, place, groups, ms, lesion_dg=False):
    c = r.c
    snap = c.snapshot()
    try:
        if lesion_dg:
            c.lesion("dg", True)
        c.set_place(r.R[place] if place is not None else None)
        c.set_events(list(groups))
        cnt, hits, nb = r._run(ms, plastic=False, bins=True)
    finally:
        if lesion_dg:
            c.lesion("dg", False)
        c.set_events([])
        c.set_place(None)
        c.restore(snap)
    n3 = c.sl["ca3"][1] - c.sl["ca3"][0]
    frac = float(hits.sum()) / (nb * n3) if nb else float("nan")
    return (cnt[slice(*c.sl["dg"])].astype(np.int16), cnt[slice(*c.sl["ca3"])].astype(np.int16),
            cnt[slice(*c.sl["dgi"])].astype(np.int16), frac, int(nb))


def run(wid, seed, k, keep_dir=None):
    from cpm import run as Rn
    t0 = time.perf_counter()
    r, p, wbase = build(wid, seed, k)
    t_build = time.perf_counter() - t0
    c = r.c
    vs = G.lived_visits(r.w)
    visits = [{"place": int(m.place), "groups": [int(g) for g in r._groups(m.events)], "day": int(m.day), "ms": Rn.window_ms(m.dwell_min)}
              for m in vs]
    kd = Path(keep_dir) if keep_dir else G.KEEP / G.jobname(wid, seed)
    kj = glob.glob(str(kd / "*_keep.json"))
    match = None
    if kj:
        kv = json.load(open(kj[0]))["visits"]
        match = len(kv) == len(visits) and all(a["place"] == b["place"] and sorted(a["groups"]) == sorted(b["groups"]) and a["day"] == b["day"]
                                               for a, b in zip(kv, visits))
    smoke = int(os.environ.get("DG_LI_SMOKE", "0"))
    sel = visits[:smoke] if smoke else visits
    gc, ca3, dgi, fr, nbs = [], [], [], [], []
    for v in sel:
        a, b, d, f, nb = probe(r, v["place"], v["groups"], v["ms"])
        gc.append(a), ca3.append(b), dgi.append(d), fr.append(f), nbs.append(nb)
    les = []
    if k == 1.0:
        for v in sel:
            les.append(probe(r, v["place"], v["groups"], v["ms"], lesion_dg=True)[1])
    own = np.asarray(c.ev_dg_own)
    e0 = c.sl["eli"][0]
    n_in = int(p["n_eli"])
    n_all = int(c.sl["eli"][1])
    ea = []
    for g in range(own.shape[0]):                          # event addressability, exactly as 42a (a0/dg_grid.py)
        first = next((v for v in visits if g in v["groups"]), None)
        if first is None:
            continue
        rk = np.random.default_rng([seed, 42, g])
        mask = np.zeros(n_all, bool)
        mask[e0 + g * n_in + rk.choice(n_in, n_in // 2, replace=False)] = True
        P, ms = first["place"], first["ms"]
        rec = {"g": g}
        for key, (pl, grp, hm) in {"place_only": (P, [], None), "full": (P, [g], None), "half": (P, [g], mask),
                                   "half_no_place": (None, [g], mask)}.items():
            rec[key] = G.probe(r, pl, grp, ms, hm)[0]
        ea.append(rec)
        if smoke:
            break
    od = OUT / "smoke" if smoke else OUT
    od.mkdir(parents=True, exist_ok=True)
    fn = od / f"{G.jobname(wid, seed)}_k{k:g}.npz"
    extra = {"ca3_noDG": np.stack(les)} if les else {}
    meta = {"world": wid, "seed": seed, "k": k, "w_dg_dgi_base": wbase, "w_dg_dgi": float(p["w_dg_dgi"]), "w_ev_dg": float(p["w_ev_dg"]),
            "n_ca3": int(c.sl["ca3"][1] - c.sl["ca3"][0]), "n_dgi": int(c.sl["dgi"][1] - c.sl["dgi"][0]), "visits": visits,
            "keep_match": match, "build_s": round(t_build, 1), "wall_s": round(time.perf_counter() - t0, 1)}
    np.savez_compressed(fn, gc=np.stack(gc), ca3=np.stack(ca3), dgi=np.stack(dgi), ca3_bin_frac=np.array(fr), n_bins=np.array(nbs), own=own,
                        ea_g=np.array([e["g"] for e in ea]),
                        **{f"ea_{key}": np.stack([e[key] for e in ea]) for key in ("place_only", "full", "half", "half_no_place")},
                        **extra, meta=json.dumps(meta))
    ms_tot = sum(v["ms"] for v in sel) / 1000.0
    print(json.dumps({"job": G.jobname(wid, seed), "k": k, "w_dg_dgi": meta["w_dg_dgi"], "w_ev_dg": meta["w_ev_dg"], "keep_match": match,
                      "n_visits": len(visits), "n_ea": len(ea), "act_median": float(np.median((np.stack(gc) > 0).mean(1))),
                      "dgi_hz": float(np.stack(dgi).sum() / (meta["n_dgi"] * ms_tot)), "ca3_bin_frac": float(np.nanmean(fr)),
                      "build_s": round(t_build, 1), "wall_s": meta["wall_s"]}))


def identity(job_npz_dir_42a, out_dir):
    """K = 1 arrays against 42a's w4.5 arrays (the shared keys): bit-identical or not."""
    res = {}
    for fn in sorted(Path(out_dir).glob("*_k1.npz")):
        ref = Path(job_npz_dir_42a) / fn.name.replace("_k1.npz", "_w4.5.npz")
        if not ref.exists():
            continue
        a, b = np.load(fn), np.load(ref)
        res[fn.name] = all(np.array_equal(a[key], b[key]) for key in ("gc", "ca3", "own", "ea_g", "ea_place_only", "ea_full", "ea_half", "ea_half_no_place"))
    print(json.dumps(res))
    return res


# ------------------------------------------------------------------ scoring
def score(outp):
    from a0 import dg_sep as S
    res = {"points": {}}
    Rs = {}
    lesion = {}
    for k in GRID:
        jobs, ctrl = {}, {}
        for wid, seed in G.JOBS:
            fn = OUT / f"{G.jobname(wid, seed)}_k{k:g}.npz"
            if not fn.exists():
                continue
            z = np.load(fn)
            meta = json.loads(str(z["meta"]))
            visits = meta["visits"]
            R = Rs.setdefault(wid, S.place_rates(wid))
            gc, ca3 = z["gc"], z["ca3"]
            ms_tot = sum(v["ms"] for v in visits) / 1000.0
            j = {"world": wid, "keep_match": meta["keep_match"], "wall_s": meta["wall_s"], "w_dg_dgi": meta["w_dg_dgi"],
                 **S.score_job(R, visits, gc, ca3), **G.extra_pairs(R, visits, gc, ca3), **G.ea_job(z),
                 "dgi_hz": float(z["dgi"].sum() / (meta["n_dgi"] * ms_tot)), "gc_hz": float(gc.sum() / (gc.shape[1] * ms_tot)),
                 "ca3_bin_frac": float(np.nanmedian(z["ca3_bin_frac"])),
                 "ca3_win_frac": float(np.median((ca3 > 0).mean(1)))}
            j["ca3_bin_frac_x_indeg"] = j["ca3_bin_frac"] * P_REC_CA3 * meta["n_ca3"]
            if "ca3_noDG" in z.files:
                ex = G.extra_pairs(R, visits, gc, z["ca3_noDG"])
                lesion[G.jobname(wid, seed)] = {"world": wid, "sedp_r_ca3_noDG": ex["sedp_r_ca3"], "dedp_r_ca3_noDG": ex["dedp_r_ca3"],
                                                "sedp_r_ca3": j["sedp_r_ca3"], "dedp_r_ca3": j["dedp_r_ca3"],
                                                "ca3_act_noDG": float(np.median((z["ca3_noDG"] > 0).mean(1))),
                                                "ca3_spikes_noDG_over_intact": float(z["ca3_noDG"].sum() / max(1, ca3.sum()))}
            jobs[G.jobname(wid, seed)] = j
            ctrl[G.jobname(wid, seed)] = S.score_job(R, visits, gc, ca3, rng=np.random.default_rng([42, seed, wid]))
        if not jobs:
            continue
        pt = {"k": k, "jobs": jobs, "control": ctrl, "summary": {}}
        for wsel, lab in ((None, "all"), (1001, "w1001"), (1170, "w1170")):
            names = [n for n, v in jobs.items() if wsel is None or v["world"] == wsel]
            if not names:
                continue
            L = S.lines([jobs[n] for n in names])
            L["control"] = S.lines([ctrl[n] for n in names])
            js = [jobs[n] for n in names]
            for key in ("sedp_r_in", "sedp_r_gc", "sedp_r_ca3", "dedp_r_gc", "dedp_r_ca3", "ea_ratio", "ea_share", "dgi_hz", "gc_hz",
                        "ca3_bin_frac", "ca3_win_frac", "ca3_bin_frac_x_indeg"):
                L[key] = S.ms([x[key] for x in js])
            e, s = L["ea_ratio"], L["ea_share"]
            L["EA"] = bool(e and e[0] - 2 * e[1] >= 0.5 and s and s[0] - 2 * s[1] >= 0.5)
            L["D8"] = bool(not L["control"]["D2b"] and not L["control"]["D4"])
            am = L["act_median"]
            L["D1_43"] = bool(0.02 <= am[0] <= 0.06)       # declared: mean GC active per window in 2 to 6% on the untrained probe
            pt["summary"][lab] = L
        sm = pt["summary"]
        if "w1001" in sm and "w1170" in sm:
            sm["all"]["D7"] = all(sm["w1170"][x] == sm["w1001"][x] for x in ("D1", "D2", "D3", "D4", "D5")) and sm["w1170"]["D1"] and sm["w1170"]["D5"]
        res["points"][f"{k:g}"] = pt
    ref = res["points"].get("1", {}).get("summary", {}).get("all", {}).get("diff_unrel_minus_chance")
    for key, pt in res["points"].items():
        a = pt["summary"]["all"]
        d = a["diff_unrel_minus_chance"]
        a["D5_43"] = bool(d[0] <= 2 * d[1] or (ref is not None and key != "1" and d[0] <= 0.5 * ref[0]))
        a["GATE_43b"] = bool(a["D1_43"] and a["D5_43"] and a["D2"] and a["D2b"] and a["D3"] and a["D4"] and a["D6"] and a["D8"] and a["EA"])
        a["n_pass_D1_D7"] = int(sum(bool(a.get(x)) for x in ("D1", "D2", "D3", "D4", "D5", "D6", "D7")))
    if lesion:
        ls = list(lesion.values())
        res["lesion_dg"] = {"jobs": lesion, **{key: S.ms([x[key] for x in ls]) for key in
                            ("sedp_r_ca3_noDG", "dedp_r_ca3_noDG", "sedp_r_ca3", "dedp_r_ca3", "ca3_act_noDG", "ca3_spikes_noDG_over_intact")},
                            "sedp_noDG_minus_dedp_noDG": S.ms([x["sedp_r_ca3_noDG"] - x["dedp_r_ca3_noDG"] for x in ls]),
                            "sedp_intact_minus_noDG": S.ms([x["sedp_r_ca3"] - x["sedp_r_ca3_noDG"] for x in ls])}
    passing = [k for k in GRID if k != 1.0 and f"{k:g}" in res["points"] and res["points"][f"{k:g}"]["summary"]["all"]["GATE_43b"]]
    res["best"] = f"{min(passing):g}" if passing else None   # declared: the passing point with the smallest K (smallest change)
    Path(outp).write_text(json.dumps(res, indent=1), encoding="utf-8")
    for key, pt in res["points"].items():
        a = pt["summary"]["all"]
        print(key, {x: a.get(x) for x in ("D1_43", "D5_43", "D1", "D2", "D2b", "D3", "D4", "D5", "D6", "D7", "D8", "EA", "GATE_43b", "n_pass_D1_D7")})
        print("   act", a["act_median"], "unrel-chance", a["diff_unrel_minus_chance"], "dgi_hz", a["dgi_hz"], "gc_hz", a["gc_hz"],
              "ca3 bin", a["ca3_bin_frac"], "x indeg", a["ca3_bin_frac_x_indeg"], "ea", a["ea_ratio"], a["ea_share"])
    if "lesion_dg" in res:
        print("lesion", {x: v for x, v in res["lesion_dg"].items() if x != "jobs"})
    print("best", res["best"])


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "run":
        run(int(a[1]), int(a[2]), float(a[3]), a[4] if len(a) > 4 else None)
    elif a[0] == "identity":
        identity(a[1], a[2])
    elif a[0] == "score":
        score(a[1])
