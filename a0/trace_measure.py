"""D12 (DEVIATIONS.md D12; audits/2026-10-31_readout_fix_plan_and_trace_measure.md section 10): a paired measure of the
weak CA3 place-to-ensemble trace in the existing A0b runs. Exploratory, post hoc. Not a recall score; it passes or
fails no A0, D10 or D11 item and changes no committed verdict.

    python -m a0.trace_measure                     # the one D12 computation (PC, one process, Below Normal)
    python -m a0.trace_measure --data-dir <dir> --out-dir <dir> --allow-overwrite     # synthetic tests only

Item 1: exactly the 50 files w{12,14,18,19,22}_s{101..105}_{main,plastoff}.json; the sha256 of each file is logged
before it is parsed; world 1, sealed/, shuffle, evoff1 and every lesion state are never opened or used. A pair is
used only if both files are "complete", froze at the same L without fallback, have identical ev_ensembles and
identical freeze-time place-probe times; otherwise it is excluded and printed. A file whose own identity (world,
circuit seed, condition) does not match its name or its partner stops the script as a harness fault.
Items 2 to 8: classes T02 / Told / N from cpm/tests.py truth() and _age_days() (bin edges of tests.t1), the world
rebuilt with the D6h hash check, (home, sleep) removed; a = ensemble cells with >= 1 spike in the 300 ms CA3 read;
Delta per pair; T over worlds then seeds; the exact two-sided sign-flip over all 2^n sign vectors, in chunks; the
hierarchical bootstrap (10,000, default_rng(20261031)) with each item's main and control values kept together.
Item 9: the wording is chosen by the declared rule and printed with the numbers filled in.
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

from cpm import tests as T, world as W  # noqa: E402

WORLDS = (12, 14, 18, 19, 22)                    # D12 item 1 (the D6h worlds)
SEEDS = (101, 102, 103, 104, 105)
CONDS = ("main", "plastoff")
DEFAULT_DATA = Path(__file__).resolve().parents[1] / ("results/a0b_cloud/results/a0b")
DEFAULT_OUT = ROOT / "results" / "a0b_trace"
BOOT_N = 10_000
BOOT_SEED = 20261031
ALPHA = 0.05
CHUNK_BITS = 20                                  # 2^20 sign vectors per chunk
BANNER = ["Stage A0. Mechanism only, synthetic data. Not a Stage A result.",
          "exploratory, post hoc (DEVIATIONS.md D12): it passes or fails no A0, D10 or D11 item."]
MDE = "minimum detectable effect stated beforehand: d_z about 0.59, about 0.19 to 0.22 cells (plan section 10.2)"
STATS = ("a", "s", "any", "ev")                   # columns of the item value matrix


class HarnessFault(RuntimeError):
    pass


# ---------------------------------------------------------------- data (item 1)
def read_logged(path: Path, log: list) -> dict:
    """sha256 of the file's bytes logged before the bytes are parsed."""
    b = path.read_bytes()
    h = hashlib.sha256(b).hexdigest()
    log.append({"file": path.name, "sha256": h, "bytes": len(b)})
    print(f"sha256 {h}  {path.name}", flush=True)
    return json.loads(b.decode("utf-8"))


def identity(res: dict, world: int, seed: int, cond: str) -> list:
    a0 = res.get("a0", {})
    bad = []
    if a0.get("world") is not None and a0.get("world") != world:
        bad.append(f"a0.world {a0.get('world')} != {world}")
    if res.get("seed") is not None and res.get("seed") != world:
        bad.append(f"seed (world) {res.get('seed')} != {world}")
    cs = res.get("circuit_seed", a0.get("circuit_seed"))
    if cs != seed:
        bad.append(f"circuit_seed {cs} != {seed}")
    if a0.get("cond_name") != cond:
        bad.append(f"cond_name {a0.get('cond_name')} != {cond}")
    return bad


def place_probes(res: dict) -> list:
    return [p for p in res["probes"] if p.get("tag") == "place" and p.get("state") == "intact"
            and p.get("place") is not None and 0 <= p["place"] < 24]


def pair_items(main: dict, ctrl: dict, world: dict) -> dict:
    """Items 2 and 3: per (place, group), the class and the main and control values (a, s, any, event-group rate)."""
    tr = T.truth(world)
    ens = [np.asarray(e, int) for e in main["ev_ensembles"]]
    pm = {p["place"]: p for p in place_probes(main)}
    pc = {p["place"]: p for p in place_probes(ctrl)}
    rows = {"T02": [], "Told": [], "N": []}
    for pl in sorted(pm):
        a_, b_ = pm[pl], pc[pl]
        ca3m, ca3c = np.asarray(a_["ca3"]), np.asarray(b_["ca3"])
        for g in range(len(W.GROUPS)):
            if T.unscored(world, pl, g):                          # (home, sleep), D6d and D7
                continue
            age = T._age_days(tr, pl, g, a_["t"])
            if age is None:
                cls = "N"
            elif 0 <= age <= 2:                                   # tests.t1 bin "0-2": 0 <= age <= 2
                cls = "T02"
            else:
                cls = "Told"
            vm = [int(np.sum(ca3m[ens[g]] >= 1)), int(np.sum(ca3m[ens[g]])), 0, float(a_["ev_hz"][g])]
            vc = [int(np.sum(ca3c[ens[g]] >= 1)), int(np.sum(ca3c[ens[g]])), 0, float(b_["ev_hz"][g])]
            vm[2], vc[2] = int(vm[0] >= 1), int(vc[0] >= 1)
            rows[cls].append((vm, vc))
    return {k: (np.array([r[0] for r in v], float).reshape(-1, 4), np.array([r[1] for r in v], float).reshape(-1, 4))
            for k, v in rows.items()}


def load_pairs(data_dir: Path, log: list) -> tuple:
    from a0.worlds import check_hash
    pairs, excluded = {}, []
    for w in WORLDS:
        world = W.build(w)
        check_hash(w, world)                                      # D6h item 9 (SystemExit on mismatch)
        for s in SEEDS:
            files = {c: data_dir / f"w{w}_s{s}_{c}.json" for c in CONDS}
            missing = [str(f.name) for f in files.values() if not f.exists()]
            if missing:
                excluded.append({"world": w, "seed": s, "reason": f"missing {missing}"})
                print(f"EXCLUDED w{w} s{s}: missing {missing}", flush=True)
                continue
            res = {c: read_logged(f, log) for c, f in files.items()}
            for c in CONDS:
                bad = identity(res[c], w, s, c)
                if bad:
                    raise HarnessFault(f"identity mismatch in {files[c].name}: {bad}")
            reasons = []
            for c in CONDS:
                a0 = res[c]["a0"]
                if a0.get("status") != "complete":
                    reasons.append(f"{c} status {a0.get('status')}")
                if a0.get("freeze", {}).get("fallback"):
                    reasons.append(f"{c} froze by fallback")
            Lm, Lc = res["main"]["a0"].get("freeze", {}).get("L"), res["plastoff"]["a0"].get("freeze", {}).get("L")
            if Lm is None or Lm != Lc:
                reasons.append(f"L main {Lm} control {Lc}")
            if res["main"].get("ev_ensembles") != res["plastoff"].get("ev_ensembles"):
                reasons.append("ev_ensembles differ")
            tm = {p["place"]: p["t"] for p in place_probes(res["main"])}
            tc = {p["place"]: p["t"] for p in place_probes(res["plastoff"])}
            if tm != tc or len(tm) != 24:
                reasons.append(f"freeze-time place probes differ or not 24 ({len(tm)}, {len(tc)})")
            if reasons:
                excluded.append({"world": w, "seed": s, "reason": "; ".join(reasons)})
                print(f"EXCLUDED w{w} s{s}: {'; '.join(reasons)}", flush=True)
                continue
            items = pair_items(res["main"], res["plastoff"], world)
            if len(items["T02"][0]) == 0 or len(items["N"][0]) == 0:
                excluded.append({"world": w, "seed": s, "reason": "no T02 or no N item"})
                print(f"EXCLUDED w{w} s{s}: no T02 or no N item", flush=True)
                continue
            pairs[(w, s)] = items
            del res
    return pairs, excluded


# ---------------------------------------------------------------- statistics (items 4 to 8)
def pair_stats(it: dict, idx: dict | None = None) -> dict:
    """Per-pair values for every reported statistic; idx gives resampled row indices per class (bootstrap)."""
    def sel(cls):
        m, c = it[cls]
        if idx is not None and cls in idx:
            m, c = m[idx[cls]], c[idx[cls]]
        return m, c
    mT, cT = sel("T02")
    mN, cN = sel("N")
    mO, cO = sel("Told")
    out = {}
    dT, dN = (mT - cT).mean(0), (mN - cN).mean(0)
    for j, k in enumerate(STATS):
        out[f"delta_{k}"] = float(dT[j] - dN[j])
    out["main_only_a"] = float(mT[:, 0].mean() - mN[:, 0].mean())
    out["control_only_a"] = float(cT[:, 0].mean() - cN[:, 0].mean())
    if len(mO):
        dO = (mO - cO).mean(0)
        for j, k in enumerate(STATS):
            out[f"told_vs_n_{k}"] = float(dO[j] - dN[j])
    else:
        for k in STATS:
            out[f"told_vs_n_{k}"] = None
    return out


def weights(keys: list) -> np.ndarray:
    """T = mean over worlds of the mean over each world's seeds: weight 1 / (n_worlds x n_seeds of that world)."""
    worlds = sorted({w for w, _ in keys})
    n_s = {w: sum(1 for x, _ in keys if x == w) for w in worlds}
    return np.array([1.0 / (len(worlds) * n_s[w]) for w, _ in keys])


def agg(keys: list, vals: dict):
    """Mean over worlds of the mean over seeds; None values are left out of their world (Told may be empty)."""
    by = {}
    for k in keys:
        v = vals[k]
        if v is not None:
            by.setdefault(k[0], []).append(v)
    return float(np.mean([np.mean(v) for v in by.values()])) if by else None


def exact_signflip(delta: np.ndarray, w: np.ndarray, chunk_bits: int = CHUNK_BITS) -> dict:
    """Item 6: all 2^n sign vectors, T* = sum_i w_i e_i Delta_i, p = #(|T*| >= |T|) / 2^n. Enumerated in chunks of
    2^chunk_bits vectors; each chunk's sums are built exactly from two lookup tables (low and high bits of the
    vector index), so every one of the 2^n vectors is evaluated."""
    c = np.asarray(w, float) * np.asarray(delta, float)
    n = len(c)
    t = float(c.sum())
    tol = 1e-12 * max(1.0, abs(t), float(np.abs(c).sum()))
    lo_bits = min(n, chunk_bits)
    hi_bits = n - lo_bits

    def table(cs):
        t_ = np.zeros(1)
        for ci in cs:                                              # every sign pattern of these entries, by doubling
            t_ = np.concatenate([t_ - ci, t_ + ci])
        return t_
    low = table(c[:lo_bits])
    high_c = c[lo_bits:]
    count = 0
    for h in range(2 ** hi_bits):                                  # one chunk of 2^lo_bits vectors per h
        hb = ((h >> np.arange(hi_bits)) & 1) * 2 - 1 if hi_bits else np.zeros(0)
        tot = low + float(np.dot(hb, high_c))
        count += int(np.sum(np.abs(tot) >= abs(t) - tol))
    total = 2 ** n
    return {"T": t, "p": count / total, "count": count, "n_vectors": total, "n_pairs": n,
            "n_chunks": 2 ** hi_bits, "chunk_size": 2 ** lo_bits}


def bootstrap(pairs: dict, keys: list, n: int = BOOT_N, seed: int = BOOT_SEED) -> dict:
    """Item 7: worlds with replacement, then seeds within each world with replacement, then within each pair the T02
    items and the N items with replacement (Told items too, descriptive, drawn after N); each item keeps its main and
    control values together. Every statistic of pair_stats is aggregated over the same resample."""
    rng = np.random.default_rng(seed)
    worlds = sorted({w for w, _ in keys})
    seeds_of = {w: [k for k in keys if k[0] == w] for w in worlds}
    names = list(pair_stats(pairs[keys[0]]).keys())
    out = {k: np.full(n, np.nan) for k in names}
    for b in range(n):
        ws = rng.integers(0, len(worlds), len(worlds))
        wvals = {k: [] for k in names}
        for wi in ws:
            ks = seeds_of[worlds[wi]]
            si = rng.integers(0, len(ks), len(ks))
            svals = {k: [] for k in names}
            for j in si:
                it = pairs[ks[j]]
                idx = {"T02": rng.integers(0, len(it["T02"][0]), len(it["T02"][0])),
                       "N": rng.integers(0, len(it["N"][0]), len(it["N"][0]))}
                if len(it["Told"][0]):
                    idx["Told"] = rng.integers(0, len(it["Told"][0]), len(it["Told"][0]))
                ps = pair_stats(it, idx)
                for k in names:
                    if ps[k] is not None:
                        svals[k].append(ps[k])
            for k in names:
                if svals[k]:
                    wvals[k].append(np.mean(svals[k]))
        for k in names:
            if wvals[k]:
                out[k][b] = np.mean(wvals[k])
    return {k: [float(np.nanpercentile(v, 2.5)), float(np.nanpercentile(v, 97.5))] for k, v in out.items()}


def wording(T_, ci, p, n_pairs, n_worlds) -> dict:
    """Item 9, the declared sentences with the numbers filled in."""
    excl0 = ci[0] > 0 or ci[1] < 0
    nums = f"T = {T_:.3f} of 12 cells, 95% interval [{ci[0]:.3f}, {ci[1]:.3f}], exact sign-flip p = {p:.4g}"
    if p < ALPHA and excl0 and T_ > 0:
        rule = "p < 0.05, the interval excludes 0 and T > 0"
        text = ("Exploratory, post hoc: in A0b, a place cue at the freeze activated more cells of the CA3 ensembles of "
                "events that happened at that place in the last 0 to 2 lived days than of ensembles of events never "
                f"there, relative to the plasticity-off control ({nums}, {n_pairs} pairs, {n_worlds} worlds). The fixed "
                "readouts did not carry this difference to the event cells or to CA1. It is a weak stored bias in CA3, "
                "not recall, and it passes no A0 test.")
    elif p < ALPHA and excl0 and T_ < 0:
        rule = "p < 0.05 and T < 0 (the same form, the opposite direction, reported as found)"
        text = ("Exploratory, post hoc: in A0b, a place cue at the freeze activated fewer cells of the CA3 ensembles of "
                "events that happened at that place in the last 0 to 2 lived days than of ensembles of events never "
                f"there, relative to the plasticity-off control ({nums}, {n_pairs} pairs, {n_worlds} worlds). The fixed "
                "readouts did not carry this difference to the event cells or to CA1. It is a weak stored bias in CA3, "
                "not recall, and it passes no A0 test.")
    else:
        rule = "p >= 0.05 or the interval includes 0"
        text = ("Exploratory, post hoc: the pooled difference reported in the diagnosis did not hold under per-run "
                f"pairing with the plasticity-off control ({nums}). By this measure A0b shows no reliable stored "
                "place-to-ensemble bias in CA3.")
    return {"rule": rule, "text": text}


def analyse(pairs: dict, excluded: list, boot_n: int = BOOT_N) -> dict:
    keys = sorted(pairs)
    if not keys:
        raise HarnessFault("no usable pair")
    per = {k: pair_stats(pairs[k]) for k in keys}
    delta = np.array([per[k]["delta_a"] for k in keys])
    w = weights(keys)
    T_ = float(np.dot(w, delta))
    sf = exact_signflip(delta, w)
    if abs(sf["T"] - T_) > 1e-12:
        raise HarnessFault("sign-flip T differs from T")
    ci = bootstrap(pairs, keys, boot_n)
    worlds = sorted({x for x, _ in keys})
    world_val = {x: float(np.mean([per[k]["delta_a"] for k in keys if k[0] == x])) for x in worlds}
    loo = {}
    for x in worlds:
        kk = [k for k in keys if k[0] != x]
        loo[str(x)] = float(np.dot(weights(kk), np.array([per[k]["delta_a"] for k in kk]))) if kk else None
    sd = float(np.std(delta, ddof=1)) if len(delta) > 1 else None
    names = list(per[keys[0]].keys())
    est = {k: agg(keys, {kk: per[kk][k] for kk in keys}) for k in names}
    out = {"banner": BANNER, "declared": "DEVIATIONS.md D12", "n_pairs": len(keys), "n_worlds": len(worlds),
           "excluded": excluded,
           "T_cells": T_, "T_over_12": T_ / 12.0, "ci95_cells": ci["delta_a"],
           "ci95_over_12": [ci["delta_a"][0] / 12.0, ci["delta_a"][1] / 12.0],
           "p_exact_signflip": sf["p"], "signflip": sf,
           "main_only_T02_minus_N": {"T": est["main_only_a"], "ci95": ci["main_only_a"]},
           "control_only_T02_minus_N": {"T": est["control_only_a"], "ci95": ci["control_only_a"]},
           "d_z": (float(np.mean(delta)) / sd) if sd else None, "mean_delta_over_pairs": float(np.mean(delta)),
           "sd_delta_over_pairs": sd,
           "n_pairs_positive": int(np.sum(delta > 0)), "n_worlds_positive": int(sum(v > 0 for v in world_val.values())),
           "world_values": {str(k): v for k, v in world_val.items()}, "leave_one_world_out_T": loo,
           "item_counts": {f"w{k[0]}_s{k[1]}": {c: int(len(pairs[k][c][0])) for c in ("T02", "Told", "N")} for k in keys},
           "per_pair_delta_a": {f"w{k[0]}_s{k[1]}": per[k]["delta_a"] for k in keys},
           "descriptive_no_p": {
               "s_summed_spikes": {"T": est["delta_s"], "ci95": ci["delta_s"]},
               "any_cell_active": {"T": est["delta_any"], "ci95": ci["delta_any"]},
               "told_vs_n_a": {"T": est["told_vs_n_a"], "ci95": ci["told_vs_n_a"]},
               "told_vs_n_s": {"T": est["told_vs_n_s"], "ci95": ci["told_vs_n_s"]},
               "told_vs_n_any": {"T": est["told_vs_n_any"], "ci95": ci["told_vs_n_any"]},
               "event_group_rate_hz": {"T": est["delta_ev"], "ci95": ci["delta_ev"]},
               "told_vs_n_event_group_rate_hz": {"T": est["told_vs_n_ev"], "ci95": ci["told_vs_n_ev"]}},
           "mde": MDE, "bootstrap": {"n": boot_n, "seed": BOOT_SEED}}
    out["wording"] = wording(T_, ci["delta_a"], sf["p"], len(keys), len(worlds))
    return out


def to_md(r: dict, inputs: list) -> str:
    f = lambda v: "n/a" if v is None else f"{v:.4f}"  # noqa: E731
    ci = lambda c: f"[{f(c[0])}, {f(c[1])}]"  # noqa: E731
    L = ["# D12: paired measure of the weak CA3 place-to-ensemble trace in A0b", ""] + [f"_{b}_" for b in BANNER] + [""]
    L += ["| Quantity | Value | 95% interval |", "|---|---|---|",
          f"| T (ensemble cells, of 12) | {f(r['T_cells'])} | {ci(r['ci95_cells'])} |",
          f"| T / 12 | {f(r['T_over_12'])} | {ci(r['ci95_over_12'])} |",
          f"| exact two-sided sign-flip p ({r['signflip']['n_vectors']:,} sign vectors) | {r['p_exact_signflip']:.6g} | |",
          f"| main only, T02 minus N | {f(r['main_only_T02_minus_N']['T'])} | {ci(r['main_only_T02_minus_N']['ci95'])} |",
          f"| control only, T02 minus N | {f(r['control_only_T02_minus_N']['T'])} | "
          f"{ci(r['control_only_T02_minus_N']['ci95'])} |",
          f"| d_z (mean / SD of Delta over pairs) | {f(r['d_z'])} | |",
          f"| pairs used / with Delta > 0 | {r['n_pairs']} / {r['n_pairs_positive']} | |",
          f"| worlds / with a positive value | {r['n_worlds']} / {r['n_worlds_positive']} | |", "",
          f"_{BANNER[0]}_ _{BANNER[1]}_", "", "| Left-out world | T |", "|---|---|"]
    L += [f"| {k} | {f(v)} |" for k, v in r["leave_one_world_out_T"].items()]
    L += ["", f"_{BANNER[0]}_ _{BANNER[1]}_", "", "Descriptive only (intervals, no p):", "",
          "| Quantity | Value | 95% interval |", "|---|---|---|"]
    L += [f"| {k} | {f(v['T'])} | {ci(v['ci95'])} |" for k, v in r["descriptive_no_p"].items()]
    L += ["", f"_{BANNER[0]}_ _{BANNER[1]}_", "", "| Pair | T02 | Told | N | Delta (cells) |", "|---|---|---|---|---|"]
    L += [f"| {k} | {c['T02']} | {c['Told']} | {c['N']} | {f(r['per_pair_delta_a'][k])} |"
          for k, c in r["item_counts"].items()]
    L += ["", f"_{BANNER[0]}_ _{BANNER[1]}_", "", "Excluded pairs: " + (json.dumps(r["excluded"]) if r["excluded"] else "none"),
          "", r["mde"] + ".", "", f"Wording rule applied (D12 item 9): {r['wording']['rule']}.", "",
          "> " + r["wording"]["text"], "", "Input files (sha256 logged before each was read):", ""]
    L += [f"- {x['file']}: {x['sha256']}" for x in inputs]
    L += ["", "The neuro-auditor reviews this output before any statement is written."]
    return "\n".join(L) + "\n"


def aion2_running() -> bool:
    if sys.platform != "win32":
        return False
    r = subprocess.run(["powershell", "-NoProfile", "-Command",
                        "(Get-Process -Name AION2 -ErrorAction SilentlyContinue | Measure-Object).Count"],
                       capture_output=True, text=True)
    return r.stdout.strip() not in ("", "0")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=str(DEFAULT_DATA))
    ap.add_argument("--out-dir", default=str(DEFAULT_OUT))
    ap.add_argument("--allow-overwrite", action="store_true", help="synthetic tests only")
    a = ap.parse_args(argv)
    from a0.worlds import a0_worlds
    if tuple(a0_worlds()) != WORLDS:
        raise SystemExit(f"D6h worlds {a0_worlds()} differ from D12's {WORLDS}")
    data, out = Path(a.data_dir), Path(a.out_dir)
    if any(part == "sealed" for part in data.parts):
        raise SystemExit("D12 item 1: nothing in sealed/ is used")
    if aion2_running():
        raise SystemExit("AION2 is running: no study computation (owner rule)")
    from a0.runner import below_normal
    below_normal()
    out.mkdir(parents=True, exist_ok=True)
    jf, mf = out / "trace_measure.json", out / "trace_measure.md"
    if (jf.exists() or mf.exists()) and not a.allow_overwrite:
        raise SystemExit(f"{out} already holds the D12 output: it is computed once (D12)")
    me = hashlib.sha256((ROOT / "a0" / "trace_measure.py").read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    print(f"a0/trace_measure.py sha256 (LF) {me}", flush=True)
    t0 = time.time()
    log = []
    try:
        pairs, excluded = load_pairs(data, log)
        res = analyse(pairs, excluded)
    except HarnessFault as e:
        (out / "trace_measure_FAULT.txt").write_text(f"HARNESS FAULT: {e}\n", encoding="utf-8")
        print(f"HARNESS FAULT: {e}", flush=True)
        return 3
    res.update({"script_sha256_lf": me, "data_dir": str(data), "inputs": log, "wall_s": round(time.time() - t0, 1)})
    jf.write_text(json.dumps(res, indent=1), encoding="utf-8")
    mf.write_text(to_md(res, log), encoding="utf-8")
    shas = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (jf, mf)}
    (out / "trace_measure.sha256").write_text("".join(f"{v}  {k}\n" for k, v in shas.items()), encoding="utf-8")
    for k, v in shas.items():
        print(f"output sha256 {v}  {k}", flush=True)
    print(f"T = {res['T_cells']:.4f} cells, 95% interval {res['ci95_cells']}, exact p = {res['p_exact_signflip']:.6g}, "
          f"{res['n_pairs']} pairs, {res['n_worlds']} worlds")
    print(res["wording"]["text"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
