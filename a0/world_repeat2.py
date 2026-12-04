"""Second repeat world for Item 13 line 9 (owner queue 2026-11-08): the same construction as a0/world_repeat.py (world 1001), on another life.

Base world 170: the first valid world in a scan of seeds 2 to 399 and 9004 to 9099 (cpm.world.build; 289 valid) in which place 4 (field)
and place 1 (smithy) are each visited on every day 1 to 4 (hits: 170, 270, 389), so bite at place 4 and danger at place 1 can repeat on
every visit of days 1 to 4 exactly as in world 1001, and the cue tests (bite@4, danger@1, hard-coded in cue30, pc1, bs0, cp2, tc) need no
change. All other events are world 170's own. w["seed"] stays 170, so the D36a pools and draws key as in world 170.
Writes results/worlds/w170.pkl (base, for the D38 guard's base check) and w1170.pkl (variant_of 170) with manifest entries.

    python -I a0/world_repeat2.py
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

BASE, WORLD_ID = 170, 1170
REPEAT = {"bite": 4, "danger": 1}


def build():
    w = copy.deepcopy(WS._BUILD(BASE))
    added = []
    for m in w["moments"]:
        if m.day <= 4 and m.dwell_min >= W.MIN_VISIT_MIN:
            for ev, P in REPEAT.items():
                if m.place == P and ev not in m.events:
                    m.events = list(m.events) + [ev]
                    added.append((m.day, P, ev))
    return w, added


def main():
    WS.build_files([BASE])
    w, added = build()
    vis = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    exp = {ev: [(m.day, m.place) for m in vis if ev in m.events] for ev in REPEAT}
    f = WS.DIR / f"w{WORLD_ID}.pkl"
    f.write_bytes(pickle.dumps(w, protocol=4))
    mf = WS.DIR / "manifest.json"
    man = json.loads(mf.read_text(encoding="utf-8"))
    man[str(WORLD_ID)] = {"sha256": WS.fsha(f), "choices": WS.fingerprint(w), "variant_of": BASE,
                          "note": "Item 13 line 9 second repeat world: world 170 with bite at place 4 and danger at place 1 on every visit of days 1 to 4"}
    mf.write_text(json.dumps(man, indent=1, sort_keys=True), encoding="utf-8", newline="\n")
    print(json.dumps({"added": added, "aversive_visits_days_1_to_5": exp, "manifest": man[str(WORLD_ID)]}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
