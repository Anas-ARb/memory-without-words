"""Bit-identity compare of two job outputs (Item 7 brake 2): every array in keep.npz and percell.npz, keep.json and
run.json / result json with timing and version fields dropped. Exit 0 only if all equal.
    python -m a0.bitid_cmp <folder_a> <folder_b> <tag>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

DROP = {"wall_s", "peak_rss_mb", "version", "t_wall", "wall", "elapsed_s", "out", "out_dir", "time", "ts"}


def strip(o):
    if isinstance(o, dict):
        return {k: strip(v) for k, v in o.items() if k not in DROP and not k.startswith("wall")}
    if isinstance(o, list):
        return [strip(v) for v in o]
    return o


def diff_json(a, b, path=""):
    if type(a) is not type(b):
        return [path or "/"]
    if isinstance(a, dict):
        out = [path + "/" + k for k in set(a) ^ set(b)]
        for k in set(a) & set(b):
            out += diff_json(a[k], b[k], path + "/" + k)
        return out
    if isinstance(a, list):
        if len(a) != len(b):
            return [path + f" len {len(a)} vs {len(b)}"]
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            out += diff_json(x, y, f"{path}[{i}]")
        return out
    return [] if a == b or (isinstance(a, float) and isinstance(b, float) and np.isnan(a) and np.isnan(b)) else [path]


def main(a, b, tag):
    A, B = Path(a), Path(b)
    bad, n = [], 0
    for suf in ("_keep.npz", "_percell.npz"):
        x, y = np.load(A / f"{tag}{suf}", allow_pickle=False), np.load(B / f"{tag}{suf}", allow_pickle=False)
        for k in sorted(set(x.files) | set(y.files)):
            n += 1
            if k not in x.files or k not in y.files or x[k].shape != y[k].shape or not np.array_equal(x[k], y[k], equal_nan=True):
                bad.append(f"{suf}:{k}")
    for suf in ("_keep.json", "_run.json", ".json"):
        fa, fb = A / f"{tag}{suf}", B / f"{tag}{suf}"
        if not fa.exists() or not fb.exists():
            bad.append(f"{suf}: missing")
            continue
        d = diff_json(strip(json.loads(fa.read_text(encoding="utf-8"))), strip(json.loads(fb.read_text(encoding="utf-8"))))
        n += 1
        if d:
            bad.append(f"{suf}: {len(d)} diffs, first {d[:5]}")
    print(json.dumps({"compared": n, "different": bad, "identical": not bad}, indent=1))
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
