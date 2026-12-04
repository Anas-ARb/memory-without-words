"""Item 74 Step 1 + (b) (audits/2026-12-04_item74b_declared.md): day-10 IL reference, Item 71 re-read against it, and the
IL stop-day switch (on) vs the Item 71 control (off). Read only, numpy only; same rules as a0/score71s2.py.
    python -m a0.score74b <out json> [<repo root>]
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

import numpy as np

OUT = sys.argv[1]
ROOT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import score74a as A  # noqa: E402  (its module-level argv read is harmless: same out/root order)

I74 = ROOT / "results" / "i74b"
I71 = ROOT / "results" / "i71s2_cloud" / "results" / "i71s2"
SEEDS = [(1170, 117), (1170, 119), (1001, 128)]
HIGH = ("bite", "danger")
IL5 = {(1170, 117): ROOT / "results" / "w2_cloud" / "results" / "w2",
       (1170, 119): ROOT / "results" / "i31_cloud" / "results" / "i31" / "ilw_119",
       (1001, 128): ROOT / "results" / "i31_cloud" / "results" / "i31" / "il_128"}


def il_median(d: Path, w: int, s: int, days: int):
    tag = f"cfg66_w{w}_d{days}_pc1_rp_il"
    f = d / f"r6a_q10_q5_q6_a36_{tag}_s{s}.json"
    if not f.exists():
        return None
    j = json.loads(f.read_text(encoding="utf-8"))
    out = {}
    for h in HIGH:
        rows = [x for x in j["pc1"]["rows"] if x["group"] == h and x["f"] == 0.0]
        out[h] = float(np.median(list(rows[0]["core_Q"].values()))) if rows else None
    return out


def strict_of(R, core, Acue, n):
    inc = np.zeros(n, bool)
    inc[core] = True
    cue = np.zeros(n, bool)
    cue[Acue] = True
    act = R & ~cue
    inside, false = int((inc & (act | cue)).sum()), int((~inc & act).sum())
    return inside / max(1, inside + false)


def arm(d: Path, ref10):
    b = A.base_of(d)
    z = np.load(b + "_keep.npz")
    k = json.loads(Path(b + "_keep.json").read_text(encoding="utf-8"))
    j = json.loads(Path(b + ".json").read_text(encoding="utf-8"))
    n = int(z["c0_y"].shape[0])
    res = {}
    for h in HIGH:
        rec, st = [], []
        for i, m in enumerate(k["meta"]):
            if m["memory"] != h:
                continue
            Acue, B, core = (z[f"c{i}_{q}"].astype(np.int64) for q in ("A", "B", "core"))
            R = A.recset(z[f"c{i}_y"].astype(np.int64), z[f"c{i}_base"].astype(np.int64), Acue)
            rec.append(float(R[B].mean()))
            st.append(strict_of(R, core, Acue, n))
        vals = list(j["cue30"]["rgate"]["core_Q_final"][h].values())
        res[h] = {"recruited": float(np.mean(rec)), "strict": float(np.mean(st)), "n": len(rec),
                  "G2_d10ref": (round(float(np.median(vals)) / ref10[h], 4) if ref10 and ref10.get(h) else None)}
    extra, _, _ = A.one(d)
    for h in HIGH:
        if h in extra["mem"]:
            res[h].update({q: extra["mem"][h][q] for q in ("wrong_per_trial", "inh_onto_core", "inh_onto_wrong", "input_from_core_wrong")})
    il = j.get("iltd") or {}
    res["iltd"] = {q: il.get(q) for q in ("updates", "stop_day", "skipped_windows", "set4_ratio_core_p5_p50_p95")}
    return res


def main():
    res = {"seeds": {}}
    for w, s in SEEDS:
        key = f"w{w}_s{s}"
        r = {"il_ref_d5": il_median(IL5[(w, s)], w, s, 5), "il_ref_d10": il_median(I74 / f"ilref_{w}_{s}", w, s, 10)}
        ref10 = r["il_ref_d10"]
        for tag, d in (("off_c71", I71 / f"c_{w}_{s}"), ("t71", I71 / f"t_{w}_{s}"), ("on_il5", I74 / f"il5_{w}_{s}")):
            if d.exists() and glob.glob(str(d / "*_keep.npz")):
                try:
                    r[tag] = arm(d, ref10)
                except Exception as e:  # reported, never hidden
                    r[tag] = {"error": repr(e)}
        res["seeds"][key] = r
    S = res["seeds"]

    def per(f):
        out = []
        for v in S.values():
            try:
                out.append(bool(f(v)))
            except (KeyError, TypeError):
                out.append(None)
        return out
    g = lambda v, a, h, q: v[a][h][q]  # noqa: E731
    res["lines"] = {
        "M_inh_core_up": per(lambda v: g(v, "on_il5", "bite", "inh_onto_core") > g(v, "off_c71", "bite", "inh_onto_core")),
        "P2_wrong_down": per(lambda v: g(v, "on_il5", "bite", "wrong_per_trial") < g(v, "off_c71", "bite", "wrong_per_trial")),
        "L1_strict_plus003": per(lambda v: g(v, "on_il5", "bite", "strict") >= g(v, "off_c71", "bite", "strict") + 0.03),
        "L2_recall_kept": per(lambda v: g(v, "on_il5", "bite", "recruited") >= g(v, "off_c71", "bite", "recruited") - 0.03),
        "L3_G2_le_125_on": per(lambda v: all(g(v, "on_il5", h, "G2_d10ref") <= 1.25 for h in HIGH)),
        "P7_ilref_bite_up": per(lambda v: v["il_ref_d10"]["bite"] > v["il_ref_d5"]["bite"]),
        "P8_c71_bite_G2_le_125": per(lambda v: g(v, "off_c71", "bite", "G2_d10ref") <= 1.25),
    }
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
