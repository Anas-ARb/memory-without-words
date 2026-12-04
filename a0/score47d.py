"""Item 47d scorer (declared in audits/2026-11-13_item47d_declared.md, written before any 47d result).
    python -m a0.score47d <out json> <47d wave dir> <PC job dir for w1170 s120>
sd50 arm on 9 seeds, each paired with its L1 reference (as a0.score47c). Lines D1 to D3 and the K watch; reported beside:
recall kept = (sd50 - ref) / (se - ref) per seed (se from 47b and 47c), per-world means, G1, false_strict, gate counts.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

OUT, WAVE, PCD = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
ROOT = Path(__file__).resolve().parents[1]
W47C = ROOT / "results" / "c2se_47c_cloud" / "results" / "c2se_47c"
sys.argv = ["score47c", "/dev/null", str(W47C)]           # a0.score47c reads its arguments at import; only its helpers are used
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import numpy as np  # noqa: E402
from a0 import score47c as S7, k44, gates as G  # noqa: E402

SH = {(1001, 119): WAVE / "sd_L1_119", (1001, 125): WAVE / "sd_L1_125", (1001, 126): WAVE / "sd_L1_126",
      (1001, 127): WAVE / "sd_L1_127", (1001, 128): WAVE / "sd_L1_128", (1170, 116): WAVE / "sd_L1w_116",
      (1170, 117): WAVE / "sd_L1w_117", (1170, 119): WAVE / "sd_L1w_119", (1170, 120): PCD}
Q = S7.Q


def main():
    wm = {wid: S7.vis_mem(wid) for wid in (1001, 1170)}
    per, err = {}, {}
    for (wid, s), (dse, dref, ild, iltag) in S7.RUNS.items():
        key = f"w{wid}_s{s}"
        try:
            vis, mem = wm[wid]
            dsh = SH[(wid, s)]
            a, b, e = k44.one(dref, wid, s, vis), k44.one(dsh, wid, s, vis), k44.one(dse, wid, s, vis)
            g1b, g2b = S7.g12(dsh, s, mem, ild, iltag)
            gse = e["recruited"] - a["recruited"]
            rb = json.load(open(next(dsh.glob(f"*_s{s}_run.json"))))["dgt"]
            per[key] = {"world": wid, "seed": s, "ref": a, "sh": b, "se": e,
                        "diff": {q: b[q] - a[q] for q in Q if a[q] is not None and b[q] is not None},
                        "recall_kept": (b["recruited"] - a["recruited"]) / gse if gse > 0 else None,
                        "G1_sh": g1b, "G2_sh": g2b, "gate_sh": {q: rb.get(q) for q in ("checked", "passed", "depressed")},
                        "ca3i_ratio": S7.ca3i_d5(dsh, s) / S7.ca3i_d5(dref, s)}
        except Exception as ex:  # reported, never hidden
            err[key] = repr(ex)
    allp = list(per.values())

    def summ(rows):
        return {q: {"ref": S7.ms([p["ref"][q] for p in rows]), "sh": S7.ms([p["sh"][q] for p in rows]), "se": S7.ms([p["se"][q] for p in rows]),
                    "diff": S7.ms([p["diff"].get(q) for p in rows])} for q in Q}
    Sm = summ(allp)
    by_world = {str(w): summ([p for p in allp if p["world"] == w]) for w in (1001, 1170)}
    g2 = [v for p in allp for v in p["G2_sh"].values()]
    g1 = [v for p in allp for v in p["G1_sh"].values()]
    n_up = sum(p["diff"].get("recruited", 0) > 0 for p in allp)
    n_in = sum(v <= G.G2_MAX for v in g2)
    above = {f"{k}:{q}": v for k, p in per.items() for q, v in p["G2_sh"].items() if v > G.G2_MAX}
    rel = [p["sh"]["ca3_d5"] / p["ref"]["ca3_d5"] - 1 for p in allp]
    ci = {k: round(p["ca3i_ratio"], 4) for k, p in per.items()}
    d = Sm["recruited"]["diff"]
    D1 = bool(d and len(allp) == 9 and d[0] > 2 * d[1] and n_up >= 7)
    D2 = bool(Sm["strict"]["sh"] and len(allp) == 9 and Sm["strict"]["sh"][0] >= 0.90)
    D3 = bool(len(g2) == 18 and n_in >= S7.G2_NEED)
    w7 = by_world["1170"]["recruited"]["sh"]
    D4 = bool(w7 and w7[2] == 4 and w7[0] >= 0.50)                 # reviewer 47d (2): world 1170 recruited alone >= 0.5
    KW = bool(len(rel) == 9 and abs(float(np.mean(rel))) <= S7.K_WATCH and len(ci) == 9 and all(S7.CA3I_BAND[0] <= v <= S7.CA3I_BAND[1] for v in ci.values()))
    res = {"per_seed": per, "errors": err, "summary_9": Sm, "by_world": by_world, "recruited_up_seeds": f"{n_up} of {len(allp)}",
           "recall_kept": S7.ms([p["recall_kept"] for p in allp]),
           "G2_sh_in": f"{n_in} of {len(g2)}", "G2_sh_above_line": above, "G1_sh_in": f"{sum(v <= G.G1_MAX for v in g1)} of {len(g1)}",
           "ca3_d5_rel_mean": S7.ms(rel), "ca3i_d5_ratio": ci, "w1170_recruited_sh": by_world["1170"]["recruited"]["sh"],
           "lines": {"D1": D1, "D2": D2, "D3": D3, "D4": D4, "K_watch": KW}, "pass_D1_to_D4": bool(D1 and D2 and D3 and D4)}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "per_seed"}, indent=1, default=float))


if __name__ == "__main__":
    main()
