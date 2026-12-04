"""DEVIATIONS.md D11: a readout must be shown alive (its D10 positive-control arm passed) before any recall is scored.

- version(): the circuit version V = sha256 over the sha256 of the LF bytes of cpm/circuit.py, cpm/run.py,
  cpm/encoder.py and cpm/tests.py and the sha256 of the frozen parameter file (item 1). The exact construction:
  sha256 of the text "cpm/circuit.py <sha>\\ncpm/run.py <sha>\\ncpm/encoder.py <sha>\\ncpm/tests.py <sha>\\nparams <sha>\\n".
- licensed(): which readouts the D10 record for V licenses (item 2). A missing record, a record of another version, a
  dry-run record or an arm that did not pass licenses nothing for that arm; a record that exists but cannot be read
  or verified stops the scorer with an error.
- liveness(): the G2 liveness items of item 4, computed without truth.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
VERSION_FILES = ("cpm/circuit.py", "cpm/run.py", "cpm/encoder.py", "cpm/tests.py")
NOT_SCORED = "not scored: readout not shown alive (D11)"
ARMS = {"event_group": "A", "ca1_decoder": "B", "ca3_half": "C"}       # readout -> D10 arm
# tests and the readout each needs (item 1); tests 3, 3a, 7, 8a (overlaps) and 9 are not gated; 6a has no arm yet
NEEDS = {"t1": "event_group", "t1b": "event_group", "t5": "event_group", "t5b": "event_group", "t5c": "event_group",
         "t6": "event_group", "t6b": "event_group", "t8c": "event_group", "base_rate": "event_group",
         "shuffle_t1": "event_group", "who": "event_group", "t8a_lure": "event_group",
         "t2": "ca1_decoder", "shuffle_t2": "ca1_decoder", "word_memory": "ca1_decoder",
         "t4": "ca3_half", "t8b": "ca3_half", "t6a": None}
LIVE_EVENT_MIN = 6                                                   # item 4: readings above threshold, of 215


def file_sha(rel: str) -> str:
    return hashlib.sha256((ROOT / rel).read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def version() -> str:
    from a0.runner import load_params
    _, psha = load_params()
    text = "".join(f"{f} {file_sha(f)}\n" for f in VERSION_FILES) + f"params {psha}\n"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def record_path(v: str | None = None, base: Path | None = None) -> Path:
    return (base or ROOT / "results" / "positive_control") / (v or version()) / "d10_record.json"


def licensed(v: str | None = None, base: Path | None = None) -> dict:
    """{readout: True/False} and the reason. Raises SystemExit if a record exists but cannot be verified. base is for
    build checks only (default results/positive_control)."""
    v = v or version()
    p = record_path(v, base)
    out = {"version": v, "record": p.as_posix(), "readouts": {r: False for r in ARMS}, "reason": None}
    if not p.exists():
        out["reason"] = "no D10 record for this circuit version"
        return out
    try:
        rec = json.loads(p.read_text(encoding="utf-8"))
        arms = rec["arms"]
        rv = rec["version"]
        dry = rec.get("dry_run", True)
    except Exception as e:                                           # noqa: BLE001
        raise SystemExit(f"D11: the D10 record {p} cannot be read or verified ({e}): scorer stops")
    if rv != v:
        out["reason"] = f"the D10 record belongs to version {rv[:12]}, not {v[:12]}"
        return out
    if dry:
        out["reason"] = "the D10 record is a dry run (not a result)"
        return out
    for r, arm in ARMS.items():
        out["readouts"][r] = bool(arms.get(arm, {}).get("verdict") == "PASS")
    out["reason"] = "per-arm verdicts of the D10 record"
    return out


def run_version(res: dict) -> str:
    """The circuit version of the run that produced a result file (D11 item 1; blocker logged in 2373c65): a D13 run
    records its own version; an A0 run records the sha256 of its code files and parameter file, from which V is
    rebuilt (cpm/tests.py, the scorer's own file, is taken as it is now). A file with neither cannot be verified."""
    a0 = res.get("a0", {})
    if a0.get("d13_version"):
        return a0["d13_version"]
    cs, ps = a0.get("code_sha256"), a0.get("params_sha256")
    if not cs or not ps or any(f not in cs for f in VERSION_FILES if f != "cpm/tests.py"):
        raise SystemExit("D11: a run file carries no circuit version: the scorer cannot verify it and stops")
    shas = {f: (file_sha(f) if f == "cpm/tests.py" else cs[f]) for f in VERSION_FILES}
    text = "".join(f"{f} {shas[f]}\n" for f in VERSION_FILES) + f"params {ps}\n"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def require_run_version(res: dict, lic: dict) -> None:
    """Refuse to score a run whose circuit version is not the one the D10 record (and so the licence) is for."""
    if lic.get("version") == "dry":
        return
    v = run_version(res)
    if v != lic["version"]:
        raise SystemExit(f"D11: run file of circuit version {v[:12]} is not the D10 record's {lic['version'][:12]}: "
                         "refused")


def allowed(lic: dict, test: str) -> bool:
    r = NEEDS.get(test)
    return r is not None and bool(lic["readouts"].get(r))


def liveness(probes: list, world: dict, templates: dict | None = None) -> dict:
    """Item 4, one state, no truth. event_group: readings of the 24 place cues x 9 groups (minus (home, sleep)) above
    the group's 99th percentile of the state's own baseline; alive if at least 6. ca1_decoder: alive if at least one
    event cue gives an answer (item 3); None if the state has no event cue. ca3_half: alive if every half cue has at
    least one CA3 spike; None if the state has no half cue."""
    from cpm import tests as T
    from cpm import world as W
    from a0 import guards as G
    thr = G.thresholds(probes)
    place = [p for p in probes if p["tag"] == "place" and p["place"] is not None and p["place"] < 24]
    n_above = 0
    if thr:
        for p in place:
            for g in range(len(W.GROUPS)):
                if T.unscored(world, p["place"], g):
                    continue
                n_above += p["ev_hz"][g] > thr[g]
    ev = [p for p in probes if p["tag"] in ("event", "armB")]
    tmpl = {int(k): v["v"] for k, v in (templates or {}).items() if int(k) < 24}
    answers = [T.decode_ca1(p["ca1"], tmpl) is not None for p in ev] if ev else []
    half = [p for p in probes if p["tag"] in ("half", "armC_half")]
    return {"event_group": {"alive": bool(thr and n_above >= LIVE_EVENT_MIN), "n_above": int(n_above),
                            "n_readings": len(place) * len(W.GROUPS) - sum(T.unscored(world, p["place"], g)
                                                                             for p in place for g in range(9))},
            "ca1_decoder": {"alive": (bool(any(answers)) if ev else None), "n_event_cues": len(ev),
                            "n_answers": int(sum(answers))},
            "ca3_half": {"alive": (bool(all(np.sum(p["ca3"]) > 0 for p in half)) if half else None),
                         "n_half": len(half)}}
