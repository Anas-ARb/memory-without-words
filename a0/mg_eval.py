"""MG evaluation (DEVIATIONS MG, owner 2026-11-07): the R34 lines on the member-gate wave. Noise SD taken from R34 (cap 16 repeats, no gate).

PASS at the 50% cue: mean uncued core recruited at least 0.5 AND mean precision at least 0.9 over the 8 memories, with g1 quiet (mean recruited
at most 0.10 and mean false cells at most 20, at the 50% cue, every g1 job). Accuracy reported, never gated. 30% and 70% reported.
CLEAN: PASS and G1, G2 (8 memories, at most 1.25 x IL base i, at drive 1.0: guard probes do not use the probe-time drive) and the provisional G3
slope rule; the old G3 is reported beside it. Noise SD of recruited, precision and false cells comes from arms e, f (cap 16, 2 noise streams on 2 seeds).
An arm within 2 SD of a line is NEAR and gets 2 extra exact-stream noise seeds before it is declared (16 jobs per cap).
    python -m a0.mg_eval
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import gates as G, tc_eval as TE  # noqa: E402

D = ROOT / "results" / "mg_cloud" / "full" / "mg"
R34 = ROOT / "results" / "r34_cloud" / "full" / "r34"
IL = ROOT / "results" / "il_cloud" / "full" / "il"
SEEDS = (115, 116, 117, 118)
TAG = "w1001_d5_pc1_rp_il_tcs3_nzig"
REC_LINE, PREC_LINE, G1Q_REC, G1Q_FALSE = 0.5, 0.9, 0.10, 20.0
FRACS, DRIVES = (0.3, 0.5, 0.7), (1.5, 1.0, 0.75, 0.5)


def load(tag, s):
    base = R34 if tag.endswith(("_ns1_c30_cap16", "_ns2_c30_cap16")) else D
    j = json.loads((base / f"r6a_q10_q5_q6_a36_{tag}_s{s}.json").read_text(encoding="utf-8"))
    r = json.loads((base / f"r6a_q10_q5_q6_a36_{tag}_s{s}_run.json").read_text(encoding="utf-8"))
    return j, r


def rows(cf, suffix, seeds):
    out = []
    for s in seeds:
        out += load(f"{cf}_{TAG}{suffix}", s)[0]["cue30"]["rows"]
    return out


def mean(rs, k, f, dr):
    v = [r[k] for r in rs if r["f"] == f and r["drive"] == dr]
    return float(np.mean(v))


def noise_sd():
    """Per memory and cue, mean over the 2 cell subsets, difference between 2 noise streams: SD per run = sqrt(mean(d^2) / 2)."""
    a, b = rows("cfg66", "_ns1_c30_cap16", (115, 116)), rows("cfg66", "_ns2_c30_cap16", (115, 116))
    res = {}
    for k in ("recruited", "precision", "false_cells"):
        d = []
        for s in (115, 116):
            for m in TE.TEST:
                for f in FRACS:
                    for dr in DRIVES:
                        pick = lambda rs: np.mean([r[k] for r in rs if r["seed"] == s and r["memory"] == m and r["f"] == f and r["drive"] == dr])  # noqa: B023,E731
                        d.append(pick(a) - pick(b))
        res[k] = float(np.sqrt(np.mean(np.square(d)) / 2))
    return res


def main():
    sd = noise_sd()
    n8 = 8
    mem = TE.mem_places_1001()
    ref = {s: TE.offplace(*TE.load(IL, "cfg66_w1001_d5_pc1_rp_il", s), mem) for s in SEEDS}
    res = {"noise_sd_per_memory": {k: round(v, 3) for k, v in sd.items()}, "lines": {"recruited": REC_LINE, "precision": PREC_LINE, "g1_recruited": G1Q_REC, "g1_false": G1Q_FALSE}, "arms": {}}
    base = json.loads((ROOT / "results" / "c30_rows.json").read_text(encoding="utf-8"))["cfg66_tcs3"]       # cap 4 comparator: TC i, seed 115, exact, drive 1.0
    res["comparator_cap4_seed115_exact"] = {f"{int(f * 100)}%": {k: round(float(np.mean([r[k] for r in base if r["f"] == f])), 3) for k in ("recruited", "precision", "false_cells", "accuracy", "rise")} for f in FRACS}
    for cap in (8, 16):
        suf = f"_c30_cap{cap}_mg"
        g66 = rows("cfg66", suf, SEEDS)
        g1 = rows("cfg1", suf, (115, 116))
        days, g1r, g2r = {}, [], []
        for s in SEEDS:
            j, r = load(f"cfg66_{TAG}{suf}", s)
            days[s] = [{k: x[k] for k in ("ca3", "ca3i", "ca1r")} for x in j["rates"]]
            m = TE.offplace(j, r, mem)
            for k in TE.TEST:
                g1r.append(m[k]["ca1r_offplace_hz"] / ref[s][k]["ca1r_offplace_hz"])
                g2r.append(m[k]["core_offplace_hz"] / ref[s][k]["core_offplace_hz"])
        g3 = G.g3(days)
        c1 = G.count_range(g1r, G.G1_MAX, key="g1_ratio", above=False)
        c2 = G.count_range(g2r, G.G2_MAX, key="g2_ratio", above=False)
        arm = {"g1": c1["text"], "g2": c2["text"], "g1_ratio": round(float(np.mean(g1r)), 2), "g2_ratio": round(float(np.mean(g2r)), 2), "g3": g3, "cues": {}}
        for dr in DRIVES:
            rec, prec = mean(g66, "recruited", 0.5, dr), mean(g66, "precision", 0.5, dr)
            qr, qf = mean(g1, "recruited", 0.5, dr), mean(g1, "false_cells", 0.5, dr)
            quiet = qr <= G1Q_REC and qf <= G1Q_FALSE
            ok = rec >= REC_LINE and prec >= PREC_LINE and quiet
            se = lambda k: sd[k] / np.sqrt(n8)  # noqa: E731
            near = abs(rec - REC_LINE) <= 2 * se("recruited") or abs(prec - PREC_LINE) <= 2 * se("precision")
            clean = ok and c1["n"] == 8 and c2["n"] == 8 and g3["pass_provisional"]
            arm["cues"][str(dr)] = {"pass_50": bool(ok), "near_line": bool(near), "clean": bool(clean), "g1_recruited": round(qr, 3), "g1_false": round(qf, 1), "g1_quiet": bool(quiet),
                                    **{f"{int(f * 100)}%": {k: round(mean(g66, k, f, dr), 3) for k in ("recruited", "precision", "false_cells", "accuracy", "rise", "ca3i_hz")} for f in FRACS}}
        res["arms"][f"cap{cap}"] = arm
    res["near_branch"] = any(c[f"50%"]["recruited"] >= 0.4 and c["50%"]["precision"] >= 0.85 for a in res["arms"].values() for c in a["cues"].values())
    res["by_far"] = not any(c["50%"]["recruited"] >= 0.4 and c["50%"]["precision"] >= 0.75 for a in res["arms"].values() for c in a["cues"].values())
    res["extra_jobs_if_near"] = G.extra_jobs(sum(any(v["near_line"] for v in a["cues"].values()) for a in res["arms"].values()))
    (D / "evaluate_mg.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
