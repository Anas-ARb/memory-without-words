"""D5 standalone check (audits/2026-10-30_d5_plan.md section 3; DEVIATIONS.md D5, D5a, D5b; TUNING_LOG 2026-10-30).

ca3net's CA3 alone (vendor/ca3net/model.py: 8,000 PC, 150 BC, its cells, synapses, MF drive, its sym STDP online with
the 0.62 scale folded in; dt 0.1 ms), fed by cpm's 1,284 EC cells through a fixed perforant path, on world 1's lived
schedule for days 1 to 10 exactly as cpm/run.py Runner.run (visits with D3 sequences, 21:00 rehearsal cues, sleep of
1 s settle + 20 s with EC at rest and MF on), circuit seed 101. No DG, CA1, event cells, theta homeostasis or weight
sum conservation, so no recall score exists anywhere in this file.

Modes (each its own process):
  calibrate   day 0 (plan 3.3): plasticity off, naive weights, MF on; w_pp from the fixed grid; 24 place cues and one
              no-cue window per value; nearest a 10% mean place-cue active fraction; INVALID (i)/(ii); day0.json
  pilot       timing pilot (plan 3.6): the first simulated seconds of day 1, arm A, plasticity on, then a projection
              of the wall time per arm from the exact schedule count; INVALID (iii) above 3 h per arm; pilot.json
  arm         one arm, A (decay tau 6 lived days, DECIDES), B (no decay) or C (start from ca3net's offline matrix,
              decay toward it); daily measures of plan 3.4; arm_<X>.json
  evaluate    the outcome rules of plan 3.5 (PASS / SPARSEN / RUNAWAY / INVALID) from the files above; verdict.json

Measures (plan 3.4), every day d = 1 to 10:
- place cues: each of the 24 places, network stored before and restored after each cue, learning off; cue 500 ms;
  CA3 active fraction = PCs with >= 1 spike in the last 300 ms over 8,000; one no-cue window (EC at rest);
- M1 every cue inside 5 to 30%; M2 PC mean rate over the day's simulated time (probes excluded, as cpm) 0.05 to 20 Hz,
  BC 1 to 60 Hz; M3 no whole 1 s window (whole 1 s bins of each run window from its start, as cpm) with the PC
  population mean above 50 Hz; M4 no visit window with the PC layer silent while EC is on; M5 all PC to PC weights in
  [0, 12.4 nS], at most 20% at 12.4 nS;
- drift guard: least squares lines over days 4 to 10 of the daily minimum and median per-cue fraction, the fraction of
  weights at wmax and the PC mean rate, extrapolated to day 38; limits: minimum and median inside 5 to 30%, wmax
  fraction at most 20%, PC rate inside 0.05 to 20 Hz; slope over days 8 to 10 against days 4 to 6 reported;
- reported, no threshold: PCs silent in every whole 300 ms visit bin of the day, the per-cue distribution, the
  background fraction, same-place CA3 overlap (cosine of the binary active vectors) day d against d - 1, the weight
  histogram (20 bins over [0, wmax]), the top 1% of PCs by summed incoming PC weight (their in-degree, number of
  inputs at or above wmax/2, summed weight), sleep population bursts (PC rate in 1 ms bins smoothed by a 5 ms moving
  mean, above mean + 3 SD of the 20 s for >= 20 ms), wall time and peak RSS.

Implementation choices (not constants of the model): before the day-0 grid the naive network settles 1 s with EC at
rest and learning off, and every day-0 cue starts from that stored state; a RUNAWAY arm ends early once a measured
limit is broken (plan 3.5), at the end of that day, or at once if a 1 s window above 50 Hz occurs.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402

from cpm import encoder as E, world as W  # noqa: E402

# the same constants and functions as cpm/run.py (copied, not imported: cpm/run.py imports cpm/circuit.py, which needs
# numba, not part of requirements-d5.txt)
CUE_MS, READ_MS = 500.0, 300.0
SLEEP_MS = 20000.0
REHEARSE_HOUR = 21.0


def window_ms(dwell_min: float) -> float:
    return 1000.0 * (1.0 + math.log2(1.0 + dwell_min))


def peak_rss_mb() -> float:
    """Peak resident memory of this process, Windows or Linux (as cpm/run.py)."""
    try:
        import resource
        return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0
    except ImportError:
        import ctypes
        import ctypes.wintypes as wt

        class PMC(ctypes.Structure):
            _fields_ = [("cb", wt.DWORD), ("PageFaultCount", wt.DWORD), ("PeakWorkingSetSize", ctypes.c_size_t),
                        ("WorkingSetSize", ctypes.c_size_t), ("a", ctypes.c_size_t), ("b", ctypes.c_size_t),
                        ("c", ctypes.c_size_t), ("d", ctypes.c_size_t), ("e", ctypes.c_size_t), ("f", ctypes.c_size_t)]
        k32, ps = ctypes.WinDLL("kernel32"), ctypes.WinDLL("psapi")
        k32.GetCurrentProcess.restype = wt.HANDLE
        ps.GetProcessMemoryInfo.argtypes = [wt.HANDLE, ctypes.POINTER(PMC), wt.DWORD]
        c = PMC()
        c.cb = ctypes.sizeof(c)
        ps.GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(c), c.cb)
        return c.PeakWorkingSetSize / 2**20


WORLD_SEED = 1
CIRCUIT_SEED = 101
DAYS = 10
DT_MS = 0.1
GRID = (0.1, 0.2, 0.4, 0.8, 1.6, 3.2)              # nS, plan 3.3
TARGET = 0.10
TAU_FORGET_DAYS = 6.0                              # cpm tau_forget_days (TESTS_DECLARED section 2)
SETTLE_MS = 1000.0
BIN_MS = 300.0                                     # D4b visit bins (ca3_bin_silent)
CUE_LO, CUE_HI = 0.05, 0.30
PC_LO, PC_HI = 0.05, 20.0
BC_LO, BC_HI = 1.0, 60.0
WIN1S_HZ = 50.0
WMAX_FRAC = 0.20
BACKGROUND_MAX = 0.30
PROJ_DAY = 38
FIT_DAYS = (4, 10)
MAX_ARM_H = 3.0
PILOT_SIM_S = 10.0
# world 1, days 1 to 10 (plan section 2, read with world.build(1)); asserted before any run
PLAN_VISITS = (11, 10, 10, 8, 12, 8, 10, 11, 10, 9)
PLAN_REHEARSAL = (0, 0, 0, 2, 3, 2, 6, 6, 10, 11)
PLAN_WINDOW_S = 586.6
OUT = ROOT / "results" / "d5"
WMX = OUT / "wmx_sym_0.5_linear.npz"


class StopPilot(Exception):
    pass


class Broken(Exception):
    pass


def setup_brian():
    from brian2 import defaultclock, ms, prefs
    prefs.codegen.target = "cython"
    prefs.codegen.runtime.cython.multiprocess_safe = True
    cache = ROOT / "build" / "cython-cache-d5"
    cache.mkdir(parents=True, exist_ok=True)
    prefs.codegen.runtime.cython.cache_dir = str(cache)
    defaultclock.dt = DT_MS * ms


def world1():
    w = W.build(WORLD_SEED)
    enc = E.Encoder(W.KINDS, W.N_ENC)
    R = enc.for_places(list(w["places"]) + list(w["novel"]))
    assert enc.n == 1284, enc.n
    by_day = {}
    for m in w["moments"]:
        by_day.setdefault(m.day, []).append(m)
    visits = [sum(1 for m in by_day.get(d, []) if m.dwell_min >= W.MIN_VISIT_MIN and "sleep" not in m.events)
              for d in range(1, DAYS + 1)]
    win = sum(window_ms(m.dwell_min) for d in range(1, DAYS + 1) for m in by_day.get(d, [])
              if m.dwell_min >= W.MIN_VISIT_MIN and "sleep" not in m.events) / 1000.0
    reh = [sum(1 for tag, every in (("t5_rehearsed", 2), ("t5c_daily", 1)) for it in w["items"][tag]
               if 1 <= d - it["day"] <= 14 and (d - it["day"]) % every == 0) for d in range(1, DAYS + 1)]
    # the plan's counts exclude every moment carrying a "sleep" event; cpm/run.py treats only sleep at home as sleep and
    # runs the 5 designed "sleep" items at other places (days 3, 4, 6, 7, 8) as visits, and so does this check
    assert tuple(visits) == PLAN_VISITS, visits
    assert tuple(reh) == PLAN_REHEARSAL, reh
    assert abs(win - PLAN_WINDOW_S) < 0.1, win
    return w, R, by_day


def lsq(days, ys):
    x, y = np.asarray(days, float), np.asarray(ys, float)
    if len(x) < 2 or not np.all(np.isfinite(y)):
        return float("nan"), float("nan")
    b, a = np.polyfit(x, y, 1)
    return float(b), float(a)


class Check:
    """One arm on world 1's lived schedule (cpm/run.py Runner.run, days 1 to 10). dry=True counts the schedule
    (simulated seconds, run calls, stores, restores, decays) without simulating."""

    def __init__(self, arm: str, w_pp: float, dry=False, wmx=None, pilot_s=None):
        self.arm, self.dry, self.w_pp = arm, dry, w_pp
        self.w, self.R, self.by_day = world1()
        self.decay_on = arm in ("A", "C")
        self.pilot_s = pilot_s
        self.sim_s = 0.0
        self.n_calls = self.n_store = self.n_restore = self.n_decay = 0
        self.t_last = 0.0
        self.walk, self.route = [], []
        self.broken = None
        self.days = []
        self.prev_active = {}
        self.wall_runs = 0.0
        if not dry:
            from vendor.ca3net import model as M
            from brian2 import Hz
            self.M, self.Hz = M, Hz
            t0 = time.perf_counter()
            self.o = M.build(len(self.R[0]), CIRCUIT_SEED, wmx=wmx, w_pp=w_pp)
            self.net = self.o["net"]
            self.w0 = np.asarray(self.o["C_PC_E"].w_exc[:]).copy()
            self.syn_j = np.asarray(self.o["C_PC_E"].j[:])
            self.build_s = time.perf_counter() - t0

    # ------------------------------------------------------------ primitives
    def set_ec(self, rates):
        if not self.dry:
            self.o["EC"].rates = (np.full(len(self.R[0]), E.REST_HZ) if rates is None else rates) * self.Hz

    def plast(self, on):
        if not self.dry:
            self.o["C_PC_E"].plast = 1.0 if on else 0.0

    def counts(self):
        return np.asarray(self.o["SM_PC"].count[:], np.int64)

    def bc_total(self):
        return int(np.asarray(self.o["SM_BC"].count[:]).sum())

    def run(self, ms, plastic, mark_ms=None, track=True):
        """Run ms of simulated time in pieces at every whole second and at mark_ms. Returns (total PC counts,
        PC counts up to mark_ms or None). Whole 1 s bins update the day's maximum PC population rate."""
        steps = int(round(ms / DT_MS))
        if self.pilot_s is not None and self.sim_s + steps * DT_MS / 1000.0 > self.pilot_s:
            steps = int(round((self.pilot_s - self.sim_s) * 1000.0 / DT_MS))
            if steps <= 0:
                raise StopPilot
        cuts = set(range(10000, steps + 1, 10000)) | {steps}
        mstep = None
        if mark_ms is not None:
            mstep = int(round(mark_ms / DT_MS))
            if 0 < mstep < steps:
                cuts.add(mstep)
        cuts = sorted(c for c in cuts if c > 0)
        self.sim_s += steps * DT_MS / 1000.0
        self.n_calls += len(cuts)
        if self.dry:
            return None, None
        from brian2 import ms as bms
        self.plast(plastic)
        c_start = self.counts()
        cum, at_mark, last, prev = {}, None, 0, c_start
        t0 = time.perf_counter()
        for c in cuts:
            self.net.run((c - last) * DT_MS * bms)
            now = self.counts()
            cum[c] = int(now.sum() - c_start.sum())
            if c == mstep:
                at_mark = now - c_start
            last, prev = c, now
            if track and c % 10000 == 0:
                k = c // 10000
                rate = (cum[c] - cum.get((k - 1) * 10000, 0)) / float(self.M.nPCs)     # spikes per cell in 1 s = Hz
                self.max1s = max(self.max1s, rate)
                if rate > WIN1S_HZ:
                    self.broken = f"1 s window at {rate:.1f} Hz"
        self.wall_runs += time.perf_counter() - t0
        if mstep is not None and mstep >= steps:
            at_mark = prev - c_start
        if self.pilot_s is not None and self.sim_s >= self.pilot_s - 1e-9:
            raise StopPilot
        if self.broken and track:
            raise Broken(self.broken)
        return prev - c_start, at_mark

    def advance(self, t):
        if t > self.t_last:
            if self.decay_on:
                self.n_decay += 1
                if not self.dry:
                    f = math.exp(-(t - self.t_last) / (TAU_FORGET_DAYS * 86400.0))
                    syn = self.o["C_PC_E"]
                    w = np.asarray(syn.w_exc[:])
                    syn.w_exc[:] = self.w0 + (w - self.w0) * f
            self.t_last = t

    # ------------------------------------------------------------ the lived schedule (cpm/run.py)
    D3_K, D3_SLOT_MS, D3_CYCLE_MS, D3_CYCLES = 4, 25.0, 125.0, 8

    def d3(self, arrival):
        path = (self.walk + [arrival])[-self.D3_K:]
        if len(path) < 2:
            return
        for _ in range(self.D3_CYCLES):
            for pid in path:
                self.set_ec(self.R[pid])
                self.run(self.D3_SLOT_MS, True)
            self.set_ec(None)
            gap = self.D3_CYCLE_MS - self.D3_SLOT_MS * len(path)
            if gap > 0:
                self.run(gap, True)

    def visit(self, m):
        self.advance(m.t)
        self.d3(m.place)
        self.set_ec(self.R[m.place])
        ms = window_ms(m.dwell_min)
        nb = int(ms // BIN_MS)
        tot, bins = self.run(ms, True, mark_ms=nb * BIN_MS if nb else None)
        if not self.dry:
            if nb:
                self.bin_hit |= bins > 0
                self.n_bins += nb
            if tot.sum() == 0:
                self.silent_windows += 1
            self.visit_active.append(float(np.mean(tot > 0)))
        self.n_visits += 1
        self.route.append(m.place)
        self.walk = [m.place]

    def rehearse(self, day):
        for tag, every in (("t5_rehearsed", 2), ("t5c_daily", 1)):
            for it in self.w["items"][tag]:
                age = day - it["day"]
                if 1 <= age <= 14 and age % every == 0:
                    self.set_ec(self.R[it["place"]])
                    self.run(CUE_MS, True)
                    self.n_rehearsal += 1
        self.set_ec(None)

    def sleep(self):
        self.set_ec(None)
        self.run(1000.0, True)
        if not self.dry:
            rm = self.o["RM_PC"]
            n0 = len(rm.rate_[:])          # PopulationRateMonitor has no reinit(): read only this sleep's samples
            rm.active = True
        try:
            self.run(SLEEP_MS, True)
        finally:
            if not self.dry:
                rm.active = False
        if not self.dry:
            r = np.asarray(rm.rate_[:], float)[n0:]
            n1 = int(round(1.0 / DT_MS))
            r1 = r[: len(r) // n1 * n1].reshape(-1, n1).mean(1)               # 1 ms bins, Hz
            sm = np.convolve(r1, np.ones(5) / 5.0, mode="same")
            thr = sm.mean() + 3 * sm.std()
            above = np.concatenate([[0], (sm > thr).astype(int), [0]])
            d = np.diff(above)
            runs = np.nonzero(d == -1)[0] - np.nonzero(d == 1)[0]
            self.bursts = {"n_bursts_20s": int(np.sum(runs >= 20)), "threshold_hz": float(thr),
                           "mean_hz": float(sm.mean())}

    def cue(self, rates):
        """Weight-restored cue from the stored day state: 500 ms, read the last 300 ms, learning off."""
        self.set_ec(rates)
        self.run(CUE_MS - READ_MS, False, track=False)
        tot, _ = self.run(READ_MS, False, track=False)
        self.n_restore += 1
        if self.dry:
            return None
        self.net.restore("probe")
        return tot > 0

    def probes(self, day):
        self.n_store += 1
        if not self.dry:
            self.net.store("probe")
        fr, act = [], {}
        for pid in range(len(self.w["places"])):
            a = self.cue(self.R[pid])
            if a is not None:
                fr.append(float(a.mean()))
                act[pid] = a
        bg = self.cue(None)
        if self.dry:
            return {}
        ov = []
        for pid, a in act.items():
            b = self.prev_active.get(pid)
            if b is not None:
                den = math.sqrt(float(a.sum()) * float(b.sum()))
                ov.append(float((a & b).sum() / den) if den > 0 else float("nan"))
        self.prev_active = act
        return {"cue_frac": fr, "cue_min": float(min(fr)), "cue_median": float(np.median(fr)),
                "cue_max": float(max(fr)), "cue_mean": float(np.mean(fr)), "background_frac": float(bg.mean()),
                "overlap_prev_day_mean": float(np.nanmean(ov)) if ov else None,
                "overlap_prev_day_min": float(np.nanmin(ov)) if ov else None}

    def weights(self):
        w = np.asarray(self.o["C_PC_E"].w_exc[:], float)
        wmax = self.M.WMAX
        insum = np.bincount(self.syn_j, w, minlength=self.M.nPCs)
        indeg = np.bincount(self.syn_j, minlength=self.M.nPCs)
        strong = np.bincount(self.syn_j, (w >= wmax / 2).astype(float), minlength=self.M.nPCs)
        top = np.argsort(insum)[::-1][: self.M.nPCs // 100]
        h, _ = np.histogram(np.clip(w, 0, wmax), bins=20, range=(0, wmax))
        return {"w_min": float(w.min()), "w_max": float(w.max()), "w_mean": float(w.mean()),
                "w_out_of_bounds": int(np.sum((w < -1e-12) | (w > wmax + 1e-9))),
                "w_at_wmax_frac": float(np.mean(w >= wmax - 1e-9)), "w_at_zero_frac": float(np.mean(w <= 0.0)),
                "w_hist20": h.tolist(),
                "top1pct": {"in_degree_mean": float(indeg[top].mean()), "strong_inputs_mean": float(strong[top].mean()),
                            "in_weight_sum_mean": float(insum[top].mean())},
                "all": {"in_degree_mean": float(indeg.mean()), "strong_inputs_mean": float(strong.mean()),
                        "in_weight_sum_mean": float(insum.mean()), "in_weight_sum_median": float(np.median(insum))}}

    def run_days(self, days=DAYS, log=None):
        t0 = time.perf_counter()
        for day in range(1, days + 1):
            self.route = []
            self.max1s = 0.0
            self.n_visits = self.n_rehearsal = 0
            self.silent_windows = 0
            self.n_bins = 0
            self.visit_active = []
            self.bursts = None
            sim0 = self.sim_s
            if not self.dry:
                self.bin_hit = np.zeros(self.M.nPCs, bool)
                pc0, bc0 = int(self.counts().sum()), self.bc_total()
            rehearsed = False
            try:
                for m in self.by_day.get(day, []):
                    hour = (m.t - (day - 1) * W.DAY) / 3600.0
                    if not rehearsed and hour >= REHEARSE_HOUR:
                        self.rehearse(day)
                        rehearsed = True
                    if "sleep" in m.events and m.place == self.w["home"]:
                        if not rehearsed:
                            self.rehearse(day)
                            rehearsed = True
                        self.advance(m.t)
                        self.sleep()
                        continue
                    if m.dwell_min >= W.MIN_VISIT_MIN:
                        self.visit(m)
                    else:
                        self.route.append(m.place)
                        self.walk.append(m.place)
            except Broken:
                pass
            if self.dry:
                self.probes(day)                      # counted only
                continue
            sim_day = self.sim_s - sim0
            rec = {"day": day, "sim_s_day": sim_day, "n_visits": self.n_visits, "n_rehearsal": self.n_rehearsal,
                   "pc_rate_hz": (int(self.counts().sum()) - pc0) / (self.M.nPCs * max(sim_day, 1e-9)),
                   "bc_rate_hz": (self.bc_total() - bc0) / (self.M.nBCs * max(sim_day, 1e-9)),
                   "max1s_pc_hz": self.max1s, "silent_visit_windows": self.silent_windows,
                   "n_visit_bins": self.n_bins, "pc_bin_silent": float(np.mean(~self.bin_hit)),
                   "visit_active_frac_mean": float(np.mean(self.visit_active)) if self.visit_active else None,
                   "sleep_bursts": self.bursts, **self.weights()}
            if self.broken:
                rec["ended_early"] = self.broken
            else:
                rec.update(self.probes(day))
            rec["wall_s"] = time.perf_counter() - t0
            rec["peak_rss_mb"] = peak_rss_mb()
            self.days.append(rec)
            if log:
                log(rec)
            if self.broken or runaway_now(rec):
                self.broken = self.broken or "measured RUNAWAY limit broken"
                break
        return self.days


def runaway_now(r):
    return bool((r.get("cue_max", 0) > CUE_HI) or r["pc_rate_hz"] > PC_HI or r["max1s_pc_hz"] > WIN1S_HZ
                or r["bc_rate_hz"] > BC_HI or r["w_at_wmax_frac"] > WMAX_FRAC)


# ---------------------------------------------------------------- outcome rules (plan 3.5)
def classify(days, complete):
    why = {"SPARSEN": [], "RUNAWAY": [], "DRIFT": [], "UNCLASSIFIED": []}
    for r in days:
        d = r["day"]
        if "cue_min" in r:
            if r["cue_min"] < CUE_LO:
                why["SPARSEN"].append(f"day {d}: a cue at {r['cue_min']:.4f} < {CUE_LO}")
            if r["cue_max"] > CUE_HI:
                why["RUNAWAY"].append(f"day {d}: a cue at {r['cue_max']:.4f} > {CUE_HI}")
        if r["pc_rate_hz"] > PC_HI:
            why["RUNAWAY"].append(f"day {d}: PC {r['pc_rate_hz']:.3f} Hz > {PC_HI}")
        if r["pc_rate_hz"] < PC_LO:
            why["UNCLASSIFIED"].append(f"day {d}: M2 PC {r['pc_rate_hz']:.4f} Hz < {PC_LO}")
        if r["bc_rate_hz"] > BC_HI:
            why["RUNAWAY"].append(f"day {d}: BC {r['bc_rate_hz']:.3f} Hz > {BC_HI}")
        if r["bc_rate_hz"] < BC_LO:
            why["UNCLASSIFIED"].append(f"day {d}: M2 BC {r['bc_rate_hz']:.4f} Hz < {BC_LO}")
        if r["max1s_pc_hz"] > WIN1S_HZ:
            why["RUNAWAY"].append(f"day {d}: 1 s window {r['max1s_pc_hz']:.2f} Hz > {WIN1S_HZ}")
        if r["silent_visit_windows"] > 0:
            why["UNCLASSIFIED"].append(f"day {d}: M4 {r['silent_visit_windows']} silent visit windows")
        if r["w_out_of_bounds"] > 0:
            why["UNCLASSIFIED"].append(f"day {d}: M5 {r['w_out_of_bounds']} weights outside [0, wmax]")
        if r["w_at_wmax_frac"] > WMAX_FRAC:
            why["RUNAWAY"].append(f"day {d}: {r['w_at_wmax_frac']:.4f} of weights at wmax > {WMAX_FRAC}")
    drift = {}
    if complete:
        fit = [r for r in days if FIT_DAYS[0] <= r["day"] <= FIT_DAYS[1]]
        dd = [r["day"] for r in fit]
        series = {"cue_min": (CUE_LO, CUE_HI), "cue_median": (CUE_LO, CUE_HI), "w_at_wmax_frac": (None, WMAX_FRAC),
                  "pc_rate_hz": (PC_LO, PC_HI), "pc_bin_silent": (None, None)}
        for k, (lo, hi) in series.items():
            b, a = lsq(dd, [r[k] for r in fit])
            early = lsq([r["day"] for r in fit if r["day"] <= 6], [r[k] for r in fit if r["day"] <= 6])[0]
            late = lsq([r["day"] for r in fit if r["day"] >= 8], [r[k] for r in fit if r["day"] >= 8])[0]
            proj = a + b * PROJ_DAY
            drift[k] = {"slope_4_10": b, "proj_day38": proj, "slope_4_6": early, "slope_8_10": late,
                        "lo": lo, "hi": hi, "outside": bool((lo is not None and proj < lo) or
                                                            (hi is not None and proj > hi))}
        med_falling = drift["cue_median"]["slope_4_10"] < 0
        for k in ("cue_min", "cue_median", "w_at_wmax_frac", "pc_rate_hz"):
            if drift[k]["outside"]:
                why["DRIFT"].append(f"{k} projected to {drift[k]['proj_day38']:.4f} at day {PROJ_DAY}")
        if drift["cue_min"]["proj_day38"] < CUE_LO and med_falling:
            why["SPARSEN"].append("projected minimum cue below 5% with a falling median")
        if drift["pc_bin_silent"]["slope_4_10"] > 0 and med_falling:
            why["SPARSEN"].append("silent-cell fraction rising over days 4 to 10 with a falling median")
        for k, lim in (("cue_min", CUE_HI), ("cue_median", CUE_HI), ("w_at_wmax_frac", WMAX_FRAC),
                       ("pc_rate_hz", PC_HI)):
            if drift[k]["proj_day38"] > lim:
                why["RUNAWAY"].append(f"projected {k} {drift[k]['proj_day38']:.4f} > {lim} at day {PROJ_DAY}")
    if not complete and not why["RUNAWAY"]:
        why["UNCLASSIFIED"].append("arm incomplete without a RUNAWAY limit")
    v = [k for k in ("RUNAWAY", "SPARSEN") if why[k]]
    if v:
        verdict = " and ".join(v)
    elif why["DRIFT"] or why["UNCLASSIFIED"]:
        verdict = "NOT PASS (no plan category: see reasons)"
    else:
        verdict = "PASS"
    return verdict, why, drift


# ---------------------------------------------------------------- modes
def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=1), encoding="utf-8")


def calibrate(args):
    setup_brian()
    t0 = time.perf_counter()
    c = Check("A", GRID[0])
    c.max1s = 0.0
    c.set_ec(None)
    c.run(SETTLE_MS, False, track=False)
    c.net.store("probe")
    rows = []
    for wpp in GRID:
        fr = []
        for pid in range(len(c.w["places"])):
            c.o["C_PC_EC"].w_pp = wpp                 # every cue restores the stored state, w_pp included
            fr.append(float(c.cue(c.R[pid]).mean()))
        c.o["C_PC_EC"].w_pp = wpp
        bg = float(c.cue(None).mean())
        rows.append({"w_pp_nS": wpp, "cue_mean": float(np.mean(fr)), "cue_min": float(min(fr)),
                     "cue_max": float(max(fr)), "background_frac": bg, "cue_frac": fr})
        print(json.dumps({k: v for k, v in rows[-1].items() if k != "cue_frac"}), flush=True)
    best = min(rows, key=lambda r: (abs(r["cue_mean"] - TARGET), r["w_pp_nS"]))
    invalid = []
    if best["background_frac"] > BACKGROUND_MAX:
        invalid.append(f"(i) no-cue background {best['background_frac']:.4f} > {BACKGROUND_MAX} at the chosen w_pp")
    if not any(CUE_LO <= r["cue_mean"] <= CUE_HI for r in rows):
        invalid.append("(ii) no grid value gives a mean place-cue fraction inside 5 to 30%")
    out = {"grid": rows, "chosen_w_pp_nS": best["w_pp_nS"], "chosen_cue_mean": best["cue_mean"], "invalid": invalid,
           "settle_ms": SETTLE_MS, "circuit_seed": CIRCUIT_SEED, "wall_s": time.perf_counter() - t0,
           "peak_rss_mb": peak_rss_mb()}
    write(OUT / "day0.json", out)
    if args.append_tuning_log:
        lines = [f"2026-10-30 (D5 day 0, written by tune/d5_check.py calibrate before day 1): plasticity off, naive "
                 f"weights, MF on, 1 s settle; 24 place cues (500 ms, read 300 ms) and one no-cue window per w_pp."]
        for r in rows:
            lines.append(f"- w_pp {r['w_pp_nS']} nS: place-cue CA3 active mean {100 * r['cue_mean']:.2f}% "
                         f"(min {100 * r['cue_min']:.2f}%, max {100 * r['cue_max']:.2f}%), no-cue "
                         f"{100 * r['background_frac']:.2f}%")
        lines.append(f"- Chosen w_pp {best['w_pp_nS']} nS (nearest 10%). "
                     + ("INVALID: " + "; ".join(invalid) if invalid else "Day-0 gates (i) and (ii) passed."))
        with open(ROOT / "TUNING_LOG.md", "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
    print(json.dumps({"chosen_w_pp_nS": best["w_pp_nS"], "invalid": invalid}), flush=True)
    return 1 if invalid else 0


def schedule_counts(arm):
    c = Check(arm, 0.0, dry=True)
    c.run_days()
    return {"sim_s": c.sim_s, "run_calls": c.n_calls, "stores": c.n_store, "restores": c.n_restore,
            "decays": c.n_decay}


def pilot(args):
    setup_brian()
    w_pp = args.w_pp
    if w_pp is None:
        w_pp = json.loads((OUT / "day0.json").read_text(encoding="utf-8"))["chosen_w_pp_nS"]
    t0 = time.perf_counter()
    c = Check("A", w_pp, pilot_s=args.pilot_s - 1.1)
    build_s = time.perf_counter() - t0
    # compile: one 1 ms run (all code objects), learning on
    c.plast(True)
    t1 = time.perf_counter()
    from brian2 import ms as bms
    c.net.run(1 * bms)
    compile_s = time.perf_counter() - t1
    c.sim_s += 0.001
    t2 = time.perf_counter()
    c.wall_runs = 0.0
    try:
        c.run_days(days=1)
    except StopPilot:
        pass
    sched_wall = time.perf_counter() - t2
    sched_sim, sched_calls = c.sim_s - 0.001, c.n_calls
    c.pilot_s = None
    c.max1s = 0.0
    c.set_ec(c.R[c.w["home"]])
    t3 = time.perf_counter()
    c.net.run(1000 * bms)
    one_s = time.perf_counter() - t3
    t4 = time.perf_counter()
    for _ in range(20):
        c.net.run(1 * bms)
    per_call = max((time.perf_counter() - t4) / 20 - one_s / 1000.0, 0.0)
    t5 = time.perf_counter()
    c.net.store("probe")
    store_s = time.perf_counter() - t5
    t6 = time.perf_counter()
    c.net.restore("probe")
    restore_s = time.perf_counter() - t6
    t7 = time.perf_counter()
    c.decay_on = True
    c.advance(c.t_last + 3600.0)
    decay_s = time.perf_counter() - t7
    sim_total = sched_sim + 1.0 + 0.020 + 0.001
    pc_rate = float(c.counts().sum()) / (c.M.nPCs * sim_total)
    bc_rate = float(np.asarray(c.o["SM_BC"].count[:]).sum()) / (c.M.nBCs * sim_total)
    proj = {}
    for arm in ("A", "B", "C"):
        s = schedule_counts(arm)
        model_s = (s["sim_s"] * one_s + s["run_calls"] * per_call + s["stores"] * store_s
                   + s["restores"] * restore_s + s["decays"] * decay_s + compile_s + build_s)
        mix_s = s["sim_s"] * sched_wall / max(sched_sim, 1e-9) + s["stores"] * store_s + \
            s["restores"] * restore_s + compile_s + build_s
        proj[arm] = {**s, "projected_h_components": model_s / 3600.0, "projected_h_pilot_mix": mix_s / 3600.0,
                     "projected_h": max(model_s, mix_s) / 3600.0}
    worst = max(p["projected_h"] for p in proj.values())
    out = {"w_pp_nS": w_pp, "w_pp_from_day0": args.w_pp is None, "pilot_sim_s": sim_total,
           "schedule_part_sim_s": sched_sim, "schedule_part_wall_s": sched_wall, "schedule_part_run_calls": sched_calls,
           "wall_per_sim_s_schedule_mix": sched_wall / max(sched_sim, 1e-9),
           "wall_per_sim_s_continuous_1s": one_s, "per_run_call_overhead_s": per_call, "store_s": store_s,
           "restore_s": restore_s, "decay_s": decay_s, "compile_s": compile_s, "build_s": build_s,
           "pc_rate_hz": pc_rate, "bc_rate_hz": bc_rate, "projection": proj, "worst_arm_h": worst,
           "invalid": ([f"(iii) the timing pilot projects {worst:.2f} h > {MAX_ARM_H} h for one arm"]
                       if worst > MAX_ARM_H else []),
           "peak_rss_mb": peak_rss_mb(), "platform": sys.platform}
    write(Path(args.out) if args.out else OUT / "pilot.json", out)
    print(json.dumps({k: v for k, v in out.items() if k != "projection"}, indent=1))
    print(json.dumps(proj, indent=1))
    return 1 if out["invalid"] else 0


def arm(args):
    setup_brian()
    day0 = json.loads((OUT / "day0.json").read_text(encoding="utf-8"))
    if day0["invalid"]:
        print("day 0 INVALID: no arm runs", day0["invalid"])
        return 1
    wmx = None
    if args.arm == "C":
        z = np.load(WMX)
        wmx = (z["row"], z["col"], z["data"])
    c = Check(args.arm, day0["chosen_w_pp_nS"], wmx=wmx)
    path = OUT / f"arm_{args.arm}.json"
    head = {"arm": args.arm, "role": "DECIDES" if args.arm == "A" else "reported only",
            "w_pp_nS": day0["chosen_w_pp_nS"], "circuit_seed": CIRCUIT_SEED, "world_seed": WORLD_SEED,
            "decay": c.decay_on, "tau_forget_days": TAU_FORGET_DAYS if c.decay_on else None,
            "start": "ca3net offline matrix (vendor/ca3net/offline.py)" if wmx else "naive w_init 0.062 nS",
            "n_pc_pc_synapses": int(len(c.w0)), "w0_mean": float(c.w0.mean()), "build_s": c.build_s}

    def log(rec):
        print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in rec.items()
                          if k not in ("cue_frac", "w_hist20")}), flush=True)
        write(path, {**head, "days": c.days, "complete": False})

    c.run_days(log=log)
    complete = len(c.days) == DAYS and not c.broken
    verdict, why, drift = classify(c.days, complete)
    write(path, {**head, "days": c.days, "complete": complete, "ended_early": c.broken, "verdict": verdict,
                 "reasons": why, "drift": drift, "sim_s": c.sim_s, "wall_s": c.days[-1]["wall_s"] if c.days else None, "peak_rss_mb": peak_rss_mb()})
    print(json.dumps({"arm": args.arm, "verdict": verdict, "reasons": why}), flush=True)
    return 0


def evaluate(args):
    def load(n):
        p = OUT / n
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None
    day0, pil = load("day0.json"), load("pilot.json")
    arms = {a: load(f"arm_{a}.json") for a in "ABC"}
    invalid = (day0 or {}).get("invalid", ["day0.json missing"]) + (pil or {}).get("invalid", ["pilot.json missing"])
    if pil and not pil.get("w_pp_from_day0"):
        invalid.append("pilot.json was not run with the day-0 w_pp")
    if invalid:
        verdict = "INVALID"
    elif not arms["A"] or "verdict" not in arms["A"]:
        verdict = "arm A not finished"
    else:
        verdict = arms["A"]["verdict"]
    out = {"verdict": verdict, "decided_by": "arm A", "invalid": invalid,
           "arm_verdicts": {a: (v or {}).get("verdict") for a, v in arms.items()},
           "arm_reasons": {a: (v or {}).get("reasons") for a, v in arms.items()},
           "chosen_w_pp_nS": (day0 or {}).get("chosen_w_pp_nS"), "pilot_worst_arm_h": (pil or {}).get("worst_arm_h"),
           "note": "no recall score: the check has no event cells"}
    write(OUT / "verdict.json", out)
    print(json.dumps(out, indent=1))
    return 0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="mode", required=True)
    p = sub.add_parser("calibrate")
    p.add_argument("--append-tuning-log", action="store_true")
    p = sub.add_parser("pilot")
    p.add_argument("--w-pp", type=float, default=None, help="only for a speed pilot without day 0 (not a gate)")
    p.add_argument("--pilot-s", type=float, default=PILOT_SIM_S)
    p.add_argument("--out", default=None)
    p = sub.add_parser("arm")
    p.add_argument("--arm", choices=("A", "B", "C"), required=True)
    sub.add_parser("evaluate")
    sub.add_parser("count")
    a = ap.parse_args()
    if a.mode == "count":
        print(json.dumps({arm_: schedule_counts(arm_) for arm_ in "ABC"}, indent=1))
        return 0
    return {"calibrate": calibrate, "pilot": pilot, "arm": arm, "evaluate": evaluate}[a.mode](a)


if __name__ == "__main__":
    sys.exit(main())
