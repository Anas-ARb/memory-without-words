"""D44 (DEVIATIONS.md D44): the settling rate clause measured on an identical daily probe block.
Block: the 24 nursery places (index 0 to 23, no events), each a weight-restored cue with 200 ms settle and 1,500 ms read,
at the end of every settling day before the day's log and advance; plasticity and package rules off (the circuit is
driven directly); per-item streams default_rng([seed, 44, i]) and ELI index 10^9 + i; every circuit attribute restored.
Clause: |r_B(k) / r_B(k - 1) - 1| < 0.05 in place of the whole-day rate change (threshold unchanged).
Outputs results/d44/.

    python -m a0.d44 checks                         # C1 to C8 (PC, gated)
    python -m a0.d44 pilot --seed 104 [--const]     # one test pilot, run to S8
    python -m a0.d44 pilots                         # 104 to 107 varied, 104 and 105 constant
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d43 as Z  # noqa: E402  (installs the D38 world loader when NEURA_WORLD_DIR is set)
from a0 import d36 as D36, pkg as K, runner as A  # noqa: E402
from cpm.circuit_d36 import D36Circuit  # noqa: E402

OUT = ROOT / "results" / "d44"
N_PLACES, SETTLE_MS, READ_MS = 24, 200.0, 1500.0
READ_S = N_PLACES * READ_MS / 1000.0
THR_RATE = 0.05


def _np_state(obj, keys=None):
    h = hashlib.sha256()
    for k in sorted(keys or vars(obj)):
        v = getattr(obj, k, None)
        if isinstance(v, np.ndarray):
            h.update(k.encode())
            h.update(np.ascontiguousarray(v).tobytes())
        elif isinstance(v, (int, float, bool, str)) or v is None:
            h.update(f"{k}={v!r}".encode())
        elif isinstance(v, np.random.Generator):
            h.update(f"{k}={v.bit_generator.state!r}".encode())
        elif isinstance(v, (list, tuple)) and all(isinstance(x, (int, float, bool, str)) for x in v):
            h.update(f"{k}={list(v)!r}".encode())
    return h.hexdigest()


class D44Runner(Z.D43Runner):
    def __init__(self, world, params, seed):
        super().__init__(world, params, seed)
        self.block_on = False
        self.block_log = {}
        self.day_extra = {}
        self.fp_equal = []
        self.det_day = None                               # C4 determinism and C5 noise floor on this day
        self.c45 = None
        self._sim0 = 0.0
        c0 = self.c.sl["ca3"][0]
        self._ens = np.zeros(self.c.sl["ca3"][1] - c0, bool)
        self._ens[np.unique(np.concatenate([np.asarray(e) for e in self.c.ev_ca3])) - c0] = True

    # ------------------------------------------------------------ the block
    def fingerprint(self):
        c = self.c
        h = hashlib.sha256(_np_state(c).encode())
        for k in ("rbar", "rstar", "rbar1", "lnH_prev"):
            v = getattr(self, k, None)
            if isinstance(v, np.ndarray):
                h.update(np.ascontiguousarray(v).tobytes())
        h.update(repr((self.sim_s, self.slow_on)).encode())
        for d, (cnt, ms) in sorted(self._wake.items()):
            h.update(np.ascontiguousarray(cnt).tobytes())
            h.update(repr(ms).encode())
        h.update(repr(self.rng.bit_generator.state).encode())
        return h.hexdigest()

    def _snap(self):
        return {k: (v.copy() if isinstance(v, np.ndarray) else copy.deepcopy(v)) for k, v in vars(self.c).items()}

    def _restore(self, snap):
        c = self.c
        for k in [k for k in vars(c) if k not in snap]:
            delattr(c, k)
        for k, v in snap.items():
            cur = getattr(c, k, None)
            if isinstance(v, np.ndarray) and isinstance(cur, np.ndarray) and cur.shape == v.shape and cur.dtype == v.dtype:
                cur[...] = v
            else:
                setattr(c, k, copy.deepcopy(v))

    def block_hash(self, stream):
        h = hashlib.sha256()
        for i in range(N_PLACES):
            h.update(json.dumps([i, i, SETTLE_MS, READ_MS, list(stream(i)), 10 ** 9 + i, [], self.c.p.get("noise_mv")],
                                default=str).encode())
            h.update(np.ascontiguousarray(self.R[i]).tobytes())
        return h.hexdigest()

    def run_block(self, stream=None):
        """Pure read: per item, from the same end-of-day state, own stream and ELI index; full restore."""
        stream = stream or (lambda i: (self.seed, 44, i))
        c = self.c
        s0, s1 = c.sl["ca3"]
        i0, i1 = c.sl["ca3i"]
        fp0 = self.fingerprint()
        snap = self._snap()
        ca3, ca3i = [], []
        s1set = np.nonzero(c.plastic == 1)[0]
        try:
            for i in range(N_PLACES):
                self._restore(snap)
                c.rng = np.random.default_rng(list(stream(i)))
                c.eli_win = 10 ** 9 + i
                c.set_place(self.R[i])
                c.set_events([])
                c.run(SETTLE_MS, plastic=False)
                n = c.run(READ_MS, plastic=False)
                n = n[0] if isinstance(n, tuple) else n
                if getattr(self, "d37", False):                    # C8: D37 C2 in block calls
                    self.d37_checks += 2
                    if np.any(c.wstep[s1set] != 0.0):
                        raise A.HarnessFault("D37: set-1 wstep is not 0 in a D44 block call")
                ca3.append(np.asarray(n[s0:s1], np.int64))
                ca3i.append(np.asarray(n[i0:i1], np.int64))
        finally:
            self._restore(snap)
        fp1 = self.fingerprint()
        ca3, ca3i = np.array(ca3), np.array(ca3i)
        tot = ca3.sum(0)
        rB = float(ca3.sum()) / (float(s1 - s0) * READ_S)
        return {"r_B": rB, "ca3i_hz": float(ca3i.sum()) / (float(i1 - i0) * READ_S),
                "ens_hz": float(tot[self._ens].sum()) / (float(self._ens.sum()) * READ_S),
                "other_hz": float(tot[~self._ens].sum()) / (float((~self._ens).sum()) * READ_S),
                "hash": self.block_hash(stream), "fp_equal": fp0 == fp1,
                "counts_ca3": ca3.tolist(), "counts_ca3i": ca3i.tolist(), "total_ca3_spikes": int(ca3.sum())}

    # ------------------------------------------------------------ hooks into the D43 settle loop
    def _live_day(self, day, by_day):
        self._sim0 = self.sim_s
        return super()._live_day(day, by_day)

    def _end_of_day(self, day, rr):
        wk = self._wake.get(day)
        waking_s = wk[1] / 1000.0 if wk else 0.0
        day_s = self.sim_s - self._sim0
        ex = {"whole_day_ca3_hz": rr["ca3"], "waking_ca3_hz": float(wk[0].mean() / waking_s) if waking_s > 0 else None,
              "waking_s": waking_s, "day_sim_s": day_s, "waking_share": waking_s / day_s if day_s > 0 else None}
        if self.block_on:
            rec = self.run_block()
            self.block_log[day] = rec
            self.fp_equal.append(rec["fp_equal"])
            ex.update({k: rec[k] for k in ("r_B", "ca3i_hz", "ens_hz", "other_hz", "hash", "fp_equal", "total_ca3_spikes")})
            if self.det_day == day:
                rep = self.run_block()
                runs = [rec["r_B"]]
                for j in range(1, 7):
                    runs.append(self.run_block(stream=lambda i, j=j: (self.seed, 44, 1, j, i))["r_B"])
                tots = [x * (self.c.sl["ca3"][1] - self.c.sl["ca3"][0]) * READ_S for x in runs]
                self.c45 = {"repeat_counts_equal": rep["counts_ca3"] == rec["counts_ca3"],
                            "repeat_fp_equal": rep["fp_equal"], "r_B_runs": runs,
                            "sd_over_mean": float(np.std(runs, ddof=1) / np.mean(runs)),
                            "fano_eff": float(np.var(tots, ddof=1) / np.mean(tots))}
        prev = self.day_extra.get(day - 1)
        if prev:
            for k in ("whole_day_ca3_hz", "waking_ca3_hz", "waking_share", "r_B"):
                if ex.get(k) is not None and prev.get(k):
                    ex[k + "_change"] = ex[k] / prev[k] - 1.0
        self.day_extra[day] = ex

    def _rate_term(self, day, rates):
        if not self.block_on:
            return super()._rate_term(day, rates)
        return abs(self.block_log[day]["r_B"] / self.block_log[day - 1]["r_B"] - 1.0)

    def extra_out(self):
        return {"block_on": self.block_on, "day_extra": {str(k): v for k, v in self.day_extra.items()},
                "block_counts": {str(k): {"ca3": v["counts_ca3"], "ca3i": v["counts_ca3i"]} for k, v in self.block_log.items()},
                "block_fp_equal_all": all(self.fp_equal) if self.fp_equal else None, "c45": self.c45}


def factory(block, det_day=None):
    def nr(world, p, seed):
        D36.RT.RouteCircuit = D36Circuit
        r = D44Runner(world, p, seed)
        r.block_on = block
        r.det_day = det_day
        return r
    return nr


def run_pilot(seed, block, const=False, full=False, maxd=None, det_day=None, tag=None):
    """a0/d43.py pilot_one with the D44 runner; output to results/d44/<tag>.json."""
    Z.new_runner = factory(block, det_day)
    Z.OUT = OUT
    Z.pilot_one(seed, const=const, full=full, maxd=maxd, tag=tag)
    return json.loads((OUT / f"{tag}.json").read_text(encoding="utf-8"))


# ---------------------------------------------------------------- C1 to C8
def _c2(_):
    return "C2", run_pilot(101, False, maxd=2, tag="c2_blockoff_s101")


def _c3(_):
    return "C3", run_pilot(101, True, maxd=3, det_day=2, tag="c3_blockon_s101")


def checks():
    t0 = time.perf_counter()
    ref = json.loads((ROOT / "results" / "d43" / "pilot_s101.json").read_text(encoding="utf-8"))
    rt = lambda x: json.loads(json.dumps(x, default=str))  # noqa: E731
    res = {"C1": {"d36": D36.check_gen()["pass"], "pkg": K.check_gen()["pass"]}}
    res["C1"]["pass"] = all(res["C1"].values())
    out = dict(lambda_job(nm) for nm in ("C2", "C3"))       # one job at a time (PC above 75% RAM)
    eq = lambda o: {k: rt(o[k][:2]) == rt(ref[k][:2]) for k in ("daily", "pkg_daily", "boundaries")}  # noqa: E731
    res["C2"] = {**eq(out["C2"]), "block_on": out["C2"]["block_on"]}
    res["C2"]["pass"] = all(v for k, v in res["C2"].items() if k != "block_on")
    o3 = out["C3"]
    res["C3"] = {**eq(o3), "fingerprint_equal_every_block": o3["block_fp_equal_all"]}
    res["C3"]["pass"] = all(res["C3"].values())
    de = o3["day_extra"]
    c45 = o3["c45"]
    res["C4"] = {"hash_S1_equals_S2": de["1"]["hash"] == de["2"]["hash"],
                 "repeat_counts_equal": c45["repeat_counts_equal"], "repeat_fp_equal": c45["repeat_fp_equal"]}
    res["C4"]["pass"] = all(res["C4"].values())
    res["C5"] = {**{k: c45[k] for k in ("r_B_runs", "sd_over_mean", "fano_eff")}, "limit": 0.0125,
                 "pass": bool(c45["sd_over_mean"] <= 0.0125)}
    n3 = 800
    rec = {d: float(np.sum(o3["block_counts"][d]["ca3"])) / (n3 * READ_S) for d in o3["block_counts"]}
    c6a = all(rec[d] == de[d]["r_B"] for d in rec)
    clause3 = abs(de["3"]["r_B"] / de["2"]["r_B"] - 1.0)
    res["C6"] = {"r_B_recomputed_equal": c6a, "clause_day3_equal_hist": clause3 == o3["hist"]["3"][2],
                 "r_B_by_day": {d: de[d]["r_B"] for d in de}}
    res["C6"]["pass"] = bool(c6a and res["C6"]["clause_day3_equal_hist"])
    h1 = {3: (0.1, 0.01, 0.01), 4: (0.01, 0.01, 0.01), 5: (0.01, 0.01, 0.01)}
    h2 = {3: (0.01, 0.01, 0.01), 4: (0.01, 0.01, 0.01)}
    h3 = {3: (0.01, 0.01, 0.01), 4: (0.01, 0.07, 0.01), 5: (0.01, 0.01, 0.01), 6: (0.01, 0.01, 0.01, 0.01)}
    h4 = {3: (0.01, 0.01, 0.01, 0.01), 4: (0.01, 0.01, 0.01, 0.01)}      # block 1%, whole-day 14% kept out of hist
    res["C7"] = {"cases": [Z.closure_v2(h1), Z.closure_v2(h2), Z.closure_v2(h3), Z.closure_v2(h4)]}
    res["C7"]["pass"] = res["C7"]["cases"] == [5, 4, 6, 4]
    res["C8"] = {"d37_c2_calls": [out["C2"]["d37_c2_calls_checked"], o3["d37_c2_calls_checked"]],
                 "pass": bool(o3["d37_c2_calls_checked"] > out["C2"]["d37_c2_calls_checked"])}
    res["wall_s"] = time.perf_counter() - t0
    res["pass"] = all(res[k]["pass"] for k in ("C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8"))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "checks.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: (v["pass"] if isinstance(v, dict) and "pass" in v else v) for k, v in res.items()}))
    return res


def lambda_job(nm):
    return {"C2": _c2, "C3": _c3}[nm](None)


def pilot_job(a):
    seed, const = a
    o = run_pilot(seed, True, const=const, full=True, tag=f"pilot{'_const' if const else ''}_s{seed}")
    return f"{seed}{'c' if const else ''}", {k: o[k] for k in ("closed_on_day", "days_run", "hist")}


def pilots(procs=6):
    jobs = [(104, False), (105, False), (106, False), (107, False), (104, True), (105, True)]
    with Pool(procs) as pool:
        res = dict(pool.map(pilot_job, jobs))
    OUT.mkdir(parents=True, exist_ok=True)
    gate = all(res[k]["closed_on_day"] is not None for k in ("104", "105"))
    (OUT / "pilots.json").write_text(json.dumps({"rows": res, "gate_104_105_close_by_S8": gate}, indent=1, default=str),
                                     encoding="utf-8")
    return gate


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("checks")
    pp = sub.add_parser("pilot")
    pp.add_argument("--seed", type=int, required=True)
    pp.add_argument("--const", action="store_true")
    ps = sub.add_parser("pilots")
    ps.add_argument("--procs", type=int, default=6)
    a = ap.parse_args(argv)
    A.below_normal()
    if a.cmd == "checks":
        return 0 if checks()["pass"] else 1
    if a.cmd == "pilot":
        pilot_job((a.seed, a.const))
        return 0
    return 0 if pilots(a.procs) else 1


if __name__ == "__main__":
    sys.exit(main())
