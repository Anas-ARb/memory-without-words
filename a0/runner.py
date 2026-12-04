"""Stage A0 driver (DEVIATIONS.md D6 to D6g): D4b as built at ab6f156 (cpm/run.py's Runner, not edited) lives days 1 to
5, then is frozen and probed. No recall score is computed here; cpm/tests.py and a0/score.py do that after G2.

    python -m a0.runner --world 7 --seed 101 --cond main --out results/a0/w7_s101_main.json

Per lived day d (D6g item 1): the driver's day (visits, D3, rehearsal, sleep), the end-of-day excitability update, the
saved end-of-day state, the 25 daily guard cues and G1, then (days before the freeze) the driver's own day probes. On
the freeze day the freeze follows G1. Stop rule (D6f): G1 failing on day 1 to 3 stops the run as unstable; on day 4 or
5 the run is frozen from the saved end-of-day d - 1 state, flagged.

Freeze: plasticity, sum conservation, excitability, decay, rehearsal and sleep off; the hash of the plastic weights,
theta, its running mean, the weight-sum targets, the CA3 resting levels and the enable flags is checked before and
after every probe; each lesion state has its own hash and the frozen hash is checked after each state is left.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import circuit as C, encoder as E, run as R, world as W  # noqa: E402
from a0 import guards as G  # noqa: E402

PARAMS_FILE = ROOT / "a0" / "params_d4b_ab6f156.json"
PARAMS_SHA256 = "bd90f7200bf3b42bfa85a793c8714dd604a73b1d7a986ee8cdb6de8223e801b9"   # D6a
FREEZE_DAY = 5
CONDS = {"main": {"sleep": "replay"},
         "plastoff": {"sleep": "replay", "plasticity_off": True},
         "shuffle": {"sleep": "replay", "shuffle_labels": True},
         "evoff1": {"sleep": "replay", "lesion_ev_plast_from": 1}}
LESION_STATES = ("L0", "L2", "L1", "L0_s1", "L0_s2", "L0_s3", "rec8b")    # main only (D6g item 9)
L2_SEED_OFFSET = 2002                                                   # D6g item 16
CODE_FILES = ("cpm/circuit.py", "cpm/run.py", "cpm/world.py", "cpm/encoder.py", "cpm/tests.py", "a0/runner.py",
              "a0/guards.py", "a0/score.py", "a0/stats.py")


class HarnessFault(RuntimeError):
    pass


def canonical(params: dict) -> bytes:
    return (json.dumps(params, sort_keys=True, indent=1) + "\n").encode("utf-8")


def load_params() -> tuple[dict, str]:
    """D6a: the frozen parameter file; its canonical sha256 must match the logged one and it must equal D4b's
    default_params(), else no run."""
    p = json.loads(PARAMS_FILE.read_text(encoding="utf-8"))
    sha = hashlib.sha256(canonical(p)).hexdigest()
    if sha != PARAMS_SHA256:
        raise SystemExit(f"parameter file sha256 {sha} is not the D6a hash {PARAMS_SHA256}")
    if p != C.default_params():
        raise SystemExit("parameter file differs from cpm.circuit.default_params(): the circuit changed since ab6f156")
    return p, sha


def code_hashes() -> dict:
    out = {}
    for f in CODE_FILES:
        b = (ROOT / f).read_bytes().replace(b"\r\n", b"\n")
        out[f] = hashlib.sha256(b).hexdigest()
    return out


def apply_time_scale(s: float, params: dict) -> dict:
    """Dry runs only (build check 'a 1% duration dry run'): every simulated window scaled by s. Marks the output as not
    a result. The frozen parameter file is untouched; the returned copy scales theta_bin_ms so the excitability code
    path still runs."""
    if s == 1.0:
        return params
    R.CUE_MS, R.READ_MS, R.SLEEP_MS = 500.0 * s, 300.0 * s, 20000.0 * s
    R.window_ms = lambda dwell_min, _f=R.window_ms: _f(dwell_min) * s
    R.Runner.D3_SLOT_MS, R.Runner.D3_CYCLE_MS = 25.0 * s, 125.0 * s
    q = dict(params)
    q["theta_bin_ms"] = params["theta_bin_ms"] * s
    return q


class A0Runner(R.Runner):
    def __init__(self, world: dict, params: dict, circuit_seed: int, cond_name: str, freeze_day: int = FREEZE_DAY,
                 lesion_states=None):
        super().__init__(world, params, circuit_seed, CONDS[cond_name])
        self.cond_name = cond_name
        self.freeze_day = freeze_day
        self.lesion_states = tuple(LESION_STATES if cond_name == "main" else ()) if lesion_states is None \
            else tuple(lesion_states)
        self.circuit_seed = circuit_seed
        self.state = "learning"
        self.expect = None                    # the hash every probe must see before and after (after the freeze)
        self.frozen = None
        self.n_hash_checks = 0
        self._pm = self.c.plastic > 0
        c0, c1 = self.c.sl["ca3"]
        self._ca3 = slice(c0, c1)
        self.saved = None
        self.pair_L = None                    # A0b item 5: the paired main run's L (controls only)
        self.dry_ignore_g1 = False
        self.dry_force_g1_fail_day = None
        self.out["a0"] = {"cond_name": cond_name, "circuit_seed": circuit_seed, "freeze_day_planned": freeze_day,
                          "g1": [], "status": "running",
                          "states": ["intact"] + list(self.lesion_states)}

    # ------------------------------------------------------------ hashes
    def state_hash(self) -> str:
        c = self.c
        h = hashlib.sha256()
        for a in (c.w[self._pm], c.theta, c.pbar if c.pbar is not None else np.zeros(0), c.target,
                  c.v_rest[self._ca3], c.enabled):
            h.update(np.ascontiguousarray(a).tobytes())
        return h.hexdigest()

    def _check(self, where: str, h: str):
        self.n_hash_checks += 1
        if h != self.expect:
            raise HarnessFault(f"hash changed {where}: state {self.state}")

    # ------------------------------------------------------------ probes (D4b's, plus layer summaries and hashes)
    def _summary(self, cnt):
        rd = R.READ_MS / 1000.0
        lay = {k: float(cnt[slice(*self.c.sl[k])].mean() / rd) for k in ("dg", "dgi", "ca3", "ca3i", "ca1", "ca1i", "ev")}
        lay["ca3_gt100"] = float(np.mean(cnt[self._ca3] / rd > 100.0))
        return lay

    def _probe(self, place=None, groups=(), half=None, lesion=None, tag="", extra=None):
        """cpm/run.py's weight-restored cue, step for step (same calls, same random draws), plus the state, the layer
        summary of the read window and the hash before and after."""
        h0 = self.state_hash()
        if self.expect is not None:
            self._check(f"before {tag}", h0)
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
        self._run(R.CUE_MS - R.READ_MS, plastic=False)
        cnt = self._run(R.READ_MS, plastic=False)
        if lesion:
            self.c.lesion(lesion, False)
        self.c.set_events([])
        self.c.set_place(None)
        self.c.restore(snap)
        h1 = self.state_hash()
        if h1 != h0:
            raise HarnessFault(f"probe {tag} changed the state (learning={self.frozen is None})")
        if self.expect is not None:
            self._check(f"after {tag}", h1)
        ev0 = self.c.sl["ev"][0]
        ev = [float(cnt[ev0 + g * C.EV_CELLS: ev0 + (g + 1) * C.EV_CELLS].mean() / (R.READ_MS / 1000.0))
              for g in range(len(W.GROUPS))]
        rec = {"tag": tag, "place": place, "groups": list(groups), "half": half, "lesion": lesion, "ev_hz": ev,
               "ca1": cnt[slice(*self.c.sl["ca1"])].tolist(), "ca3": cnt[slice(*self.c.sl["ca3"])].tolist(),
               "dg": cnt[slice(*self.c.sl["dg"])].tolist(), "t": self.t_last, "state": self.state,
               "lay": self._summary(cnt), **(extra or {})}
        self.out["probes"].append(rec)
        return rec

    def _baseline(self, day):
        """cpm/run.py's 100 random place-like cues, step for step, plus the state, layer summaries and hashes."""
        for k in range(R.N_BASELINE):
            r = np.full(self.enc.n, E.REST_HZ)
            r[self.rng.choice(self.enc.n, E.ACTIVE, replace=False)] = E.MAX_HZ
            h0 = self.state_hash()
            if self.expect is not None:
                self._check("before baseline", h0)
            snap = self.c.snapshot()
            self.c.set_place(r)
            self.c.set_events([])
            self._run(R.CUE_MS - R.READ_MS, plastic=False)
            cnt = self._run(R.READ_MS, plastic=False)
            self.c.restore(snap)
            h1 = self.state_hash()
            if h1 != h0:
                raise HarnessFault("baseline cue changed the state")
            if self.expect is not None:
                self._check("after baseline", h1)
            ev0 = self.c.sl["ev"][0]
            ev = [float(cnt[ev0 + g * C.EV_CELLS: ev0 + (g + 1) * C.EV_CELLS].mean() / (R.READ_MS / 1000.0))
                  for g in range(len(W.GROUPS))]
            self.out["probes"].append({"tag": "baseline", "day": day, "ev_hz": ev, "state": self.state,
                                       "lay": self._summary(cnt)})
        self.c.set_place(None)

    # ------------------------------------------------------------ saved end-of-day state (stop rule)
    def _save(self, day):
        c = self.c
        self.saved = {"day": day, "w": c.w.copy(), "V": c.V.copy(), "Ie": c.Ie.copy(), "Ii": c.Ii.copy(),
                      "ref": c.ref.copy(), "xpre": c.xpre.copy(), "ypost": c.ypost.copy(), "theta": c.theta.copy(),
                      "pbar": None if c.pbar is None else c.pbar.copy(), "v_rest": c.v_rest.copy(),
                      "t_last": self.t_last, "templates_ca1": copy.deepcopy(self.out["templates_ca1"]),
                      "templates_ca3": copy.deepcopy(self.out["templates_ca3"])}

    def _restore_saved(self):
        c, s = self.c, self.saved
        c.w[:], c.V[:], c.Ie[:], c.Ii[:], c.ref[:] = s["w"], s["V"], s["Ie"], s["Ii"], s["ref"]
        c.xpre[:], c.ypost[:], c.theta[:], c.v_rest[:] = s["xpre"], s["ypost"], s["theta"], s["v_rest"]
        c.pbar = None if s["pbar"] is None else s["pbar"].copy()
        self.t_last = s["t_last"]
        self.out["templates_ca1"], self.out["templates_ca3"] = s["templates_ca1"], s["templates_ca3"]

    # ------------------------------------------------------------ one lived day (cpm/run.py Runner.run, its day body)
    def _live_day(self, day, by_day):
        w = self.w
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
            if not rehearsed and hour >= R.REHEARSE_HOUR:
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
                self.walk.append(m.place)
        for pid, vs in self.ca1_day.items():
            self.out["templates_ca1"][str(pid)] = {"day": day, "v": np.mean(vs, 0).tolist()}
        for pid, vs in self.ca3_day.items():
            self.out["templates_ca3"][str(pid)] = {"day": day, "v": np.mean(vs, 0).tolist()}
        self._rates(day, self.c.counts - c_start, self.sim_s - s_start)
        frac = self.win_active / max(self.n_win, 1)
        bfrac = self.bin_hits / max(self.n_bins, 1)
        if self.plastic and self.n_bins > 0:
            self.c.excitability_homeostasis(bfrac)
        r = self.out["rates"][-1]
        r.update({"n_visit_windows": self.n_win, "ca3_visit_active_frac": float(frac.mean()),
                  "n_visit_bins": int(self.n_bins), "ca3_visit_bin_frac": float(bfrac.mean()),
                  "ca3_bin_silent": float(np.mean(self.bin_hits == 0)),
                  **self.c.theta_stats(),
                  **{f"max1s_{k}": float(v) for k, v in zip(("dg", "ca3", "ca1", "ev"), self.c.max1s)},
                  **{f"silent_win_{k}": v for k, v in self.silent.items()}})
        return r

    def _guard_cues(self, day):
        """D6f: 24 weight-restored place cues and one no-cue window, learning off."""
        gp = [self._probe(place=pid, tag="guard_place", extra={"day": day}) for pid in range(len(self.w["places"]))]
        gn = self._probe(place=None, tag="guard_nocue", extra={"day": day})
        return gp, gn

    # ------------------------------------------------------------ freeze, battery, lesion states
    def _freeze(self, L, fallback):
        c = self.c
        c.decay = lambda lived_s: None             # D6g item 3: decay off explicitly (no lived time passes anyway)
        self.plastic = False
        if self.cond.get("plasticity_off"):
            if not (np.array_equal(c.w, c.w0) and not np.any(c.theta)):
                raise HarnessFault("plasticity-off control: weights differ from w0 or theta is not 0 at the freeze")
        self.state = "intact"
        self.frozen = self.state_hash()
        self.expect = self.frozen
        self.out["a0"]["freeze"] = {
            "L": L, "fallback": fallback, "t": self.t_last, "hash_state": self.frozen,
            "sha256_plastic_w": hashlib.sha256(np.ascontiguousarray(c.w[self._pm]).tobytes()).hexdigest(),
            "sha256_theta": hashlib.sha256(np.ascontiguousarray(c.theta).tobytes()).hexdigest(),
            "w_equals_w0": bool(np.array_equal(c.w, c.w0)), "theta_all_zero": bool(not np.any(c.theta)),
            "theta_stats": c.theta_stats()}

    def _cues(self, L, events=True, novel_half=False, dg_lesion=False, rec_half=False, graded=False):
        w = self.w
        self._baseline(L)
        for pid in range(len(w["places"])):
            self._probe(place=pid, tag="place", extra={"day": L})
        if events:
            for g in range(len(W.GROUPS)):
                self._probe(groups=[g], tag="event", extra={"day": L})
        self._probe(place=None, tag="nocue", extra={"day": L})
        for a, b in w["pairs"]:
            for pid in (a, b):
                self._probe(place=pid, tag="pair_rep", extra={"day": L})
                if dg_lesion:
                    self._probe(place=pid, tag="pair_dg_lesion", lesion="dg", extra={"day": L})
        if graded:
            for pid in [w["grad_ref"]] + list(w["graded"]):
                self._probe(place=pid, tag="graded", extra={"day": L})
        if novel_half:
            visited = sorted({m.place for m in w["moments"] if m.day <= L and m.dwell_min >= W.MIN_VISIT_MIN})
            for pid in range(24, len(self.R)):
                self._probe(place=pid, tag="novel_full", extra={"day": L})
            for pid in range(len(self.R)):
                self._probe(place=pid, half=1, tag="half", extra={"day": L, "trained": pid in visited})
                if rec_half:
                    self._probe(place=pid, half=1, tag="half_rec_lesion", lesion="rec", extra={"day": L})

    def _enter(self, name):
        c = self.c
        self._held = (c.w.copy(), c.v_rest.copy())
        if name == "L0":
            c.w[self._pm] = c.w0[self._pm]
        elif name.startswith("L0_s"):
            m = c.plastic == int(name[-1])
            c.w[m] = c.w0[m]
        elif name == "L2":
            rng = np.random.default_rng(self.circuit_seed + L2_SEED_OFFSET)
            for s in (1, 2, 3):
                idx = np.nonzero(c.plastic == s)[0]
                perm = rng.permutation(len(idx))
                w0s = c.w0[idx]
                if np.all(w0s == w0s[0]):                  # D4b: one start weight per set, so permute weights exactly
                    c.w[idx] = c.w[idx][perm]
                else:
                    c.w[idx] = w0s + (c.w[idx] - w0s)[perm]
        elif name == "L1":
            c.apply_theta(np.zeros_like(c.theta))          # theta kept in c.theta; resting levels at base
        elif name == "rec8b":
            c.lesion("rec", True)
        else:
            raise ValueError(name)
        self.state = name
        self.expect = self.state_hash()

    def _leave(self, name):
        c = self.c
        c.w[:], c.v_rest[:] = self._held
        if name == "rec8b":
            c.lesion("rec", False)
        self.state = "intact"
        self.expect = self.frozen
        self._check(f"after leaving {name}", self.state_hash())

    def battery(self, L):
        tm = self.out["a0"].setdefault("state_timing", {})
        t0, s0 = time.perf_counter(), self.sim_s
        self._cues(L, events=True, novel_half=True, dg_lesion=True, rec_half=True, graded=True)
        tm["intact"] = {"sim_s": self.sim_s - s0, "wall_s": time.perf_counter() - t0}
        for name in self.lesion_states:
            t0, s0 = time.perf_counter(), self.sim_s
            self._enter(name)
            if name == "rec8b":
                self._cues(L, events=False)
            elif name in ("L0", "L1", "L2"):
                self._cues(L, events=True, novel_half=True)
            else:
                self._cues(L, events=True)
            self._leave(name)
            tm[name] = {"sim_s": self.sim_s - s0, "wall_s": time.perf_counter() - t0}
        self._check("end of battery", self.state_hash())

    # ------------------------------------------------------------ the A0 run
    def run_a0(self, out_path: Path):
        by_day = {}
        for m in self.w["moments"]:
            by_day.setdefault(m.day, []).append(m)
        t0 = time.perf_counter()
        a0 = self.out["a0"]
        L, fallback = None, False
        pair_L, saved_L = self.pair_L, None
        try:
            for day in range(1, self.freeze_day + 1):
                r = self._live_day(day, by_day)
                prev = self.saved
                self._save(day)
                gp, gn = self._guard_cues(day)
                g1 = G.g1_day(r, gp, gn, self.c)
                g1["day"] = day
                a0["g1"].append(g1)
                print(json.dumps({"day": day, "sim_s": round(self.sim_s, 1), "wall_s": round(time.perf_counter() - t0, 1),
                                  "g1": g1["pass"], "ca3_cue_min": g1["ca3_cue_min"], "bg": g1["background"],
                                  "theta_at_bound": r["theta_at_bound"], "ca3": r["ca3"], "ca3i": r["ca3i"],
                                  "ca3_cue_mean": g1["ca3_cue_mean"], "g1_d6f": g1["pass_d6f"],
                                  "t7_per_cue_outside": g1["t7_per_cue"]["cues_outside"]}),
                      flush=True)
                g1_fail = not g1["pass"]
                if self.dry_ignore_g1:                  # dry runs only: record G1, do not stop
                    g1_fail = False
                if self.dry_force_g1_fail_day == day:   # dry runs only: exercise the stop rule
                    g1_fail = True
                if pair_L is not None and day > pair_L:
                    g1["reported_only"] = True          # A0b item 5: days after the paired L are reported, not scored
                    g1_fail = False
                if g1_fail:
                    a0["g1_fail_day"] = day
                    if day <= 3:
                        a0["status"] = f"unstable_during_learning_day{day}"
                        break
                    self.saved = prev
                    self._restore_saved()
                    L, fallback = day - 1, True
                    break
                if pair_L is not None and day == pair_L:
                    saved_L = self.saved                 # the end-of-day state at the main run's L
                if day < self.freeze_day:
                    self._day_probes(day)
                else:
                    L = day
            paired = False
            if pair_L is not None and L is not None and not fallback and pair_L < L:
                self.saved = saved_L                     # A0b item 5: frozen at the main run's L from its saved state
                self._restore_saved()
                L, paired = pair_L, True
            if pair_L is not None:
                a0["pair_L"], a0["paired_at_main_L"] = pair_L, paired
                a0["pair_L_matches"] = bool(L == pair_L)
            a0["learning_sim_s"], a0["learning_wall_s"] = self.sim_s, time.perf_counter() - t0
            if L is not None:
                self._freeze(L, fallback)
                tb = time.perf_counter()
                sb = self.sim_s
                self.battery(L)
                a0["battery_sim_s"], a0["battery_wall_s"] = self.sim_s - sb, time.perf_counter() - tb
                a0["status"] = (f"complete_fallback_L{L}" if fallback else
                                (f"complete_paired_L{L}" if paired else "complete"))
        except HarnessFault as e:
            a0["status"] = "harness_fault"
            a0["fault"] = str(e)
        a0["n_hash_checks"] = self.n_hash_checks
        self.out["sim_s"], self.out["wall_s"] = self.sim_s, time.perf_counter() - t0
        self.out["peak_rss_mb"] = R.peak_rss_mb()
        self.out["theta_final"] = self.c.theta.tolist()
        self.out["ev_ensembles"] = [(cells - self.c.sl["ca3"][0]).tolist() for cells in self.c.ev_ca3]
        if getattr(self, "timing_only", False):
            self.out["probes"] = []                    # timing pilot: no probe record is kept
            self.out["templates_ca1"], self.out["templates_ca3"] = {}, {}
        out_path.parent.mkdir(parents=True, exist_ok=True)
        tmp = out_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.out), encoding="utf-8")
        tmp.replace(out_path)
        return self.out


def paired_main_L(path: Path, world: int, seed: int) -> int:
    """A0b item 5: the L at which the paired main run froze. Refuses (no run) if the main output is missing, is not a
    complete main run of the same world and seed, or has no L. Reads the run's a0 record only."""
    if not path.exists():
        raise SystemExit(f"A0b item 5: paired main output {path} missing: control not run")
    a = json.loads(path.read_text(encoding="utf-8"))["a0"]
    if a.get("cond_name") != "main" or a.get("world") != world or a.get("circuit_seed", seed) != seed:
        raise SystemExit(f"A0b item 5: {path} is not the main run of world {world} seed {seed}: control not run")
    L = a.get("freeze", {}).get("L")
    if not str(a.get("status")).startswith("complete") or L is None:
        raise SystemExit(f"A0b item 5: paired main {path} has no freeze L (status {a.get('status')}): control not run")
    return int(L)


def below_normal():
    if sys.platform == "win32":
        import ctypes
        k32 = ctypes.WinDLL("kernel32")
        k32.GetCurrentProcess.restype = ctypes.c_void_p
        k32.SetPriorityClass(ctypes.c_void_p(k32.GetCurrentProcess()), 0x00004000)   # BELOW_NORMAL_PRIORITY_CLASS


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--world", type=int, required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--cond", choices=sorted(CONDS), required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--time-scale", type=float, default=1.0, help="dry runs only; output marked not a result")
    ap.add_argument("--freeze-day", type=int, default=FREEZE_DAY, help="dry runs only")
    ap.add_argument("--dry-ignore-g1", action="store_true", help="dry runs only: record G1 but do not stop")
    ap.add_argument("--dry-force-g1-fail-day", type=int, default=None, help="dry runs only: exercise the stop rule")
    ap.add_argument("--timing-only", action="store_true", help="drop probe records from the output (timing pilot)")
    ap.add_argument("--pair-with", default=None,
                    help="controls: the paired main run's output (A0b item 5: frozen at the main run's L)")
    a = ap.parse_args(argv)
    if a.world in (2, 3, 4, 5, 6):
        raise SystemExit("worlds 2 to 6 are the Stage A test worlds: never generated for A0 (D6b)")
    from a0.worlds import a0_worlds, check_hash
    if a.world != 1 and a.world not in a0_worlds():
        raise SystemExit(f"A0 uses world 1 (pipeline) and the D6h worlds {a0_worlds()}")
    dry = (a.time_scale != 1.0 or a.freeze_day != FREEZE_DAY or a.dry_ignore_g1 or a.dry_force_g1_fail_day is not None
           or a.timing_only)
    if (a.dry_ignore_g1 or a.dry_force_g1_fail_day is not None) and a.time_scale == 1.0 and a.freeze_day == FREEZE_DAY:
        raise SystemExit("the dry-run guard switches need a dry run (--time-scale or --freeze-day)")
    pair_L = None
    if a.cond == "main" and a.pair_with:
        raise SystemExit("--pair-with is for controls only")
    if a.cond != "main":
        if a.pair_with is None:
            if not dry:
                raise SystemExit("A0b item 5: a control needs --pair-with <its main run's output> (its L must match)")
        else:
            pair_L = paired_main_L(Path(a.pair_with), a.world, a.seed)
    out = Path(a.out)
    if out.exists() and not dry:
        raise SystemExit(f"{out} exists: refusing to overwrite")
    below_normal()
    params, sha = load_params()
    params = apply_time_scale(a.time_scale, params)
    world = W.build(a.world)
    check_hash(a.world, world)       # D6h rule 9
    run = A0Runner(world, params, a.seed, a.cond, freeze_day=a.freeze_day)
    run.dry_ignore_g1, run.dry_force_g1_fail_day = a.dry_ignore_g1, a.dry_force_g1_fail_day
    run.timing_only = a.timing_only
    run.pair_L = pair_L
    run.out["a0"].update({"world": a.world, "params_sha256": sha, "code_sha256": code_hashes(),
                          "time_scale": a.time_scale, "dry_run": dry,
                          "label": "Stage A0. Mechanism only, synthetic data. Not a Stage A result."})
    res = run.run_a0(out)
    a0 = res["a0"]
    print(json.dumps({"done": out.name, "status": a0["status"], "L": a0.get("freeze", {}).get("L"),
                      "sim_s": round(res["sim_s"], 1), "wall_s": round(res["wall_s"], 1),
                      "wall_per_sim": round(res["wall_s"] / max(res["sim_s"], 1e-9), 4),
                      "peak_mb": round(res["peak_rss_mb"]), "hash_checks": a0["n_hash_checks"]}), flush=True)
    return 0 if a0["status"] != "harness_fault" else 3


if __name__ == "__main__":
    sys.exit(main())
