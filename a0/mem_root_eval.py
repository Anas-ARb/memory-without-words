"""Evaluate the memory root-cause wave (owner 2026-11-06): per-arm day table, top phases, tracemalloc growth, attribute sizes
(deep() counted owned array data twice in the first wave: array-held attributes are halved here), and the identity check
against results/tc_merged (arm a, seed 115).
    python -m a0.mem_root_eval [folder]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "results" / "tc_merged" / "tc"
STEM = "r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_tcs3_s115"


def identity(d):
    ref = json.loads((REF / f"{STEM}.json").read_text(encoding="utf-8"))
    st = STEM.replace("_tcs3_", "_tcs3_lean_") if (d / f"{STEM.replace('_tcs3_', '_tcs3_lean_')}.json").exists() else STEM
    x = json.loads((d / f"{st}.json").read_text(encoding="utf-8"))
    diff = sorted({k for a, b in zip(ref["rates"], x["rates"]) for k in a if a[k] != b.get(k)})
    pa, pb = np.load(REF / f"{STEM}_percell.npz"), np.load(d / f"{st}_percell.npz")
    return {"rates_keys_differing": diff, "pc1_rows_equal": ref["pc1"]["rows"] == x["pc1"]["rows"], "tc_equal": ref["tc"] == x["tc"],
            "percell_equal": all(np.array_equal(pa[k], pb[k]) for k in pa.files), "days": len(x["rates"])}


def main():
    D = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "results" / "memroot_cloud" / "full" / "memroot"
    res = {}
    for arm in sorted(p.name for p in D.iterdir() if p.is_dir() and (p / "mem.json").exists() and p.name != "smoke"):
        m = json.loads((D / arm / "mem.json").read_text(encoding="utf-8"))
        rows = [{k: r.get(k) for k in ("day", "rss_start", "rss_end", "hwm", "traced_mb", "rss_after_gc", "rss_after_trim", "gc_unreachable", "mallinfo", "nrt") if r.get(k) is not None} for r in m["days"]]
        ph = sorted(m["phases"].items(), key=lambda kv: -kv[1]["sum_up"])[:12]
        f = D / f"rss_{arm}.txt"
        ext = None
        if f.exists():
            v = [ln.split() for ln in f.read_text().splitlines()]
            v = [(int(a[1]) / 1024, int(a[2]) / 1024) for a in v if len(a) == 3]
            ext = {"max_rss": round(max(a for a, _ in v)), "hwm": round(max(b for _, b in v)), "n": len(v)}
        res[arm] = {"wall_s": m.get("wall_s"), "days": rows, "sampler": ext, "end": m["stages"].get("end"), "mallinfo_end": m.get("mallinfo_end"), "nrt_end": m.get("nrt_end"),
                    "top_phases": [{"phase": k, "n": v["n"], "first": round(v["first_rss"]), "last": round(v["last_rss"]), "up": round(v["sum_up"]), "down": round(v["sum_down"]), "hwm": round(v["hwm"])} for k, v in ph],
                    "identity": identity(D / arm)}
        if arm == "trace":
            res[arm]["top_by_day"] = {r["day"]: r.get("top") for r in m["days"]}
            res[arm]["growth_by_day"] = {r["day"]: r.get("growth") for r in m["days"]}
            res[arm]["attrs_halved_arrays_by_day"] = {r["day"]: {k: round(v / 2, 1) for k, v in (r.get("attrs") or {}).items()} for r in m["days"]}
    out = D / "mem_eval.json"
    out.write_text(json.dumps(res, indent=1), encoding="utf-8")
    for arm, v in res.items():
        print("==", arm, "wall", v["wall_s"], "sampler", v["sampler"], "identity", v["identity"])
        for r in v["days"]:
            print("  ", {k: r[k] for k in r if k not in ("mallinfo", "nrt")}, "malloc", r.get("mallinfo"), "nrt", r.get("nrt"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
