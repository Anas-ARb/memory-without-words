"""Item 64 scorer (audits/2026-11-19_item64_declared.md; written before any run). 0 EUR, PC.
    python -m a0.score64 <out json> <wave dir> [more wave dirs; the first with a finished run of a seed is used]
Per seed (rm_{world}_{seed}): recruited / strict in the recall state (k44, cue30 f = 0.5, drive 0.75) vs the saved L1 run of the
same seed; G2 (a) low state (ordinary pc1, vs the old IL), must equal the saved L1 G2; G2 (b) recall state forced ON at wrong places,
no cue = median core_Q_on / the old IL's ordinary median core_Q. Identity: all arrays except the cue-trial arrays (c*_y, c*_base)
must equal the saved L1 run. Line R: recruited >= L1 + 0.05 on >= 4 of 5 seeds with strict >= 0.88 on those seeds.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

OUT, WDS = sys.argv[1], [Path(x) for x in sys.argv[2:]]   # one or more wave dirs (wave 1 and its rerun)
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score47c", "/dev/null", str(ROOT / "results" / "c2se_47c_cloud" / "results" / "c2se_47c")]  # score47c reads argv at import
from a0 import score47c as S7, k44, tc_eval as TE  # noqa: E402

SEEDS = [(1170, 117), (1170, 119), (1001, 128), (1001, 127), (1170, 120)]


def job_json(d):
    fs = [f for f in d.glob("*.json") if not f.name.endswith(("_run.json", "_keep.json"))]
    return json.loads(fs[0].read_text(encoding="utf-8"))


def main():
    res = {"seeds": {}}
    for w, s in SEEDS:
        cands = [x / f"rm_{w}_{s}" for x in WDS if list((x / f"rm_{w}_{s}").glob("*_keep.npz"))]   # first wave dir with a finished run
        d = cands[0] if cands else WDS[0] / f"rm_{w}_{s}"
        key = f"w{w}_s{s}"
        if not cands:
            res["seeds"][key] = "missing run"
            continue
        _, dref, il, iltag = S7.RUNS[(w, s)]
        vis, mem = S7.vis_mem(w)
        new, old = k44.one(d, w, s, vis), k44.one(dref, w, s, vis)
        g_a = S7.g12(d, s, mem, il, iltag)[1]
        g_l1 = S7.g12(dref, s, mem, il, iltag)[1]
        j = job_json(d)
        ilj = json.loads((il / f"r6a_q10_q5_q6_a36_{iltag}_s{s}.json").read_text(encoding="utf-8"))
        g_b = {}
        for name in TE.TEST:
            on = j["pc1"].get("rmode", {}).get(name)
            ilrow = [x for x in ilj["pc1"]["rows"] if x["group"] == name and x["f"] == 0.0]
            if on and ilrow:
                g_b[name] = round(float(np.median(list(on["core_Q_on"].values())) / np.median(list(ilrow[0]["core_Q"].values()))), 3)
        r = subprocess.run([sys.executable, "-m", "a0.arm_cmp", str(dref), str(d)], capture_output=True, text=True, cwd=ROOT)
        try:
            diff = json.loads(r.stdout)["arrays_different"]
            other = [a for a in diff if not re.match(r"^c\d+_(y|base)$", str(a).split(":")[-1])]   # names like "_keep.npz:c0_y" (fixed after wave 1)
        except Exception as e:                           # reported, never hidden
            diff, other = None, [f"arm_cmp failed: {e}: {r.stdout[-200:]} {r.stderr[-200:]}"]
        res["seeds"][key] = {"recruited": new["recruited"], "strict": new["strict"], "L1_recruited": old["recruited"], "L1_strict": old["strict"],
                             "gain": round(new["recruited"] - old["recruited"], 3), "G2a": g_a, "G2a_equals_L1": g_a == g_l1, "G2_L1": g_l1,
                             "G2b_recall_state_on_no_cue": g_b, "arrays_different_n": None if diff is None else len(diff),
                             "arrays_different_other_than_cue_trials": other}
    rows = [v for v in res["seeds"].values() if isinstance(v, dict)]
    ok = [v for v in rows if v["gain"] >= 0.05 and v["strict"] >= 0.88]
    res["line_R"] = {"seeds_meeting": len(ok), "of": len(rows), "pass": len(ok) >= 4 if len(rows) == 5 else None}
    res["G2a"] = {"memory_seeds_le_1.25": sum(1 for v in rows for x in v["G2a"].values() if x <= 1.25), "of": 2 * len(rows),
                  "all_equal_L1": all(v["G2a_equals_L1"] for v in rows)}
    db = [v["G2b_recall_state_on_no_cue"].get("danger") for v in rows if v["G2b_recall_state_on_no_cue"].get("danger") is not None]
    res["G2b_danger_median"] = float(np.median(db)) if db else None
    res["identity_ok"] = all(v["arrays_different_other_than_cue_trials"] == [] for v in rows)
    res["predictions"] = {"P1_gain_ge_0.05_on_4_of_5": res["line_R"]["pass"],
                          "P2_G2b_danger_median_le_1.25": (res["G2b_danger_median"] is not None and res["G2b_danger_median"] <= 1.25)}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
