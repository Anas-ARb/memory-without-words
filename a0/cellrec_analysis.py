"""CELLREC analysis (owner 2026-11-04): are the never-potentiated own-core pairs the cells silent under the partial cue?
One seed (115), CX base ii g66, PC rerun with per-cell recording (results/crec). Analysis only.

Per test memory (bite at 4, danger at 1; g66 reference core as recorded by PC1):
1. Per core cell: share of its incoming own-core set-3 synapses never potentiated (unmarked), and its read spikes under
   the full cue (f 0) and the 50% and 75% partial cues at its place.
2. Silent (0 spikes at f 0.5) against responding core cells: mean unmarked incoming share, mean unmarked outgoing share;
   Spearman rank correlation of f 0.5 spikes with the marked incoming share.
3. Mechanism: for every own-core pair, the presynaptic cell's spike count within 2 s of each of the post cell's plateaus
   (max over its plateaus), marked against unmarked pairs.
4. Bit identity: the PC run's rates against the server's CX ii g66 seed 115 file.

    python -m a0.cellrec_analysis
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "results" / "crec"
TAG = "r6a_q10_q5_q6_a36_cfg66_w1001_d5_s3n0_pc1_rp_il_cx_crec_s115"
SERVER = ROOT / "results" / "cx_cloud" / "full" / "cx" / "r6a_q10_q5_q6_a36_cfg66_w1001_d5_s3n0_pc1_rp_il_cx_s115.json"


def spearman(a, b):
    ra, rb = np.argsort(np.argsort(a)), np.argsort(np.argsort(b))
    return float(np.corrcoef(ra, rb)[0, 1]) if len(a) > 2 else None


def main():
    z = np.load(D / f"{TAG}_cellrec.npz")
    j = json.loads((D / f"{TAG}.json").read_text(encoding="utf-8"))
    pre, post, mk = z["s3_pre"], z["s3_post"], z["s3_marked"]
    pp, pc_ = z["plat_post"], z["plat_counts"]
    c0 = int(j["q6b"]["ca3_0"])                       # plat_counts columns are CA3 cells from c.sl["ca3"][0]
    res = {}
    for mem in ("bite", "danger"):
        k = f"pc1_{mem}_core"
        if k not in z.files:
            res[mem] = {"missing": True}
            continue
        core = z[k].astype(np.int64)
        f0, f5, f75 = z[f"pc1_{mem}_f0.0"], z[f"pc1_{mem}_f0.5"], z[f"pc1_{mem}_f0.75"]
        own = np.isin(pre, core) & np.isin(post, core)
        op, oq, om = pre[own], post[own], mk[own]
        inc = np.array([1.0 - om[oq == x].mean() if np.any(oq == x) else np.nan for x in core])   # unmarked incoming share
        out = np.array([1.0 - om[op == x].mean() if np.any(op == x) else np.nan for x in core])
        silent = f5 == 0
        ok = ~np.isnan(inc)
        # mechanism: pre spikes near the post's plateaus
        rows = {int(x): np.nonzero(pp == x)[0] for x in np.unique(oq)}
        near = np.array([int(pc_[rows[int(q)], int(p) - c0].max()) if len(rows.get(int(q), [])) else -1 for p, q in zip(op, oq)])
        have = near >= 0
        res[mem] = {
            "n_core": int(len(core)), "n_own_pairs": int(own.sum()), "share_unmarked_pairs": float(1 - om.mean()),
            "core_spikes_f0_f05_f075_mean": [float(f0.mean()), float(f5.mean()), float(f75.mean())],
            "silent_at_f05": int(silent.sum()), "silent_at_f0": int((f0 == 0).sum()),
            "unmarked_in_share_silent": float(np.nanmean(inc[silent])) if silent.any() else None,
            "unmarked_in_share_responding": float(np.nanmean(inc[~silent])) if (~silent).any() else None,
            "unmarked_out_share_silent": float(np.nanmean(out[silent])) if silent.any() else None,
            "unmarked_out_share_responding": float(np.nanmean(out[~silent])) if (~silent).any() else None,
            "spearman_f05_spikes_vs_marked_in_share": spearman(f5[ok], 1 - inc[ok]),
            "spearman_f0_spikes_vs_marked_in_share": spearman(f0[ok], 1 - inc[ok]),
            "near_pre_spikes_marked_p10_p50_p90": np.percentile(near[have & om], [10, 50, 90]).tolist() if np.any(have & om) else None,
            "near_pre_spikes_unmarked_p10_p50_p90": np.percentile(near[have & ~om], [10, 50, 90]).tolist() if np.any(have & ~om) else None,
            "pairs_without_a_recorded_post_plateau": int((~have).sum()),
        }
    sv = json.loads(SERVER.read_text(encoding="utf-8"))
    res["bit_identity_vs_server"] = {"rates_equal": sv["rates"] == j["rates"], "pc1_rows_equal": sv["pc1"]["rows"] == j["pc1"]["rows"],
                                      "cx_equal": sv.get("cx") == j.get("cx")}
    (ROOT / "results" / "cellrec_analysis.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
