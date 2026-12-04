"""D36 and D36a (DEVIATIONS.md D36, D36a): runner and build checks for set 2 as LEC-like input (ELI), the reader-only
event cells, and (D36a) the BTSP trigger as a per-cell stochastic plateau schedule. Outputs are marked "build check, not
a result".

    python -m a0.d36 check-gen      # cpm/circuit_d36.py's kernel and run() equal their generated text
    python -m a0.d36 check-b7b8     # B7: the reader's old set 2 stays exactly 0; B8: no schedule, no plateau
    python -m a0.d36 r1             # R1: D19 harness through _kernel_d36 (threshold path and scheduled path) == D19
    python -m a0.d36 check-b5p      # D36a B5' (draw check, no simulation) and B5'k (kernel, scheduled onset)
    python -m a0.d36 check-b6p      # D36a B6': the schedule used in a plastic lived day equals a recomputation
    python -m a0.d36 m1             # D36a M1: plasticity-off D10 outputs equal the D36 record (1% dry, seed 101)
    python -m a0.d36 tref           # D36a: T_ref, the median own-event visit window of world 1
"""
from __future__ import annotations

import argparse
import hashlib
import inspect
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d18 as D18, d19 as D19, d27r as R, pkg as K  # noqa: E402
from a0 import d36_gen as GEN  # noqa: E402
from a0 import guards as G, runner as A  # noqa: E402
from cpm import run as CR, world as W  # noqa: E402
from cpm.circuit import DT  # noqa: E402
from cpm.circuit_d36 import D36Circuit, _kernel_d36  # noqa: E402

RT = D18.RT
OUT = ROOT / "results" / "d36"
CHECKS = OUT / "checks"
LABEL = "build check, not a result"
REUSE_TAU_S = 6 * 3600.0                  # owner queue 2026-11-08: reuse-bias schedule variant only (Cai 2016, Rashid 2016 linking window, UNVERIFIED)
VERSION_FILES = K.VERSION_FILES + ("cpm/circuit_d36.py", "a0/d36.py", "a0/d36_gen.py", "a0/ca1btsp.py", "a0/q6b.py", "a0/mg.py", "a0/s2l.py", "a0/cf.py", "a0/rp.py", "a0/iltd.py", "a0/lean.py", "a0/lean_gen.py", "a0/kernel_lean.py", "a0/kernel_live.py", "a0/fast_normal.py", "a0/speed_live.py", "a0/speed_batch.py")   # B1R, Q6b, CF 2026-11-03
PLAT_MS = 300.0
D36_FIELDS = {"d36_set2": True, "n_eli": 1000, "p_eli_ca3": 0.25, "w_eli_ca3": 1.85, "d36_r_on": 2.5,
              "d36_r_off": 0.0, "d36a_sched": True,
              "btsp_q": 0.144, "btsp_h_window": 0.145, "btsp_mod_k": 2.26, "btsp_mod_clip": 2.24,
              "set1_ref_for_r_on": {"w_ec_ca3": 4.5, "p_ec_ca3": 0.15, "encoder_max_hz": 40.0}}


def version() -> str:
    return hashlib.sha256("".join(f"{f} {K.fsha(f)}\n" for f in VERSION_FILES).encode("utf-8")).hexdigest()


def write_check(name, res):
    CHECKS.mkdir(parents=True, exist_ok=True)
    res = {"label": LABEL, "version": version(), **res}
    (CHECKS / f"{name}.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({"check": name, "pass": res.get("pass")}, default=str), flush=True)
    return res


def check_gen():
    kern, run_src = GEN.gen()
    t = (ROOT / "cpm" / "circuit_d36.py").read_text(encoding="utf-8")
    a, b = t.index("def _kernel_d36("), t.index("\n\n\nclass D36Circuit")
    k_ok = t[a:b + 1] == kern
    r_ok = t[t.index("    def run(self, ms: float"):] == run_src
    from a0 import lean_gen as LG
    lt = LG.gen()[0]
    l_ok = (ROOT / "a0" / "kernel_lean.py").read_text(encoding="utf-8") == lt and (ROOT / "a0" / "kernel_live.py").read_text(encoding="utf-8") == LG.gen_live(lt)
    return write_check("gen", {"kernel_equal": k_ok, "run_equal": r_ok, "lean_kernel_equal": l_ok, "pass": k_ok and r_ok and l_ok})


# ---------------------------------------------------------------- D36a schedule (item 3): pure functions
def t_ref_ms():
    """D36a item 3.1: the median own-event visit-window length in the world-1 schedule (ms)."""
    w = W.build(1)
    gidx = {g for g in W.GROUPS}
    vis = [CR.window_ms(m.dwell_min) for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN
           and not ("sleep" in m.events and m.place == w["home"]) and any(e in gidx for e in m.events)]
    return float(np.median(vis))


def eligibility(seed, g, P, n, q):
    """D36a item 3.3: default_rng([circuit seed, 36, 3, group, place index]), one draw per ensemble cell."""
    return np.random.default_rng([seed, 36, 3, int(g), int(P)]).random(n) < q


def window_draws(seed, wi, n, n_steps):
    """D36a item 3.3: default_rng([circuit seed, 36, 4, window index]): per ensemble cell a uniform for yes/no and an
    onset step uniform on [0, n_steps - plateau steps]. Drawn for every cell, eligible or not, in group order."""
    rr = np.random.default_rng([seed, 36, 4, int(wi)])
    return rr, n


def hazard_s(h_window, t_ref_s):
    return -math.log(1.0 - h_window) / t_ref_s


def modulation(D, D0, k, clip):
    return np.clip(np.where(D0 > 0, D / np.where(D0 > 0, D0, 1.0), 1.0) ** k, 1.0 / clip, clip)


class D36Runner(K.PkgRunner):
    """The package runner on D36Circuit, with D36a's per-cell stochastic plateau schedule (item 3). Builder readings
    (logged before any run): the window index of the schedule generator counts plastic visit windows (bins) of this
    runner from 0; pools are kept per (world seed, group, place); D27r's L4 record is not produced (no event kicks)."""

    def __init__(self, world, params, seed):
        super().__init__(world, params, seed)
        c, p = self.c, self.c.p
        # D37 item 3: set-1 pair STDP off through set 1's pair-STDP step (kernel unchanged), behind d37_set1_pstdp_off
        self.d37 = bool(p.get("d37_set1_pstdp_off", False))
        self.d37_checks = 0
        if self.d37:
            self._s1 = c.plastic == 1
            c.wstep = c.wstep.copy()
            c.wstep[self._s1] = 0.0
            if getattr(c, "wstep_orig", None) is not None:
                c.wstep_orig = c.wstep_orig.copy()
                c.wstep_orig[self._s1] = 0.0
        # D45 (Q10): the set-4 Vogels rule off through set 4's learning rate (kernel unchanged), behind q10_set4_static
        self.q10 = bool(p.get("q10_set4_static", False))
        self.q10_checks = 0
        if self.q10:
            pkg_any = any(self.on[k] for k in ("pkg_o1", "pkg_scaling", "pkg_handback", "pkg_settle"))
            if pkg_any and not self.on["pkg_o1"]:
                raise SystemExit("D45: q10_set4_static with a package rule on and pkg_o1 false (Vogels path open): refusing")
            if self.on["pkg_o1"] and math.isfinite(self.tau_o1):
                raise SystemExit("D45: q10_set4_static with finite tau_O1 (O1 shares the do4 gate): refusing")
            c.p["istdp_eta"] = 0.0
            self._q10_base = not pkg_any
            self._w4_build = c.w[self.i4].copy()
            self.lesion_states = tuple(x for x in self.lesion_states if x != "L1")       # D45 item 4
            if isinstance(self.out.get("a0"), dict):
                self.out["a0"]["states"] = ["intact"] + list(self.lesion_states)
        # D46 (Q5): set-2 pair STDP off through set 2's pair-STDP step (kernel unchanged), behind q5_set2_pstdp_off
        self.q5 = bool(p.get("q5_set2_pstdp_off", False))
        self.q5_checks = 0
        if self.q5:
            if getattr(self, "cond", {}).get("lesion_ev_plast_from"):
                raise SystemExit("D46: q5_set2_pstdp_off with condition evoff1 (the lesion would be a no-op): refusing")
            self._s2 = c.plastic == 2
            c.wstep = c.wstep.copy()
            c.wstep[self._s2] = 0.0
            if getattr(c, "wstep_orig", None) is not None:
                c.wstep_orig = c.wstep_orig.copy()
                c.wstep_orig[self._s2] = 0.0
        # D47 (Q6): set-3 pair STDP off through set 3's pair-STDP step (kernel unchanged), behind q6_set3_pstdp_off
        self.q6 = bool(p.get("q6_set3_pstdp_off", False))
        self.q6_checks = 0
        if self.q6:
            if p.get("lesion_L_N"):
                raise SystemExit("D47: q6_set3_pstdp_off with lesion_L_N (the lesion would be a no-op; L-N follows Q6b): refusing")
            self._s3 = c.plastic == 3
            c.wstep = c.wstep.copy()
            c.wstep[self._s3] = 0.0
            if getattr(c, "wstep_orig", None) is not None:
                c.wstep_orig = c.wstep_orig.copy()
                c.wstep_orig[self._s3] = 0.0
        self.sched = bool(getattr(c, "d36", False) and getattr(c, "sched_on", False))
        self.pool = {}
        self.sched_win = 0
        self.sched_log = []
        self._cur_place = None
        if self.sched:
            self.t_ref_s = float(p.get("btsp_t_ref_ms") or t_ref_ms()) / 1000.0
            self.h_s = hazard_s(float(p["btsp_h_window"]), self.t_ref_s)
            n_in = int(p["n_eli"])
            e0 = c.sl["eli"][0]
            pre = c.pre[c.eli_set2]
            self.grp_syn = [c.eli_set2[(pre >= e0 + g * n_in) & (pre < e0 + (g + 1) * n_in)] for g in range(len(W.GROUPS))]
            self.out["d36a"] = {"t_ref_s": self.t_ref_s, "h_s": self.h_s, "log": self.sched_log}

    def _visit(self, m):
        self._cur_place = m.place
        self._cur_t = float(m.t)                       # lived time (s), read only by the reuse-bias schedule variant
        self._d36_rec = None
        try:
            out = super()._visit(m)
        finally:
            self._cur_place = None
        ww = self.windows[-1] if self.windows else None
        if self._d36_rec is not None and ww is not None and "d20" in ww and getattr(self.c, "d36", False):
            c, rec = self.c, self._d36_rec                   # D20 accounting without the zeroed reader set 2
            pm = (c.plastic > 0) & live_mask(c)
            tot = rec["acc_ltd"] + rec["acc_ltp"] + rec["acc_btsp"]
            ww["d20"]["accounting_max_abs"] = float(np.max(np.abs((rec["w_end_pre"][pm] - rec["w_start"][pm]) - tot[pm])
                                                           / c.w0[pm]))
        self._d36_rec = None
        return out

    def _rates(self, day, cnt_day, sim_s_day):
        super()._rates(day, cnt_day, sim_s_day)
        c = self.c
        if getattr(c, "d36", False):                         # report fields without the zeroed reader set 2
            m = (c.plastic > 0) & live_mask(c)
            r = self.out["rates"][-1]
            r["w_max_frac"] = float(np.mean(c.w[m] >= c.wcap[m] - 1e-9))
            r["w_min"], r["w_max_ratio"] = float(c.w[m].min()), float((c.w[m] / c.wcap[m]).max())

    def daily_report(self, day, guard_place):
        out = super().daily_report(day, guard_place)
        c = self.c
        if getattr(c, "d36", False):
            m = (c.plastic == 2) & live_mask(c)
            out["hist"]["2"] = np.histogram(c.w[m] / c.wcap[m], bins=20, range=(0.0, 1.0))[0].tolist()
            out["below_0.05_w0"]["2"] = int(np.sum(c.w[m] < 0.05 * c.w0[m]))
        return out

    def _drive(self, g, cells):
        """D_i and D0_i of D36a item 3.1: the sum of the cell's set-2 weights from group g (now and at w0)."""
        c = self.c
        idx = self.grp_syn[g]
        D = np.bincount(c.post[idx], weights=c.w[idx], minlength=c.N)[cells]
        D0 = np.bincount(c.post[idx], weights=c.w0_orig[idx] if hasattr(c, "w0_orig") else c.w0[idx], minlength=c.N)[cells]
        return D, D0

    def schedule(self, ms, groups, place):
        c, p = self.c, self.c.p
        n_steps = int(round(ms / DT))
        lim = n_steps - int(round(PLAT_MS / DT))
        wi = self.sched_win
        self.sched_win += 1
        if lim < 1 or place is None:
            return {}
        rr = np.random.default_rng([self.seed, 36, 4, wi])
        best = {}
        rec = {"wi": wi, "place": int(place), "ms": ms, "groups": []}
        for g in sorted(set(groups)):
            ens = np.asarray(c.ev_ca3[g])
            key = (self.w["seed"], g, int(place))
            if key not in self.pool:
                self.pool[key] = {"elig": eligibility(self.seed, g, place, len(ens), float(p["btsp_q"])),
                                  "formed": np.zeros(len(ens), bool)}
            pl = self.pool[key]
            u = rr.random(len(ens))
            on = rr.integers(0, lim + 1, size=len(ens))
            D, D0 = self._drive(g, ens)
            m = modulation(D, D0, float(p["btsp_mod_k"]), float(p["btsp_mod_clip"]))
            pw = 1.0 - np.exp(-self.h_s * m * ms / 1000.0)
            rb = float(p.get("reuse_bias") or 0.0)
            if rb:                                         # owner queue 2026-11-08 item 1 step 2: schedule variant, off by default. A cell that plateaued
                # recently (any memory) is more likely to be picked: pw x (1 + B x r), r = sum exp(-dt / 6 h) over its earlier plateaus (Cai 2016, Rashid 2016)
                hist = getattr(self, "_reuse_hist", {})
                t_now = float(getattr(self, "_cur_t", 0.0))
                r_tr = np.array([sum(np.exp(-(t_now - tj) / REUSE_TAU_S) for tj in hist.get(int(x), ())) for x in ens])
                pw = np.minimum(pw * (1.0 + rb * r_tr), 1.0)
            hit = pl["elig"] & ~pl["formed"] & (u < pw)
            for cell, o in zip(ens[hit].tolist(), on[hit].tolist()):
                best[cell] = min(best.get(cell, o), o)
            rec["groups"].append({"g": int(g), "elig": pl["elig"].tolist(), "formed_before": pl["formed"].tolist(),
                                  "D": D.tolist(), "D0": D0.tolist(), "m": m.tolist(), "u": u.tolist(),
                                  "onset": on.tolist(), "hit": hit.tolist()})
        for g in sorted(set(groups)):                       # formation for every memory whose event is on at onset
            ens = np.asarray(c.ev_ca3[g])
            pl = self.pool[(self.w["seed"], g, int(place))]
            pl["formed"] |= np.isin(ens, list(best))
        rec["scheduled"] = {str(k): v for k, v in best.items()}
        if float(p.get("reuse_bias") or 0.0):
            if not hasattr(self, "_reuse_hist"):
                self._reuse_hist = {}
            for cell in best:
                self._reuse_hist.setdefault(int(cell), []).append(float(getattr(self, "_cur_t", 0.0)))
        self.sched_log.append(rec)
        return best

    def _run(self, ms, **kw):
        c = self.c
        trig = bool(kw.get("plastic") and kw.get("bins")) and self.plastic and not getattr(c, "trig_off", False)
        if self.sched and trig and c.eli_groups and self.frozen is None:
            for cell, o in self.schedule(ms, c.eli_groups, self._cur_place).items():
                c.plat_step[cell] = o
        try:
            res = super()._run(ms, **kw)
            if kw.get("bins") and kw.get("plastic") and c.last_rec is not None:
                self._d36_rec = c.last_rec
            return res
        finally:
            if self.sched:
                c.plat_step[:] = -1
            if self.d37:                                     # D37 C2: set 1's pair-STDP step stays exactly 0
                self.d37_checks += 1
                if np.any(c.wstep[self._s1] != 0.0):
                    raise A.HarnessFault("D37: set-1 wstep is not 0 after a run call")
            if self.q10:                                     # D45 C6 and C2: eta stays 0; set 4 static in the base
                self.q10_checks += 1
                if c.p["istdp_eta"] != 0.0:
                    raise A.HarnessFault("D45: istdp_eta is not 0 after a run call")
                if self._q10_base and not np.array_equal(c.w[self.i4], self._w4_build):
                    raise A.HarnessFault("D45: a set-4 weight moved in the base")
            if self.q5:                                      # D46 C2: set 2's pair-STDP step stays exactly 0
                self.q5_checks += 1
                wo = getattr(c, "wstep_orig", None)
                if np.any(c.wstep[self._s2] != 0.0) or (wo is not None and np.any(wo[self._s2] != 0.0)):
                    raise A.HarnessFault("D46: set-2 wstep is not 0 after a run call")
            if self.q6:                                      # D47 C2: set 3's pair-STDP step stays exactly 0
                self.q6_checks += 1
                wo = getattr(c, "wstep_orig", None)
                if np.any(c.wstep[self._s3] != 0.0) or (wo is not None and np.any(wo[self._s3] != 0.0)):
                    raise A.HarnessFault("D47: set-3 wstep is not 0 after a run call")


def live_mask(c):
    """Every synapse except the reader's zeroed old set 2 (D36 item 7.2), for report fields that divide by w0 or wcap."""
    m = np.ones(len(c.w), bool)
    if getattr(c, "d36", False):
        m[c.old_set2] = False
    return m


def _weight_hist_d36(c, bins=20, _orig=G.weight_hist):
    """guards.weight_hist with the reader's zeroed old set 2 left out (report field; identical when d36 is off)."""
    if not getattr(c, "d36", False):
        return _orig(c, bins)
    out = {}
    lm = live_mask(c)
    for s in (1, 2, 3):
        m = (c.plastic == s) & lm
        h, _ = np.histogram(c.w[m] / c.wcap[m], bins=bins, range=(0.0, 1.0))
        out[str(s)] = h.tolist()
    return out


G.weight_hist = _weight_hist_d36


def d36_params(base="800", calibrated=True, **over):
    """Base plus D36 fields; with calibrated (default) the R4 values in a0/params_d36_<base>.json (written by the R4
    analysis, never by hand) replace the start values once R4 has run."""
    p = R.d16_params() if base == "800" else R.load_cand()[0]
    fields = dict(D36_FIELDS)
    pf = ROOT / "a0" / f"params_d36_{base}.json"
    if calibrated and pf.exists():
        fields.update(json.loads(pf.read_text(encoding="utf-8")))
    return dict(p, **{**fields, **over})


def by_day_of(world):
    out = {}
    for m in world["moments"]:
        out.setdefault(m.day, []).append(m)
    return out


# ---------------------------------------------------------------- checks
def check_b7b8():
    """B7: after one plastic lived day (800 cells, seed 101, d36 on, r_on 2.5) and after a set-2 off/on toggle as
    a0/route.py turn_on does, the reader's old set-2 synapses have w, w0, wcap, wstep (and the package copies) exactly 0.
    B8 (D36a form): with eligibility q 0 no cell is ever scheduled, and no visit window has a plateau; kernel: plat_step
    -1 never plateaus (B5'k carries the scheduled case)."""
    RT.RouteCircuit = D36Circuit
    world = W.build(1)
    r = D36Runner(world, d36_params(btsp_q=0.0), 101)
    c = r.c
    rr = r._live_day(1, by_day_of(world))
    terms = {k: float(np.max(np.abs(getattr(c, k)[c.old_set2]))) for k in ("w", "w0", "wcap", "wstep", "w0_orig",
                                                                             "wcap_orig", "wstep_orig")}
    en_after_day = bool(np.any(c.enabled[c.old_set2]))
    s2 = np.nonzero(c.plastic == 2)[0]
    c.enabled[s2] = False
    c.enabled[s2] = True
    c.set_place(r.R[0])
    c.set_events([0])
    c.run(2000.0, plastic=True, bins=True)
    c.set_events([])
    terms2 = {k: float(np.max(np.abs(getattr(c, k)[c.old_set2]))) for k in ("w", "w0", "wcap", "wstep")}
    b7 = all(v == 0.0 for v in terms.values()) and all(v == 0.0 for v in terms2.values()) and not en_after_day
    plats = [w.get("n_plateau_cells", 0) for w in r.windows]
    n_ev_win = sum(1 for w in r.windows if w.get("groups"))
    eli_spk = int(c.counts[slice(*c.sl["eli"])].sum())
    n_sched = sum(len(x["scheduled"]) for x in r.sched_log)
    b8_day = sum(plats) == 0 and n_ev_win > 0 and eli_spk > 0 and n_sched == 0
    k0 = d19_single(sched=True, at_trig=False)
    b8_kernel = k0["n_plateaus"] == 0
    return write_check("b7b8", {"b7_terms_after_day": terms, "b7_terms_after_toggle": terms2,
                                "b7_enabled_after_day": en_after_day, "n_old_set2": int(len(c.old_set2)),
                                "n_eli_set2": int(len(c.eli_set2)), "b8_plateaus_per_window_sum": int(sum(plats)),
                                "b8_event_windows": n_ev_win, "b8_scheduled": n_sched, "eli_spikes_day1": eli_spk,
                                "b8_kernel_no_schedule_plateaus": k0["n_plateaus"],
                                "day1_rates": {k: rr.get(k) for k in ("ca3", "ca3i", "ev", "eci", "ec5")},
                                "b7_pass": b7, "b8_pass": bool(b8_day and b8_kernel), "pass": bool(b7 and b8_day and b8_kernel)})


def k18_via_d36(*args, plat_step=None, sched_on=False):
    """_kernel_d18's argument list run on _kernel_d36 with the D20 records, gate, O1, R1 and ELI off."""
    N, M = len(args[1]), len(args[13])
    n = args[0]
    ps = np.full(N, -1, np.int64) if plat_step is None else plat_step
    _kernel_d36(*args, np.zeros(M), np.zeros(M), np.zeros(M), np.full(M, -1, np.int8), np.zeros((n // 400 + 1, 6, 3)),
                np.full(N, -1, np.int8), np.zeros((n // 40 + 1, 4), np.int64), np.full(N, -1, np.int64), np.zeros(N),
                np.zeros(N, np.int64), False, False, np.ones(N), False, np.zeros(N, np.bool_), np.zeros(N), np.zeros(N),
                0.0, 0.0, np.ones(N), False, np.zeros(N, np.bool_), np.zeros(1, np.int64), np.zeros(0, np.int64),
                ps, sched_on)


def d19_harness(sched=False, at_trig=True):
    """D19's run_kernel on _kernel_d36. sched False: the base threshold path (thr 1 at the trigger arrival). sched True:
    the scheduled path, plat_step 0 in the one-step chunk at the trigger step when at_trig, else -1 everywhere."""
    src = inspect.getsource(D19.run_kernel)
    call = "        _kernel_d18(k,"
    if src.count(call) != 1:
        raise SystemExit("D19 harness anchor not found once")
    if sched:
        src = src.replace(call, "        _ps = np.full(N, -1, np.int64)\n"
                                f"        if {bool(at_trig)!r} and s == trig_step:\n"
                                "            _ps[ca3] = 0\n"
                                "        k18_via_d36(k,")
        tail = "c[\"kp\"], c[\"km\"], c[\"ap\"], c[\"bp\"], c[\"am\"], c[\"bm\"])"
        if src.count(tail) != 1:
            raise SystemExit("D19 harness tail not found once")
        src = src.replace(tail, tail[:-1] + ", plat_step=_ps, sched_on=True)")
    else:
        src = src.replace(call, "        k18_via_d36(k,")
    ns = dict(vars(D19))
    ns["k18_via_d36"] = k18_via_d36
    exec(compile(src, "<d36_run_kernel>", "exec"), ns)
    return ns["run_kernel"]


def d19_single(sched, at_trig):
    rk = d19_harness(sched, at_trig)
    P = json.loads(D19.PARAMS_FILE.read_text(encoding="utf-8"))
    g, c, ta, tb, _ = D19.grids(P["fitted"], P["d18"], P["single_spike"])["S_sat_d18"]
    return rk(g, c, ta, tb, 0.0)


def r1():
    """R1: every D19 grid through _kernel_d36 equals D19's committed kernel W bit for bit, on the threshold path
    (switch-off form) and on the scheduled path (D36a form, the plateau scheduled at the trigger step), with one
    plateau in the scheduled step."""
    P = json.loads(D19.PARAMS_FILE.read_text(encoding="utf-8"))
    Gd = D19.grids(P["fitted"], P["d18"], P["single_spike"])
    ref = json.loads(next((ROOT / "results" / "d19").glob("d19_*.json")).read_text(encoding="utf-8"))["arms"]
    rows, ok = [], True
    for form, rk in (("threshold", d19_harness(False)), ("scheduled", d19_harness(True, True))):
        for nm, (g, c, ta, tb, _) in Gd.items():
            k = rk(g, c, ta, tb, 0.0)
            eq = k["W"].tolist() == ref[nm]["W_kernel"]
            mx = float(np.max(np.abs(np.asarray(k["W"]) - np.asarray(ref[nm]["W_kernel"]))))
            one = k["plateau_starts"] == [k["trig_step"]]
            ok &= eq and one
            rows.append({"form": form, "grid": nm, "bit_equal": eq, "max_abs_diff": mx, "one_plateau_in_step": one})
    return write_check("r1", {"rows": rows, "pass": bool(ok)})


def ci99(p, n):
    h = 2.576 * math.sqrt(p * (1 - p) / n)
    return p - h, p + h


def check_b5p():
    """D36a B5' (no simulation) from the declared generators and B5'k (kernel)."""
    q, hw, seed = 0.144, 0.145, 101
    n_ens = 12
    res, ok = {}, True
    el = []
    k = 0
    while len(el) < 10_000:
        el += eligibility(seed, k % 9, k // 9, n_ens, q).tolist()
        k += 1
    el = np.asarray(el[:10_000])
    lo, hi = ci99(q, 10_000)
    res["eligibility"] = {"frac": float(el.mean()), "ci99": [lo, hi], "pass": bool(lo <= el.mean() <= hi)}
    u = np.concatenate([np.random.default_rng([seed, 36, 4, wi]).random(n_ens) for wi in range(834)])[:10_000]
    lo, hi = ci99(hw, 10_000)
    res["plateau_draws"] = {"frac": float(np.mean(u < hw)), "ci99": [lo, hi], "pass": bool(lo <= np.mean(u < hw) <= hi)}
    first = []
    k = 0
    while len(first) < 20_000:
        e = eligibility(seed, k % 9, 1000 + k // 9, n_ens, q)
        uu = np.random.default_rng([seed, 36, 4, 50_000 + k]).random(n_ens)
        first += (e & (uu < hw)).tolist()
        k += 1
    first = np.asarray(first[:20_000])
    p_star = q * hw
    lo, hi = ci99(p_star, 20_000)
    res["first_window_all_ensemble"] = {"frac": float(first.mean()), "expected": p_star, "ci99": [lo, hi],
                                        "pass": bool(lo <= first.mean() <= hi)}
    n_c = 10_000
    e = np.random.default_rng([seed, 36, 3, 99, 99]).random(n_c) < q
    formed = np.zeros(n_c, bool)
    dep = {}
    for n in range(1, 31):
        uu = np.random.default_rng([seed, 36, 4, 90_000 + n]).random(n_c)
        formed |= e & ~formed & (uu < hw)
        if n in (1, 5, 10, 30):
            exp_ = q * (1 - (1 - hw) ** n)
            lo, hi = ci99(exp_, n_c)
            dep[str(n)] = {"frac": float(formed.mean()), "expected": exp_, "ci99": [lo, hi],
                           "pass": bool(lo <= formed.mean() <= hi)}
    res["depletion"] = dep
    k1 = d19_single(sched=True, at_trig=True)
    k0 = d19_single(sched=True, at_trig=False)
    res["b5k"] = {"scheduled_plateau_starts": k1["plateau_starts"], "trig_step": k1["trig_step"],
                  "no_schedule_plateaus": k0["n_plateaus"],
                  "pass": bool(k1["plateau_starts"] == [k1["trig_step"]] and k0["n_plateaus"] == 0)}
    ok = all(v["pass"] for kk, v in res.items() if kk != "depletion") and all(v["pass"] for v in dep.values())
    return write_check("b5p", {**res, "pass": bool(ok)})


def check_b6p():
    """D36a B6': one plastic lived day (800 cells, seed 101, D36a): every scheduled window's eligibility, draws, onsets
    and hits equal a recomputation from the seeds and the logged drives; m recomputed from D and D0 to 1e-12; realised
    plateau cells per window equal the scheduled cells."""
    RT.RouteCircuit = D36Circuit
    world = W.build(1)
    r = D36Runner(world, d36_params(), 101)
    r._live_day(1, by_day_of(world))
    p = r.c.p
    bad, n_win, n_sched = [], 0, 0
    for rec in r.sched_log:
        n_win += 1
        rr = np.random.default_rng([101, 36, 4, rec["wi"]])
        n_steps = int(round(rec["ms"] / DT))
        lim = n_steps - int(round(PLAT_MS / DT))
        best = {}
        for gr in rec["groups"]:
            ens = np.asarray(r.c.ev_ca3[gr["g"]])
            u = rr.random(len(ens))
            on = rr.integers(0, lim + 1, size=len(ens))
            el = eligibility(101, gr["g"], rec["place"], len(ens), float(p["btsp_q"]))
            m = modulation(np.asarray(gr["D"]), np.asarray(gr["D0"]), float(p["btsp_mod_k"]), float(p["btsp_mod_clip"]))
            pw = 1.0 - np.exp(-r.h_s * m * rec["ms"] / 1000.0)
            hit = el & ~np.asarray(gr["formed_before"]) & (u < pw)
            if not (u.tolist() == gr["u"] and on.tolist() == gr["onset"] and el.tolist() == gr["elig"]
                    and hit.tolist() == gr["hit"] and np.max(np.abs(m - np.asarray(gr["m"]))) <= 1e-12):
                bad.append(rec["wi"])
            for cell, o in zip(ens[hit].tolist(), on[hit].tolist()):
                best[cell] = min(best.get(cell, o), o)
        if {str(k): v for k, v in best.items()} != rec["scheduled"]:
            bad.append(rec["wi"])
        n_sched += len(best)
    c3 = r.c.sl["ca3"][0]
    realised = sum(w.get("n_plateau_cells", 0) for w in r.windows)
    return write_check("b6p", {"n_windows_scheduled": n_win, "n_plateaus_scheduled": n_sched,
                               "n_plateaus_realised": int(realised), "mismatch_windows": sorted(set(bad)),
                               "t_ref_s": r.t_ref_s, "h_s": r.h_s,
                               "pass": bool(not bad and realised == n_sched and n_win > 0)})


def check_m1():
    """D36a M1 (owner: the bit-identity proof counts as the D10 record): the D10 1% dry run of seed 101 on the D36a
    version gives probe outputs bit-equal to the D36 version's dry run (results/d36/m1/d36_dry_w1_s101_d10.json)."""
    from a0 import d36_r2 as R2
    ref = json.loads((OUT / "m1" / "d36_dry_w1_s101_d10.json").read_text(encoding="utf-8"))
    path = R2.run_seed(101, 0.01)
    new = json.loads(Path(path).read_text(encoding="utf-8"))
    keys = ("probes", "rates", "templates_ca1", "templates_ca3")
    eq = {k: new.get(k) == ref.get(k) for k in keys}
    eq["freeze_hash"] = new["a0"].get("freeze", {}).get("hash_state") == ref["a0"].get("freeze", {}).get("hash_state")
    eq["d10"] = new.get("d10") == ref.get("d10")
    return write_check("m1", {"equal": eq, "n_probes": [len(new.get("probes", [])), len(ref.get("probes", []))],
                              "pass": all(eq.values())})


# ---------------------------------------------------------------- R3 build identity (D36 item 9)
def _use_d36_in_pkg():
    """The package's identity harnesses (a0/pkg.py check_a1, check_a3) with D36Circuit and D36Runner substituted;
    switches absent, so this is D36 item 9 B1a and B1b. Outputs under results/d36/checks/r3/."""
    K.PkgCircuit = D36Circuit
    K.PkgRunner = D36Runner
    K.CHECKS = CHECKS / "r3"


def r3_b1a(arm):
    _use_d36_in_pkg()
    return K.check_a1(arm)


def r3_b1b():
    _use_d36_in_pkg()
    return K.check_a3()


def r3_local():
    """B1c, B2, B3, B4 (D36 item 9, R3), PC, short. B1c (builder reading, logged before the run): with the switch on and
    every event stripped from the world schedule (no ELI spike), one lived day leaves every existing cell and synapse
    bit equal to the switch-off circuit whose reader's old set-2 synapses are zeroed and disabled the same way (the
    removal D36 declares), so ELI never touches the kernel stream."""
    import copy
    RT.RouteCircuit = D36Circuit
    world = W.build(1)
    w0 = copy.deepcopy(world)
    for m in w0["moments"]:
        if not ("sleep" in m.events and m.place == w0["home"]):
            m.events = [e for e in m.events if e not in W.GROUPS]
    res = {}
    on = D36Runner(w0, d36_params(), 101)
    off = D36Runner(w0, R.d16_params(), 101)
    co = off.c
    v0, v1 = co.sl["ev"]
    old2 = np.nonzero((co.plastic == 2) & (co.pre >= v0) & (co.pre < v1))[0]
    for k in ("w", "w0", "wcap", "wstep", "w0_orig", "wcap_orig", "wstep_orig"):
        a = getattr(co, k, None)
        if isinstance(a, np.ndarray):
            a[old2] = 0.0
    co.enabled[old2] = False
    co.target = co._plastic_sums()
    co.T0 = co.target.copy()
    for r_ in (on, off):
        r_._live_day(1, by_day_of(w0))
    N0, M0 = co.N, len(co.w)
    cn = on.c
    eq = {"V": bool(np.array_equal(cn.V[:N0], co.V)), "counts": bool(np.array_equal(cn.counts[:N0], co.counts)),
          "w": bool(np.array_equal(cn.w[:M0], co.w)), "theta": bool(np.array_equal(cn.theta, co.theta)),
          "eli_spikes": int(cn.counts[slice(*cn.sl["eli"])].sum())}
    res["B1c"] = {**eq, "pass": bool(eq["V"] and eq["counts"] and eq["w"] and eq["theta"] and eq["eli_spikes"] == 0)}
    c = cn
    n_in = int(c.p["n_eli"])
    e0 = c.sl["eli"][0]
    pre, post = c.pre[c.eli_set2], c.post[c.eli_set2]
    Ks = []
    for g in range(len(W.GROUPS)):
        mg = (pre >= e0 + g * n_in) & (pre < e0 + (g + 1) * n_in)
        cnt = np.bincount(post[mg], minlength=c.N)[np.asarray(c.ev_ca3[g])]
        Ks += cnt.tolist()
    ens_all = set(np.concatenate([np.asarray(e) for e in c.ev_ca3]).tolist())
    lo, hi = 250 - 3.291 * math.sqrt(1000 * 0.25 * 0.75), 250 + 3.291 * math.sqrt(1000 * 0.25 * 0.75)
    res["B2"] = {"n_sources": int(c.sl["eli"][1] - c.sl["eli"][0]), "K_min_max": [int(min(Ks)), int(max(Ks))],
                 "K_bounds_99.9": [lo, hi], "n_onto_non_ensemble": int(sum(1 for x in post.tolist() if x not in ens_all)),
                 "reader_set2_max_abs_w": float(np.max(np.abs(c.w[c.old_set2]))),
                 "reader_set2_enabled": int(c.enabled[c.old_set2].sum())}
    res["B2"]["pass"] = bool(res["B2"]["n_sources"] == 9000 and lo <= min(Ks) and max(Ks) <= hi
                             and res["B2"]["n_onto_non_ensemble"] == 0 and res["B2"]["reader_set2_max_abs_w"] == 0.0
                             and res["B2"]["reader_set2_enabled"] == 0)
    pc = K.psp_constants(c.p["tau_pyr"], c.p["tau_e"], c.p["tau_i"])
    peak = float(c.p["w_eli_ca3"]) * pc["E"]["peak"]
    res["B3"] = {"peak_mv": peak, "target": 0.30, "pass": bool(abs(peak / 0.30 - 1.0) <= 0.02)}
    c.set_events([0])
    n = int(round(100_000.0 / DT))
    _, ptr, cells = c._eli_raster(n)
    spikes = np.bincount(cells, minlength=c.N)
    g0 = np.asarray(c.ev_ca3[0])
    mg = (pre >= e0) & (pre < e0 + n_in)
    arr = np.bincount(post[mg], weights=spikes[pre[mg]], minlength=c.N)[g0] / 100.0
    Kg = np.bincount(post[mg], minlength=c.N)[g0]
    ratio = arr / (Kg * float(c.p["d36_r_on"]))
    c.set_events([])
    _, ptr2, cells2 = c._eli_raster(n)
    res["B4"] = {"in_event_ratio_min_max": [float(ratio.min()), float(ratio.max())], "outside_spikes": int(len(cells2)),
                 "pass": bool(np.all(np.abs(ratio - 1.0) <= 0.02) and len(cells2) == 0)}
    return write_check("r3_local", {**res, "pass": all(v["pass"] for v in res.values())})


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for nm in ("check-gen", "check-b7b8", "r1", "check-b5p", "check-b6p", "m1", "tref", "version", "r3-b1b", "r3-local"):
        sub.add_parser(nm)
    b1 = sub.add_parser("r3-b1a")
    b1.add_argument("--arm", choices=("B", "T"), required=True)
    a = ap.parse_args(argv)
    if a.cmd == "version":
        print(version())
        return 0
    if a.cmd == "check-gen":
        return 0 if check_gen()["pass"] else 1
    if a.cmd == "tref":
        print(json.dumps({"t_ref_ms": t_ref_ms()}))
        return 0
    from a0 import d13 as D13
    if D13.busy():
        raise SystemExit(f"{D13.busy()} running: close AION2 and Unreal first")
    A.below_normal()
    if not check_gen()["pass"]:
        raise SystemExit("check-gen failed: refusing")
    if a.cmd == "r3-b1a":
        return 0 if r3_b1a(a.arm)["pass"] else 1
    fn = {"check-b7b8": check_b7b8, "r1": r1, "check-b5p": check_b5p, "check-b6p": check_b6p, "m1": check_m1,
          "r3-b1b": r3_b1b, "r3-local": r3_local}
    return 0 if fn[a.cmd]()["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
