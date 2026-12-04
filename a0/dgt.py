"""DGT, the DG-tag gate (owner queue 2026-11-09 03:35 Item 20, audits/2026-11-09_item20_declared.md). Flag --dg-gate hard|soft:G, off by default;
when off nothing here is imported. Needs --dg-instruct (a0/dgi.py), which exposes each window's DG probe activity as r._dgi_last.
Label-free replacement of the oracle memory gate, the 19d setting:
- DG tag: in each plastic window (one visit with events at place P), the top 8% of CA3 cells by number of active granule inputs (mossy wiring;
  activity from the window's DG probe, ties by rng [seed, 20, wi]) are tagged for every event group g of the visit at P; tags persist (tau unlimited).
- Engram tag: the pre cell itself plateaued (any memory; DG-chosen cells) in a window within 1 day before, this window included.
- A raise q -> p in window n for p's plateau of group g passes if q is DG-tagged for (g, P) and engram-tagged.
  hard: other raises are blocked (as the oracle gate). soft:G: other raises are scaled by G (q6b gain_fn hook).
[MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells; a day-long priming trace after a plateau]
Note: the log-only 19d score used the whole visit's granule counts; here the window's 6 s DG probe stands in for them.
Item 21 (owner queue 2026-11-09 05:25) options, appended to the spec as ':'-tokens, each off by default (Item 20 specs unchanged):
- pN: tag the top N% instead of 8%;
- visit: tag from a DG probe of the whole window (plasticity off, state restored, as a0/dgi.py) instead of its 6 s probe;
- tK: a DG tag lives K plastic windows (the window it was set in counts as 1), instead of forever; the engram tag stays 1 day.
- gK (Item 25, owner queue 2026-11-09): also require the group argmax: q passes for p's group g only if, in some visit of (g, P) so far, g gave q
  the most active granule inputs among the visit's groups (whole-window DG probe), at least K, and strictly more than any other group.
- gYmO (Item 29, owner queue 2026-11-09 18:55): mixed threshold. A raise onto a young post cell (its first plateau ever is in this window)
  needs the argmax tag at Y, onto an older post cell at O. Uses only the post cell's own plateau history.
  [MODEL-ASSUMPTION: a short-lived DG-driven synaptic tag, minutes, against a day-long engram priming trace]
"""
from __future__ import annotations

import numpy as np

TOP_P = 8.0
TAU_P = 86400.0


def install(r, spec):
    c = r.c
    mode = str(spec)
    tok = mode.split(":")
    G = None if tok[0] == "hard" else float(tok[1])
    top_p, src, tau_w, gK, gKo = TOP_P, "probe", None, None, None
    se = False                                           # Item 47b: "se" token, C2 (group argmax) waived for same-memory engram pairs
    se_gain = None                                       # Item 47d (prepared, not run): "shNN" = se, a raise that passes ONLY by the waiver is scaled by NN/100
    se_dep = None                                        # Item 47d (run): "sdNN" = se, plus overlap depression: a waiver-only pair q -> p whose pre cell q
    for t in tok[1 if G is None else 2:]:                # plateaued at ANOTHER place within TAU_P is not raised and goes to Wv x (1 - NN/100)
        if t == "se":
            se = True
        elif t.startswith("sh"):
            se, se_gain = True, float(t[2:]) / 100.0
        elif t.startswith("sd"):
            se, se_dep = True, 1.0 - float(t[2:]) / 100.0
        elif t == "visit":
            src = "visit"
        elif t.startswith("p"):
            top_p = float(t[1:])
        elif t.startswith("t"):
            tau_w = int(t[1:])
        elif t.startswith("g") and "m" in t:            # Item 29 mixed: gYmO, young post cells (first plateau now) need Y, older ones O
            gK, gKo = (int(x) for x in t[1:].split("m"))
        elif t.startswith("g"):
            gK = int(t[1:])
        else:
            raise ValueError(f"--dg-gate token {t!r}")
    d0, d1 = c.sl["dg"]
    c0, c1 = c.sl["ca3"]
    mf = np.nonzero((c.pre >= d0) & (c.pre < d1) & (c.post >= c0) & (c.post < c1))[0]
    mpre, mpost = (c.pre[mf] - d0).astype(np.int64), (c.post[mf] - c0).astype(np.int64)
    n3 = c1 - c0
    tag = {}
    gtag = {}                                            # gK (Item 25): (g, P) -> cells whose group argmax was g in a visit of (g, P)
    if gK is not None:
        grp_of = np.argmax(np.asarray(c.ev_dg_own), axis=0)
    gtag_o = {}                                          # mixed (Item 29): the argmax tag at the old-cell threshold gKo
    first_t = np.full(c.N, np.inf) if gKo is not None else None
    tag_w = {}                                           # tK: (g, P) -> last window index each cell was tagged
    last_gp = {}                                         # se (Item 47b): (g, P) -> last plateau time of each cell for that group at that place
    nw = {"n": 0}
    last_t = np.full(c.N, -1e18)
    st = {"mode": mode, "top_p": top_p, "src": src, "tau_w": tau_w, "gK": gK, "gKo": gKo, "gtag_frac_mean": 0.0, "windows": 0, "tag_frac_mean": 0.0, "checked": 0, "passed": 0}
    r.out["dgt"] = st
    # Item 47a (audits/2026-11-12_item47a_declared.md): log-only recorder of each condition per gate check, env NEURA_DGT_LOG=<dir>.
    # Reads arrays the gate already computed; no rng call, no state change. Unset: nothing here runs.
    import os as _os
    LOGD = _os.environ.get("NEURA_DGT_LOG")
    LOG = {"pre": [], "post": [], "wi": [], "P": [], "g": [], "c1": [], "c2": [], "c3": [], "ok": []} if LOGD else None
    if LOG is not None:
        import atexit as _ax

        def _save():
            if LOG["pre"]:
                _os.makedirs(LOGD, exist_ok=True)
                tmp = _os.path.join(LOGD, f"dgtlog_s{int(r.seed)}.tmp.npz")   # written whole, then renamed (a reader never sees half a file)
                np.savez_compressed(tmp, ca3_start=np.int64(c0), windows=np.int64(nw["n"]),
                                    **{k: np.concatenate(v) for k, v in LOG.items()})
                _os.replace(tmp, _os.path.join(LOGD, f"dgtlog_s{int(r.seed)}.npz"))
        _ax.register(_save)
    sched0 = r.schedule
    done = {"n": len(r.sched_log)}

    def schedule(ms, groups, place):
        res = sched0(ms, groups, place)
        if len(r.sched_log) <= done["n"]:
            return res
        done["n"] = len(r.sched_log)
        rec = r.sched_log[-1]
        wi, P = int(rec["wi"]), int(rec["place"])
        act = r._dgi_last["act"]
        assert r._dgi_last["wi"] == wi
        if src == "visit":
            act = r._dgi_probe(r._dgi_last["ms"]) > 0
        n_in = np.bincount(mpost[act[mpre]], minlength=n3)[:n3] + np.random.default_rng([int(r.seed), 20, wi]).random(n3) * 0.5
        top = np.zeros(c.N, bool)
        top[c0 + np.nonzero(n_in >= np.quantile(n_in, 1 - top_p / 100.0))[0]] = True
        if gK is not None:                               # group argmax over the visit's event groups, whole-window DG probe (as Item 24's log)
            act_w = r._dgi_probe(r._dgi_last["ms"]) > 0
            gs = [int(grp["g"]) for grp in rec["groups"]]
            Mg = np.stack([np.bincount(mpost[act_w[mpre] & (grp_of[mpre] == g)], minlength=n3)[:n3] for g in gs])
            o = np.argsort(-Mg, axis=0, kind="stable")
            bd = Mg[o[0], np.arange(n3)]
            sd = Mg[o[1], np.arange(n3)] if len(gs) > 1 else np.zeros(n3, Mg.dtype)
            win = (bd >= gK) & (bd > sd)
            for jj, g in enumerate(gs):
                m = np.zeros(c.N, bool)
                m[c0 + np.nonzero(win & (o[0] == jj))[0]] = True
                gtag[(g, P)] = gtag.get((g, P), np.zeros(c.N, bool)) | m
                st["gtag_frac_mean"] += float(m[c0:c1].mean()) / len(gs)
                if gKo is not None:
                    mo = np.zeros(c.N, bool)
                    mo[c0 + np.nonzero((bd >= gKo) & (bd > sd) & (o[0] == jj))[0]] = True
                    gtag_o[(g, P)] = gtag_o.get((g, P), np.zeros(c.N, bool)) | mo
        k_now = nw["n"]
        nw["n"] += 1
        if LOG is not None and k_now > 0 and k_now % 5 == 0:
            _save()                                      # Item 47a: flush the previous windows' checks every 5 windows (in-wave check)
        t_n = float(r.t_last)
        hit_now = {}
        hit_w = {}                                       # Item 47d (shNN): g -> (post plateau mask, pre mask passing C1 + waiver but NOT C2)
        for grp in rec["groups"]:
            g = int(grp["g"])
            key = (g, P)
            if tau_w is None:
                tag[key] = tag.get(key, np.zeros(c.N, bool)) | top
            else:
                lw = tag_w.setdefault(key, np.full(c.N, -10**9, np.int64))
                lw[top] = k_now
                tag[key] = (k_now - lw) < tau_w
            cells = np.asarray(grp.get("dg_cells", []), np.int64)
            last_t[cells] = t_n
            if se:
                lg = last_gp.setdefault(key, np.full(c.N, -1e18))
                lg[cells] = t_n
            if gKo is not None:
                first_t[cells] = np.minimum(first_t[cells], t_n)
            h = np.zeros(c.N, bool)
            h[cells] = True
            if (se_gain is not None or se_dep is not None) and gK is not None:
                hit_w[g] = (h, tag[key] & ~gtag[key] & ((t_n - last_gp[key]) <= TAU_P))
            if gKo is None:
                hit_now[g] = (h, tag[key] if gK is None else tag[key] & ((gtag[key] | ((t_n - last_gp[key]) <= TAU_P)) if se else gtag[key]))
            else:
                hit_now[g] = (h, tag[key] & gtag[key], tag[key] & gtag_o[key])
        eng = (t_n - last_t) <= TAU_P
        if se_dep is not None:                           # Item 47d: cells that plateaued (any group) at a place other than P within TAU_P
            oth = np.zeros(c.N, bool)
            for kk, arr in last_gp.items():
                if kk[1] != P:
                    oth |= (t_n - arr) <= TAU_P
        young = (first_t == t_n) if gKo is not None else None
        st["windows"] += 1
        st["tag_frac_mean"] += float(top[c0:c1].mean())

        def ok_of(syn):
            pre, post = c.pre[syn], c.post[syn]
            ok = np.zeros(len(syn), bool)
            for hv in hit_now.values():
                if len(hv) == 2:
                    ok |= hv[0][post] & hv[1][pre]
                else:                                    # mixed: young post cells use the gK tag, older ones the gKo tag
                    y = young[post]
                    ok |= hv[0][post] & ((y & hv[1][pre]) | (~y & hv[2][pre]))
            ok &= eng[pre]
            if LOG is not None and gKo is None:
                gsel = np.full(len(syn), -1, np.int64)
                c1v = np.zeros(len(syn), bool)
                c2v = np.zeros(len(syn), bool)
                for gg, hv in hit_now.items():
                    hp = hv[0][post]
                    gsel[hp & (gsel < 0)] = gg
                    c1v |= hp & tag[(gg, P)][pre]
                    c2v |= hp & (gtag[(gg, P)][pre] if gK is not None else True)
                m = gsel >= 0
                LOG["pre"].append(pre[m].astype(np.int32)); LOG["post"].append(post[m].astype(np.int32))
                LOG["wi"].append(np.full(int(m.sum()), wi, np.int32)); LOG["P"].append(np.full(int(m.sum()), P, np.int16))
                LOG["g"].append(gsel[m].astype(np.int16)); LOG["c1"].append(c1v[m]); LOG["c2"].append(c2v[m])
                LOG["c3"].append(eng[pre][m]); LOG["ok"].append(ok[m])
            st["checked"] += int(len(syn))
            st["passed"] += int(ok.sum())
            return ok

        def waived_only(syn):
            """Item 47d: synapses whose raise passes only through the same-engram waiver (no group in this window passes them with C2)."""
            pre, post = c.pre[syn], c.post[syn]
            w = np.zeros(len(syn), bool)
            full = np.zeros(len(syn), bool)
            for gg, hv in hit_w.items():
                hp = hv[0][post]
                w |= hp & hv[1][pre]
                full |= hp & tag[(gg, P)][pre] & gtag[(gg, P)][pre]
            return w & ~full

        if G is None:
            r.q6b["gate_fn"] = ok_of
            if se_gain is not None:                      # Item 47d: waiver-only raises go only part of the way (binary rule: Wv + (1 - Wv) x gain)
                r.q6b["gain_fn"] = lambda syn: np.where(waived_only(syn), se_gain, 1.0)
            if se_dep is not None:                       # Item 47d: overlap depression of waiver-only pairs whose pre cell is engram-active at another place

                def dep_fn(syn):
                    m = waived_only(syn) & oth[c.pre[syn]]
                    st["depressed"] = st.get("depressed", 0) + int(m.sum())
                    return m, se_dep
                r.q6b["dep_fn"] = dep_fn
        else:
            r.q6b["gain_fn"] = lambda syn: np.where(ok_of(syn), 1.0, G)
        return res

    def pre_ok(g, P):
        """Item 27b: the label-free gate's pass mask over pre cells for a plateau of group g at place P, as of the last plastic window (DG tag,
        and the group argmax when gK is set, AND the engram tag); used by a0/rcu.py in the recall window instead of the oracle core."""
        key = (int(g), int(P))
        ok = tag.get(key, np.zeros(c.N, bool)).copy()
        if gK is not None:
            ok &= (gtag_o if gKo is not None else gtag).get(key, np.zeros(c.N, bool))   # mixed: recall-time posts are old cells
        ok &= (float(r.t_last) - last_t) <= TAU_P
        return ok

    r._dgt_pre_ok = pre_ok
    r.schedule = schedule
    return st
