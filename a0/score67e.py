"""Item 67e scorer (audits/2026-11-19_item67e_declared.md): official (a)/(b)/(c) via a0.score67; the SUPPLEMENTARY post-warm-up line
(as Item 67c); checks: the wrong-place block equals wave 2's (declared), stage-1 F4 equals wave 2's. 0 EUR.
    python -m a0.score67e <out json>
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = sys.argv[1]
WD = ROOT / "results" / "i67e_cloud" / "results" / "i67e"
W2 = ROOT / "results" / "i67b_cloud" / "results" / "i67b"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score67", "/dev/null", "/dev/null"]
from a0 import score67 as S  # noqa: E402


def agg(trials, key):
    mems = sorted({t["memory"] for t in trials})
    return float(np.mean([np.mean([t[key] for t in trials if t["memory"] == m]) for m in mems]))


def main():
    off = Path(OUT).with_name(Path(OUT).stem + "_official.json")
    r = subprocess.run([sys.executable, "-m", "a0.score67", str(off), str(WD)], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(r.stderr[-2000:])
    official = json.loads(off.read_text(encoding="utf-8"))
    supp, checks, allpw, per = {}, {}, [], {}
    for w, s in S.SEEDS:
        _, dref, _, _ = S.S7.RUNS[(w, s)]
        zn, kn, jn = S.load(WD / f"rm_{w}_{s}")
        zl, kl, _ = S.load(dref)
        _, _, j2 = S.load(W2 / f"rm_{w}_{s}")
        a, b = jn["cue30"]["rgate"], j2["cue30"]["rgate"]
        log = a["cue"]
        trials, mism = [], 0
        for i, m in enumerate(kn["meta"]):
            g = log[i]
            if (g["memory"], g["f"], g["drive"]) != (m["memory"], m["f"], m["drive"]) or kl["meta"][i] != m:
                mism += 1
                continue
            rn, sn = S.trial(zn, i)
            rl, sl = S.trial(zl, i)
            trials.append({"memory": m["memory"], "pw": g["n_hist"] >= a["warmup"], "fire": g["fire"], "rs1": g["rec_stage1"],
                           "rn": rn, "sn": sn, "rl": rl, "sl": sl})
        pw = [t for t in trials if t["pw"]]
        allpw += pw
        per[(w, s)] = (trials, pw)
        checks[f"w{w}_s{s}"] = {"mismatched": mism, "place_block_equals_wave2": a["place"] == b["place"] and a["core_Q_final"] == b["core_Q_final"],
                                "stage1_F4_equals_wave2": [x["F4"] for x in log] == [x["F4"] for x in b["cue"]],
                                "cue_fires": sum(x["fire"] for x in log), "cue_fires_wave2": sum(x["fire"] for x in b["cue"])}
    med = float(np.median([t["rs1"] for t in allpw]))
    npass = 0
    for (w, s), (trials, pw) in per.items():
        hi = [t for t in pw if t["rs1"] > med]
        gain, st = agg(pw, "rn") - agg(pw, "rl"), agg(pw, "sn")
        ok = gain >= 0.05 and st >= 0.88
        npass += ok
        supp[f"w{w}_s{s}"] = {"gain_pw": round(gain, 3), "strict_pw": round(st, 3), "fire_rate_pw": round(sum(t["fire"] for t in pw) / len(pw), 3),
                              "false_alarm_rate_pw": round(sum(t["fire"] for t in hi) / max(1, len(hi)), 3), "meets": ok}
    res = {"official": official, "supplementary_postwarmup": {"seeds": supp, "seeds_passing": npass, "pass": npass >= 4, "median_stage1_pw": med},
           "checks": checks}
    o, s128, s117 = official, official["seeds"]["w1001_s128"], official["seeds"]["w1170_s117"]
    res["predictions"] = {"P1_a_10_of_10": o["a"]["pass"], "P2_b": o["b"]["pass"], "P3_s128_strict_ge_088": s128["strict_48"] >= 0.88,
                          "P4_s117_gain_ge_005_48": round(s117["recall_48"] - s117["L1_recall_48"], 6) >= 0.05,
                          "P5_fa_le_030_every_seed": all(v["false_alarm_rate"] <= 0.30 for v in o["seeds"].values() if isinstance(v, dict))}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
