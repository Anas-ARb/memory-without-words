"""R34 detail tables beside r34_eval: N-of-8 at the 50% cue, dose bins, own-core weights, day rates, wave memory and speed. Writes detail_r34.json.
    python -m a0.r34_detail
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import r34_eval as E, tc_eval as TE  # noqa: E402

D = E.D


def n_of_8(rs, dr):
    rec, prec = [], []
    for s in E.SEEDS:
        for m in TE.TEST:
            x = [r for r in rs if r["seed"] == s and r["memory"] == m and r["f"] == 0.5 and r["drive"] == dr]
            if x:
                rec.append(np.mean([r["recruited"] for r in x]))
                prec.append(np.mean([r["precision"] for r in x]))
    rec, prec = np.array(rec), np.array(prec)
    both = (rec >= E.REC_LINE) & (prec >= E.PREC_LINE)
    # one job has 2 test memories per seed? report the true count and the mean over seeds
    return {"n": int(len(rec)), "rec_ge": int((rec >= E.REC_LINE).sum()), "prec_ge": int((prec >= E.PREC_LINE).sum()), "both": int(both.sum()),
            "rec_range": [round(float(rec.min()), 3), round(float(rec.max()), 3)], "prec_range": [round(float(prec.min()), 3), round(float(prec.max()), 3)]}


def dose(rs, dr, f=0.5):
    out = {}
    for lo in [b for b in (0, 1, 2, 3, 5, 8, 12)]:
        n = f_ = 0.0
        for r in rs:
            if r["f"] == f and r["drive"] == dr:
                for b in r["dose"]:
                    if b["lo"] == lo and b["n"]:
                        n += b["n"]
                        f_ += b["n"] * b["fire"]
        out[str(lo)] = {"cells": round(n / max(1, len([r for r in rs if r["f"] == f and r["drive"] == dr])), 1), "fire": round(f_ / n, 3) if n else None}
    return out


def main():
    res = {"test": list(TE.TEST), "arms": {}}
    for cap in (8, 16):
        suf = f"_c30_cap{cap}"
        rs = E.rows("cfg66", suf, E.SEEDS)
        arm = {"n_of_8": {str(d): n_of_8(rs, d) for d in E.DRIVES}, "dose": {str(d): dose(rs, d) for d in E.DRIVES}, "by_seed_50": {}, "days": {}, "w": {}}
        for s in E.SEEDS:
            j, r = E.load(f"cfg66_{E.TAG}{suf}", s)
            x = [q for q in rs if q["seed"] == s and q["f"] == 0.5]
            arm["by_seed_50"][str(s)] = {str(d): {k: round(float(np.mean([q[k] for q in x if q["drive"] == d])), 3) for k in ("recruited", "precision", "false_cells")} for d in E.DRIVES}
            arm["days"][str(s)] = [{k: round(v[k], 3) for k in ("ca3", "ca3i", "ca1r", "max1s_ca3", "ca3_visit_active_frac")} for v in j["rates"]]
            arm["w"][str(s)] = j["set_w_over_w_start_p5_p50_p95_by_day"]
            if s == 115:
                arm["tc_keys"] = {k: (v if not isinstance(v, (list, dict)) else type(v).__name__) for k, v in (j.get("tc") or {}).items()}
                arm["wall_s"] = j.get("wall_s")
        res["arms"][f"cap{cap}"] = arm
    jobs = [ln.split() for ln in (D / "wave_jobs.txt").read_text(encoding="utf-8").splitlines() if ln.strip()]
    walls = [float(x[5]) for x in jobs]
    peaks = [float(x[6]) for x in jobs]
    t0, t1 = min(float(x[2]) for x in jobs), max(float(x[3]) for x in jobs)
    res["wave"] = {"jobs": len(jobs), "wall_s_min": min(walls), "wall_s_max": max(walls), "peak_mb_max": max(peaks), "peak_mb_sum": sum(peaks), "span_s": t1 - t0, "rc_bad": sum(x[4] != "0" for x in jobs)}
    (D / "detail_r34.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=None, default=str)[:9000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
