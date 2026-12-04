"""CRCNS hc-3 metadata (Mizuseki, Sirota, Pastalkova, Diba, Buzsaki 2013, doi 10.6080/K09G5JRZ; CRCNS terms: cite, do not
redistribute). Reads the owner's local copy data/crcns_hc3/crcns-hc3-metadata-tables.zip (data/ is git-ignored, never
pushed) and prints whole-session rate percentiles (totalFireRate = spikes / total recording length, sleep included) per
region and cell type. Output results/hc3/rates.json (results/ is git-ignored).

    python -m a0.hc3_rates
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
ZIP = ROOT / "data" / "crcns_hc3" / "crcns-hc3-metadata-tables.zip"
OUT = ROOT / "results" / "hc3"
GROUPS = (("CA3", "p"), ("CA3", "i"), ("CA1", "p"), ("CA1", "i"), ("DG", "p"), ("DG", "i"))


def _num(v):
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x if np.isfinite(x) else None


def _pooled_sd(groups):
    """Pooled within-group SD of log10 rate: sqrt(sum over groups of squared deviations from the group mean / (N - k))."""
    ss = sum(float(((g - g.mean()) ** 2).sum()) for g in groups)
    n = sum(len(g) for g in groups)
    return float(np.sqrt(ss / (n - len(groups)))), float(np.sqrt(ss / n))


def within(rows, reg, ct, min_cells=15):
    """Within-session (topdir) and within-animal spread of log10 totalFireRate (cells with rate > 0), groups of at
    least min_cells cells for sessions; per-session share under 0.1 Hz and p95/p5 (numpy linear). SDs are ddof 0 (the
    pooled form divides by N, and by N - k in the _nk field)."""
    by = {"session": {}, "animal": {}}
    for r in rows:
        v = _num(r[2])
        if r[0] == reg and r[1] == ct and v is not None and v > 0:
            by["session"].setdefault(r[4], []).append(v)
            by["animal"].setdefault(r[5], []).append(v)
    ses = {k: np.asarray(v) for k, v in by["session"].items() if len(v) >= min_cells}
    ani = {k: np.asarray(v) for k, v in by["animal"].items()}
    lg = [np.log10(v) for v in ses.values()]
    sd_ses = [float(x.std()) for x in lg]                                  # ddof 0, as the model figures
    u01 = [float((v < 0.1).mean()) for v in ses.values()]
    rr = [float(np.percentile(v, 95) / np.percentile(v, 5)) for v in ses.values()]
    pw, pw_n = _pooled_sd(lg)
    pa, pa_n = _pooled_sd([np.log10(v) for v in ani.values()])
    q = lambda a: {"median": float(np.median(a)), "min": float(np.min(a)), "max": float(np.max(a))}  # noqa: E731
    return {"min_cells_per_session": min_cells, "n_sessions": len(ses), "n_cells": int(sum(len(v) for v in ses.values())),
            "pooled_within_session_log10_sd": pw_n, "pooled_within_session_log10_sd_nk": pw,
            "per_session_log10_sd": q(sd_ses), "sd_of_session_means": float(np.std([x.mean() for x in lg])) if len(lg) > 1 else None,
            "n_animals": len(ani), "pooled_within_animal_log10_sd": pa_n, "pooled_within_animal_log10_sd_nk": pa,
            "per_session_share_under_0p1hz": q(u01), "per_session_p95_over_p5": q(rr),
            "pooled_share_under_0p1hz_in_these_sessions": float(np.mean(np.concatenate(list(ses.values())) < 0.1))}


def rates():
    with tempfile.TemporaryDirectory() as td, zipfile.ZipFile(ZIP) as z:
        z.extract("hc3-metadata-tables/hc3-tables.db", td)
        db = sqlite3.connect(Path(td) / "hc3-metadata-tables" / "hc3-tables.db")
        rows = db.execute("select region, cellType, totalFireRate, fireRate, topdir, animal from cell").fetchall()
        db.close()
    out = {"source": "CRCNS hc-3 metadata, Mizuseki et al. 2013, doi 10.6080/K09G5JRZ", "field": "totalFireRate > 0",
           "percentiles": "numpy linear", "groups": {}}
    for reg, ct in GROUPS:
        x = np.array([v for r in rows if r[0] == reg and r[1] == ct for v in [_num(r[2])] if v is not None and v > 0])
        out["groups"][f"{reg}_{ct}"] = {"n": int(len(x)), "p5_p25_p50_p75_p95": np.percentile(x, [5, 25, 50, 75, 95]).tolist(),
                                        "mean": float(x.mean()), "share_under_1hz": float((x < 1).mean()),
                                        "log10_sd": float(np.log10(x).std())}
    out["within"] = {f"{reg}_{ct}": within(rows, reg, ct) for reg, ct in (("CA3", "p"), ("CA3", "i"))}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "rates.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    rates()
    sys.exit(0)
