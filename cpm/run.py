"""Lived-time driver (TESTS_DECLARED.md sections 2 and 4): runs one world through the circuit under one condition and
writes every probe result. No test verdict is computed here (cpm/tests.py does that from the saved results).

Per lived moment, in time order:
- passes (dwell under 2 lived minutes) are not presented; they count as places on the route (for D3);
- a visit: lived-time decay over the gap, then place input (and the visit's event groups) for 1 + log2(1 + dwell)
  simulated s with plasticity on; then the D3 route sequence (DEVIATIONS.md D3) if enabled;
- 21:00 each day: rehearsal re-cues (test 5 items every 2 days, test 5c items every day), place cue 500 ms, learning ON;
- sleep: 20 simulated s offline (place input off), condition "replay", "none" (skipped) or "dose" (awake re-presentation
  of the day's visited places in random order, same plasticity time); CA3 spikes recorded for test 6a;
- end of day: the D4 CA3 excitability update (DEVIATIONS.md D4, measured as in D4b: the fraction of the day's whole
  300 ms visit bins with a spike) from the day's visit windows only, then
  weight-restored probes (section 2): every place cue on held-out days and days 38 and 48, item probes for tests 5,
  5b, 5c and 6 on their schedule, event cues, completion, lesion probes at days 38 and 48, and, only when the condition
  switch "theta_mean_guard" is on (default off), on day 48 the D4 guard (every place cue again with every CA3 theta set
  to the CA3 mean theta; reported, no threshold).
"""
from __future__ import annotations

import json
import math
import time
from pathlib import Path

import numpy as np

from cpm import circuit as C, encoder as E, world as W

CUE_MS, READ_MS = 500.0, 300.0
SLEEP_MS = 20000.0
REHEARSE_HOUR = 21.0
N_BASELINE = 100


def peak_rss_mb() -> float:
    """Peak resident memory of this process (test 9), Windows or Linux."""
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


def window_ms(dwell_min: float) -> float:
    return 1000.0 * (1.0 + math.log2(1.0 + dwell_min))


class Runner:
    def __init__(self, world: dict, params: dict, circuit_seed: int, condition: dict):
        self.w = world
        self.cond = dict(condition)
        self.enc = E.Encoder(W.KINDS, W.N_ENC)
        self.R = self.enc.for_places(list(world["places"]) + list(world["novel"]))
        if self.cond.get("shuffle_labels"):
            # control: place input patterns permuted across places (event log unchanged), so the input a place gives is
            # unrelated to where its events happened; event frequencies are kept
            perm = np.random.default_rng(circuit_seed + 99).permutation(len(self.R))
            self.R = self.R[perm]
        self.c = C.Circuit(self.enc.n, len(W.GROUPS), params, seed=circuit_seed)
        self.rng = np.random.default_rng(circuit_seed + 7)
        self.g_index = {g: i for i, g in enumerate(W.GROUPS)}
        self.t_last = 0.0
        self.sim_s = 0.0
        self.out = {"probes": [], "sleep": [], "templates_ca1": {}, "templates_ca3": {}, "rates": [], "cond": self.cond,
                    "seed": world["seed"], "circuit_seed": circuit_seed}
        self.route = []
        self.walk = []
        self.ca1_day, self.ca3_day = {}, {}
        self.d3_ca3 = []
        self.plastic = not self.cond.get("plasticity_off", False)

    # ---------------------------------------------------------------- helpers
    def _advance(self, t):
        if t > self.t_last:
            self.c.decay(t - self.t_last)
            self.t_last = t

    def _run(self, ms, **kw):
        self.sim_s += ms / 1000.0
        return self.c.run(ms, **kw)

    def _groups(self, events):
        return [self.g_index[e] for e in events if e in self.g_index]

    def _visit(self, m):
        self._advance(m.t)
        if self.cond.get("d3", True):
            self._d3(m.place)
        self.c.set_place(self.R[m.place])
        self.c.set_events(self._groups(m.events))
        ms = window_ms(m.dwell_min)
        cnt, hits, nb = self._run(ms, plastic=self.plastic, bins=True)
        groups = self._groups(m.events)
        s1, s3 = slice(*self.c.sl["ca1"]), slice(*self.c.sl["ca3"])
        # D4b: the excitability rule counts whole 300 ms bins of the visit window with >= 1 CA3 spike; every visit
        # counts, with or without events (D3 slots, rehearsal, sleep, the dose arm and probes do not)
        self.bin_hits += hits
        self.n_bins += nb
        # D4 window measure, kept as a report only: rate >= 1 spike per theta_bin_ms over the window
        self.win_active += cnt[s3] * 1000.0 / ms >= 1000.0 / self.c.p["theta_bin_ms"] - 1e-9
        self.n_win += 1
        for k in ("dg", "ca3", "ca1"):                          # test 7: no layer fully silent with its input on
            if cnt[slice(*self.c.sl[k])].sum() == 0:
                self.silent[k] += 1
        ev0 = self.c.sl["ev"][0]
        if groups and sum(int(cnt[ev0 + g * C.EV_CELLS:ev0 + (g + 1) * C.EV_CELLS].sum()) for g in groups) == 0:
            self.silent["ev"] += 1
        self.ca1_day.setdefault(m.place, []).append(cnt[s1].astype(float))
        self.ca3_day.setdefault(m.place, []).append(cnt[s3].astype(float))    # sleep decoder: visit windows only
        self.c.set_events([])
        self.route.append(m.place)
        self.walk = [m.place]                                   # the next walk starts here

    D3_K, D3_SLOT_MS, D3_CYCLE_MS, D3_CYCLES = 4, 25.0, 125.0, 8

    def _d3(self, arrival):
        """DEVIATIONS.md D3 (audits/2026-10-29_d3_theta_sequences.md): at arrival, theta-style compressed sequences of
        the path just walked (last visit, places passed through, arrival; at most D3_K, ending at arrival), D3_SLOT_MS
        per place, the rest of each D3_CYCLE_MS cycle silent, D3_CYCLES cycles; same encoder pattern and rate as a
        visit, plasticity under the same rules (off in the plasticity-off control), event cells off."""
        path = (self.walk + [arrival])[-self.D3_K:]
        if len(path) < 2:
            return
        self.c.set_events([])
        s3 = slice(*self.c.sl["ca3"])
        for _ in range(self.D3_CYCLES):
            for pid in path:
                self.c.set_place(self.R[pid])
                cnt = self._run(self.D3_SLOT_MS, plastic=self.plastic)
                self.d3_ca3.append(int(cnt[s3].sum()))
            self.c.set_place(None)
            gap = self.D3_CYCLE_MS - self.D3_SLOT_MS * len(path)
            if gap > 0:
                self._run(gap, plastic=self.plastic)

    def _probe(self, place=None, groups=(), half=None, lesion=None, tag="", extra=None):
        """Weight-restored cue: snapshot, cue, read the last READ_MS, restore."""
        snap = self.c.snapshot()
        if lesion:
            self.c.lesion(lesion, True)
        if place is not None:
            r = self.R[place].copy()
            if half is not None:
                act = np.nonzero(r > E.REST_HZ)[0]
                drop = self.rng.choice(act, len(act) // 2, replace=False)
                r[drop] = E.REST_HZ
            self.c.set_place(r)
        else:
            self.c.set_place(None)
        self.c.set_events(list(groups))
        self._run(CUE_MS - READ_MS, plastic=False)
        cnt = self._run(READ_MS, plastic=False)
        if lesion:
            self.c.lesion(lesion, False)
        self.c.set_events([])
        self.c.set_place(None)
        self.c.restore(snap)
        ev0 = self.c.sl["ev"][0]
        ev = [float(cnt[ev0 + g * C.EV_CELLS: ev0 + (g + 1) * C.EV_CELLS].mean() / (READ_MS / 1000.0))
              for g in range(len(W.GROUPS))]
        rec = {"tag": tag, "place": place, "groups": list(groups), "half": half, "lesion": lesion, "ev_hz": ev,
               "ca1": cnt[slice(*self.c.sl["ca1"])].tolist(), "ca3": cnt[slice(*self.c.sl["ca3"])].tolist(),
               "dg": cnt[slice(*self.c.sl["dg"])].tolist(), "t": self.t_last, **(extra or {})}
        self.out["probes"].append(rec)
        return rec

    def _baseline(self, day):
        """100 cues of random place-like input (60 active cells at the place rate), weight-restored."""
        for k in range(N_BASELINE):
            r = np.full(self.enc.n, E.REST_HZ)
            r[self.rng.choice(self.enc.n, E.ACTIVE, replace=False)] = E.MAX_HZ
            snap = self.c.snapshot()
            self.c.set_place(r)
            self.c.set_events([])
            self._run(CUE_MS - READ_MS, plastic=False)
            cnt = self._run(READ_MS, plastic=False)
            self.c.restore(snap)
            ev0 = self.c.sl["ev"][0]
            ev = [float(cnt[ev0 + g * C.EV_CELLS: ev0 + (g + 1) * C.EV_CELLS].mean() / (READ_MS / 1000.0))
                  for g in range(len(W.GROUPS))]
            self.out["probes"].append({"tag": "baseline", "day": day, "ev_hz": ev})
        self.c.set_place(None)

    def _sleep(self, day):
        mode = self.cond.get("sleep", "replay")
        self.c.set_place(None)
        self.c.set_events([])
        self._run(1000.0, plastic=self.plastic)                 # 1 s settle with input off (D3 guard, every arm)
        if mode == "none":
            return
        if mode == "dose":
            # dose-matched awake re-presentation: the day's visited places in random order, same plasticity time
            places = sorted(set(self.route)) or [self.w["home"]]
            per = SLEEP_MS / len(places)
            for pid in self.rng.permutation(places):
                self.c.set_place(self.R[int(pid)])
                self._run(per, plastic=self.plastic, plast_gain=self.c.p["sleep_plast"])
            self.c.set_place(None)
            return
        cnt, rec = self.c.run(SLEEP_MS, plastic=self.plastic, noise_mv=self.c.p["sleep_noise_mv"],
                              plast_gain=self.c.p["sleep_plast"], record=True)
        self.sim_s += SLEEP_MS / 1000.0
        # CA3 spikes in 100 ms bins (indices only, to keep files small)
        bins = rec.reshape(-1, int(100 / C.DT), rec.shape[1]).sum(1)
        self.out["sleep"].append({"day": day, "route": list(self.route), "ca3_bins": bins.astype(np.int16).tolist()})

    def _rates(self, day, cnt_day, sim_s_day):
        out = {}
        for k in ("dg", "dgi", "ca3", "ca3i", "ca1", "ca1i", "ev"):
            s = slice(*self.c.sl[k])
            out[k] = float(cnt_day[s].mean() / max(sim_s_day, 1e-9))
        m = self.c.plastic > 0
        out["w_max_frac"] = float(np.mean(self.c.w[m] >= self.c.wcap[m] - 1e-9))
        out["w_min"], out["w_max_ratio"] = float(self.c.w[m].min()), float((self.c.w[m] / self.c.wcap[m]).max())
        self.out["rates"].append({"day": day, **out})

    # ---------------------------------------------------------------- the lived run
    def run(self, out_path: Path, days=W.DAYS):
        w, items = self.w, self.w["items"]
        by_day = {}
        for m in w["moments"]:
            by_day.setdefault(m.day, []).append(m)
        t0 = time.perf_counter()
        for day in range(1, days + 1):
            if self.cond.get("lesion_ev_plast_from") and day >= self.cond["lesion_ev_plast_from"]:
                self.c.lesion("ev_plast", True)
            self.route, self.ca1_day, self.ca3_day = [], {}, {}
            c_start, s_start = self.c.counts.copy(), self.sim_s
            self.win_active = np.zeros(self.c.sl["ca3"][1] - self.c.sl["ca3"][0], np.int64)
            self.n_win = 0
            self.bin_hits = np.zeros(self.c.sl["ca3"][1] - self.c.sl["ca3"][0], np.int64)
            self.n_bins = 0
            self.silent = {"dg": 0, "ca3": 0, "ca1": 0, "ev": 0}
            self.c.max1s[:] = 0.0
            rehearsed = False
            for m in by_day.get(day, []):
                hour = (m.t - (day - 1) * W.DAY) / 3600.0
                if not rehearsed and hour >= REHEARSE_HOUR:
                    self._rehearse(day)
                    rehearsed = True
                if "sleep" in m.events and m.place == w["home"]:
                    if not rehearsed:
                        self._rehearse(day)
                        rehearsed = True
                    self._advance(m.t)
                    self._sleep(day)
                    continue
                if m.dwell_min >= W.MIN_VISIT_MIN:
                    self._visit(m)
                else:
                    self.route.append(m.place)
                    self.walk.append(m.place)                   # a pass: perceived on the walk (D3), not a visit
            for pid, vs in self.ca1_day.items():
                self.out["templates_ca1"][str(pid)] = {"day": day, "v": np.mean(vs, 0).tolist()}
            for pid, vs in self.ca3_day.items():
                self.out["templates_ca3"][str(pid)] = {"day": day, "v": np.mean(vs, 0).tolist()}
            self._rates(day, self.c.counts - c_start, self.sim_s - s_start)
            frac = self.win_active / max(self.n_win, 1)                 # D4 window measure (report only)
            bfrac = self.bin_hits / max(self.n_bins, 1)                 # D4b: per-cell fraction of visit bins
            if self.plastic and self.n_bins > 0:                        # D4/D4b; off with plasticity off
                self.c.excitability_homeostasis(bfrac)
            r = self.out["rates"][-1]
            r.update({"n_visit_windows": self.n_win, "ca3_visit_active_frac": float(frac.mean()),
                      "n_visit_bins": int(self.n_bins), "ca3_visit_bin_frac": float(bfrac.mean()),
                      "ca3_bin_silent": float(np.mean(self.bin_hits == 0)),
                      **self.c.theta_stats(),
                      **{f"max1s_{k}": float(v) for k, v in zip(("dg", "ca3", "ca1", "ev"), self.c.max1s)},
                      **{f"silent_win_{k}": v for k, v in self.silent.items()}})
            if day == 38:
                self.out["theta_day38"] = self.c.theta.tolist()
            self._day_probes(day)
            print(json.dumps({"day": day, "sim_s": round(self.sim_s, 1), "wall_s": round(time.perf_counter() - t0, 1),
                              **{k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if k != "day"}}),
                  flush=True)
        self.out["sim_s"], self.out["wall_s"] = self.sim_s, time.perf_counter() - t0
        self.out["peak_rss_mb"] = peak_rss_mb()
        self.out["theta_final"] = self.c.theta.tolist()
        self.out["ev_ensembles"] = [(cells - self.c.sl["ca3"][0]).tolist() for cells in self.c.ev_ca3]
        d = np.array(self.d3_ca3 or [0])
        self.out["d3_ca3_spikes_per_slot"] = {"n_slots": int(len(self.d3_ca3)), "mean": float(d.mean()),
                                              "frac_zero": float(np.mean(d == 0))}
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(self.out), encoding="utf-8")
        return self.out

    def _rehearse(self, day):
        """Declared re-cues with learning ON: test 5 rehearsed items every 2 lived days, test 5c items every day, from
        the day after the item until 14 days after it."""
        for tag, every in (("t5_rehearsed", 2), ("t5c_daily", 1)):
            for it in self.w["items"][tag]:
                age = day - it["day"]
                if 1 <= age <= 14 and age % every == 0:
                    self.c.set_place(self.R[it["place"]])
                    self._run(CUE_MS, plastic=self.plastic)
        self.c.set_place(None)

    def _day_probes(self, day):
        w, items = self.w, self.w["items"]
        ho = day >= W.HELD_OUT_FROM
        if ho or day in (38, 48):
            self._baseline(day)
            for pid in range(len(w["places"])):
                self._probe(place=pid, tag="place", extra={"day": day})
        if ho:
            for g in range(len(W.GROUPS)):
                self._probe(groups=[g], tag="event", extra={"day": day})
        for tag in ("t5_rehearsed", "t5c_daily", "unrehearsed", "t5b_heavy", "oneshot"):
            for k, it in enumerate(items[tag]):
                age = day - it["day"]
                if 0 <= age <= 14:
                    self._probe(place=it["place"], tag=f"item:{tag}", extra={"day": day, "item": k, "age": age})
        if day in (38, 48):
            for a, b in w["pairs"]:
                for pid in (a, b):
                    self._probe(place=pid, tag="pair_rep", extra={"day": day})        # second visit-like cue (3a)
                    self._probe(place=pid, tag="pair_dg_lesion", lesion="dg", extra={"day": day})
            for pid in [w["grad_ref"]] + list(w["graded"]):
                self._probe(place=pid, tag="graded", extra={"day": day})
            visited = sorted({m.place for m in w["moments"] if m.day <= day and m.dwell_min >= W.MIN_VISIT_MIN})
            for pid in range(24, len(self.R)):                                     # never-visited places: full cue
                self._probe(place=pid, tag="novel_full", extra={"day": day})
            for pid in range(len(self.R)):                                         # 24 places and 6 never visited
                self._probe(place=pid, half=1, tag="half", extra={"day": day, "trained": pid in visited})
                self._probe(place=pid, half=1, tag="half_rec_lesion", lesion="rec", extra={"day": day})
        if day == W.DAYS and self.cond.get("theta_mean_guard", False):
            self._theta_mean_probes(day)

    def _theta_mean_probes(self, day):
        """D4 guard (design section 4, reported with no threshold), behind the condition switch "theta_mean_guard"
        (default off; owner 2026-10-29: not run now): every place cue again with every CA3 theta set to the CA3 mean
        theta during the probe; theta is restored afterwards. The probes run after all other day-48 probes, so the
        switch does not change any earlier result."""
        self.c.apply_theta(np.full_like(self.c.theta, self.c.theta.mean()))
        try:
            for pid in range(len(self.w["places"])):
                self._probe(place=pid, tag="place_theta_mean", extra={"day": day})
        finally:
            self.c.apply_theta(self.c.theta)
