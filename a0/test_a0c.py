"""Synthetic tests of the A0c analysis wrapper (a0/a0c_trace.py): exclusion paths, the G2 filter, A1 to A3 arithmetic,
the wording rule, the version refusal. Every input is generated here (a0/test_trace_measure.make_dataset); no run file
is read.

    python -m a0.test_a0c
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import a0c_trace as AT, trace_measure as TM  # noqa: E402
from a0.test_trace_measure import make_dataset, edit  # noqa: E402

RESULTS = []


def check(name, ok, **info):
    RESULTS.append({"check": name, "pass": bool(ok), **info})
    print(("PASS " if ok else "FAIL ") + name + ("  " + json.dumps(info, default=str) if info else ""), flush=True)


def as_a0c(folder: Path):
    for w in TM.WORLDS:
        for s in TM.SEEDS:
            edit(folder, f"w{w}_s{s}_main.json", lambda d: d["a0"].update(d13_version=AT.VERSION))


def main():
    tmp = Path(tempfile.mkdtemp(prefix="a0c_synthetic_"))
    AT.D12_JSON = tmp / "no_d12.json"                       # synthetic controls: no D12 hash log to match
    data = tmp / "data"
    make_dataset(data, effect=0.15, seed=11)
    as_a0c(data)
    ok_all = lambda world, res: (True, {"g1_pass_days": [], "g2": {}, "cue_mean": {}})  # noqa: E731
    pairs, exc, g2f, runs = AT.load_pairs(data, data, False, [], g2_fn=ok_all)
    r = AT.compute(pairs, exc, g2f, runs, boot_n=300)
    k = (12, 101)
    it = pairs[k]
    hand = {"A1": it["T02"][0][:, 0].mean() - it["N"][1][:, 0].mean(),
            "A2": it["T02"][0][:, 0].mean() - it["T02"][1][:, 0].mean(),
            "A3": it["N"][0][:, 0].mean() - it["N"][1][:, 0].mean()}
    got = r["per_pair_A"]["w12_s101"]
    worlds = {}
    for kk, v in r["per_pair_A"].items():
        worlds.setdefault(kk.split("_")[0], []).append(v["A1"])
    agg = float(np.mean([np.mean(v) for v in worlds.values()]))
    check("A1 to A3 per pair equal the hand computation (main T02 - control N, main T02 - control T02, main N - "
          "control N), and A1's estimate is the mean over worlds of the seed means",
          all(abs(got[a] - hand[a]) < 1e-12 for a in hand) and abs(agg - r["A"]["A1"]["T"]) < 1e-12
          and r["n_pairs"] == 25 and r["T_cells"] > 0, per_pair=got, A=r["A"])
    check("D12's statistics come from the imported module unchanged (T equals TM.analyse on the same pairs)",
          abs(r["T_cells"] - TM.analyse(pairs, [], 300)["T_cells"]) < 1e-12 and TM.pair_stats.__name__ == "pair_stats"
          and TM.bootstrap.__name__ == "bootstrap")
    # exclusion paths and the G2 filter
    ex = tmp / "exclusions"
    make_dataset(ex, effect=0.15, seed=11)
    as_a0c(ex)
    edit(ex, "w12_s102_main.json", lambda d: d["a0"].update(status="harness_fault"))
    edit(ex, "w18_s104_plastoff.json", lambda d: d["a0"]["freeze"].update(L=4))
    edit(ex, "w22_s105_main.json", lambda d: d["a0"]["freeze"].update(fallback=True))

    def g2_fn(world, res):
        fail = res["seed"] == 14 and res["circuit_seed"] == 103
        return (not fail, {"g1_pass_days": [], "g2": {"intact": not fail}, "cue_mean": {}})
    p2, e2, f2, r2 = AT.load_pairs(ex, ex, False, [], g2_fn=g2_fn)
    rx = AT.compute(p2, e2, f2, r2, boot_n=300)
    reasons = {f"w{e['world']}_s{e['seed']}": e["reason"] for e in e2}
    check("exclusion paths: incomplete status, control L mismatch, fallback freeze and a failed main intact G2 are "
          "each excluded and printed; the G2-excluded pair appears only in the sensitivity T",
          rx["n_pairs"] == 21 and len(reasons) == 4 and "G2" in reasons.get("w14_s103", "")
          and "sensitivity_T_with_g2_excluded_pairs" in rx, excluded=reasons,
          sensitivity_T=rx.get("sensitivity_T_with_g2_excluded_pairs"), T=rx["T_cells"])
    # version refusal
    vr = tmp / "version"
    make_dataset(vr, effect=0.0, seed=12)
    as_a0c(vr)
    edit(vr, "w19_s102_main.json", lambda d: d["a0"].update(d13_version="0" * 64))
    try:
        AT.load_pairs(vr, vr, False, [], g2_fn=ok_all)
        refused = False
    except TM.HarnessFault as e:
        refused = "80c1c1fa" in str(e)
    check("a main file of another circuit version stops the analysis as a harness fault (A0c item 1)", refused)
    # wording
    s_up = AT.interval_form("A1", 0.3, (0.1, 0.5), absolute=True)
    s_dn = AT.interval_form("A1", -0.4, (-0.6, -0.2), absolute=True)
    s_0 = AT.interval_form("A1", 0.05, (-0.2, 0.3), absolute=True)
    t_pos = AT.a0c_wording(TM.wording(0.37, [0.12, 0.6], 0.001, 25, 5)["text"])
    t_null = AT.a0c_wording(TM.wording(0.05, [-0.1, 0.2], 0.4, 25, 5)["text"])
    check("wording: the three A1 forms by interval; T's D12 sentence with \"in A0c (D13, circuit version 80c1c1fa)\", "
          "the verified-control phrase and \"Exploratory\"",
          s_up.startswith("In absolute terms, place cues at recent true pairs activated more")
          and "smaller loss, not activity above the control" in s_dn and "not distinguishable" in s_0
          and t_pos.startswith("Exploratory: in A0c (D13, circuit version 80c1c1fa), a place cue")
          and "the A0b control runs, verified identical under 80c1c1fa, A0c item 3" in t_pos
          and "post hoc" not in t_pos and t_null.startswith("Exploratory: the pooled difference")
          and "By this measure A0c (D13, circuit version 80c1c1fa)" in t_null,
          A2_line=AT.interval_form("A2", 0.05, (-0.3, 0.4)))
    md = AT.to_md(r)
    check("the report carries both A0c banner lines and no banned word outside the declared sentences",
          AT.BANNER[0] in md and AT.BANNER[1] in md and not AT.banned_outside(md, r))
    n_fail = sum(not x["pass"] for x in RESULTS)
    print(f"{len(RESULTS) - n_fail} of {len(RESULTS)} A0c synthetic checks pass")
    return 1 if n_fail else 0


if __name__ == "__main__":
    sys.exit(main())
