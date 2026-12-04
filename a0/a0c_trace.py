"""A0c items 6 to 9: D12's measure applied unchanged to A0c. Exploratory; no recall score (D11).

    python -m a0.a0c_trace --a0c-dir results/a0c --a0b-dir <A0b folder>            # the one A0c computation
    python -m a0.a0c_trace --repro --a0b-dir <A0b folder> --out-dir <scratch>       # item 6 reproduction check

a0/trace_measure.py (287daf5, sha256 88d5b7e0...4f84) is imported, not copied: read_logged, identity, place_probes,
pair_items, pair_stats, weights, agg, exact_signflip, bootstrap, analyse and wording are its own. The only
differences (item 6): main files from the A0c folder, control files from the A0b folder (3a hashes checked against
D12's log), a pair enters only if its main intact state passes G2, and the item 7 and 9 additions. A1 to A3 are
computed on the same bootstrap resamples: pair_stats is extended with them for the run (the resample draws do not
depend on which statistics are computed).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import world as W  # noqa: E402
from a0 import trace_measure as TM  # noqa: E402

VERSION = "80c1c1fa44d820842d13d451916d834f78c1cfe545e550807dfb4360df584a1e"
TM_SHA = "88d5b7e0fa557d71cfbe8c9195b40a5e86603d5aeac9f991a7087e4443e75f84"
D12_JSON = ROOT / "results" / "a0b_trace" / "trace_measure.json"
OUT = ROOT / "results" / "a0c_trace"
BANNER = ["Stage A0. Mechanism only, synthetic data. Not a Stage A result.",
          "exploratory (A0c; measure declared in D12 and declared for A0c before the run)"]
REPRO = {"T": 0.3396, "p_count": 162, "ci": (0.174, 0.506), "main_only": 0.3150, "control_only": -0.0246}
BANNED = ("recall", "remembers", "retrieval", "memory of the event", "learned what happened where", "fixes",
          "restores")


def g2_intact(world, res) -> tuple:
    """Main intact state G2 (A0b item 2 band), from the frozen scorer's guards(); no recall is read."""
    from a0 import score as SC
    g = SC.guards(world, res)
    st = g["g2"].get("intact")
    return (bool(st and st["pass"]), {"g1_pass_days": g["g1_pass_days"], "g2": {k: v["pass"] for k, v in g["g2"].items()},
                                      "cue_mean": {k: v["ca3_cue_mean"] for k, v in g["g2"].items()}})


def ens_other(res) -> dict:
    """Truth-free ensemble/other participation ratio per state (24 place cues)."""
    ens = [np.asarray(e) for e in res["ev_ensembles"]]
    allens = np.unique(np.concatenate(ens))
    other = np.setdiff1d(np.arange(800), allens)
    out = {}
    for st in res["a0"].get("states", []):
        act = np.array([np.asarray(p["ca3"]) >= 1 for p in res["probes"] if p.get("state") == st
                        and p["tag"] == "place" and p["place"] is not None and p["place"] < 24])
        if len(act):
            o = act[:, other].mean()
            out[st] = float(act[:, allens].mean() / o) if o > 0 else None
    return out


def load_pairs(a0c: Path, a0b: Path, repro: bool, log: list, g2_fn=g2_intact):
    from a0.worlds import check_hash
    logged = {x["file"]: x["sha256"] for x in json.loads(D12_JSON.read_text(encoding="utf-8"))["inputs"]} \
        if D12_JSON.exists() else {}
    pairs, excluded, g2_failed, runs = {}, [], {}, {}
    main_dir = a0b if repro else a0c
    for w in TM.WORLDS:
        world = W.build(w)
        check_hash(w, world)
        for s in TM.SEEDS:
            fm, fc = main_dir / f"w{w}_s{s}_main.json", a0b / f"w{w}_s{s}_plastoff.json"
            if not fm.exists() or not fc.exists():
                excluded.append({"world": w, "seed": s, "reason": "missing file"})
                print(f"EXCLUDED w{w} s{s}: missing file", flush=True)
                continue
            m, c = TM.read_logged(fm, log), TM.read_logged(fc, log)
            if logged and log[-1]["sha256"] != logged.get(fc.name):
                raise TM.HarnessFault(f"A0c item 3a: {fc.name} differs from the sha256 D12 logged")
            for res, cond in ((m, "main"), (c, "plastoff")):
                bad = TM.identity(res, w, s, cond)
                if bad:
                    raise TM.HarnessFault(f"identity mismatch w{w} s{s} {cond}: {bad}")
            if not repro and m["a0"].get("d13_version") != VERSION:
                raise TM.HarnessFault(f"A0c item 1: w{w} s{s} main is not circuit version 80c1c1fa")
            reasons = []
            for res, cond in ((m, "main"), (c, "plastoff")):
                if res["a0"].get("status") != "complete":
                    reasons.append(f"{cond} status {res['a0'].get('status')}")
                if res["a0"].get("freeze", {}).get("fallback"):
                    reasons.append(f"{cond} froze by fallback")
            Lm, Lc = m["a0"].get("freeze", {}).get("L"), c["a0"].get("freeze", {}).get("L")
            if Lm is None or Lm != Lc:
                reasons.append(f"L main {Lm} control {Lc}")
            if m.get("ev_ensembles") != c.get("ev_ensembles"):
                reasons.append("ev_ensembles differ")
            tm = {p["place"]: p["t"] for p in TM.place_probes(m)}
            tc = {p["place"]: p["t"] for p in TM.place_probes(c)}
            if tm != tc or len(tm) != 24:
                reasons.append("freeze-time place probes differ or not 24")
            if reasons:
                excluded.append({"world": w, "seed": s, "reason": "; ".join(reasons)})
                print(f"EXCLUDED w{w} s{s}: {'; '.join(reasons)}", flush=True)
                continue
            ok, ginfo = g2_fn(world, m)
            runs[f"w{w}_s{s}"] = {**ginfo, "ensemble_other_by_state": ens_other(m)}
            items = TM.pair_items(m, c, world)
            if not ok:
                g2_failed[(w, s)] = items
                excluded.append({"world": w, "seed": s, "reason": "main intact G2 failed (A0c item 6)"})
                print(f"EXCLUDED w{w} s{s}: main intact G2 failed", flush=True)
                continue
            pairs[(w, s)] = items
            del m, c
    return pairs, excluded, g2_failed, runs


def extended_stats(it, idx=None, _base=TM.pair_stats):
    """D12's pair_stats plus A1 = main T02 - control N, A2 = main T02 - control T02, A3 = main N - control N (cells)."""
    out = _base(it, idx)
    def sel(cls):
        m, c = it[cls]
        if idx is not None and cls in idx:
            m, c = m[idx[cls]], c[idx[cls]]
        return m[:, 0], c[:, 0]
    mT, cT = sel("T02")
    mN, cN = sel("N")
    out.update({"A1": float(mT.mean() - cN.mean()), "A2": float(mT.mean() - cT.mean()), "A3": float(mN.mean() - cN.mean())})
    return out


def interval_form(name, v, ci, absolute=False) -> str:
    if absolute and name == "A1":
        if ci[0] > 0:
            return ("In absolute terms, place cues at recent true pairs activated more ensemble cells in the A0c main "
                    "runs than at never-true pairs in the plasticity-off control (A1 = "
                    f"{v:.3f} [{ci[0]:.3f}, {ci[1]:.3f}]).")
        if ci[1] < 0:
            return ("In absolute terms, the main runs activated fewer ensemble cells at recent true pairs than the "
                    f"control did at never-true pairs (A1 = {v:.3f} [{ci[0]:.3f}, {ci[1]:.3f}]), so the difference is "
                    "a smaller loss, not activity above the control.")
        return ("In absolute terms, main true-pair activation was not distinguishable from the control's never-true "
                f"level (A1 = {v:.3f} [{ci[0]:.3f}, {ci[1]:.3f}]).")
    side = "wholly above 0" if ci[0] > 0 else ("wholly below 0" if ci[1] < 0 else "includes 0")
    return f"{name} = {v:.3f} [{ci[0]:.3f}, {ci[1]:.3f}] (interval {side})."


def a0c_wording(d12_text: str) -> str:
    """Item 9: D12's sentence with "in A0b", "the plasticity-off control" and "Exploratory, post hoc" replaced.
    Builder's reading: the "did not hold" sentence names A0b as "By this measure A0b"; it is replaced the same way."""
    t = d12_text.replace("Exploratory, post hoc", "Exploratory")
    t = t.replace("in A0b", "in A0c (D13, circuit version 80c1c1fa)")
    t = t.replace("By this measure A0b", "By this measure A0c (D13, circuit version 80c1c1fa)")
    t = t.replace("the plasticity-off control", "the plasticity-off control (the A0b control runs, verified identical "
                                                "under 80c1c1fa, A0c item 3)")
    return t


def compute(pairs, excluded, g2_failed, runs, boot_n=TM.BOOT_N) -> dict:
    captured = {}
    real_boot = TM.bootstrap

    def boot(p, k, n=boot_n, seed=TM.BOOT_SEED):
        captured.update(real_boot(p, k, n, seed))
        return captured
    TM.pair_stats, TM.bootstrap = extended_stats, boot
    try:
        res = TM.analyse(pairs, excluded, boot_n)
        keys = sorted(pairs)
        per = {k: extended_stats(pairs[k]) for k in keys}
        est = {a: TM.agg(keys, {k: per[k][a] for k in keys}) for a in ("A1", "A2", "A3")}
    finally:
        TM.pair_stats, TM.bootstrap = extended_stats.__defaults__[1], real_boot
    if g2_failed:
        allp = {**pairs, **g2_failed}
        ka = sorted(allp)
        d = np.array([TM.pair_stats(allp[k])["delta_a"] for k in ka])
        res["sensitivity_T_with_g2_excluded_pairs"] = float(np.dot(TM.weights(ka), d))
    res["A"] = {a: {"T": est[a], "ci95": captured[a]} for a in ("A1", "A2", "A3")}
    res["per_pair_A"] = {f"w{k[0]}_s{k[1]}": {a: per[k][a] for a in ("A1", "A2", "A3")} for k in keys}
    res["wording_a0c"] = a0c_wording(res["wording"]["text"])
    res["A1_sentence"] = interval_form("A1", est["A1"], captured["A1"], absolute=True)
    res["A2_line"] = interval_form("A2", est["A2"], captured["A2"])
    res["A3_line"] = interval_form("A3", est["A3"], captured["A3"])
    res["banner"] = BANNER
    res["runs"] = runs
    if D12_JSON.exists():
        t12 = json.loads(D12_JSON.read_text(encoding="utf-8"))["T_cells"]
        res["T_a0c_minus_T_a0b_descriptive"] = res["T_cells"] - t12
    return res


def to_md(r) -> str:
    f = lambda v: "n/a" if v is None else f"{v:.4f}"  # noqa: E731
    L = ["# A0c: D12's trace measure on D13 (circuit version 80c1c1fa)", ""] + [f"_{b}_" for b in BANNER] + [""]
    L += ["| Quantity | Value | 95% interval |", "|---|---|---|",
          f"| T (cells of 12) | {f(r['T_cells'])} | [{f(r['ci95_cells'][0])}, {f(r['ci95_cells'][1])}] |",
          f"| exact sign-flip p | {r['p_exact_signflip']:.6g} ({r['signflip']['count']} of {r['signflip']['n_vectors']}) | |",
          f"| main only (T02 - N) | {f(r['main_only_T02_minus_N']['T'])} | {r['main_only_T02_minus_N']['ci95']} |",
          f"| control only (T02 - N) | {f(r['control_only_T02_minus_N']['T'])} | {r['control_only_T02_minus_N']['ci95']} |"]
    L += [f"| {a} | {f(v['T'])} | [{f(v['ci95'][0])}, {f(v['ci95'][1])}] |" for a, v in r["A"].items()]
    L += [f"| pairs / worlds | {r['n_pairs']} / {r['n_worlds']} | |", "", f"_{BANNER[0]}_ _{BANNER[1]}_", "",
          "Excluded: " + (json.dumps(r["excluded"]) if r["excluded"] else "none"), ""]
    if "sensitivity_T_with_g2_excluded_pairs" in r:
        L += [f"Sensitivity: T with the G2-excluded pairs included = {f(r['sensitivity_T_with_g2_excluded_pairs'])}.", ""]
    if "T_a0c_minus_T_a0b_descriptive" in r:
        L += [f"T(A0c) minus T(A0b), descriptive only: {f(r['T_a0c_minus_T_a0b_descriptive'])}.", ""]
    L += ["> " + r["wording_a0c"], "", "> " + r["A1_sentence"], "", r["A2_line"], "", r["A3_line"], "",
          "The neuro-auditor reviews this output before any statement is written."]
    return "\n".join(L) + "\n"


def banned_outside(md: str, r: dict) -> list:
    body = md.replace(r["wording_a0c"], "").replace(r["A1_sentence"], "").lower()
    return [b for b in BANNED if b in body]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--a0c-dir", default=str(ROOT / "results" / "a0c"))
    ap.add_argument("--a0b-dir", required=True)
    ap.add_argument("--out-dir", default=str(OUT))
    ap.add_argument("--repro", action="store_true", help="item 6 reproduction on the A0b files (build check)")
    ap.add_argument("--allow-overwrite", action="store_true", help="tests and the reproduction only")
    a = ap.parse_args(argv)
    me = hashlib.sha256((ROOT / "a0" / "trace_measure.py").read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    if me != TM_SHA:
        raise SystemExit(f"a0/trace_measure.py is not 287daf5's ({me[:12]})")
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    jf = out / "a0c_trace.json"
    if jf.exists() and not (a.allow_overwrite or a.repro):
        raise SystemExit(f"{jf} exists: computed once")
    from a0.runner import below_normal
    below_normal()
    log = []
    try:
        pairs, excluded, g2f, runs = load_pairs(Path(a.a0c_dir), Path(a.a0b_dir), a.repro, log)
        r = compute(pairs, excluded, g2f, runs)
    except TM.HarnessFault as e:
        (out / "a0c_trace_FAULT.txt").write_text(f"HARNESS FAULT: {e}\n", encoding="utf-8")
        print(f"HARNESS FAULT: {e}")
        return 3
    r.update({"inputs": log, "trace_measure_sha256": me, "repro_build_check": a.repro})
    if a.repro:
        r["label"] = "build check, not a result (A0c item 6 reproduction of D12 on the A0b files)"
        r["repro_expected"] = REPRO
        r["repro_equal"] = bool(round(r["T_cells"], 4) == REPRO["T"] and r["signflip"]["count"] == REPRO["p_count"]
                                and round(r["ci95_cells"][0], 3) == REPRO["ci"][0]
                                and round(r["ci95_cells"][1], 3) == REPRO["ci"][1]
                                and round(r["main_only_T02_minus_N"]["T"], 4) == REPRO["main_only"]
                                and round(r["control_only_T02_minus_N"]["T"], 4) == REPRO["control_only"])
    jf.write_text(json.dumps(r, indent=1, default=str), encoding="utf-8")
    md = to_md(r)
    (out / "a0c_trace.md").write_text(md, encoding="utf-8")
    shas = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (jf, out / "a0c_trace.md")}
    (out / "a0c_trace.sha256").write_text("".join(f"{v}  {k}\n" for k, v in shas.items()), encoding="utf-8")
    print(json.dumps({"T": r["T_cells"], "ci": r["ci95_cells"], "p_count": r["signflip"]["count"],
                      "main_only": r["main_only_T02_minus_N"]["T"], "control_only": r["control_only_T02_minus_N"]["T"],
                      "A": r["A"], "n_pairs": r["n_pairs"], "repro_equal": r.get("repro_equal"),
                      "banned_outside_sentences": banned_outside(md, r), "outputs": shas}, indent=1))
    return 0 if (not a.repro or r["repro_equal"]) else 4


if __name__ == "__main__":
    sys.exit(main())
