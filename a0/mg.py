"""Member gate (DEVIATIONS MG, owner 2026-11-07). DIAGNOSTIC, MODEL-ASSUMPTION, not biology: no synaptic label of this kind is known. Off by default (--member-gate), bit-identical when off.
A plateau may raise a set-3 input only if the presynaptic cell is a member: it has had a scheduled plateau, in this visit or an earlier one, for a memory of this visit at this place.
Other active inputs are left as they are. The Q6b test near >= 0.25 and the depotentiation test stay as they were.
"""
from __future__ import annotations

import numpy as np


def install(r, mode="visit"):
    """mode "visit": the member gate above. mode "memory" (MM, owner 2026-11-07, DIAGNOSTIC, MODEL-ASSUMPTION): a plateau may raise an input only if the
    presynaptic cell has had a plateau, now or earlier, for the same memory at this place as the post cell's plateau in this window."""
    c = r.c
    sched0 = r.schedule
    leak = float(c.p.get("gate_leak") or 0.0)           # LEAK (owner queue 2026-11-08 Item 10): 0 = the oracle gate exactly, no draw
    leak_rng = np.random.default_rng([int(r.seed if hasattr(r, "seed") else c.circuit_seed), 41]) if leak > 0.0 else None
    tag = {}
    st = {"calls": 0, "visits": 0, "members_mean": 0.0}
    if leak > 0.0:
        st.update(leak=leak, leak_draws=0, leak_pass=0)
        r.out["mg_leak"] = st                            # LEAK counters in the run json (only when eps > 0; eps = 0 output unchanged)
    gate = np.zeros(c.N, bool)
    done = {"n": len(r.sched_log)}

    def schedule(ms, groups, place):
        res = sched0(ms, groups, place)
        st["calls"] += 1
        if len(r.sched_log) > done["n"]:
            done["n"] = len(r.sched_log)
            rec = r.sched_log[-1]
            gate[:] = False
            for grp in rec["groups"]:
                g = int(grp["g"])
                key = (g, int(rec["place"]))
                ens = np.asarray(c.ev_ca3[g])
                tag[key] = tag.get(key, np.zeros(c.N, bool))
                cells_now = np.asarray(grp["dg_cells"], np.int64) if "dg_cells" in grp else ens[np.asarray(grp["hit"], bool)]   # Item 19b: DG-chosen cells
                tag[key][cells_now] = True
                np.logical_or(gate, tag[key], out=gate)
            st["visits"] += 1
            st["members_mean"] += float(gate.sum())
            if mode == "memory":
                hit_now = {}
                for grp in rec["groups"]:
                    g = int(grp["g"])
                    h = np.zeros(c.N, bool)
                    h[np.asarray(grp["dg_cells"], np.int64) if "dg_cells" in grp else np.asarray(c.ev_ca3[g])[np.asarray(grp["hit"], bool)]] = True
                    hit_now[g] = (h, tag[(g, int(rec["place"]))])

                def gate_fn(syn, hit_now=hit_now):
                    pre, post = c.pre[syn], c.post[syn]
                    ok = np.zeros(len(syn), bool)
                    for h, t in hit_now.values():
                        ok |= h[post] & t[pre]
                    if leak > 0.0:                      # LEAK (owner queue Item 10): a wrong-memory input passes with probability eps
                        u = leak_rng.random(len(syn))
                        lk = (~ok) & (u < leak)
                        st["leak_draws"] += int(len(syn))
                        st["leak_pass"] += int(lk.sum())
                        ok |= lk
                    return ok
                r.q6b["gate_fn"] = gate_fn
            else:
                r.q6b["gate"] = gate
        return res
    r.schedule = schedule
    r.mg = st
    return st
