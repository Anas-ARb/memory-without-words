"""Lean window memory (owner 2026-11-06). A switch (p["lean"], --lean), not a model change: no file in VERSION_FILES is
edited. attach(r) must run before Q6b, RP, IL and TC wrap c.run.

- c.run: a copy of D36Circuit.run using a0/kernel_lean.py (accounting lines removed), so the three accumulators, the
  three full weight copies and the D20 record are never made; c.last_rec and c.keep_rec stay None. D20 and D21 then skip
  their per-visit reports and r.masks is never filled. c.last_window (plateau counter) is kept as it is.
- The spike raster is 1 ms instead of 0.25 ms. Exact only if no cell fires twice in 1 ms, so attach refuses a CA3
  refractory period under 1 ms. Its two readers are adapted from their own source text: q6b._update and Runner._sleep.
- p["noise"] = "zig" (--noise zig, off by default): live mode, ziggurat on xoshiro256++ for the per-cell normal, not the
  exact stream. p["noise_seed"] (--noise-seed): another noise stream from the same wiring. Study waves keep the exact stream.
- w0_orig, wcap_orig and wstep_orig become one constant per plastic code (compact), same values on every read.
The lost output is the research accounting of D20 and D21; nothing in a TC, CX or IL job reads it (identity proof:
a0/mem_root.py arm lean2 against results/tc_merged).
"""
from __future__ import annotations

import atexit
import inspect
import json
import textwrap
import types

import numpy as np

from a0 import fast_normal as FN0

SP_OLD = "sp = rec[: n_ms * spd][:, uc].reshape(n_ms, spd, len(uc)).sum(1, dtype=np.int16)"
SP_NEW = "sp = rec[:n_ms][:, uc]"
SL_OLD = "bins = rec.reshape(-1, int(100 / C.DT), rec.shape[1]).sum(1)"
SL_NEW = "bins = rec.reshape(-1, 100, rec.shape[1]).sum(1)"
_patched = {"done": False}
# Item 52 NMDA-like recurrent term (declared numbers): threshold 5 mV / 0.162 mV per w (F1331/F1332); x1.75 above
# (F1331 +50 to +100% over linear, midpoint); x0.725 below (NMDA share 0.275 blocked, F0772)
NM_THR, NM_UP, NM_DOWN = 5.0 / 0.162, 1.75, 1.0 - 0.275
# Item 53 CA3 branch spikes (audits/2026-11-05_dendritic_design_proposal.md sections 1 and 2; declared 2026-11-13): 20 branches,
# theta_b 10 w_start, 5 ms integration (exponential), 5 ms branch refractory, kick after 2.7 ms (11 steps of 0.25 ms = 2.75 ms),
# kick = (v_th - v_rest) / PSP per w, about one somatic spike from rest (F1443)
PSP_MV_PER_W = 0.162
DEND_B, DEND_THETA, DEND_TAU_MS, DEND_REF_STEPS, DEND_DLY_STEPS = 20, 10.0, 5.0, 20, 11
# Item 55 (audits/2026-11-13_item55_declared.md): each set-3 synapse adds at most w_start to a branch [MODEL-ASSUMPTION]
DEND_UCAP = 1.0
_ZX, _ZR = np.asarray(FN0.ZX), np.asarray(FN0.ZR)


def _rewrite(fn, old, new):
    src = textwrap.dedent(inspect.getsource(fn))
    if src.count(old) != 1:
        raise RuntimeError(f"lean: expected text not found in {fn.__qualname__}")
    ns = {}
    exec(compile(src.replace(old, new), f"<lean {fn.__qualname__}>", "exec"), fn.__globals__, ns)  # noqa: S102  own repo source
    return ns[fn.__name__]


def _patch_readers():
    if _patched["done"]:
        return
    from a0 import q6b as QB
    from cpm import run as R
    QB._update = _rewrite(QB._update, SP_OLD, SP_NEW)
    R.Runner._sleep = _rewrite(R.Runner._sleep, SL_OLD, SL_NEW)
    _patched["done"] = True


class SetConst:
    """Read-only stand-in for a per-synapse array whose values are one constant per plastic code: same values on read."""

    def __init__(self, plastic, table):
        self.plastic, self.table = plastic, table

    def __getitem__(self, idx):
        return self.table[self.plastic[idx]]


def compact(c):
    """Replace w0_orig, wcap_orig and wstep_orig by SetConst when each plastic code on them is one value. Runs at the first
    c.run, after every rule has attached. Codes outside sc_mask read NaN, so a reader outside the sets that were checked
    shows up at once. A non-uniform array is kept as it is and reported."""
    out = {}
    codes = int(c.plastic.max()) + 1
    for name in ("w0_orig", "wcap_orig", "wstep_orig"):
        a = getattr(c, name, None)
        if a is None:
            continue
        table, ok = np.full(codes, np.nan), True
        for k in range(codes):
            m = c.sc_mask & (c.plastic == k)
            if not m.any():
                continue
            v = a[m]
            if not np.all(v == v[0]):
                ok = False
                break
            table[k] = v[0]
        if ok:
            setattr(c, name, SetConst(c.plastic, table))
        out[name] = bool(ok)
    return out


def run(self, ms, plastic=True, noise_mv=None, plast_gain=1.0, record=False, bins=False):
    from a0.kernel_lean import kernel_lean
    zig = p_noise(self) == "zig"
    if not getattr(self, "_compacted", False):
        self._compacted = compact(self)
    from cpm import circuit_d36 as CD
    from cpm.circuit import DT
    if not (self.btsp and self.route):
        if self.p.get("nmda") or self.p.get("dend"):
            raise RuntimeError("lean: --nmda and --dend need the btsp route kernel")
        return CD.D18Circuit.run(self, ms, plastic=plastic, noise_mv=noise_mv, plast_gain=plast_gain, record=record, bins=bins)
    p = self.p
    n = int(round(ms / DT))
    ext_on, ext_ptr, ext_cell = self._eli_raster(n)
    n_ca3 = self.sl["ca3"][1] - self.sl["ca3"][0]
    bin_steps = int(round(p["theta_bin_ms"] / DT))
    n_bins = n // bin_steps if bins else 0
    hits = np.zeros(n_ca3 if bins else 0, np.int64)
    lastb = np.full(n_ca3 if bins else 0, -1, np.int64)
    c0 = self.counts.copy()
    ev_plast = 0.0 if getattr(self, "ev_plast_off", False) else 1.0
    rec = np.zeros(((n + 3) // 4, n_ca3), np.bool_) if record else np.zeros((0, 0), np.bool_)
    steps_1s = int(round(1000.0 / DT))
    n_full = n // steps_1s
    lbin = np.zeros((n_full, 6), np.int64)
    eta4 = p["istdp_eta"] * self.set4_gain if (plastic and self.d13) else 0.0
    trig = bool(plastic and bins) and not self.trig_off
    if trig:
        self.plat_done[:] = False
    plat_n = np.zeros(self.N, np.int64)
    e0, e1 = self.sl["ec"]
    no_f = np.zeros(0)
    no_i = np.zeros(0, np.int64)
    seed = self.rng.integers(1, 2**62)
    tail = ()
    fn = kernel_lean
    if zig:                                              # seeded per call from c.rng, so probes that restore c.rng stay transparent
        from a0 import fast_normal as FN
        from a0.kernel_live import kernel_live
        fn = kernel_live
        tail = (FN.seed_state(int(seed)), _ZX, _ZR)
    if p.get("nmda"):                                    # Item 52 (audits/2026-11-13_item52_declared.md); absent in every other run
        from a0.kernel_nmda import kernel_nmda
        fn = kernel_nmda
        tail = (self.Ir, NM_THR, NM_UP, NM_DOWN)
    if p.get("dend"):                                    # Item 53 (audits/2026-11-13_item53_declared.md); absent in every other run
        from a0.kernel_dend import kernel_dend
        if self._dend["inv_ws"] is None:                 # w_start of set 3, read at the first run (before any learning)
            self._dend["inv_ws"] = 1.0 / float(np.median(self.w[self.plastic == 3]))
        d = self._dend
        fn = kernel_dend
        tail = (d["br"], d["acc"], d["tlast"], d["bref"], DEND_B, d["inv_ws"], DEND_THETA, DEND_TAU_MS, DEND_REF_STEPS,
                DEND_DLY_STEPS, d["boost"], d["qc"], d["qt"], d["qht"], d["step"][0], d["nb"],
                DEND_UCAP if p.get("dend_cap") else np.inf)    # Item 55 cap; inf keeps Item 53 exactly
        nb0 = int(d["nb"][0])
    fn(n, self.V, self.Ie, self.Ii, self.ref, self.tau, self.ref_t, self.inhib, self.is_input,
                self.rates_in, self.ev_drive, self.ptr, self.post, self.w, self.kind, self.plastic, self.enabled,
                self.pl_ptr, self.pl_idx, self.pre, self.xpre, self.ypost, self.counts,
                self.v_rest, p["v_th"], p["v_reset"], p["tau_e"], p["tau_i"],
                p["noise_mv"] if noise_mv is None else noise_mv, DT,
                bool(plastic), p["a_plus"] * plast_gain, p["a_minus"] * plast_gain, p["tau_plus"], p["tau_minus"],
                self.wcap, ev_plast, seed, rec, self.sl["ca3"][0], p["w_ev_in"],
                self.layer, lbin, steps_1s, hits, lastb, bin_steps, n_bins,
                self.inh4, self.i4_ptr, self.i4_idx, self.alpha, eta4, p["istdp_wmin"], p["istdp_wmax"],
                trig, self.wstep, self.w0, self.et, self.isg, self.plat_t, self.plat_done, self.thr, self.ring,
                self.cnt, self.ring_pos, plat_n, e0, e1, n_ca3,
                1.0 / p["btsp_et_full_hz"], p["btsp_tau_et_s"] * 1000.0, self.lam_is, p["btsp_tau_is_s"] * 1000.0,
                p["btsp_plateau_ms"], p["btsp_wmax"], p["btsp_kp"], p["btsp_km"], p["btsp_ap"], p["btsp_bp"],
                p["btsp_am"], p["btsp_bm"], no_f, no_f, no_f, self.cls, np.zeros((0, 6, 3)), self.grp, np.zeros((0, 4), np.int64),
                no_i, no_f, no_i, bool(trig and self.gate), self.o1_on, self.o1d, self.r1_on, self.r1_mask,
                self.lamE, self.lamI, self.jE, self.jI, self.nf, ext_on, self.ext_skip, ext_ptr, ext_cell,
                self.plat_step, self.sched_on, *tail)
    if p.get("dend"):
        self._dend["step"][0] += n
        self._dend["tot"]["learn" if plastic else "other"] += int(self._dend["nb"][0]) - nb0   # Item 55 counter, never restored
    if n_full:
        sizes = np.array([self.sl[k][1] - self.sl[k][0] for k in CD.LAYERS6], float)
        self.max1s = np.maximum(self.max1s, (lbin / sizes).max(0))
    if trig:
        self.last_window = {"plat_n": plat_n, "w_pre_scale": self.w[self.s1_idx].copy()}
    if plastic:
        self.homeostasis()
    if trig:
        self.last_window["w_post_scale"] = self.w[self.s1_idx].copy()
    if bins:
        return (self.counts - c0, hits, n_bins) + ((rec,) if record else ())
    return (self.counts - c0, rec) if record else self.counts - c0


def p_noise(c):
    return c.p.get("noise")


def attach(r):
    c = r.c
    if c.p.get("noise_seed") is not None:                # owner 2026-11-06: another noise stream, wiring untouched (built already)
        c.rng = np.random.default_rng([int(c.p["noise_seed"]), int(r.seed), 55])
    if p_noise(c) not in (None, "zig"):
        raise RuntimeError(f"lean: unknown noise {p_noise(c)!r}")
    s = slice(*c.sl["ca3"])
    if float(np.min(c.ref_t[s])) < 1.0:
        raise RuntimeError(f"lean: CA3 refractory {float(np.min(c.ref_t[s]))} ms is under 1 ms; the 1 ms raster would not be exact")
    _patch_readers()
    if c.p.get("nmda"):                                  # Item 52: recurrent current Ir, kept in snapshot and restore
        if p_noise(c) == "zig":
            raise RuntimeError("lean: --nmda runs on the exact stream only")
        c.Ir = np.zeros(len(c.V))
        snap0, rest0 = c.snapshot, c.restore
        c.snapshot = lambda: (snap0(), c.Ir.copy())
        c.restore = lambda s: (rest0(s[0]), c.Ir.__setitem__(slice(None), s[1]))
    if c.p.get("dend"):                                  # Item 53: branch state, kept in snapshot and restore
        if p_noise(c) == "zig" or c.p.get("nmda"):
            raise RuntimeError("lean: --dend runs on the exact stream only and not with --nmda")
        n3 = s.stop - s.start
        gap = float(c.p["v_th"]) - float(np.median(c.v_rest[s]))
        c._dend = {"br": np.random.default_rng([int(r.seed), 53]).integers(0, DEND_B, size=len(c.w)).astype(np.int64),
                   "acc": np.zeros(n3 * DEND_B), "tlast": np.zeros(n3 * DEND_B, np.int64),
                   "bref": np.full(n3 * DEND_B, -10**12, np.int64), "qc": np.zeros(1 << 16, np.int64),
                   "qt": np.zeros(1 << 16, np.int64), "qht": np.zeros(2, np.int64), "step": np.zeros(1, np.int64),
                   "nb": np.zeros(2, np.int64), "inv_ws": None, "boost": gap / PSP_MV_PER_W,
                   "tot": {"learn": 0, "other": 0}}
        atexit.register(lambda d_=c._dend: print(json.dumps({"dend_branch_spikes": d_["tot"], "n_ca3": int(n3),
                                                            "queue_drops": int(d_["nb"][1]), "cap": bool(c.p.get("dend_cap"))}),
                                                flush=True))
        keys = ("acc", "tlast", "bref", "qc", "qt", "qht", "step", "nb")
        snap1, rest1 = c.snapshot, c.restore

        def _rest(sv):
            rest1(sv[0])
            for k_, v_ in zip(keys, sv[1]):
                c._dend[k_][:] = v_
        c.snapshot = lambda: (snap1(), tuple(c._dend[k_].copy() for k_ in keys))
        c.restore = _rest
    c.run = types.MethodType(run, c)
    r.lean = {"ref_ms": float(np.min(c.ref_t[s]))}
    return r.lean
