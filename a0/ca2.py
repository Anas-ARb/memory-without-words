"""CA2 (Item 44a, owner queue 2026-11-11 "ITEM 44 APPROVED"; design audits/ca2_design_note.md section 2). Flag --ca2, off by default.

Off: this module is not used; `python -m a0.ca2 <d47 job args>` without --ca2 runs a0.d47 unchanged (bit-identical by construction,
checked at 1% by a0/i44a_cloud.sh). No shipped file is edited.
On: CA2Circuit subclasses cpm.circuit_d36.D36Circuit. After the base has built everything with its own generators, it appends
n_ca2 CA2 pyramidal cells and n_ca2i CA2 interneurons after every existing cell, and draws its synapses from its own generator
default_rng([seed, 44]). The synapse arrays are merged and stably re-sorted by pre (old synapses keep their relative order); every
synapse index set the circuit already holds is remapped through the permutation, the by-pre and by-post indexes are rebuilt, and the
result is checked (B1 to B4 below). This happens inside the circuit constructor, so the runner and every attached module compute their
own index sets from the final arrays.
First build (note section 2; DG -> CA2, CA2 -> CA3 and CA2 recurrents left out, declared):
  EC -> CA2          p 0.08, w 5 x w_ec_ca1 x g    fixed  [distal EPSP 5 to 6 x CA1: Chevaleyre and Siegelbaum 2010, Sun 2014;
                                                          p as EC -> CA1: MODEL-ASSUMPTION]
  ELI -> CA2         p 0.05, w as EC -> CA2        fixed  [LEC-like event input onto CA2, same synapse strength as EC: MODEL-ASSUMPTION]
  CA3 -> CA2         p_ca3_ca1, 0.62 x w_ca3_ca1   fixed  [SC EPSP 10.8 vs 17.5 mV in CA1; no SC LTP (RGS14): no plasticity]
  CA3 -> CA2i        p_ca3_ca3i, w_ca3_ca3i        fixed  [feedforward inhibition; constants as CA3 -> CA3i: MODEL-ASSUMPTION]
  CA2 -> CA2i        p_ca3_ca3i, w_ca3_ca3i        fixed  [feedback inhibition for stability: MODEL-ASSUMPTION]
  CA2i -> CA2        p_ca3i_ca3, w_ca3i_ca3        fixed, inhibitory [as CA3i -> CA3: MODEL-ASSUMPTION]
  CA2 -> CA1         p 0.05, 2 x w_ca3_ca1         fixed  [p about 5%, potency about 2 x CA3 -> CA1: research file topic 3]
  n_ca2 = 0.10 x n_ca3 [count not found: MODEL-ASSUMPTION]; n_ca2i = n_ca2 x (n_ca3i / n_ca3) x 2.68 [PV density 24.1e3 vs 9.0e3 per
  mm^3, CA2 vs CA3, Botcher 2014]. Cells: pyramidal and interneuron constants of CA3 and CA3i (rest, tau, refractory).
  g: one scalar on the EC and ELI weights onto CA2, set before 44b by the declared calibration (calib mode, absolute wake-rate target).
No plasticity on any CA2 synapse in the first build (declared): EC -> CA2 LTP exists in biology but the model has no live pair rule to
carry it (set-1 pair STDP is off by D37); so CA2 cannot drift from its own synapses here.
Checks at build: B1 every old synapse keeps pre, post, w, plastic, kind; B2 every remapped index set points at the same (pre, post)
pairs; B3 the by-pre index is valid; B4 the plastic sums (target) of every old cell are unchanged.
    python -m a0.ca2 [--ca2] [--ca2-g G] job <a0.d47 job arguments>
    python -m a0.ca2 calib <world> <seed> <n_visits> <g> [<g> ...]
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm.circuit_d36 import D36Circuit  # noqa: E402

CA2_DEFAULTS = {"ca2": True, "ca2_frac": 0.10, "ca2_pv_ratio": 24.1 / 9.0, "ca2_g": 1.0,
                "p_ec_ca2": 0.08, "ec_ca2_x_ca1": 5.0, "p_eli_ca2": 0.05, "p_ca2_ca1": 0.05, "ca2_ca1_x_ca3": 2.0,
                "sc_ca2_x_ca1": 10.8 / 17.5}
INDEX_SETS = ("dg_ca3", "eli_set2", "old_set2", "rec_ca3")          # remapped; pl_idx, i4_idx, s1_idx are rebuilt
PTRS = ("ptr", "pl_ptr", "i4_ptr")


class CA2Circuit(D36Circuit):
    def __init__(self, n_ec, n_groups, params, seed):
        super().__init__(n_ec, n_groups, params, seed)
        if self.p.get("ca2"):
            self.ca2_build = self._add_ca2(seed)

    def _add_ca2(self, seed):
        t0 = time.perf_counter()
        p = self.p
        N0, M0 = self.N, len(self.w)
        n3 = self.sl["ca3"][1] - self.sl["ca3"][0]
        n3i = self.sl["ca3i"][1] - self.sl["ca3i"][0]
        n2 = int(round(float(p["ca2_frac"]) * n3))
        n2i = int(round(n2 * n3i / n3 * float(p["ca2_pv_ratio"])))
        self.sl["ca2"] = (N0, N0 + n2)
        self.sl["ca2i"] = (N0 + n2, N0 + n2 + n2i)
        N = N0 + n2 + n2i
        ext = N - N0
        old_pairs = {k: (self.pre[getattr(self, k)].copy(), self.post[getattr(self, k)].copy()) for k in INDEX_SETS if hasattr(self, k)}
        old_target = self.target.copy()
        old = {k: getattr(self, k).copy() for k in ("pre", "post", "w", "plastic", "kind")}
        # per-cell arrays: grow, then set the CA2 rows (pyramids as CA3, interneurons as CA3i)
        for k, a in list(vars(self).items()):
            if isinstance(a, np.ndarray) and a.ndim >= 1 and a.shape[0] == N0 and k not in PTRS:
                setattr(self, k, np.concatenate([a, np.zeros((ext,) + a.shape[1:], dtype=a.dtype)]))
        self.N = N
        c3, i3 = self.sl["ca3"][0], self.sl["ca3i"][0]
        for (a, b), src in ((self.sl["ca2"], c3), (self.sl["ca2i"], i3)):
            for k in ("tau", "ref_t", "inhib", "v_rest", "v_rest0", "nf", "H", "Hbg", "o1d"):
                arr = getattr(self, k, None)
                if isinstance(arr, np.ndarray) and arr.shape[0] == N:
                    arr[a:b] = arr[src]
            self.V[a:b] = self.v_rest[a:b]
        for k, v in (("layer", -1), ("grp", -1), ("plat_step", -1)):
            arr = getattr(self, k, None)
            if isinstance(arr, np.ndarray) and arr.shape[0] == N:
                arr[N0:] = v
        # synapses, own generator, in a fixed order
        rr = np.random.default_rng([seed, 44])
        g = float(p["ca2_g"])
        w_ec = float(p["ec_ca2_x_ca1"]) * float(p["w_ec_ca1"]) * g
        spec = [("ec", "ca2", float(p["p_ec_ca2"]), w_ec, 0),
                ("eli", "ca2", float(p["p_eli_ca2"]), w_ec, 0),
                ("ca3", "ca2", float(p["p_ca3_ca1"]), float(p["sc_ca2_x_ca1"]) * float(p["w_ca3_ca1"]), 0),
                ("ca3", "ca2i", float(p["p_ca3_ca3i"]), float(p["w_ca3_ca3i"]), 0),
                ("ca2", "ca2i", float(p["p_ca3_ca3i"]), float(p["w_ca3_ca3i"]), 0),
                ("ca2i", "ca2", float(p["p_ca3i_ca3"]), float(p["w_ca3i_ca3"]), 1),
                ("ca2", "ca1", float(p["p_ca2_ca1"]), float(p["ca2_ca1_x_ca3"]) * float(p["w_ca3_ca1"]), 0)]
        if "eli" not in self.sl:
            spec = [s for s in spec if s[0] != "eli"]
        pre_l, post_l, w_l, k_l, counts = [], [], [], [], {}
        for a_, b_, prob, w, kind in spec:
            a0, a1 = self.sl[a_]
            b0, b1 = self.sl[b_]
            I, J = [], []
            for r0 in range(0, a1 - a0, 500):                  # chunked rows (memory), one stream
                r1 = min(r0 + 500, a1 - a0)
                m = rr.random((r1 - r0, b1 - b0)) < prob
                i, j = np.nonzero(m)
                I.append(i + r0)
                J.append(j)
            i, j = np.concatenate(I), np.concatenate(J)
            pre_l.append(i + a0)
            post_l.append(j + b0)
            w_l.append(np.full(len(i), w))
            k_l.append(np.full(len(i), kind, np.int8))
            counts[f"{a_}->{b_}"] = {"n": int(len(i)), "p": prob, "w": w, "kind": kind}
        pre_n = np.concatenate(pre_l).astype(self.pre.dtype)
        post_n = np.concatenate(post_l).astype(self.post.dtype)
        w_n = np.concatenate(w_l)
        kind_n = np.concatenate(k_l)
        m_new = len(pre_n)
        # per-synapse fields: copy a fixed EC -> DG synapse (excitatory) or a fixed DGI -> DG synapse (inhibitory), then set the rest
        ec0, ec1 = self.sl["ec"]
        d0, d1 = self.sl["dg"]
        i0, i1 = self.sl["dgi"]
        te = int(np.nonzero((old["pre"] >= ec0) & (old["pre"] < ec1) & (old["post"] >= d0) & (old["post"] < d1))[0][0])
        ti = int(np.nonzero((old["pre"] >= i0) & (old["pre"] < i1) & (old["post"] >= d0) & (old["post"] < d1))[0][0])
        tmpl = np.where(kind_n == 1, ti, te)
        for k, a in list(vars(self).items()):
            if isinstance(a, np.ndarray) and a.ndim == 1 and a.shape[0] == M0:
                setattr(self, k, np.concatenate([a, a[tmpl]]))
        M = M0 + m_new
        self.pre[M0:], self.post[M0:], self.kind[M0:] = pre_n, post_n, kind_n
        for k in ("w", "w0", "w0_orig"):
            a = getattr(self, k, None)
            if isinstance(a, np.ndarray) and len(a) == M:
                a[M0:] = w_n
        for k in ("wcap", "wcap_orig"):
            a = getattr(self, k, None)
            if isinstance(a, np.ndarray) and len(a) == M:
                a[M0:] = w_n * float(p["w_max_factor"])
        self.plastic[M0:] = 0
        self.enabled[M0:] = True
        for k, v in (("inh4", False), ("cls", -1), ("is_route", False)):
            a = getattr(self, k, None)
            if isinstance(a, np.ndarray) and len(a) == M:
                a[M0:] = v
        # stable re-sort by pre; old synapses keep their relative order
        order = np.argsort(self.pre, kind="stable")
        inv = np.empty(M, np.int64)
        inv[order] = np.arange(M)
        for k, a in list(vars(self).items()):
            if isinstance(a, np.ndarray) and a.ndim == 1 and a.shape[0] == M:
                setattr(self, k, a[order])
        for k in INDEX_SETS:
            if hasattr(self, k):
                setattr(self, k, inv[getattr(self, k)])
        self.ptr = np.concatenate([[0], np.cumsum(np.bincount(self.pre, minlength=N))]).astype(np.int64)
        P = np.nonzero(self.plastic > 0)[0]
        o2 = np.argsort(self.post[P], kind="stable")
        self.pl_idx = P[o2].astype(np.int64)
        self.pl_ptr = np.concatenate([[0], np.cumsum(np.bincount(self.post[P], minlength=N))]).astype(np.int64)
        idx4 = np.nonzero(self.inh4)[0]
        o4 = np.argsort(self.post[idx4], kind="stable")
        self.i4_idx = idx4[o4].astype(np.int64)
        self.i4_ptr = np.concatenate([[0], np.cumsum(np.bincount(self.post[idx4], minlength=N))]).astype(np.int64)
        self.s1_idx = np.nonzero(self.plastic == 1)[0]
        self.target = self._plastic_sums()
        if hasattr(self, "T0"):
            self.T0[N0:] = self.target[N0:]
        # build checks
        oi = inv[:M0]
        chk = {"B1": bool(all(np.array_equal(getattr(self, k)[oi], old[k]) for k in old)),
               "B2": bool(all(np.array_equal(self.pre[getattr(self, k)], pp) and np.array_equal(self.post[getattr(self, k)], qq)
                              for k, (pp, qq) in old_pairs.items())),
               "B3": bool(np.all(np.diff(self.pre) >= 0) and self.ptr[-1] == M and all(
                   np.all(self.pre[self.ptr[i]:self.ptr[i + 1]] == i) for i in (0, N0 - 1, N0, N - 1))),
               "B4": bool(np.array_equal(self.target[:N0], old_target))}
        if not all(chk.values()):
            raise RuntimeError(f"CA2 build check failed: {chk}")
        self.set_events([])
        return {"n_ca2": n2, "n_ca2i": n2i, "N0": N0, "N": N, "M0": M0, "M": M, "synapses": counts, "checks": chk,
                "g": g, "build_s": round(time.perf_counter() - t0, 1)}


REC = {"runner": None, "visits": [], "cur": None}


def install(g=1.0, record=False):
    """Route a0.d45's job path (and anything that reads a0.d45.D36Circuit) through CA2Circuit with the CA2 fields on.
    record: also keep the runner and, for every lived visit window (the run call with bins and plasticity on inside _visit),
    the CA2, CA1 and CA3 spike counts (read-only wrappers; nothing in the simulation changes)."""
    from a0 import d45 as D45

    class _C(CA2Circuit):
        def __init__(self, n_ec, n_groups, params, seed):
            super().__init__(n_ec, n_groups, dict(params, **dict(CA2_DEFAULTS, ca2_g=float(g))), seed)
    _C.__name__ = "CA2Circuit"
    D45.D36Circuit = _C
    if record:
        from a0 import d36 as D36
        R = D36.D36Runner
        init0, visit0, run0 = R.__init__, R._visit, R._run

        def init(self, *a, **k):
            init0(self, *a, **k)
            REC["runner"] = self

        def visit(self, m, *a, **k):
            REC["cur"] = m
            try:
                return visit0(self, m, *a, **k)
            finally:
                REC["cur"] = None

        def run(self, ms, **kw):
            res = run0(self, ms, **kw)
            m = REC["cur"]
            if m is not None and kw.get("bins") and kw.get("plastic") and getattr(self.c, "p", {}).get("ca2"):
                cnt = res[0] if isinstance(res, tuple) else res
                c = self.c
                REC["visits"].append({"place": int(m.place), "day": int(m.day), "t": float(m.t), "groups": [int(x) for x in self._groups(m.events)],
                                      "ms": float(ms), "ca2": cnt[slice(*c.sl["ca2"])].astype(np.int16).copy(),
                                      "ca1": cnt[slice(*c.sl["ca1"])].astype(np.int16).copy(),
                                      "ca3": cnt[slice(*c.sl["ca3"])].astype(np.int16).copy(),
                                      "ca2i": cnt[slice(*c.sl["ca2i"])].astype(np.int16).copy()})
                REC["cur"] = None                          # one record per visit: its first window
            return res
        R.__init__, R._visit, R._run = init, visit, run
    return _C


def post_probes(out_dir, days=(4, 5)):
    """After the lived run, on the trained circuit (plasticity off, state restored per probe): every lived visit of `days` three
    times: intact; EC and ELI -> CA2 off (C4); CA2 -> CA1 off (C5). Saves <out_dir>/ca2_rec.npz with the lived-visit counts."""
    r = REC["runner"]
    c = r.c
    a2, b2 = c.sl["ca2"]
    pre_ec = ((c.pre >= c.sl["ec"][0]) & (c.pre < c.sl["ec"][1])) | (("eli" in c.sl) & (c.pre >= c.sl.get("eli", (0, 0))[0]) & (c.pre < c.sl.get("eli", (0, 0))[1]))
    in_ca2 = np.nonzero(pre_ec & (c.post >= a2) & (c.post < b2))[0]
    out_ca1 = np.nonzero((c.pre >= a2) & (c.pre < b2) & (c.post >= c.sl["ca1"][0]) & (c.post < c.sl["ca1"][1]))[0]
    from cpm import run as Rn
    sel = [v for v in REC["visits"] if v["day"] in days]
    probes = {"intact": [], "no_ec": [], "no_ca2_ca1": []}
    for v in sel:
        for key, idx in (("intact", None), ("no_ec", in_ca2), ("no_ca2_ca1", out_ca1)):
            snap = c.snapshot()
            en = c.enabled.copy()
            try:
                if idx is not None:
                    c.enabled[idx] = False
                c.set_place(r.R[v["place"]])
                c.set_events(v["groups"])
                cnt = r._run(v["ms"], plastic=False)
            finally:
                c.enabled[:] = en
                c.set_events([])
                c.set_place(None)
                c.restore(snap)
            probes[key].append({k: cnt[slice(*c.sl[k])].astype(np.int16) for k in ("ca2", "ca1", "ca3")})
    V = REC["visits"]
    meta = {"visits": [{k: v[k] for k in ("place", "day", "t", "groups", "ms")} for v in V],
            "probe_visits": [{k: v[k] for k in ("place", "day", "groups", "ms")} for v in sel], "build": c.ca2_build,
            "n_in_ca2_off": int(len(in_ca2)), "n_ca2_ca1_off": int(len(out_ca1))}
    arrs = {f"lived_{k}": np.stack([v[k] for v in V]) for k in ("ca2", "ca1", "ca3", "ca2i")}
    for key, rows in probes.items():
        for k in ("ca2", "ca1", "ca3"):
            arrs[f"{key}_{k}"] = np.stack([x[k] for x in rows]) if rows else np.zeros((0, 0), np.int16)
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    np.savez_compressed(Path(out_dir) / "ca2_rec.npz", meta=json.dumps(meta), **arrs)
    return meta


# ------------------------------------------------------------------ calibration (declared before 44b; untrained, plasticity off)
def calib(wid, seed, n_vis, gs):
    """For each g: build the L1 circuit with CA2 on, run the first n_vis lived visits as plasticity-off probes (state restored),
    report mean rates (Hz) of CA2, CA3, CA1, CA2i. Target (declared): CA2 mean rate closest to 3.7 Hz (Oliva 2016 wake rates 3.0 and
    4.4 Hz; mean), not the C1 order."""
    from a0 import dg_grid as G
    from cpm import run as Rn
    out = []
    for g in gs:
        Cls = install(g)
        from a0 import d36 as D36, d45 as D45, d47 as D47
        from cpm import world as W
        got = {}

        def grab(seed_, scale, extra, tag_prefix, *a, **kw):
            D36.RT.RouteCircuit = D45.D36Circuit
            pp, _ = D36.R.load_cand()
            pp = dict(pp, d37_set1_pstdp_off=True, q10_set4_static=True, **extra)
            if pp.get("cf"):
                from a0 import cf as CF
                pp = CF.params(pp, pp["cf"])
                CF.install(pp["cf"])
            r = D36.D36Runner(W.build(int(pp.get("world_id", 1))), pp, seed_)
            if pp.get("lean"):
                from a0 import lean as LN
                LN.attach(r)
            got["r"] = r
            raise StopIteration
        orig = D45._run_job
        D45._run_job = grab
        try:
            D47.job("r6a", seed, trigger="d36a", cap=12, world=wid, days=5, rp=True, iltd=True, tc="s3", pc1=True, cue30=True, dg_e3=True,
                    cf="g66d50", dg_instruct="core:1.7", dg_gate="hard:p5:g6", w_ca3i_ca3=6.0, out=str(ROOT / "results" / "ca2_calib" / "tmp"))
        except StopIteration:
            pass
        finally:
            D45._run_job = orig
        r = got["r"]
        c = r.c
        assert type(c).__name__ == "CA2Circuit" and c.p.get("ca2"), "CA2 circuit not in use"
        vs = G.lived_visits(r.w)[:n_vis]
        tot = np.zeros(c.N)
        ms_all = 0.0
        for m in vs:
            snap = c.snapshot()
            try:
                c.set_place(r.R[m.place])
                c.set_events(r._groups(m.events))
                ms = Rn.window_ms(m.dwell_min)
                tot += r._run(ms, plastic=False)
                ms_all += ms
            finally:
                c.set_events([])
                c.set_place(None)
                c.restore(snap)
        hz = {k: float(tot[slice(*c.sl[k])].mean() / (ms_all / 1000.0)) for k in ("ca2", "ca2i", "ca3", "ca1", "ca3i")}
        act = {k: float((tot[slice(*c.sl[k])] > 0).mean()) for k in ("ca2", "ca3", "ca1")}
        out.append({"g": g, "hz": hz, "active_any": act, "build": c.ca2_build, "n_visits": len(vs), "sim_s": ms_all / 1000.0})
        print(json.dumps(out[-1]))
    best = min(out, key=lambda o: abs(o["hz"]["ca2"] - 3.7))
    res = {"world": wid, "seed": seed, "runs": out, "chosen_g": best["g"], "target_hz": 3.7}
    od = ROOT / "results" / "ca2_calib"
    od.mkdir(parents=True, exist_ok=True)
    (od / f"calib_{wid}_{seed}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("chosen_g", best["g"])
    return res


def main(argv):
    if argv and argv[0] == "calib":
        calib(int(argv[1]), int(argv[2]), int(argv[3]), [float(x) for x in argv[4:]])
        return 0
    on = "--ca2" in argv
    g = 1.0
    if "--ca2-g" in argv:
        i = argv.index("--ca2-g")
        g = float(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    argv = [x for x in argv if x != "--ca2"]
    if on:
        install(g, record=True)
    from a0 import d47 as D47
    sys.argv = ["a0.d47"] + argv
    rc = D47.main()
    if on and rc in (0, None) and REC["runner"] is not None:
        out = argv[argv.index("--out") + 1] if "--out" in argv else "."
        pd = os.environ.get("NEURA_CA2_PROBE_DAYS")       # smoke only (1% runs stop on day 1); the wave keeps days 4 and 5
        meta = post_probes(out, tuple(int(x) for x in pd.split(",")) if pd else (4, 5))
        print(json.dumps({"ca2_rec": str(Path(out) / "ca2_rec.npz"), "lived_visits": len(meta["visits"]),
                          "probe_visits": len(meta["probe_visits"]), "n_in_ca2_off": meta["n_in_ca2_off"], "n_ca2_ca1_off": meta["n_ca2_ca1_off"]}))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
