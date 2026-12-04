"""Exact-resume check (owner 2026-11-07). Compares the uninterrupted job with the job resumed from its saved state, same machine: every array in the keep file and the cue30 rows, day rates and spikes must be equal.
    python -m a0.ckpt_check <folder a> <folder b>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np


def main():
    a, b = Path(sys.argv[1]), Path(sys.argv[2])
    fa = next(a.glob("*_keep.npz"))
    za, zb = np.load(fa), np.load(b / fa.name)
    diff = [k for k in za.files if not np.array_equal(za[k], zb[k])]
    miss = sorted(set(za.files) ^ set(zb.files))
    ja = json.loads(fa.with_name(fa.name.replace("_keep.npz", ".json")).read_text(encoding="utf-8"))
    jb = json.loads((b / fa.name.replace("_keep.npz", ".json")).read_text(encoding="utf-8"))
    rows = (ja.get("cue30") or {}).get("rows", [])
    rb = (jb.get("cue30") or {}).get("rows", [])
    rates = ja["rates"] == jb["rates"]
    res = {"arrays": len(za.files), "arrays_differ": diff[:10], "arrays_missing": miss[:10], "rows": len(rows), "rows_equal": sum(x == y for x, y in zip(rows, rb)), "rates_equal": rates}
    res["pass"] = not diff and not miss and len(rows) == len(rb) and res["rows_equal"] == len(rows) and rates
    print(json.dumps(res))
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
