"""A0c item 3: the integrity check of the reused A0b controls.

    python -m a0.a0c_verify 3a --a0b-dir <A0b folder> [--d12 results/a0b_trace/trace_measure.json]
    python -m a0.a0c_verify 3b --a0b-dir <A0b folder> --a0c-dir results/a0c

3a: each of the 25 A0b control files re-hashed equals the sha256 D12 logged. 3b: each fresh plasticity-off run
(seed 101, one per world) equals its A0b file in every stored field of item 3 (left out by construction: version and
code labels, parameter and code hashes, wall times, peak RSS, the a0.d13 block, hash_state); and at its freeze every
weight equals w0, set 4 is at 3.0 mV and alpha is 0. Exit 3 on any difference (a harness fault: no main run starts).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORLDS = (12, 14, 18, 19, 22)
SEEDS = (101, 102, 103, 104, 105)
PROBE_KEYS = ("tag", "state", "place", "groups", "t", "dg", "ca3", "ca1", "ev_hz")
TOP_KEYS = ("rates", "templates_ca1", "templates_ca3", "sleep", "ev_ensembles", "theta_final")


def check_3a(a0b: Path, d12: Path) -> dict:
    logged = {x["file"]: x["sha256"] for x in json.loads(d12.read_text(encoding="utf-8"))["inputs"]}
    rows, bad = [], []
    for w in WORLDS:
        for s in SEEDS:
            name = f"w{w}_s{s}_plastoff.json"
            h = hashlib.sha256((a0b / name).read_bytes()).hexdigest()
            ok = logged.get(name) == h
            rows.append({"file": name, "sha256": h, "equal": ok})
            if not ok:
                bad.append(name)
    return {"check": "3a", "n": len(rows), "n_equal": len(rows) - len(bad), "differ": bad, "pass": not bad,
            "rows": rows}


def compare(fresh: dict, ref: dict) -> list:
    diff = [k for k in TOP_KEYS if fresh.get(k) != ref.get(k)]
    fa, ra = fresh["a0"], ref["a0"]
    if fa.get("g1") != ra.get("g1"):
        diff.append("a0.g1")
    for k in ("L", "t"):
        if fa.get("freeze", {}).get(k) != ra.get("freeze", {}).get(k):
            diff.append(f"a0.freeze.{k}")
    if fa.get("n_hash_checks") != ra.get("n_hash_checks"):
        diff.append("a0.n_hash_checks")
    pf, pr = fresh["probes"], ref["probes"]
    if len(pf) != len(pr):
        diff.append(f"probes count {len(pf)} != {len(pr)}")
    else:
        bad = [i for i, (x, y) in enumerate(zip(pf, pr)) if any(x.get(k) != y.get(k) for k in PROBE_KEYS)]
        if bad:
            diff.append(f"probes differ at {len(bad)} records, first {bad[0]}")
    fz = fa.get("freeze", {})
    for k in ("w_equals_w0_every_synapse", "set4_all_3mV", "alpha_all_zero"):
        if fz.get(k) is not True:
            diff.append(f"freeze {k} not true")
    return diff


def check_3b(a0b: Path, a0c: Path) -> dict:
    rows, bad = [], []
    for w in WORLDS:
        name = f"w{w}_s101_plastoff.json"
        fp = a0c / name
        if not fp.exists():
            rows.append({"file": name, "missing": True})
            bad.append(name)
            continue
        fresh = json.loads(fp.read_text(encoding="utf-8"))
        ref = json.loads((a0b / name).read_text(encoding="utf-8"))
        d = compare(fresh, ref)
        rows.append({"file": name, "differences": d, "status": fresh["a0"]["status"],
                     "d13_version": fresh["a0"].get("d13_version")})
        if d:
            bad.append(name)
    return {"check": "3b", "n": len(WORLDS), "differ": bad, "pass": not bad, "rows": rows}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("which", choices=("3a", "3b"))
    ap.add_argument("--a0b-dir", required=True)
    ap.add_argument("--a0c-dir", default=str(ROOT / "results" / "a0c"))
    ap.add_argument("--d12", default=str(ROOT / "results" / "a0b_trace" / "trace_measure.json"))
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    r = check_3a(Path(a.a0b_dir), Path(a.d12)) if a.which == "3a" else check_3b(Path(a.a0b_dir), Path(a.a0c_dir))
    text = json.dumps(r, indent=1)
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
    print(json.dumps({k: v for k, v in r.items() if k != "rows"}))
    for row in r["rows"]:
        if not row.get("equal", True) or row.get("differences") or row.get("missing"):
            print(json.dumps(row))
    return 0 if r["pass"] else 3


if __name__ == "__main__":
    sys.exit(main())
