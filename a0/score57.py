"""Item 57 scorer (declared in audits/2026-11-18_item57_declared.md, written before the launch).
    python -m a0.score57 <out json> <results dir: holds l_<w>_<s>, il_<w>_<s>, se_1170_117>
Lines on the 7 seeds (L1 + ddc vs IL + ddc of the same seed; CA3 and recall against the old L1 of the same seed):
G guard G2 <= 1.25 on bite and danger on >= 13 of 14 memory-seeds; R3 danger G2 <= 1.4 on 7 of 7; R2 CA3 d5 ratio within
1/1.5 to 1.5 on 7 of 7; R1 recruited >= 0.40 on >= 6 of 7. PASS = all four. Recall: paired d = recruited(L1 + ddc) -
recruited(old L1), mean +- SE (SD / sqrt n); lower if mean < -2 SE. Missing seeds are listed and not scored as passes.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

OUT, RD = sys.argv[1], Path(sys.argv[2])
ROOT = Path(__file__).resolve().parents[1]
sys.argv = ["score47c", "/dev/null", str(ROOT / "results" / "c2se_47c_cloud" / "results" / "c2se_47c")]  # score47c reads argv at import
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import score47c as S7, k44, gates as G  # noqa: E402

SEEDS = [(1001, 119), (1001, 127), (1001, 128), (1170, 116), (1170, 117), (1170, 119), (1170, 120)]


def done(d):
    return d.is_dir() and any(d.glob("*_keep.json")) and any(d.glob("*_run.json"))


def main():
    rows, missing = {}, []
    for w, s in SEEDS:
        dl, di = RD / f"l_{w}_{s}", RD / f"il_{w}_{s}"
        if not (done(dl) and done(di)):
            missing.append(f"w{w} s{s}")
            continue
        vis, mem = S7.vis_mem(w)
        _, dref_old, il_old, iltag_old = S7.RUNS[(w, s)]
        new, old = k44.one(dl, w, s, vis), k44.one(dref_old, w, s, vis)
        _, g_c = S7.g12(dl, s, mem, di, f"cfg66_w{w}_d5_pc1_rp_il_ddc")
        _, g_old = S7.g12(dl, s, mem, il_old, iltag_old)
        rows[f"w{w}_s{s}"] = {"new": new, "old_L1": old, "G2_vs_IL_ddc": g_c, "G2_vs_IL_old": g_old,
                              "ca3_ratio": new["ca3_d5"] / old["ca3_d5"], "d_recruited": new["recruited"] - old["recruited"]}
    n = len(rows)
    g_in = sum(v <= G.G2_MAX for r in rows.values() for v in r["G2_vs_IL_ddc"].values())
    lines = {
        "G": n == 7 and g_in >= 13,
        "R3": n == 7 and all(r["G2_vs_IL_ddc"]["danger"] <= 1.4 for r in rows.values()),
        "R2": n == 7 and all(1 / 1.5 <= r["ca3_ratio"] <= 1.5 for r in rows.values()),
        "R1": n == 7 and sum(r["new"]["recruited"] >= 0.40 for r in rows.values()) >= 6,
    }
    ds = [r["d_recruited"] for r in rows.values()]
    rec = None
    if n >= 2:
        mu = sum(ds) / n
        sd = math.sqrt(sum((x - mu) ** 2 for x in ds) / (n - 1))
        se = sd / math.sqrt(n)
        rec = {"n": n, "mean_d": mu, "sd": sd, "se": se, "lower": mu < -2 * se, "d": ds}
    se_arm = None
    dse, dil = RD / "se_1170_117", RD / "il_1170_117"
    if done(dse) and done(dil):
        vis, mem = S7.vis_mem(1170)
        m = k44.one(dse, 1170, 117, vis)
        _, g = S7.g12(dse, 117, mem, dil, "cfg66_w1170_d5_pc1_rp_il_ddc")
        se_arm = {"measures": m, "G2_vs_IL_ddc": g, "danger_le_1.4": g["danger"] <= 1.4}
    res = {"rows": rows, "missing": missing, "guard_in": f"{g_in} of {2 * n}", "lines": lines,
           "pass": bool(all(lines.values())), "recall": rec, "se_ddc_s117": se_arm}
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("missing", "guard_in", "lines", "pass", "recall")}, indent=1, default=float))
    if se_arm:
        print(json.dumps({"se_ddc_s117": {"recruited": se_arm["measures"]["recruited"], "strict": se_arm["measures"]["strict"],
                                          "G2": se_arm["G2_vs_IL_ddc"]}}, default=float))


if __name__ == "__main__":
    main()
