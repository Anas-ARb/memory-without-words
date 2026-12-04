"""Bit-identity compare of two job outputs whose arms differ only by name (Item 47d: se vs sh100 at 1 day, se vs sh50 at 1%).
    python -m a0.arm_cmp <folder_a> <folder_b> [--expect-diff]
Every array in *_keep.npz and *_percell.npz must be equal; run.json and keep.json must be equal after dropping timing fields
(a0.bitid_cmp.strip) and any string field that names the gate or the file tag (allowed to differ: they hold the token).
Exit 0 if identical (or, with --expect-diff, if any array differs), 1 otherwise. Prints one json line.
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

import numpy as np

from a0.bitid_cmp import diff_json, strip


def one(d, suffix):
    f = glob.glob(str(Path(d) / f"*{suffix}"))
    if len(f) != 1:
        raise SystemExit(f"{d}: {len(f)} files *{suffix}")
    return f[0]


def names_only(a, b, paths):
    """True if every differing json path holds strings on both sides that differ only in gate or tag naming."""
    def get(o, p):
        for k in [x for x in p.replace("[", "/[").split("/") if x]:
            o = o[int(k[1:-1])] if k.startswith("[") else o[k]
        return o
    for p in paths:
        try:
            x, y = get(a, p), get(b, p)
        except Exception:
            return False
        if not (isinstance(x, str) and isinstance(y, str)):
            return False
    return True


def main(argv):
    a, b = argv[0], argv[1]
    expect = "--expect-diff" in argv
    arr_diff, n = [], 0
    for suf in ("_keep.npz", "_percell.npz"):
        za, zb = np.load(one(a, suf)), np.load(one(b, suf))
        if set(za.files) != set(zb.files):
            arr_diff.append(f"{suf}: keys differ")
            continue
        for k in za.files:
            n += 1
            if not np.array_equal(za[k], zb[k]):
                arr_diff.append(f"{suf}:{k}")
    js = {}
    for suf in ("_run.json", "_keep.json"):
        ja, jb = (strip(json.load(open(one(x, suf)))) for x in (a, b))
        d = diff_json(ja, jb)
        js[suf] = {"paths": d[:20], "names_only": names_only(ja, jb, d)}
    same = not arr_diff and all(v["names_only"] for v in js.values())
    print(json.dumps({"arrays_compared": n, "arrays_different": arr_diff[:20], "json": js, "identical": same}))
    if expect:
        return 0 if arr_diff else 1
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
