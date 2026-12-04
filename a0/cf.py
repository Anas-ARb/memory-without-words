"""CF (DEVIATIONS.md CF, owner 2026-11-03): core fraction by event reach and salience, a declared diagnostic test. Model code
(in D36.VERSION_FILES).

- params(p, arm): event ensemble e = 7% of CA3 (ev_ens; Alme 2014 lambda 0.07, F1052), the readout line w_ens_ca1r scaled
  by (old ensemble / new) so a full ensemble drives CA1r(G) as before, Q6c (p_ca3_ca3 0.057, w_ca3_ca3 x 0.10 / 0.057),
  Q6b on with its threshold, and the arm's salience gains.
- Salience gain on eligibility (MODEL-ASSUMPTION): the D36a eligible share per (group, place) becomes min(1, g q); the
  draw is the same uniform per cell (a0/d36.py eligibility), so the eligible set at g > 1 contains the set at g 1.
  Arms: g66 (bite, danger 6.6; Denny 2014 F1299), g37 (bite, danger 3.7; Cupolillo 2025 F1300/F1301), both with meal and
  sale 2.0 (F1304, F1307, F1309); sleep and talk 1 (sleep: Claude's choice, not named by the owner); g1 every group 1.
- summary(r): measured own-core inputs per core cell (set-3 synapses from the memory's core onto each core cell, built
  wiring), core sizes, and the gains used.
"""
from __future__ import annotations

import numpy as np

from cpm import world as W

E_SHARE, P_REC, P_REC0 = 0.07, 0.057, 0.10
ARMS = {"g66": {"bite": 6.6, "danger": 6.6, "meal": 2.0, "sale": 2.0},
        "g37": {"bite": 3.7, "danger": 3.7, "meal": 2.0, "sale": 2.0},
        "g1": {},
        "g66d34": {"bite": 6.6, "danger": 3.4, "meal": 2.0, "sale": 2.0},
        "g66d50": {"bite": 6.6, "danger": 5.0, "meal": 2.0, "sale": 2.0}}   # D50 (owner 2026-11-07): danger gain between 3.4 and 6.6, aiming danger@1 at 3 to 5% of CA3   # C test (owner 2026-11-07): danger's gain lowered so danger@1 holds about 30% of its ensemble
SELF_REF = {"g66d34", "g66d50"}                                    # arms whose own cores are the reference cores; every other arm keeps g66 as the reference
_GAIN = {"g": None}


def ref_arm(r):
    if r.c.p.get("ref_arm"):                               # an explicit reference arm (owner 2026-11-07: g1 controls of the combined wave score against g66d34)
        return r.c.p["ref_arm"]
    a = r.c.p.get("cf_arm")
    return a if a in SELF_REF else "g66"


def gains(arm):
    t = ARMS[arm]
    return [float(t.get(name, 1.0)) for name in W.GROUPS]


def params(p, arm):
    n_ca3 = int(p.get("n_ca3") or 800)
    old = int(p.get("ev_ens") or 12)
    new = int(round(E_SHARE * n_ca3))
    q = dict(p)
    q.update(ev_ens=new, w_ens_ca1r=float(p["w_ens_ca1r"]) * old / new, p_ca3_ca3=P_REC,
             w_ca3_ca3=float(p["w_ca3_ca3"]) * P_REC0 / P_REC, q6b=True, q6b_thr=True, cf_arm=arm, cf_ens_old=old)
    if abs(float(p.get("p_ca3_ca3", P_REC0)) - P_REC0) > 1e-12:
        raise SystemExit("CF: expected the base set-3 p 0.10 before Q6c")
    return q


def install(arm):
    """Patch a0/d36.py eligibility so the D36a pool uses min(1, g q) for the group (one runner per process)."""
    from a0 import d36 as D36
    if not hasattr(D36, "_eligibility_base"):
        D36._eligibility_base = D36.eligibility
    g = gains(arm)
    _GAIN["g"] = g

    def elig(seed, grp, P, n, q):
        return D36._eligibility_base(seed, grp, P, n, min(1.0, g[int(grp)] * q))
    D36.eligibility = elig
    return g


def uninstall():
    from a0 import d36 as D36
    if hasattr(D36, "_eligibility_base"):
        D36.eligibility = D36._eligibility_base
    _GAIN["g"] = None


def summary(r):
    c = r.c
    cores = {}
    for rec in getattr(r, "sched_log", []):
        for grp in rec["groups"]:
            if "dg_cells" in grp:                        # Item 19b (a0/dgi.py)
                if grp["dg_cells"]:
                    cores.setdefault((grp["g"], rec["place"]), set()).update(int(x) for x in grp["dg_cells"])
                continue
            hit = np.asarray(grp["hit"], bool)
            if hit.any():
                e = np.asarray(c.ev_ca3[grp["g"]])
                cores.setdefault((grp["g"], rec["place"]), set()).update(e[hit].tolist())
    s3 = c.plastic == 3
    pre, post = c.pre[s3], c.post[s3]
    rows = []
    for (g, P), cells in sorted(cores.items()):
        cs = np.array(sorted(cells))
        m = np.isin(post, cs) & np.isin(pre, cs)
        per = np.bincount(np.searchsorted(cs, post[m]), minlength=len(cs)) if m.any() else np.zeros(len(cs), int)
        rows.append({"g": int(g), "group": W.GROUPS[int(g)], "place": int(P), "n_core": len(cs),
                     "own_core_inputs_mean": float(per.mean()), "own_core_inputs_p10_p50_p90": np.percentile(per, [10, 50, 90]).tolist()})
    return {"arm": c.p.get("cf_arm"), "gains": _GAIN["g"], "ev_ens": len(c.ev_ca3[0]), "ens_share": len(c.ev_ca3[0]) / (c.sl["ca3"][1] - c.sl["ca3"][0]),
            "n_set3": int(s3.sum()), "cores": rows}
