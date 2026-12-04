"""Repeat world for the CP test (owner 2026-11-03; D38: built on the PC, shipped with a manifest entry).

World 1 with two aversive events repeated at one place each on every visit of days 1 to 4 (all other events as in world 1):
- bite at field_4 (place 4; fields allow bite in cpm/world.py EVENT_P) on its 4 visits, days 1 to 4;
- danger at smithy_1 (place 1) on its 4 visits, days 1 to 4. Diagnostic choice: no road, forest or bridge place (the kinds
  that allow danger) is visited 4 times in days 1 to 4 of world 1; only home, smithy_1, field_4 and tavern_19 are.
Day 5 onwards unchanged (day 5 is the CP next-day probe day; no bite or danger is added there). w["seed"] stays 1, so the
D36a pools and draws key as in world 1. Saved as results/worlds/w1001.pkl with a manifest entry (sha256, choices
fingerprint, variant_of 1).

    python -I a0/world_repeat.py
"""
from __future__ import annotations

import copy
import json
import pickle
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from a0 import world_ship as WS  # noqa: E402
from cpm import world as W  # noqa: E402

WORLD_ID = 1001
REPEAT = {"bite": 4, "danger": 1}


def build():
    w = copy.deepcopy(WS._BUILD(1))
    added = []
    for m in w["moments"]:
        if m.day <= 4 and m.dwell_min >= W.MIN_VISIT_MIN:
            for ev, P in REPEAT.items():
                if m.place == P and ev not in m.events:
                    m.events = list(m.events) + [ev]
                    added.append((m.day, P, ev))
    return w, added


def main():
    w, added = build()
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    exp = {ev: [(m.day, m.place) for m in vis if ev in m.events] for ev in REPEAT}
    f = WS.DIR / f"w{WORLD_ID}.pkl"
    f.write_bytes(pickle.dumps(w, protocol=4))
    mf = WS.DIR / "manifest.json"
    man = json.loads(mf.read_text(encoding="utf-8"))
    man[str(WORLD_ID)] = {"sha256": WS.fsha(f), "choices": WS.fingerprint(w), "variant_of": 1,
                          "note": "CP repeat world: bite at place 4 and danger at place 1 on every visit of days 1 to 4"}
    mf.write_text(json.dumps(man, indent=1, sort_keys=True), encoding="utf-8", newline="\n")
    print(json.dumps({"added": added, "aversive_visits_days_1_to_5": exp, "manifest": man[str(WORLD_ID)]}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
