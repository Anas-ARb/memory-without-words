"""Stage A report from results/stage_a: every test per test world (main condition: mean over circuit seeds 101 to 105),
the 4-of-5-worlds-and-mean rule, the controls, and the plasticity-off value beside every recall result (owner rule 3).
Every table is labelled "mechanism only, synthetic data". Writes results/stage_a/stage_a_report.md and .json.

    python report_stage_a.py --worlds 2 3 4 5 6
"""
import argparse
import json
from pathlib import Path

import numpy as np

from cpm import tests as T, world as W
from a0 import d11 as D11

HERE = Path(__file__).resolve().parent
RES = HERE / "results" / "stage_a"
LABEL = "Mechanism only, synthetic data."


def load(world, seed, cond):
    p = RES / f"w{world}_s{seed}_{cond}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def per_world(world, lic):
    """D11: every test whose readout has no passed D10 arm for this circuit version is "not scored" (no number)."""
    ok = lambda test: D11.allowed(lic, test)  # noqa: E731
    NS = D11.NOT_SCORED
    wd = W.build(world)
    mains = [r for s in range(101, 106) if (r := load(world, s, "main")) is not None]
    c = {k: load(world, 101, k) for k in ("nosleep", "dose", "plastoff", "shuffle", "evoff39")}
    out = {"world": world, "n_main_seeds": len(mains)}

    def mean_over(fn, key):
        vals = [fn(wd, r)[key] for r in mains]
        vals = [v for v in vals if v is not None]
        return float(np.mean(vals)) if vals else None

    def passes(fn):
        return [bool(fn(wd, r)["pass"]) for r in mains]

    if ok("t1"):
        out["t1"] = {k: mean_over(T.t1, k) for k in ("hit_0-2", "hit_3-7", "hit_8-14", "false_recall")}
        out["t1"]["pass_seeds"] = passes(T.t1)
        out["t1b"] = {"next_day_hit": mean_over(T.t1b, "next_day_hit"), "pass_seeds": passes(T.t1b)}
    else:
        out["t1"], out["t1b"] = {"status": NS}, {"status": NS}
    if ok("t2"):
        out["t2"] = {"accuracy": mean_over(T.t2, "accuracy"), "chance": mean_over(T.t2, "chance"),
                     "no_answer_frac": mean_over(T.t2, "no_answer_frac"), "pass_seeds": passes(T.t2)}
    else:
        out["t2"] = {"status": NS}
    t3 = [T.t3(wd, r) for r in mains]
    out["t3"] = {"same_place": float(np.mean([x["same_place_overlap"] for x in t3])),
                 "pair_overlap": float(np.mean([x["pair_overlap_mean"] for x in t3])),
                 "graded": {k: float(np.mean([x["graded_ca3"][k] for x in t3])) for k in t3[0]["graded_ca3"]},
                 "a_pass_seeds": [x["a_pass"] for x in t3], "b_pass_seeds": [x["b_pass"] for x in t3]}
    if ok("t4"):
        t4 = [T.t4(wd, r) for r in mains]
        out["t4"] = {"trained_r": float(np.mean([x["trained_r"] for x in t4])),
                     "novel_r": float(np.mean([x["novel_r"] for x in t4 if x["novel_r"] is not None] or [np.nan])),
                     "pass_seeds": [x["pass"] for x in t4]}
    else:
        out["t4"] = {"status": NS}
    for k, fn in (("t5", T.t5), ("t5b", T.t5b), ("t5c", T.t5c), ("t6b", T.lures)):
        out[k] = [fn(wd, r) for r in mains] if ok(k) else {"status": NS}
    out["t7"] = [T.t7(wd, r) for r in mains]
    # t8 mixes readouts (8a lures: event group; 8b: CA3 half cue; 8c: event group): computed only if all are licensed
    out["t8"] = ([T.t8(wd, r, c["evoff39"] if i == 0 else None) for i, r in enumerate(mains)]
                 if (ok("t8a_lure") and ok("t8b") and ok("t8c")) else {"status": NS})
    out["t6a"] = {"status": NS + " (test 6a has no D10 arm yet)"}
    if mains and c["nosleep"] and c["dose"]:
        out["t6"] = T.t6(wd, mains[0], c["nosleep"], c["dose"]) if ok("t6") else {"status": NS}
    out["t9"] = [{"peak_rss_mb": r.get("peak_rss_mb"), "sim_s": r["sim_s"], "wall_s": r["wall_s"],
                  "sim_per_wall": r["sim_s"] / r["wall_s"]} for r in mains]
    out["controls"] = {}
    if c["plastoff"]:
        out["controls"]["plasticity_off"] = {k: (fn(wd, c["plastoff"]) if ok(k) else {"status": NS})
                                             for k, fn in (("t1", T.t1), ("t1b", T.t1b), ("t2", T.t2), ("t4", T.t4),
                                                           ("t5", T.t5))}
    if c["shuffle"]:
        if ok("shuffle_t1") and ok("shuffle_t2"):
            s1, s2 = T.t1(wd, c["shuffle"]), T.t2(wd, c["shuffle"])
            out["controls"]["shuffled_labels"] = {"t1": s1, "t2": s2, "at_chance": bool(
                (s1["hit_0-2"] or 0) - (s1["false_recall"] or 0) <= 0.10 and
                (s2["accuracy"] or 0) <= (s2["chance"] or 0) + 0.10)}
        else:
            out["controls"]["shuffled_labels"] = {"status": NS}
    if mains:
        out["controls"]["base_rate_predictor"] = (T.base_rate_predictor(wd, mains[0]) if ok("base_rate")
                                                  else {"status": NS})
    return out


def rule(flags_by_world, means_ok):
    n = sum(flags_by_world)
    return bool(n >= 4 and means_ok)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--worlds", type=int, nargs="+", required=True)
    a = ap.parse_args()
    lic = D11.licensed()                       # D11 item 2: before any probe is read
    worlds = [per_world(w, lic) for w in a.worlds]
    (RES / "stage_a_report.json").write_text(json.dumps(worlds, indent=1, default=str), encoding="utf-8")
    lines = [f"# Stage A results ({LABEL})", "", f"_{LABEL}_ Not the proof (only Stage C counts).", "",
             "D1: tests 5, 5b and 5c share one unrehearsed control set, so those three comparisons are not independent.",
             "Every recall result shows the plasticity-off control beside it.", ""]
    lines.append(f"D11 licence: {lic['readouts']} ({lic['reason']}); unlicensed readouts are \"{D11.NOT_SCORED}\".")
    lines.append("")
    lines.append("| World | T1 hit 0-2 d (plast. off) | T1 false recall (plast. off) | T1b next day (plast. off) | "
                 "T2 accuracy (plast. off) / chance | T3 pair CA3 overlap | T4 trained r (plast. off) |")
    lines.append("|---|---|---|---|---|---|---|")
    fmt = lambda v: "n/a" if v is None else (v if isinstance(v, str) else f"{v:.2f}")  # noqa: E731
    gv = lambda d, k: d.get(k, d.get("status")) if isinstance(d, dict) else None  # noqa: E731
    for w in worlds:
        po = w["controls"].get("plasticity_off", {})
        lines.append(f"| {w['world']} | {fmt(gv(w['t1'], 'hit_0-2'))} ({fmt(gv(po.get('t1', {}), 'hit_0-2'))}) | "
                     f"{fmt(gv(w['t1'], 'false_recall'))} ({fmt(gv(po.get('t1', {}), 'false_recall'))}) | "
                     f"{fmt(gv(w['t1b'], 'next_day_hit'))} ({fmt(gv(po.get('t1b', {}), 'next_day_hit'))}) | "
                     f"{fmt(gv(w['t2'], 'accuracy'))} ({fmt(gv(po.get('t2', {}), 'accuracy'))}) / {fmt(gv(w['t2'], 'chance'))} | "
                     f"{fmt(w['t3']['pair_overlap'])} | {fmt(gv(w['t4'], 'trained_r'))} ({fmt(gv(po.get('t4', {}), 'trained_r'))}) |")
    lines += ["", "Per-test verdicts, per-seed values, controls and all other tests: stage_a_report.json.",
              f"_{LABEL}_"]
    (RES / "stage_a_report.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
