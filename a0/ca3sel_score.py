"""Item 45c scorer: S1 and S5 and K (declared in audits/2026-11-12_item45c_declared.md before the wave).
S2 (false_strict), S3 (strict) and S4 (recruited) come from a0.k44 run on the same wave (paired on minus ref).
Per seed (9 seeds; mean +- SE, 2 SE rule):
  S1a  mean over cores of [mean w/w0 of CA3->CA3i synapses from core cells] minus [mean w/w0 from all other CA3 cells]  > 2 SE
  S1b  mean over core pairs of the Pearson r between their CA3i weight profiles (per CA3i cell: mean w/w0 from that core);
       pass if mean + 2 SE < 0.5 (different cores bind different CA3i cells)
  S1 passes if S1a and S1b pass.
  S5   day 5 CA3i rate on / ref: mean -+ 2 SE inside [0.5, 2]; and no CA3i cell above 100 Hz over day 5 wake in any on run
  K    on minus ref, day 5 rates of DG, CA1, CA1r: every |mean| <= 2 SE
Cores: the keep file's "ref" sets with >= 5 cells.
    python -m a0.ca3sel_score <out json> <wave dir>
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

import numpy as np

JOBS = [("L1", s) for s in (119, 125, 126, 127, 128)] + [("L1w", s) for s in (116, 117, 119, 120)]


def _main_json(d):
    return [f for f in glob.glob(f"{d}/*.json") if not f.endswith(("_keep.json", "_run.json")) and not Path(f).name.startswith("ca3sel")][0]


def rates(d, day=5):
    return {r["day"]: r for r in json.load(open(_main_json(d)))["rates"]}[day]


def s1(d):
    z = np.load(Path(d, "ca3sel_w.npz"))
    w, pre, post = z["w_over_w0"].astype(np.float64), z["pre"], z["post"]
    pre_l = pre - int(z["ca3_start"])
    post_l = post - int(z["ca3i_start"])
    n_i = int(post_l.max()) + 1
    k = json.load(open(glob.glob(f"{d}/*_keep.json")[0]))
    cores = [np.asarray(v) for v in k["ref"].values() if len(v) >= 5]
    diffs, profs = [], []
    for c in cores:
        m = np.isin(pre_l, c)
        diffs.append(w[m].mean() - w[~m].mean())
        s = np.bincount(post_l[m], weights=w[m], minlength=n_i)
        n = np.bincount(post_l[m], minlength=n_i)
        profs.append(np.where(n > 0, s / np.maximum(n, 1), np.nan))
    rs = []
    for i in range(len(profs)):
        for j in range(i + 1, len(profs)):
            a, b = profs[i], profs[j]
            ok = ~np.isnan(a) & ~np.isnan(b)
            if ok.sum() > 10 and a[ok].std() > 0 and b[ok].std() > 0:
                rs.append(float(np.corrcoef(a[ok], b[ok])[0, 1]))
    return float(np.mean(diffs)), (float(np.mean(rs)) if rs else float("nan")), len(cores)


def ms(x):
    x = np.asarray(x, dtype=float)
    return [round(float(x.mean()), 5), round(float(x.std(ddof=1) / np.sqrt(len(x))), 5), int(len(x))]


def main(out, wave):
    W = Path(wave)
    per, errs = {}, {}
    for arm, s in JOBS:
        on, ref = W / f"{__import__('os').environ.get('K44_ON', 'on')}_{arm}_{s}", W / f"ref_{arm}_{s}"
        try:
            ro, rr = rates(on), rates(ref)
            a, b, nc = s1(on)
            z = np.load(glob.glob(f"{on}/*_percell.npz")[0])
            d5 = list(z["days"]).index(5)
            mx = float((z["ca3i_wake"][d5] / (z["ms_wake"][d5] / 1000.0)).max())
            per[f"{arm}_{s}"] = {"s1a": a, "s1b": b, "n_cores": nc, "ca3i_ratio": ro["ca3i"] / rr["ca3i"], "ca3i_max_hz_d5": mx,
                                 "k_dg": ro["dg"] - rr["dg"], "k_ca1": ro["ca1"] - rr["ca1"], "k_ca1r": ro["ca1r"] - rr["ca1r"]}
        except Exception as e:  # reported, never swallowed silently
            errs[f"{arm}_{s}"] = repr(e)
    v = list(per.values())
    summ = {k: ms([x[k] for x in v]) for k in ("s1a", "s1b", "ca3i_ratio", "ca3i_max_hz_d5", "k_dg", "k_ca1", "k_ca1r")} if v else {}
    lines = {}
    if v:
        S1a = summ["s1a"][0] > 2 * summ["s1a"][1]
        S1b = summ["s1b"][0] + 2 * summ["s1b"][1] < 0.5
        lines = {"S1a": S1a, "S1b": S1b, "S1": S1a and S1b,
                 "S5": (summ["ca3i_ratio"][0] - 2 * summ["ca3i_ratio"][1] >= 0.5 and summ["ca3i_ratio"][0] + 2 * summ["ca3i_ratio"][1] <= 2.0
                        and max(x["ca3i_max_hz_d5"] for x in v) < 100.0),
                 "K": all(abs(summ[k][0]) <= 2 * summ[k][1] for k in ("k_dg", "k_ca1", "k_ca1r"))}
    Path(out).write_text(json.dumps({"per_seed": per, "summary": summ, "lines": lines, "errors": errs}, indent=1), encoding="utf-8")
    print(json.dumps({"lines": lines, "errors": errs}))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
