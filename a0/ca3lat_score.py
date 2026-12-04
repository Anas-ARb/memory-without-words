"""Item 45d line L0 (mechanism: learned inhibition is lateral), per arm. Declared in audits/ca3_lateral_inhibition_design_note.md.
Per seed: for each core c (keep "ref" sets with >= 5 cells):
  O_c = the CA3i cells in the top 10% of mean E->I w/w0 from c's cells (ca3sel_w.npz)
  d_c = mean I->E w/w0 from O_c onto CA3 cells NOT in c  minus  mean I->E w/w0 from O_c onto c's cells   (ca3lat_w.npz)
L0 per seed = mean over cores of d_c. Pass: mean over 9 seeds > 0 by > 2 SE.
    python -m a0.ca3lat_score <out json> <wave dir> <arm prefix, e.g. A>
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

import numpy as np

JOBS = [("L1", s) for s in (119, 125, 126, 127, 128)] + [("L1w", s) for s in (116, 117, 119, 120)]


def l0(d):
    e = np.load(Path(d, "ca3sel_w.npz"))
    i = np.load(Path(d, "ca3lat_w.npz"))
    a3, ai = int(e["ca3_start"]), int(e["ca3i_start"])
    e_pre, e_post, e_w = e["pre"] - a3, e["post"] - ai, e["w_over_w0"].astype(np.float64)
    i_pre, i_post, i_w = i["pre"] - ai, i["post"] - a3, i["w_over_w0"].astype(np.float64)
    n_i = int(max(e_post.max(), i_pre.max())) + 1
    k = json.load(open(glob.glob(f"{d}/*_keep.json")[0]))
    out = []
    for cells in k["ref"].values():
        if len(cells) < 5:
            continue
        c = np.asarray(cells)
        m = np.isin(e_pre, c)
        s = np.bincount(e_post[m], weights=e_w[m], minlength=n_i)
        n = np.bincount(e_post[m], minlength=n_i)
        prof = np.where(n > 0, s / np.maximum(n, 1), -np.inf)
        own = np.argsort(prof)[::-1][: max(1, n_i // 10)]
        sel = np.isin(i_pre, own)
        tc = np.isin(i_post, c)
        if (sel & tc).any() and (sel & ~tc).any():
            out.append(float(i_w[sel & ~tc].mean() - i_w[sel & tc].mean()))
    return float(np.mean(out)), len(out)


def main(out, wave, arm):
    W = Path(wave)
    per, errs = {}, {}
    for a, s in JOBS:
        try:
            v, n = l0(W / f"{arm}_{a}_{s}")
            per[f"{a}_{s}"] = {"l0": v, "n_cores": n}
        except Exception as e:  # reported, never hidden
            errs[f"{a}_{s}"] = repr(e)
    x = np.array([p["l0"] for p in per.values()])
    summ = [float(x.mean()), float(x.std(ddof=1) / np.sqrt(len(x))), int(len(x))] if len(x) > 1 else None
    res = {"arm": arm, "per_seed": per, "l0": summ, "L0": bool(summ and summ[0] > 2 * summ[1]), "errors": errs}
    Path(out).write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({"arm": arm, "l0": summ, "L0": res["L0"], "errors": errs}))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2], sys.argv[3]))
