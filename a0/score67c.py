"""Item 67c (audits/2026-11-19_item67c_declared.md): SUPPLEMENTARY offline re-score of Item 67 / 67b. 0 EUR, PC.
    python -m a0.score67c <out json>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

OUT = sys.argv[1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score67", "/dev/null", "/dev/null"]
from a0 import score67 as S  # noqa: E402

WAVES = {"0.30": ROOT / "results" / "i67_cloud" / "results" / "i67", "0.60": ROOT / "results" / "i67b_cloud" / "results" / "i67b"}


def agg(trials, key):
    mems = sorted({t["memory"] for t in trials})
    return float(np.mean([np.mean([t[key] for t in trials if t["memory"] == m]) for m in mems]))


def main():
    res = {"note": "SUPPLEMENTARY, added after seeing Item 67 / 67b; official (b) stays as scored", "waves": {}}
    pooled = {"fa": [], "useful": []}
    for pct, wd in WAVES.items():
        seeds, allpw = {}, []
        for w, s in S.SEEDS:
            _, dref, _, _ = S.S7.RUNS[(w, s)]
            zn, kn, jn = S.load(wd / f"rm_{w}_{s}")
            zl, kl, _ = S.load(dref)
            rg = jn["cue30"]["rgate"]
            log = rg["cue"]
            mism = 0
            trials = []
            for i, m in enumerate(kn["meta"]):
                g = log[i] if i < len(log) else None
                if g is None or (g["memory"], g["f"], g["drive"]) != (m["memory"], m["f"], m["drive"]) or kl["meta"][i] != m:
                    mism += 1
                    continue
                rn, sn = S.trial(zn, i)
                rl, sl = S.trial(zl, i)
                A = zl[f"c{i}_A"].astype(np.int64)
                y, base = zl[f"c{i}_y"].astype(np.int64), zl[f"c{i}_base"].astype(np.int64)
                inR = y > base
                inR[A] = True
                trials.append({"memory": m["memory"], "pw": g["n_hist"] >= rg["warmup"], "fire": g["fire"], "F4": g["F4"],
                               "F1": float(inR.sum() / len(A)), "rs1": g["rec_stage1"], "rn": rn, "sn": sn, "rl": rl, "sl": sl})
            pw = [t for t in trials if t["pw"]]
            allpw += pw
            seeds[(w, s)] = (trials, pw, mism, rg)
        med = float(np.median([t["rs1"] for t in allpw]))
        out = {"median_stage1_recall_postwarmup": med, "seeds": {}}
        npass = 0
        for (w, s), (trials, pw, mism, rg) in seeds.items():
            gain_pw = agg(pw, "rn") - agg(pw, "rl")
            st_pw = agg(pw, "sn")
            hi = [t for t in pw if t["rs1"] > med]
            fired = [t for t in pw if t["fire"]]
            fa = [t for t in fired if t["rs1"] > med]
            useful = [t for t in fired if t["rn"] > t["rl"]]
            both = [t for t in fired if t["rs1"] > med and t["rn"] > t["rl"]]
            pooled["fa"] += [t["F4"] for t in fa]
            pooled["useful"] += [t["F4"] for t in useful]
            ok = gain_pw >= 0.05 and st_pw >= 0.88
            npass += ok
            g2 = [x for x in S_g2(wd, w, s)]
            out["seeds"][f"w{w}_s{s}"] = {
                "n_trials": len(trials), "n_postwarmup": len(pw), "mismatched": mism,
                "gain_48": round(agg(trials, "rn") - agg(trials, "rl"), 3), "gain_pw": round(gain_pw, 3),
                "strict_pw": round(st_pw, 3), "L1_strict_pw": round(agg(pw, "sl"), 3),
                "strict_loss_48": round(agg(trials, "sl") - agg(trials, "sn"), 3),
                "supp_line": ok, "fire_rate_pw": round(len(fired) / max(1, len(pw)), 3),
                "false_alarm_rate_pw": round(len(fa) / max(1, len(hi)), 3),
                "place_fire_rate": round(float(np.mean([v["fire"] for v in rg["place"].values()])), 3), "max_G2": max(g2),
                "useful": {"n": len(useful), "F4_med": rnd(np.median([t["F4"] for t in useful]) if useful else None),
                           "F1_med": rnd(np.median([t["F1"] for t in useful]) if useful else None)},
                "false_alarm": {"n": len(fa), "F4_med": rnd(np.median([t["F4"] for t in fa]) if fa else None),
                                "F1_med": rnd(np.median([t["F1"] for t in fa]) if fa else None)},
                "overlap_useful_and_fa": len(both), "fired_neither": len([t for t in fired if t not in useful and t not in fa])}
        out["supp_line"] = {"seeds_passing": npass, "pass": npass >= 4}
        res["waves"][pct] = out
    s128 = res["waves"]["0.60"]["seeds"]["w1001_s128"]
    mfa, mus = float(np.median(pooled["fa"])), float(np.median(pooled["useful"]))
    res["pooled_F4"] = {"false_alarm_median": round(mfa, 4), "n_fa": len(pooled["fa"]), "useful_median": round(mus, 4), "n_useful": len(pooled["useful"])}
    res["predictions"] = {"P1_supp_line_060": res["waves"]["0.60"]["supp_line"]["pass"], "P2_s128_strict_pw_lt_088": s128["strict_pw"] < 0.88,
                          "P3_fa_F4_lower": mfa < mus}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


def rnd(x):
    return None if x is None else round(float(x), 4)


def S_g2(wd, w, s):
    j = json.loads((wd.parent.parent.parent.parent / "audits" / "scores" / "2026-11-19" / ("score67.json" if wd.name == "i67" else "score67b.json")).read_text(encoding="utf-8"))
    return j["seeds"][f"w{w}_s{s}"]["G2_monitor_driven"].values()


if __name__ == "__main__":
    main()
