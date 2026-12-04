"""D13 (DEVIATIONS.md D13; plan audits/2026-10-31_learning_side_plan_and_scale.md section 5): drivers for the D13
circuit (cpm/circuit_d13.py), the 4-day smoke, the 48-day decision run, the report-only additions of item 6 and the
decision items of item 4. No recall score is computed here (D11). The frozen A0 files (D6a) are not edited.

    python -m a0.d13 smoke --seed 101            # 4 lived days, world 1 (run seeds 101 and 102)
    python -m a0.d13 decision --seed 101         # 48 lived days, world 1; decision by D13 item 4 only

r0_i (item 2, owner 2026-10-31): each CA3 cell's mean rate over the WAKING plastic simulated time of lived days 1 and
2 (visit windows, D3 slots, rehearsal cues; sleep, its 1 s settle and every probe excluded), frozen at the end of
day 2; alpha_i = 2 r0_i x 0.020 s. Set 4 acts from lived day 3 at gain 1 in waking plastic time and gain 0 in sleep.
L0 resets sets 1 to 3 and keeps set 4; L1 is "set 4 reset to 3.0 mV" (item 5).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import circuit as C, run as R, tests as T, world as W  # noqa: E402
from cpm.circuit_d13 import D13Circuit  # noqa: E402
from a0 import guards as G, runner as A  # noqa: E402

PARAMS_FILE = ROOT / "a0" / "params_d13.json"
PARAMS_SHA256 = "ce6552a0a7a3e0b5b4c8aab14c55700855e6add85313efb78f9714526d1483d5"
D13_KEYS = {"set4_istdp": True, "istdp_eta": 0.0616, "istdp_wmin": 0.0, "istdp_wmax": 15.0, "istdp_from_day": 3,
            "istdp_sleep_gain": 0.0, "istdp_r0_days": 2, "istdp_tau_s": 0.020}
VERSION_FILES = ("cpm/circuit.py", "cpm/run.py", "cpm/encoder.py", "cpm/tests.py", "cpm/circuit_d13.py", "a0/d13.py")
OUT_ROOT = ROOT / "results" / "d13"
SET4_BOUND_MAX = 0.25                 # item 4: at most 25% of set-4 weights at 0 or at 15 mV on day 38
CA3_CUE = (0.05, 0.30)


def load_params() -> tuple[dict, str]:
    p = json.loads(PARAMS_FILE.read_text(encoding="utf-8"))
    sha = hashlib.sha256(A.canonical(p)).hexdigest()
    if sha != PARAMS_SHA256:
        raise SystemExit(f"D13 parameter file sha256 {sha} is not {PARAMS_SHA256}")
    base = {k: v for k, v in p.items() if k not in D13_KEYS}
    if base != C.default_params() or {k: p[k] for k in D13_KEYS} != D13_KEYS:
        raise SystemExit("D13 parameter file is not D4b's default_params plus the declared D13 values")
    return p, sha


def version() -> str:
    """D11 item 1 for D13: a new circuit version (the D13 code files and the D13 parameter file are in it)."""
    def fsha(f):
        return hashlib.sha256((ROOT / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    text = "".join(f"{f} {fsha(f)}\n" for f in VERSION_FILES) + f"params {PARAMS_SHA256}\n"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class D13Runner(A.A0Runner):
    """The A0 runner on the D13 circuit. With params lacking "set4_istdp" (D4b's file) everything is D4b's."""

    def __init__(self, world, params, circuit_seed, cond_name, **kw):
        super().__init__(world, params, circuit_seed, cond_name, **kw)
        self.c = D13Circuit(self.enc.n, len(W.GROUPS), params, seed=circuit_seed)     # same seed: same wiring
        self._pm = self.c.plastic > 0
        self.d13 = self.c.d13
        self.in_sleep = False
        self.cur_day = 0
        self.r0 = None
        self._wake = {}                                  # day -> [CA3 counts, ms] over waking plastic time
        self._sleep_ms = {}
        self.out["d13"] = {"daily": [], "params_sha256": None}

    # hashes include set 4 and the set points
    def state_hash(self) -> str:
        h = hashlib.sha256(super().state_hash().encode())
        if self.d13:
            for a in (self.c.w[self.c.inh4], self.c.alpha, np.array([self.c.set4_gain])):
                h.update(np.ascontiguousarray(a).tobytes())
        return h.hexdigest()

    def _run(self, ms, **kw):
        res = super()._run(ms, **kw)
        if self.d13 and kw.get("plastic") and self.plastic:
            cnt = res[0] if isinstance(res, tuple) else res
            if self.in_sleep:
                self._sleep_ms[self.cur_day] = self._sleep_ms.get(self.cur_day, 0.0) + ms
            else:
                acc = self._wake.setdefault(self.cur_day, [np.zeros(self.c.n_ca3), 0.0])
                acc[0] += cnt[slice(*self.c.sl["ca3"])]
                acc[1] += ms
        return res

    def _sleep(self, day):
        """Sleep: set-4 gain istdp_sleep_gain (0, Hengen 2016); the sleep's plastic time is not part of r0."""
        g = self.c.set4_gain
        self.in_sleep = True
        self.c.set4_gain = self.p_d13("istdp_sleep_gain")
        try:
            return super()._sleep(day)
        finally:
            self.in_sleep = False
            self.c.set4_gain = g

    def p_d13(self, k):
        return self.c.p[k]

    def _live_day(self, day, by_day):
        self.cur_day = day
        if self.d13:
            self.c.set4_gain = 1.0 if (self.plastic and day >= self.p_d13("istdp_from_day")) else 0.0
        r = super()._live_day(day, by_day)
        if self.d13 and self.plastic and day == self.p_d13("istdp_r0_days"):
            days = range(1, day + 1)
            cnt = sum(self._wake[d][0] for d in days)
            ms = sum(self._wake[d][1] for d in days)
            self.r0 = cnt / (ms / 1000.0)
            c0, c1 = self.c.sl["ca3"]
            self.c.alpha[c0:c1] = 2.0 * self.r0 * self.p_d13("istdp_tau_s")
            self.out["d13"]["r0"] = {"waking_ms_days_1_2": ms, "sleep_ms_days_1_2": sum(self._sleep_ms.get(d, 0.0)
                                                                                         for d in days),
                                     "mean_hz": float(self.r0.mean()), "frac_zero": float(np.mean(self.r0 == 0)),
                                     "quantiles_hz": np.percentile(self.r0, [5, 25, 50, 75, 95]).tolist()}
        return r

    def _freeze(self, L, fallback):
        self.c.set4_gain = 0.0
        super()._freeze(L, fallback)

    def _enter(self, name):
        if name == "L1" and self.d13:                    # item 5: L1 = set 4 reset to its start, 3.0 mV
            c = self.c
            self._held = (c.w.copy(), c.v_rest.copy())
            c.w[c.inh4] = c.w0[c.inh4]
            self.state = name
            self.expect = self.state_hash()
            return
        super()._enter(name)

    def _guard_cues(self, day):
        gp, gn = super()._guard_cues(day)
        self.out["d13"]["daily"].append(self.daily_report(day, gp))
        return gp, gn

    # ---------------------------------------------------------------- item 6 (report only)
    def daily_report(self, day, guard_place) -> dict:
        c = self.c
        out = {"day": day, "hist": {}, "below_0.05_w0": {}}
        for s in (1, 2, 3):
            m = c.plastic == s
            out["hist"][str(s)] = np.histogram(c.w[m] / c.wcap[m], bins=20, range=(0.0, 1.0))[0].tolist()
            out["below_0.05_w0"][str(s)] = int(np.sum(c.w[m] < 0.05 * c.w0[m]))
        if self.d13:
            w4 = c.w[c.inh4]
            out["hist"]["4"] = np.histogram(w4, bins=20, range=(c.p["istdp_wmin"], c.p["istdp_wmax"]))[0].tolist()
            out["below_0.05_w0"]["4"] = int(np.sum(w4 < 0.05 * c.w0[c.inh4]))
            out["set4"] = {"mean": float(w4.mean()), "sd": float(w4.std()), "min": float(w4.min()), "max": float(w4.max()),
                           "frac_at_0": float(np.mean(w4 <= c.p["istdp_wmin"])),
                           "frac_at_15": float(np.mean(w4 >= c.p["istdp_wmax"])), "n": int(len(w4))}
        c3 = c.sl["ca3"][0]
        ens = [np.asarray(e) - c3 for e in c.ev_ca3]
        allens = np.unique(np.concatenate(ens))
        other = np.setdiff1d(np.arange(c.n_ca3), allens)
        act = np.array([np.asarray(p["ca3"]) >= 1 for p in guard_place])
        oth = float(act[:, other].mean())
        out["ensemble_other_ratio"] = float(act[:, allens].mean() / oth) if oth > 0 else None
        out["per_group_ensemble_ratio"] = [float(act[:, e].mean() / oth) if oth > 0 else None for e in ens]
        if self.d13 and self.r0 is not None and day in self._wake and self._wake[day][1] > 0:
            rate = self._wake[day][0] / (self._wake[day][1] / 1000.0)
            d = rate - self.r0
            out["rate_minus_r0"] = {"mean": float(d.mean()), "sd": float(d.std()),
                                    "quantiles": np.percentile(d, [5, 25, 50, 75, 95]).tolist()}
        if self.d13:                                     # D13b, report only, no random draw
            out["per_cell"] = self.per_cell(day)
        return out

    def per_cell(self, day) -> dict:
        """D13b: per CA3 cell, its r0 (None before the end of day 2), its waking rate of the day (Hz), and per post cell
        the mean of its set-4 input weights and the number of those inputs at 0."""
        c = self.c
        c0, c1 = c.sl["ca3"]
        acc = self._wake.get(day)
        rate = (acc[0] / (acc[1] / 1000.0)).tolist() if acc and acc[1] > 0 else None
        mean4, zero4 = [], []
        for cell in range(c0, c1):
            q = c.i4_idx[c.i4_ptr[cell]:c.i4_ptr[cell + 1]]
            wq = c.w[q]
            mean4.append(float(wq.mean()) if len(wq) else None)
            zero4.append(int(np.sum(wq <= c.p["istdp_wmin"])))
        return {"r0_hz": None if self.r0 is None else self.r0.tolist(), "waking_rate_hz": rate,
                "set4_mean_per_post": mean4, "set4_inputs_at_0_per_post": zero4}

    # ---------------------------------------------------------------- lived run (smoke and decision)
    def run_lived(self, out_path: Path, days: int):
        by_day = {}
        for m in self.w["moments"]:
            by_day.setdefault(m.day, []).append(m)
        t0 = time.perf_counter()
        for day in range(1, days + 1):
            r = self._live_day(day, by_day)
            gp, gn = self._guard_cues(day)
            g1 = G.g1_day(r, gp, gn, self.c)
            g1["day"] = day
            self.out["a0"]["g1"].append(g1)
            self._day_probes(day)
            dr = self.out["d13"]["daily"][-1]
            print(json.dumps({"day": day, "sim_s": round(self.sim_s, 1), "wall_s": round(time.perf_counter() - t0, 1),
                              "ca3": round(r["ca3"], 4), "ca3i": round(r["ca3i"], 3), "cue_min": g1["ca3_cue_min"],
                              "cue_mean": round(g1["ca3_cue_mean"], 4), "ens_other": dr["ensemble_other_ratio"],
                              "set4": dr.get("set4")}), flush=True)
        self.out["sim_s"], self.out["wall_s"] = self.sim_s, time.perf_counter() - t0
        self.out["peak_rss_mb"] = R.peak_rss_mb()
        self.out["ev_ensembles"] = [(cells - self.c.sl["ca3"][0]).tolist() for cells in self.c.ev_ca3]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        tmp = out_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.out), encoding="utf-8")
        tmp.replace(out_path)
        return self.out


# ---------------------------------------------------------------- gates and decision
def rates_ok(r) -> list:
    bad = []
    for k in ("ca3", "ca1", "ev"):
        if not 0.05 <= r[k] <= 20:
            bad.append([k, r[k]])
    if not 0.02 <= r["dg"] <= 2:
        bad.append(["dg", r["dg"]])
    for k in ("dgi", "ca3i", "ca1i"):
        if not 1 <= r[k] <= 60:
            bad.append([k, r[k]])
    return bad


def smoke_gates(res) -> dict:
    """D13b smoke gate (DEVIATIONS.md D13b): (a) test 7 rates on days 3 and 4; (b) on day 4, CA3i at or under 60 Hz
    and set-4 weights at 0 or at 15 mV at or under 25%; (c) the per-cue mean on day 4 at or above the per-cue mean on
    day 2. The per-cue values of every day are reported in full, with the cues under 5% (the original D13 gate, now
    reported only; D13 stays FAILED at it)."""
    g1 = {x["day"]: x for x in res["a0"]["g1"]}
    rates = {x["day"]: x for x in res["rates"]}
    daily = {x["day"]: x for x in res["d13"]["daily"]}
    out = {"gate": "D13b", "per_cue_by_day": {d: g1[d]["ca3_cue"] for d in sorted(g1)},
           "cues_below_5pct_by_day": {d: sorted(int(k) for k, v in g1[d]["ca3_cue"].items() if v < 0.05)
                                      for d in sorted(g1)},
           "per_cue_mean_by_day": {d: g1[d]["ca3_cue_mean"] for d in sorted(g1)},
           "ensemble_other_ratio_by_day": {d: daily[d]["ensemble_other_ratio"] for d in sorted(daily)}}
    a = {d: rates_ok(rates[d]) for d in (3, 4)}
    s4 = daily[4].get("set4") or {}
    bound4 = (s4.get("frac_at_0", 0.0) + s4.get("frac_at_15", 0.0)) if s4 else None
    b = {"ca3i_day4": rates[4]["ca3i"], "set4_at_bound_day4": bound4,
         "pass": bool(rates[4]["ca3i"] <= 60.0 and bound4 is not None and bound4 <= SET4_BOUND_MAX)}
    cmean = {"day2": g1[2]["ca3_cue_mean"], "day4": g1[4]["ca3_cue_mean"]}
    cmean["pass"] = bool(cmean["day4"] >= cmean["day2"])
    out.update({"a_rates_days_3_4": {"violations": a, "pass": not a[3] and not a[4]}, "b_day4": b,
                "c_cue_mean_day4_vs_day2": cmean})
    out["pass"] = bool(out["a_rates_days_3_4"]["pass"] and b["pass"] and cmean["pass"])
    return out


def decision(res, world) -> dict:
    """D13 item 4: the frozen test 7 (days 1 to 38 and the day-38 probes, with D4b's extra test 7 items), every
    day-38 place cue's CA3 fraction inside 5 to 30%, at most 25% of set-4 weights at 0 or at 15 mV on day 38. Days 39
    to 48 reported only."""
    sys.path.insert(0, str(ROOT / "tune"))
    from tune import d4_stability as S4
    dec, p38 = S4.summary(world, res, set(range(1, 39)), {38})
    dec["per_cue_day38"] = S4.per_cue(p38)
    d38 = next((x for x in res["d13"]["daily"] if x["day"] == 38), None)
    s4 = d38.get("set4") if d38 else None
    bound = None if s4 is None else s4["frac_at_0"] + s4["frac_at_15"]
    later = set(range(39, 49))
    rep, pl = S4.summary(world, res, later, later)
    out = {"test7_days_1_38_and_day38_probes": dec, "set4_at_bound_day38": bound,
           "set4_bound_pass": bool(bound is not None and bound <= SET4_BOUND_MAX),
           "reported_only_days_39_48": {"t7": rep["t7"], "n_extra": rep["n_extra"],
                                        "per_cue_by_day": {d: S4.per_cue([p for p in pl if p["day"] == d])
                                                           for d in sorted(later) if any(p["day"] == d for p in pl)}},
           "d13_daily": res["d13"]["daily"]}
    out["decision_pass"] = bool(dec["pass"] and dec["per_cue_day38"]["ca3_per_cue_pass"] and out["set4_bound_pass"])
    return out


def busy() -> list:
    if sys.platform != "win32":
        return []
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "Get-Process -Name AION2,UnrealEditor,UE4Editor -ErrorAction SilentlyContinue"
                        " | Select-Object -ExpandProperty Name"], capture_output=True, text=True)
    return [x for x in r.stdout.split() if x]


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("smoke", "decision"):
        sp = sub.add_parser(name)
        sp.add_argument("--seed", type=int, required=True)
        sp.add_argument("--out-dir", default=None)
    a = ap.parse_args(argv)
    if busy():
        raise SystemExit(f"{busy()} running: close AION2 and Unreal first")
    A.below_normal()
    params, sha = load_params()
    v = version()
    out_dir = Path(a.out_dir) if a.out_dir else OUT_ROOT / v
    days = 4 if a.cmd == "smoke" else 48
    out = out_dir / f"{a.cmd}_w1_s{a.seed}.json"
    if out.exists():
        raise SystemExit(f"{out} exists: refusing to overwrite")
    world = W.build(1)
    run = D13Runner(world, params, a.seed, "main")
    run.out["a0"].update({"world": 1, "params_sha256": sha, "d13_version": v, "label":
                          "D13 (DEVIATIONS.md D13). Stage A0 circuit work: mechanism only, synthetic data. No recall score."})
    run.out["d13"]["params_sha256"] = sha
    res = run.run_lived(out, days)
    verdict = smoke_gates(res) if a.cmd == "smoke" else decision(res, world)
    verdict.update({"version": v, "params_sha256": sha, "seed": a.seed, "sim_s": res["sim_s"], "wall_s": res["wall_s"],
                    "peak_rss_mb": res["peak_rss_mb"], "r0": res["d13"].get("r0")})
    vf = out.with_suffix(".verdict.json")
    vf.write_text(json.dumps(verdict, indent=1, default=str), encoding="utf-8")
    key = "pass" if a.cmd == "smoke" else "decision_pass"
    print(json.dumps({"cmd": a.cmd, "seed": a.seed, key: verdict[key], "verdict_file": str(vf)}))
    return 0 if verdict[key] else 1


if __name__ == "__main__":
    sys.exit(main())
