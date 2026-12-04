"""CF build checks at 800 cells (PC; DEVIATIONS CF). Report plus pass/fail.

1. CF off equals the previous base bit for bit (2 lived days; rates against results/q6b/checks_800.json 'off').
2. Structure per arm: ensemble 56 = 7% of 800; w_ens_ca1r x 12/56; set-3 count near 0.057 x 800 x 799; w_ca3_ca3 x 1.754.
3. Eligibility: per group the pool share near min(1, g x 0.144); the g1 eligible set is inside the g66 and g37 sets.
4. Each arm 2 lived days with Q6b: CA3 rates and peak 1-s; plateaus per group class; set-3 changes only on plateau cells;
   W at most 1; measured own-core inputs per core cell (cf.summary).

    python -m a0.cf_check
"""
from __future__ import annotations

import json
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cpm import world as W  # noqa: E402


def runner(arm=None, seed=101):
    from a0 import d36 as D36, d47 as P, cf as CF, q6b as QB
    from cpm import circuit as C
    from cpm.circuit_d36 import D36Circuit
    D36.RT.RouteCircuit = D36Circuit
    p = dict(D36.d36_params("800"), d37_set1_pstdp_off=True, q10_set4_static=True, **P.Q56)
    CF.uninstall()
    if arm:
        p = CF.params(p, arm)
        CF.install(arm)
    saved = C.EV_ENS
    C.EV_ENS = int(p.get("ev_ens") or saved)
    try:
        r = D36.D36Runner(W.build(1), p, seed)
    finally:
        C.EV_ENS = saved
    if p.get("q6b"):
        QB.attach(r)
    return r, p


def main():
    from a0 import runner as A, d36 as D36, cf as CF, q6b as QB
    A.below_normal()
    t0 = time.perf_counter()
    tmp = Path(tempfile.mkdtemp())
    res = {}
    off, _ = runner(None)
    o = off.run_lived(tmp / "off.json", 2)
    ref = json.loads((ROOT / "results" / "q6b" / "checks_800.json").read_text(encoding="utf-8"))["arms"]["off_ca3_by_day"]
    res["1_cf_off_equals_base"] = {"ca3_by_day": [x["ca3"] for x in o["rates"]], "ref": ref,
                                   "pass": [x["ca3"] for x in o["rates"]] == ref}
    elig = {}
    for arm in ("g1", "g37", "g66"):
        r, p = runner(arm)
        c = r.c
        n3 = c.sl["ca3"][1] - c.sl["ca3"][0]
        s3 = c.plastic == 3
        st = {"ev_ens": len(c.ev_ca3[0]), "ens_share": len(c.ev_ca3[0]) / n3, "w_ens_ca1r": p["w_ens_ca1r"],
              "n_set3": int(s3.sum()), "n_set3_expected": 0.057 * n3 * (n3 - 1), "w_ca3_ca3": float(np.unique(c.w[s3]).max())}
        g = CF.gains(arm)
        e = {}
        for gi in range(len(W.GROUPS)):
            m = D36.eligibility(101, gi, 0, len(c.ev_ca3[gi]), float(p["btsp_q"]))
            e[W.GROUPS[gi]] = m
        elig[arm] = e
        st["elig_share"] = {k: float(v.mean()) for k, v in e.items()}
        st["elig_expected"] = {W.GROUPS[i]: min(1.0, g[i] * 0.144) for i in range(len(g))}
        w0 = c.w.copy()
        out = r.run_lived(tmp / f"{arm}.json", 2)
        qs = r.q6b
        sel = qs["s3"]
        ch = np.nonzero(c.w[sel] != w0[sel])[0]
        plat = set(x for lg in qs["log"] for x in lg["cells"])
        Wv = 0.25 * c.w[sel] / qs["w_start"]
        by_grp = {}
        for rec in r.sched_log:
            for grp in rec["groups"]:
                by_grp[W.GROUPS[grp["g"]]] = by_grp.get(W.GROUPS[grp["g"]], 0) + int(np.sum(grp["hit"]))
        summ = CF.summary(r)
        st.update({"ca3_by_day": [x["ca3"] for x in out["rates"]], "max1s_ca3_by_day": [x.get("max1s_ca3") for x in out["rates"]],
                   "ca3i_by_day": [x["ca3i"] for x in out["rates"]], "plateaus_by_group": by_grp, "q6b_plateaus": qs["plateaus"],
                   "set3_changes_on_plateau_cells_only": bool(all(int(c.post[sel[k]]) in plat for k in ch)),
                   "W_max": float(Wv.max()), "W_ok": bool(Wv.max() <= 1 + 1e-9 and Wv.min() >= 0),
                   "own_core": [{k: x[k] for k in ("group", "place", "n_core", "own_core_inputs_mean")} for x in summ["cores"]]})
        st["structure_ok"] = bool(st["ev_ens"] == 56 and abs(st["n_set3"] / st["n_set3_expected"] - 1) < 0.05
                                  and abs(st["w_ca3_ca3"] - 1.0 * 0.10 / 0.057) < 1e-9
                                  and all(abs(st["elig_share"][k] - st["elig_expected"][k]) < 0.2 for k in st["elig_share"]))
        res[arm] = st
        CF.uninstall()
    nested = all(np.all(elig["g1"][k] <= elig[a][k]) for a in ("g37", "g66") for k in elig["g1"])
    res["3_eligibility_nested"] = bool(nested)
    res["version"] = D36.version()
    res["pass"] = bool(res["1_cf_off_equals_base"]["pass"] and nested and all(
        res[a]["structure_ok"] and res[a]["set3_changes_on_plateau_cells_only"] and res[a]["W_ok"] for a in ("g1", "g37", "g66")))
    res["wall_s"] = time.perf_counter() - t0
    out = ROOT / "results" / "cf" / "checks_800.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: (v if not isinstance(v, dict) else {m: x for m, x in v.items() if m not in ("own_core", "elig_share", "elig_expected")})
                      for k, v in res.items()}, default=str))
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
