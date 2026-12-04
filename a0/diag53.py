"""Item 53 S1 diagnosis (0 EUR, read-only on saved outputs): how many set-3 synapses can fire a branch on their own
(w / w_start >= theta_b = 10), per arm, at day 5. Also the old L1 (45c) for comparison.
    python -m a0.diag53 <pilot dir> [old L1 dir]
"""
from __future__ import annotations

import glob
import sys
from pathlib import Path

import numpy as np

THETA = 10.0


def one(d):
    f = glob.glob(str(Path(d) / "*_keep.npz"))
    if not f:
        f = glob.glob(str(Path(d) / "**" / "*_keep.npz"), recursive=True)
    z = np.load(f[0])
    w, ws = z["w_s3"].astype(float), float(np.median(z["w_start"])) if "w_start" in z else None
    if ws is None or not np.isfinite(ws) or ws <= 0:
        ws = 2.9825
    u = w / ws
    post = z["s3_post"]
    big = u >= THETA
    cells = np.unique(post[big]).size
    return {"file": Path(f[0]).name, "n_s3": int(w.size), "w_start_used": round(ws, 4), "u_max": round(float(u.max()), 2),
            "n_alone": int(big.sum()), "frac_alone": round(float(big.mean()), 5), "post_cells_with_one": int(cells),
            "u_p99": round(float(np.percentile(u, 99)), 2)}


def main(argv):
    pd = Path(argv[0])
    for a in ("ilw_117", "ref_L1w_117", "se_L1w_117"):
        print(a, one(pd / a))
    if len(argv) > 1:
        print("old_L1", one(argv[1]))


if __name__ == "__main__":
    main(sys.argv[1:])
