"""CA3 pyramidal burstiness, hc-3 session ec013.978 (awake rat, linear track; owner 2026-11-04, report only).

Data and position/running/field definitions as a0/hc3_ca3_fields.py (CRCNS hc-3, Mizuseki et al. 2013, doi
10.6080/K09G5JRZ; cite, do not redistribute). Burst (owner): a run of 2 or more spikes with every ISI <= 6 ms.
Reported, pooled over CA3 pyramidal cells and as the median of per-cell values (cells with at least 50 spikes):
share of spikes in bursts, spikes per burst, intraburst ISI, burst rate (bursts per s), over the whole session and
in-field (running, inside the cell's field bins in its preferred direction; cells with a field only). Compared with
Kowalski 2016 (anaesthetised, whole cell: 6.4 spikes per burst, ISI 4.9 ms; F1324). Rows appended to facts/data_stats.csv.

    python -I a0/hc3_bursts.py
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from a0 import hc3_ca3_fields as F  # noqa: E402

ISI_MAX = 0.006


def bursts(st):
    st = np.sort(st)
    if len(st) < 2:
        return [], st
    isi = np.diff(st)
    inb = isi <= ISI_MAX
    out, i = [], 0
    while i < len(isi):
        if inb[i]:
            j = i
            while j < len(isi) and inb[j]:
                j += 1
            out.append(st[i:j + 1])
            i = j
        else:
            i += 1
    return out, st


def stats(spike_sets, dur):
    n_sp = sum(len(s) for s in spike_sets)
    bl = [b for s in spike_sets for b in bursts(s)[0]]
    in_b = sum(len(b) for b in bl)
    isis = np.concatenate([np.diff(b) for b in bl]) if bl else np.array([])
    return {"n_spikes": int(n_sp), "n_bursts": len(bl), "share_spikes_in_bursts": in_b / n_sp if n_sp else None,
            "spikes_per_burst_mean": float(np.mean([len(b) for b in bl])) if bl else None,
            "spikes_per_burst_median": float(np.median([len(b) for b in bl])) if bl else None,
            "spikes_per_burst_p90": float(np.percentile([len(b) for b in bl], 90)) if bl else None,
            "intraburst_isi_ms_mean": float(isis.mean() * 1000) if len(isis) else None,
            "intraburst_isi_ms_median": float(np.median(isis) * 1000) if len(isis) else None,
            "burst_rate_hz": len(bl) / dur if dur > 0 else None}


def main():
    D, S = F.DIR, F.SESS
    whl = np.loadtxt(D / f"{S}.whl")
    a, b = whl[:, :2], whl[:, 2:4]
    ok_a, ok_b = (a >= 0).all(1), (b >= 0).all(1)
    pos = np.where(ok_a[:, None] & ok_b[:, None], (a + b) / 2, np.where(ok_a[:, None], a, b))
    valid = ok_a | ok_b
    p = pos[valid]
    mu = p.mean(0)
    u = np.linalg.svd(p - mu, full_matrices=False)[2][0]
    proj = np.full(len(pos), np.nan)
    proj[valid] = (p - mu) @ u
    lo, hi = np.nanpercentile(proj, [2, 98])
    L = hi - lo
    t = np.arange(len(pos)) / F.FPOS
    sm = proj.copy()
    good = ~np.isnan(sm)
    sm[good] = np.convolve(np.where(good, proj, 0)[good], np.ones(5) / 5, mode="same")
    v = np.gradient(np.where(good, sm, np.nan)) * F.FPOS
    run = good & (np.abs(v) > 0.02 * L) & (proj >= lo) & (proj <= hi)
    d = np.sign(v)
    bins = np.zeros(len(pos), int)
    bins[good] = np.clip(((proj[good] - lo) / L * F.NB).astype(int), 0, F.NB - 1)
    occ = {s: np.bincount(bins[run & (d == s)], minlength=F.NB) / F.FPOS for s in (1, -1)}
    ids = F.cells()
    res_all = {}
    for ele in sorted({e for e, _ in ids}):
        res = np.loadtxt(D / f"{S}.res.{ele}", dtype=np.int64) / F.FS
        clu = np.loadtxt(D / f"{S}.clu.{ele}", dtype=np.int64)[1:]
        for e, c in ids:
            if e == ele and c > 1:
                res_all[(e, c)] = res[clu == c]
    dur = float(t[-1])
    per_cell, infield_sets, infield_time = [], [], 0.0
    for k, st in res_all.items():
        idx = np.clip(np.round(st * F.FPOS).astype(int), 0, len(pos) - 1)
        rm = {}
        for s in (1, -1):
            m = run[idx] & (d[idx] == s)
            cnt = np.bincount(bins[idx[m]], minlength=F.NB).astype(float)
            o = occ[s]
            rm[s] = np.where(F.gsmooth(o) >= 0.2, F.gsmooth(cnt) / np.maximum(F.gsmooth(o), 1e-9), np.nan)
        sd = 1 if np.nanmax(rm[1]) >= np.nanmax(rm[-1]) else -1
        r = rm[sd]
        pk = float(np.nanmax(r))
        j = int(np.nanargmax(r))
        lo_j, hi_j = j, j
        while lo_j > 0 and not np.isnan(r[lo_j - 1]) and r[lo_j - 1] >= 0.2 * pk:
            lo_j -= 1
        while hi_j < F.NB - 1 and not np.isnan(r[hi_j + 1]) and r[hi_j + 1] >= 0.2 * pk:
            hi_j += 1
        has = bool(pk >= 1.0 and hi_j - lo_j + 1 >= 3)
        row = {"cell": f"{k[0]}_{k[1]}", "has_field": has, **{f"all_{a_}": b_ for a_, b_ in stats([st], dur).items()}}
        if has:
            inf = run & (d == sd) & (bins >= lo_j) & (bins <= hi_j)
            ts = inf.sum() / F.FPOS
            sel = st[inf[idx]]
            # in-field spike sets: bursts may not span a gap between in-field samples; keep spikes only
            infield_sets.append(sel)
            infield_time += ts
            row.update({f"in_{a_}": b_ for a_, b_ in stats([sel], ts).items()}, infield_s=float(ts))
        per_cell.append(row)
    pooled_all = stats(list(res_all.values()), dur * len(res_all))
    pooled_in = stats(infield_sets, infield_time)
    big = [x for x in per_cell if x["all_n_spikes"] >= 50]
    med = lambda key, rows: float(np.median([x[key] for x in rows if x.get(key) is not None])) if any(x.get(key) is not None for x in rows) else None  # noqa: E731
    out = {"session": S, "isi_max_ms": ISI_MAX * 1000, "n_cells": len(res_all), "n_cells_ge50_spikes": len(big),
           "n_cells_with_field": sum(x["has_field"] for x in per_cell),
           "pooled_whole_session": pooled_all, "pooled_infield": pooled_in,
           "per_cell_median_whole": {k: med(f"all_{k}", big) for k in ("share_spikes_in_bursts", "spikes_per_burst_mean", "intraburst_isi_ms_median", "burst_rate_hz")},
           "per_cell_median_infield": {k: med(f"in_{k}", [x for x in big if x["has_field"]]) for k in ("share_spikes_in_bursts", "spikes_per_burst_mean", "intraburst_isi_ms_median", "burst_rate_hz")},
           "kowalski_2016_anaesthetised": {"spikes_per_burst": 6.4, "intraburst_isi_ms": 4.9, "fact": "F1324"}, "per_cell": per_cell}
    p_out = ROOT / "results" / "hc3" / "ca3_bursts_ec013.978.json"
    p_out.write_text(json.dumps(out, indent=1), encoding="utf-8")
    ds = ROOT / "facts" / "data_stats.csv"
    rows = list(csv.DictReader(ds.open(encoding="utf-8")))
    hdr = list(rows[0].keys())
    nxt = max(int(r["id"][1:]) for r in rows) + 1
    grp = "CA3_p ec013.978 linear"
    today = dt.date.today().isoformat()
    add = [("share of spikes in bursts (ISI <= 6 ms), pooled, whole session", pooled_all["share_spikes_in_bursts"], "fraction", len(res_all)),
           ("spikes per burst, pooled mean, whole session", pooled_all["spikes_per_burst_mean"], "count", len(res_all)),
           ("spikes per burst, pooled median, whole session", pooled_all["spikes_per_burst_median"], "count", len(res_all)),
           ("intraburst ISI, pooled median, whole session", pooled_all["intraburst_isi_ms_median"], "ms", len(res_all)),
           ("burst rate per cell, pooled, whole session", pooled_all["burst_rate_hz"], "Hz", len(res_all)),
           ("share of spikes in bursts, per-cell median (cells >= 50 spikes), whole session", out["per_cell_median_whole"]["share_spikes_in_bursts"], "fraction", len(big)),
           ("share of spikes in bursts, pooled, in-field running", pooled_in["share_spikes_in_bursts"], "fraction", out["n_cells_with_field"]),
           ("spikes per burst, pooled mean, in-field running", pooled_in["spikes_per_burst_mean"], "count", out["n_cells_with_field"]),
           ("intraburst ISI, pooled median, in-field running", pooled_in["intraburst_isi_ms_median"], "ms", out["n_cells_with_field"]),
           ("burst rate, pooled, in-field running", pooled_in["burst_rate_hz"], "Hz", out["n_cells_with_field"])]
    for q, val, un, n in add:
        rows.append({"id": f"S{nxt:04d}", "quantity": q, "value": f"{val:.6g}" if val is not None else "", "units": un, "group": grp, "n": n,
                     "script": "a0/hc3_bursts.py", "output": "results/hc3/ca3_bursts_ec013.978.json", "date": today})
        nxt += 1
    with ds.open("w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, fieldnames=hdr)
        w.writeheader()
        w.writerows(rows)
    print(json.dumps({k: v for k, v in out.items() if k != "per_cell"}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
