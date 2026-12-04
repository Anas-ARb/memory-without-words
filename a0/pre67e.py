"""Item 67e pre-launch offline check (audits/2026-11-19_item67e_declared.md): own-history F1 ceiling vs the 67d cross-seed ceiling. 0 EUR.
    python -m a0.pre67e <out json>
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

OUT = sys.argv[1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.argv = ["score67d", "/dev/null"]
from a0 import score67d as D  # noqa: E402
from cpm import world as W  # noqa: E402

M = D.M
FOUR, P, WIN, WARM, CMUL = D.FOUR, D.P, D.WIN, D.WARM, D.CMUL


def own_fires(rows):
    f4 = [r["F4_support_cv"] for r in rows]
    f1 = [r["F1_size_vs_cue"] for r in rows]
    out = []
    for i in range(len(rows)):
        if i < WARM:
            out.append(False)
            continue
        h4, h1 = np.asarray(f4[:i][-WIN:]), np.asarray(f1[:i][-WIN:])
        out.append(f4[i] >= float(np.quantile(h4, 1.0 - P)) and f1[i] < CMUL * float(np.median(h1)))
    return out


def main():
    worlds, data = {}, {}
    for w, s in FOUR:
        if w not in worlds:
            wd = pickle.loads((D.RES / "worlds" / f"w{w}.pkl").read_bytes())   # the project's own PC-built world (sha256 in its manifest)
            worlds[w] = [m for m in wd["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
        data[(w, s)], dr = M.seed_rows(w, s, worlds[w])
        assert dr == 0, f"dropped trials on w{w} s{s}"
    med = float(np.median([r["rec"] for rows in data.values() for r in rows[WARM:]]))
    res = {"median_stage1_recall_pw_4seeds": med, "seeds": {}}
    for (w, s), rows in data.items():
        others = [r["F1_size_vs_cue"] for k, v in data.items() if k != (w, s) for r in v]
        c_cross = CMUL * float(np.median(others))
        f4f = D.f4_fires([r["F4_support_cv"] for r in rows])
        cross = [a and r["F1_size_vs_cue"] < c_cross for a, r in zip(f4f, rows)]
        own = own_fires(rows)
        out = {"c_cross": round(c_cross, 4), "decisions_differ": int(sum(a != b for a, b in zip(own, cross)))}
        for name, fires in (("own_history", own), ("cross_seed_67d", cross), ("F4_only", f4f)):
            for r, e in zip(rows, fires):
                r["gr"], r["gs"] = (r["rec_rs"], r["strict_rs"]) if e else (r["rec"], r["strict"])
            pw, fpw = rows[WARM:], fires[WARM:]
            hi = [e for r, e in zip(pw, fpw) if r["rec"] > med]
            out[name] = {"gain_pw": round(D.agg(pw, "gr") - D.agg(pw, "rec"), 3), "strict_pw": round(D.agg(pw, "gs"), 3),
                         "fire_rate_pw": round(sum(fpw) / len(fpw), 3), "false_alarm_rate_pw": round(sum(hi) / max(1, len(hi)), 3)}
        res["seeds"][f"w{w}_s{s}"] = out
    s128, s117 = res["seeds"]["w1001_s128"]["own_history"], res["seeds"]["w1170_s117"]["own_history"]
    res["stop"] = {"s128_fa_gt_0.45": s128["false_alarm_rate_pw"] > 0.45, "s117_gain_pw_lt_0.03": s117["gain_pw"] < 0.03}
    res["launch"] = not any(res["stop"].values())
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
