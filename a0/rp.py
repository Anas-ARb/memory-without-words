"""RP (DEVIATIONS RP, owner 2026-11-04, option (c)): repeated own-memory plateaus. Model code (in D36.VERSION_FILES).

D36a's one-plateau-per-memory-per-place rule is removed: on every own-event window the hazard applies again to every
eligible ensemble cell (hit = eligible AND u < pw), so a cell may plateau again on a later exposure of the same memory.
Implemented by clearing every pool's "formed" flags before each scheduler call (a0/d36.py schedule reads them); draws,
eligibility, modulation and onsets are unchanged, so the set of cells that ever plateau (the core) is identical to the
one-plateau rule; only the number of plateaus per cell grows.
"""
from __future__ import annotations


def install(r):
    sched0 = r.schedule
    st = {"calls": 0}

    def schedule(ms, groups, place):
        for pl in r.pool.values():
            pl["formed"][:] = False
        st["calls"] += 1
        return sched0(ms, groups, place)
    r.schedule = schedule
    r.rp = st
    return st
