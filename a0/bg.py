"""BG, branch gate with allocated ownership (owner queue 2026-11-08 Item 14b, audits/2026-11-08_item14b_branch_gate_declared.md). Diagnostic, off by
default (--branch-gate, p["branch_gate"] = "K:mode"); when off nothing here is imported, so every run is unchanged.
MODEL-ASSUMPTION: the context signal is given, not generated. Python abstraction of Onasch 2026 (branch-specific dendritic gating), no SOM or VIP cells.

- Every CA3 pyramidal cell has K distal branches. Modes alloc / random / shuffle use "fire" ownership (below); palloc / prandom use "plateau"
  ownership: a synapse takes a branch only when it first comes up as a raise candidate (pre active near the post's plateau), never at mere firing.
- A context signal opens one branch per memory-place (g, P) on every cell. The branch for (g, P) on cell p is chosen the first time p meets
  that context: the least-used branch of p ("alloc"), or a random branch ("random"). In "shuffle" the open branch is that of a random
  memory-place, drawn per window, unrelated to the true one (control).
- A set-3 synapse q -> p owns the branch that was open on p when q first fired in a context window (the first open memory of that visit, in
  group order). If it has no owner yet when it first comes up as a raise candidate, it takes the branch of p's plateau memory then.
- A plateau of p for (g, P) may raise q -> p only if the synapse owns the branch open for (g, P) on p. This replaces the oracle gate.
- Counted in every window (r.out["bg"]): raise candidates that the oracle memory gate would block ("wrong") or pass ("right"), and how many of
  each the branch gate blocks. Block fraction = wrong blocked / wrong candidates.
"""
from __future__ import annotations

import numpy as np

MODES = ("alloc", "random", "shuffle", "palloc", "prandom")   # p*: ownership only at plateau co-activity (first raise candidacy), not at first firing
MAX_KEYS = 64


def install(r, spec):
    K, mode = str(spec).split(":")
    K = int(K)
    assert mode in MODES and 2 <= K <= 127
    c = r.c
    st_q = r.q6b
    s3 = st_q["s3"]
    pos = np.full(len(c.w), -1, np.int64)
    pos[s3] = np.arange(len(s3))
    owner = np.full(len(s3), -1, np.int8)
    bmap = np.full((c.N, MAX_KEYS), -1, np.int8)        # branch of memory-place key k on cell p
    use = np.zeros((c.N, K), np.int16)
    keys = {}
    rng = np.random.default_rng([int(r.seed), 43, K, MODES.index(mode)])
    tag = {}
    out = {"K": K, "mode": mode, "wrong_cand": 0, "wrong_blocked": 0, "right_cand": 0, "right_blocked": 0, "windows": 0, "owned_after_window": 0, "keys": 0}
    r.out["bg"] = out
    cur = {"open": [], "hit_now": {}}
    sched0 = r.schedule
    done = {"n": len(r.sched_log)}

    def key_of(g, P):
        kk = (int(g), int(P))
        if kk not in keys:
            keys[kk] = len(keys)
            out["keys"] = len(keys)
        return keys[kk]

    def branch(cells, k):
        """Branch of key k on each cell; allocated on first meeting."""
        b = bmap[cells, k]
        new = np.nonzero(b < 0)[0]
        if len(new):
            cn = cells[new]
            uc, first = np.unique(cn, return_index=True)
            if mode in ("random", "prandom"):
                nb = rng.integers(0, K, size=len(uc)).astype(np.int8)
            else:
                nb = np.argmin(use[uc], axis=1).astype(np.int8)     # least-used branch, lowest index on ties
            bmap[uc, k] = nb
            use[uc, nb] += 1
            b = bmap[cells, k]
        return b

    def open_key(g, P):
        if mode == "shuffle":
            return int(rng.integers(0, MAX_KEYS))
        return key_of(g, P)

    def schedule(ms, groups, place):
        res = sched0(ms, groups, place)
        if len(r.sched_log) > done["n"]:
            done["n"] = len(r.sched_log)
            rec = r.sched_log[-1]
            P = int(rec["place"])
            cur["open"], cur["hit_now"] = [], {}
            for grp in rec["groups"]:
                g = int(grp["g"])
                ens = np.asarray(c.ev_ca3[g])
                t = tag.setdefault((g, P), np.zeros(c.N, bool))
                h = np.zeros(c.N, bool)
                h[ens[np.asarray(grp["hit"], bool)]] = True
                t |= h
                k = open_key(g, P)
                cur["open"].append(k)
                cur["hit_now"][g] = (h, t, k)
            out["windows"] += 1
            st_q["gate_fn"] = gate_fn
        else:
            cur["open"], cur["hit_now"] = [], {}
        return res

    def gate_fn(syn):
        pre, post = c.pre[syn], c.post[syn]
        ps = pos[syn]
        oracle = np.zeros(len(syn), bool)
        ok = np.zeros(len(syn), bool)
        for h, t, k in cur["hit_now"].values():
            m = h[post]
            if not m.any():
                continue
            oracle |= m & t[pre]
            idx = np.nonzero(m)[0]
            b = branch(post[idx], k)
            o = owner[ps[idx]]
            free = o < 0
            owner[ps[idx[free]]] = b[free]                 # first contact: the synapse takes the branch open now
            ok[idx] |= free | (o == b)
        out["wrong_cand"] += int((~oracle).sum())
        out["wrong_blocked"] += int((~oracle & ~ok).sum())
        out["right_cand"] += int(oracle.sum())
        out["right_blocked"] += int((oracle & ~ok).sum())
        return ok

    run0 = c.run
    c0, c1 = c.sl["ca3"]

    def run(ms, *a, **kw):
        plastic = kw.get("plastic", a[0] if a else True)
        res = run0(ms, *a, **kw)
        if plastic and cur["open"] and not mode.startswith("p"):
            cnt = np.asarray(res[0] if isinstance(res, tuple) else res)
            free = np.nonzero(owner < 0)[0]
            if len(free):
                fired = cnt[c.pre[s3[free]]] > 0
                sel = free[fired]
                if len(sel):
                    owner[sel] = branch(c.post[s3[sel]], cur["open"][0])
            out["owned_after_window"] = int((owner >= 0).sum())
        return res

    c.run = run
    r.schedule = schedule
    r.bg = {"owner": owner, "bmap": bmap, "use": use}
    return out
