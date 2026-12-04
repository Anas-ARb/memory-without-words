"""Item 71 Stage 2 (audits/OWNER_QUEUE.md, reviewer 23 Nov 09:50): update-a-memory harness. Off unless NEURA_M2 is set.
    NEURA_M2=test      after the world is built: record M2 = (first other event at each test place after day 5, that place)
    NEURA_M2=control   the same M2 definition, then remove every M2 event at its place after day 5 (control arm: input only)
The circuit, plasticity, gate and guard code are untouched; a0/cue30.py adds M2 cue trials (same rule as the neutral block) when
world["m2_def"] exists. With NEURA_M2 unset nothing here runs.
"""
from __future__ import annotations

from cpm import world as W

import os
DAY0 = int(os.environ.get("NEURA_M2_DAY0", "5"))   # 5 in every real run; a smoke may set 0 to exercise the trials at 1% (1 lived day)


def prepare(world, days, mode):
    from a0 import cue30 as C30
    vis = [m for m in world["moments"] if m.dwell_min >= W.MIN_VISIT_MIN]
    defs, stripped = {}, {}
    for name, P in C30.TEST.items():
        g2 = None
        for m in vis:
            if m.place == P and DAY0 < m.day <= days:
                cand = [e for e in m.events if e != name]
                if cand:
                    g2 = cand[0]
                    break
        force = os.environ.get("NEURA_M2_FORCE")         # smoke only ("P:group"): exercise the trial loop on a memory with a core at 1%
        if force and int(force.split(":")[0]) == P:
            g2 = force.split(":", 1)[1]
        if g2 is None:
            continue
        defs[str(P)] = {"m1": name, "g2": g2, "salient": g2 in ("bite", "danger")}
        if mode == "control":
            n = 0
            for m in world["moments"]:
                if m.place == P and m.day > DAY0 and g2 in m.events:
                    m.events = [e for e in m.events if e != g2]
                    n += 1
            stripped[str(P)] = n
    world["m2_def"] = {"mode": mode, "day0": DAY0, "days": days, "defs": defs, "stripped": stripped}
    return world["m2_def"]
