"""CA3 pyramidal in-field rates on the linear track, hc-3 session ec013.978 (owner 2026-11-03, report only).

Data: CRCNS hc-3 (Mizuseki, Sirota, Pastalkova, Diba, Buzsaki 2013, doi 10.6080/K09G5JRZ; cite, do not redistribute),
local copy data/crcns_hc3/ec013.978_x/ (only .res, .clu, .whl, .xml extracted), metadata zip for cell identity.
Format (hc-3 description v0.9): spike times .res.N at 20 kHz (xml samplingRate 20000), cluster ids .clu.N (first line =
number of clusters; clusters 0 and 1 are noise / unsortable and are dropped); position .whl at 39.0625 Hz, columns
x1 y1 x2 y2 (two LEDs), -1 = not tracked. Cell identity: metadata cell table (topdir ec013.56, ele = shank, clu, region,
cellType); CA3 pyramidal cells only.

Definitions (MINE, declared here; DERIVED numbers):
- position: mean of the two LEDs (either if one is missing), projected on the track's main axis (first principal axis);
  track = 2nd to 98th percentile of the projection, cut into 50 equal bins;
- running: speed above 2% of the track length per second (about 5 cm/s if the track is 250 cm; the cm scale is not in
  the files), speed from positions smoothed over 5 samples; direction from the sign of the axis velocity;
- rate maps: per direction, spikes / occupancy per bin, both Gaussian-smoothed (sigma 1 bin), bins with at least 0.2 s
  of occupancy;
- peak in-field rate = the map's maximum (over both directions); field = contiguous bins around the peak at or above
  20% of the peak; a cell has a field if its peak is at least 1 Hz and the field spans at least 3 bins;
  in-field mean = the mean rate over the field's bins;
- share active (the model's comparison): over all running 300 ms windows, the share of CA3 pyramidal cells with at least
  one spike, and the mean spikes per active cell (the model at a place cue: 12.4%, 1.36 spikes, about 4.5 Hz).

    python -I a0/hc3_ca3_fields.py
"""
from __future__ import annotations

import json
import sqlite3
import sys
import tempfile
import zipfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SESS = "ec013.978"
TOP = "ec013.56"
DIR = ROOT / "data" / "crcns_hc3" / "ec013.978_x" / TOP / SESS
ZIP = ROOT / "data" / "crcns_hc3" / "crcns-hc3-metadata-tables.zip"
FS, FPOS, NB = 20000.0, 39.0625, 50


def cells():
    with tempfile.TemporaryDirectory() as td, zipfile.ZipFile(ZIP) as z:
        z.extract("hc3-metadata-tables/hc3-tables.db", td)
        db = sqlite3.connect(Path(td) / "hc3-metadata-tables" / "hc3-tables.db")
        out = [(int(e), int(c)) for e, c in db.execute("select ele, clu from cell where topdir=? and region='CA3' and cellType='p'", (TOP,))]
        db.close()
    return out


def gsmooth(x, s=1.0):
    k = np.exp(-0.5 * (np.arange(-4, 5) / s) ** 2)
    k /= k.sum()
    return np.convolve(x, k, mode="same")


def main():
    whl = np.loadtxt(DIR / f"{SESS}.whl")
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
    t = np.arange(len(pos)) / FPOS
    sm = proj.copy()
    good = ~np.isnan(sm)
    sm[good] = np.convolve(np.where(good, proj, 0)[good], np.ones(5) / 5, mode="same")
    v = np.gradient(np.where(good, sm, np.nan)) * FPOS
    run = good & (np.abs(v) > 0.02 * L) & (proj >= lo) & (proj <= hi)
    d = np.sign(v)
    bins = np.zeros(len(pos), int)
    bins[good] = np.clip(((proj[good] - lo) / L * NB).astype(int), 0, NB - 1)   # untracked samples are never running
    occ = {s: np.bincount(bins[run & (d == s)], minlength=NB) / FPOS for s in (1, -1)}

    ids = cells()
    res_all, maps = {}, {}
    for ele in sorted({e for e, _ in ids}):
        res = np.loadtxt(DIR / f"{SESS}.res.{ele}", dtype=np.int64) / FS
        clu = np.loadtxt(DIR / f"{SESS}.clu.{ele}", dtype=np.int64)[1:]
        for e, c in ids:
            if e == ele and c > 1:
                res_all[(e, c)] = res[clu == c]
    rows = []
    for k, st in res_all.items():
        idx = np.clip(np.round(st * FPOS).astype(int), 0, len(pos) - 1)
        rm = {}
        for s in (1, -1):
            m = run[idx] & (d[idx] == s)
            cnt = np.bincount(bins[idx[m]], minlength=NB).astype(float)
            o = occ[s]
            r = np.where(gsmooth(o) >= 0.2, gsmooth(cnt) / np.maximum(gsmooth(o), 1e-9), np.nan)
            rm[s] = r
        both = np.nanmax(np.vstack([rm[1], rm[-1]]), axis=0)
        sd = 1 if np.nanmax(rm[1]) >= np.nanmax(rm[-1]) else -1
        r = rm[sd]
        pk = float(np.nanmax(r))
        j = int(np.nanargmax(r))
        lo_j, hi_j = j, j
        while lo_j > 0 and not np.isnan(r[lo_j - 1]) and r[lo_j - 1] >= 0.2 * pk:
            lo_j -= 1
        while hi_j < NB - 1 and not np.isnan(r[hi_j + 1]) and r[hi_j + 1] >= 0.2 * pk:
            hi_j += 1
        width = hi_j - lo_j + 1
        has = bool(pk >= 1.0 and width >= 3)
        rows.append({"ele": k[0], "clu": k[1], "n_spikes": int(len(st)), "mean_rate_session": float(len(st) / t[-1]),
                     "peak_hz": pk, "field_bins": int(width), "has_field": has,
                     "infield_mean_hz": float(np.nanmean(r[lo_j:hi_j + 1])) if has else None,
                     "infield_mean_hz_50pct": float(np.nanmean(np.where(r[lo_j:hi_j + 1] >= 0.5 * pk, r[lo_j:hi_j + 1], np.nan))) if has else None})
        maps[f"{k[0]}_{k[1]}"] = both.tolist()
    # share active in running 300 ms windows
    w = 0.3
    tr = t[run]
    edges = np.arange(t[0], t[-1], w)
    runw = np.histogram(tr, bins=edges)[0] >= int(0.8 * w * FPOS)          # windows mostly running
    act, spk = [], []
    for st in res_all.values():
        c = np.histogram(st, bins=edges)[0][runw]
        act.append(c >= 1)
        spk.append(c)
    act, spk = np.array(act), np.array(spk)
    share = act.mean(0)
    per_active = spk[act].mean() if act.any() else None
    f = [x for x in rows if x["has_field"]]
    pk = np.array([x["peak_hz"] for x in f])
    im = np.array([x["infield_mean_hz"] for x in f])
    out = {"session": SESS, "topdir": TOP, "behavior": "linear", "duration_s": float(t[-1]), "n_ca3_pyr_metadata": len(ids),
           "n_ca3_pyr_with_spikes": len(rows), "running_s": float(run.sum() / FPOS),
           "share_with_field": len(f) / max(len(rows), 1),
           "peak_hz_median": float(np.median(pk)) if len(pk) else None, "peak_hz_p90": float(np.percentile(pk, 90)) if len(pk) else None,
           "peak_hz_all_cells_median": float(np.median([x["peak_hz"] for x in rows])),
           "infield_mean_50pct_median": float(np.median([x["infield_mean_hz_50pct"] for x in f])) if f else None,
           "infield_mean_hz_median": float(np.median(im)) if len(im) else None, "infield_mean_hz_p90": float(np.percentile(im, 90)) if len(im) else None,
           "share_active_per_300ms_running_mean": float(share.mean()), "share_active_p10_p50_p90": np.percentile(share, [10, 50, 90]).tolist(),
           "spikes_per_active_cell_300ms": float(per_active) if per_active is not None else None, "n_windows": int(runw.sum()),
           "definitions": __doc__.split("Definitions")[1].split("    python")[0].strip(), "cells": rows, "rate_maps_both_dirs_max": maps}
    outp = ROOT / "results" / "hc3" / "ca3_fields_ec013.978.json"
    outp.parent.mkdir(parents=True, exist_ok=True)
    outp.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k not in ("cells", "definitions")}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
