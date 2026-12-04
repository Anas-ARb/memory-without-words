"""The A0 worlds, chosen by D6h (a0/selection_a0.json, committed before any A0 circuit run). One place for every module
that needs them; the world hash is checked before every run (D6h rule 9)."""
from __future__ import annotations

import json
from pathlib import Path

SELECTION = Path(__file__).resolve().parent / "selection_a0.json"


def selection() -> dict:
    return json.loads(SELECTION.read_text(encoding="utf-8"))


def a0_worlds() -> tuple:
    s = selection()
    if not s.get("complete") or len(s["chosen"]) != 5:
        raise SystemExit("a0/selection_a0.json is not a complete D6h selection of five worlds")
    return tuple(c["seed"] for c in s["chosen"])


def check_hash(seed: int, world) -> None:
    """World 1 (the pipeline world) has no D6h hash; every A0 world must match its committed hash."""
    if seed == 1:
        return
    from a0.count_items import world_hash
    want = {c["seed"]: c["world_sha256"] for c in selection()["chosen"]}.get(seed)
    got = world_hash(world)
    if want is None or got != want:
        raise SystemExit(f"world {seed}: hash {got[:12]} does not match the D6h selection ({str(want)[:12]}): "
                         "harness fault, not run")
