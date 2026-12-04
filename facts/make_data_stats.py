"""Regenerate facts/data_stats.csv from results/hc3/rates.json (CRCNS hc-3 rates computed by a0/hc3_rates.py).

Read-only on results/. One row per number in rates.json. Values are printed to 6 significant digits; the date is the
modification date of rates.json (the day the numbers were computed).

    python facts/make_data_stats.py
"""
from __future__ import annotations

import csv
import datetime as dt
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "results" / "hc3" / "rates.json"
OUT = ROOT / "facts" / "data_stats.csv"
SCRIPT = "a0/hc3_rates.py"
OUTPUT = "results/hc3/rates.json"
PCT = ("p5", "p25", "p50", "p75", "p95")
HEADER = ["id", "quantity", "value", "units", "group", "n", "script", "output", "date"]


def fmt(v):
    if v is None:
        return "null"
    if isinstance(v, bool):
        return str(v)
    if isinstance(v, int):
        return str(v)
    return f"{float(v):.6g}"


def units(key):
    if "share" in key:
        return "fraction"
    if "log10_sd" in key or key == "sd_of_session_means":
        return "log10 Hz (SD)"
    if "p95_over_p5" in key:
        return "ratio"
    if key.startswith("n_") or key in ("n", "min_cells_per_session"):
        return "count"
    return "Hz"


def main():
    data = json.loads(SRC.read_text(encoding="utf-8"))
    date = dt.date.fromtimestamp(SRC.stat().st_mtime).isoformat()
    field = data.get("field", "")
    rows = []

    def add(q, v, u, g, n):
        rows.append([q, fmt(v), u, g, "" if n is None else str(n), SCRIPT, OUTPUT, date])

    for g, d in data["groups"].items():
        n = d.get("n")
        add(f"cells with {field}", n, "count", g, n)
        for p, v in zip(PCT, d["p5_p25_p50_p75_p95"]):
            add(f"whole-session rate {p} (totalFireRate)", v, "Hz", g, n)
        for k in ("mean", "share_under_1hz", "log10_sd"):
            if k in d:
                add(f"whole-session rate {k}", d[k], units(k), g, n)
    for g, d in data.get("within", {}).items():
        n = d.get("n_cells")
        for k, v in d.items():
            if isinstance(v, dict):
                for s, x in v.items():
                    add(f"within: {k} {s}", x, units(k), g, n)
            else:
                add(f"within: {k}", v, units(k), g, n)

    # owner 2026-11-03: CA3 in-field rates, hc-3 session ec013.978 (a0/hc3_ca3_fields.py; definitions in its docstring)
    f2 = ROOT / "results" / "hc3" / "ca3_fields_ec013.978.json"
    if f2.exists():
        d2 = json.loads(f2.read_text(encoding="utf-8"))
        date2 = dt.date.fromtimestamp(f2.stat().st_mtime).isoformat()
        g2 = f"CA3_p {d2['session']} linear"
        n2 = d2["n_ca3_pyr_with_spikes"]
        nf = sum(1 for c in d2["cells"] if c["has_field"])
        for q, k, u, n in (("share of CA3 pyramidal cells with a field", "share_with_field", "fraction", n2),
                           ("in-field peak rate median (field cells)", "peak_hz_median", "Hz", nf),
                           ("in-field peak rate p90 (field cells)", "peak_hz_p90", "Hz", nf),
                           ("peak rate median (all CA3 pyramidal cells)", "peak_hz_all_cells_median", "Hz", n2),
                           ("in-field mean rate median (field >= 20% of peak)", "infield_mean_hz_median", "Hz", nf),
                           ("in-field mean rate p90 (field >= 20% of peak)", "infield_mean_hz_p90", "Hz", nf),
                           ("in-field mean rate median (bins >= 50% of peak)", "infield_mean_50pct_median", "Hz", nf),
                           ("share of CA3 pyramidal cells active per running 300 ms window (mean)", "share_active_per_300ms_running_mean", "fraction", n2),
                           ("spikes per active cell per running 300 ms window", "spikes_per_active_cell_300ms", "count", n2),
                           ("running time", "running_s", "s", None)):
            rows.append([q, fmt(d2[k]), u, g2, "" if n is None else str(n), "a0/hc3_ca3_fields.py",
                         "results/hc3/ca3_fields_ec013.978.json", date2])

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(HEADER)
        for i, r in enumerate(rows, 1):
            w.writerow([f"S{i:04d}"] + r)
    print(f"{len(rows)} rows -> {OUT.relative_to(ROOT).as_posix()} (source {data.get('source', '')})")


if __name__ == "__main__":
    main()
