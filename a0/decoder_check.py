"""Item D (owner 2026-11-07): what a simple readout needs from CA3, from saved keep files only, no run.
Readout: cosine match between the active CA3 set of a cue read (cued cells plus cells that fired) and each memory core template (every (memory, place) core).
The read is decoded right if the cued memory's own core scores highest. A false cell is harmless for this readout if decoding stays right with a clear margin.
Margin = (own score - best other score) / own score. Reports correct share and margin against strict and adjusted precision, binned, over every saved cue read.
    python -m a0.decoder_check [without_cue | with_cue]
With the cue in the active set the cued half alone picks its own core, so every read decodes right (1,056 of 1,056): that readout tests nothing. The default leaves the cued cells out.
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

MODE = sys.argv[1] if len(sys.argv) > 1 else "without_cue"
sys.argv = sys.argv[:1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from cpm import world as W  # noqa: E402
from a0 import fcheck2_eval as F2  # noqa: E402

KEYS = ("y", "base", "A", "B", "core")
BINS = (0.0, 0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.95, 1.01)


def runs():
    for folder in ("s1", "s12", "mg_cloud/full/mg", "mg1212_cloud/full/mg12"):
        d = ROOT / "results" / folder
        for f in sorted(d.glob("*_keep.npz")):
            if "cfg66" in f.name:
                yield folder, f


def main():
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    w = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    rows = []
    for folder, f in runs():
        z = np.load(f)
        k = json.loads(f.with_name(f.name.replace("_keep.npz", "_keep.json")).read_text(encoding="utf-8"))
        ref = F2.cores(k)
        keys = sorted(ref)
        T = np.zeros((len(keys), 8000), bool)
        for i, key in enumerate(keys):
            T[i, list(ref[key])] = True
        tn = T.sum(1).astype(float)
        for i, x in enumerate(k["meta"]):
            c = {q: z[f"c{i}_{q}"].astype(np.int64) for q in KEYS}
            act = c["y"] > 0
            act[c["A"]] = MODE == "with_cue"                  # without the cue: the readout sees only what recall added
            if not act.any():
                continue
            sc = (T & act).sum(1) / np.sqrt(max(act.sum(), 1) * tn)
            own = keys.index((x["g"], x["P"]))
            other = np.delete(sc, own)
            tk = F2.together(ref, x["g"], x["P"], vis)
            assoc = [keys.index(q) for q in tk]
            non_assoc = np.delete(sc, [own] + assoc) if len(sc) > 1 + len(assoc) else np.zeros(1)
            excl = set().union(*[ref[q] for q in tk]) if tk else set()
            s = F2.scores(c, ref, excl)
            rows.append({"folder": folder, "f": x["f"], "drive": x["drive"], "memory": x["memory"], "precision_strict": s["precision_strict"], "precision_adjusted": s["precision_adjusted"], "recruited": s["recruited"],
                         "correct": bool(sc[own] > other.max()), "margin": float((sc[own] - other.max()) / sc[own]), "margin_vs_unrelated": float((sc[own] - non_assoc.max()) / sc[own]),
                         "memory_correct": bool(keys[int(np.argmax(sc))][0] == x["g"]), "top_other_is_associate": bool(len(assoc) and np.argmax(np.where(np.arange(len(sc)) == own, -1, sc)) in assoc)})
    out = {"n_reads": len(rows), "by_strict": [], "by_adjusted": []}
    for key, name in (("precision_strict", "by_strict"), ("precision_adjusted", "by_adjusted")):
        for lo, hi in zip(BINS[:-1], BINS[1:]):
            r = [q for q in rows if lo <= q[key] < hi]
            if r:
                out[name].append({"bin": [lo, hi], "reads": len(r), "correct": round(float(np.mean([q["correct"] for q in r])), 3), "margin_median": round(float(np.median([q["margin"] for q in r])), 3),
                                  "margin_p10": round(float(np.percentile([q["margin"] for q in r], 10)), 3), "margin_vs_unrelated_p10": round(float(np.percentile([q["margin_vs_unrelated"] for q in r], 10)), 3),
                                  "top_other_associate": round(float(np.mean([q["top_other_is_associate"] for q in r])), 3), "recruited_mean": round(float(np.mean([q["recruited"] for q in r])), 3)})
    (ROOT / "results" / f"decoder_check_{MODE}.json").write_text(json.dumps({"summary": out, "rows": rows}), encoding="utf-8")
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
