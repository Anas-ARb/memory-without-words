"""Paper estimate for the plateau-selection design (no model run). Uses the FO logs of seeds 115 and 116: removes strong synapses a rule would not have made, then reads the new dose through
the same cue's measured dose-to-firing curve. Ignores recurrent spread and any change in inhibition, so it is a rough estimate.
Rules: oracle = keep only synapses with a raise in a visit of the cued memory at its place (upper bound, a real rule cannot know this).
in_core = keep a synapse only if, in some raise, the presynaptic cell is in a core of that visit (a group present at that place).
member = causal in_core: the presynaptic cell has had a plateau for a memory of that visit at that place in that visit or earlier (the rule the design proposes).
co_plateau = keep a synapse only if, in some raise, the presynaptic cell also has a scheduled plateau in that visit window.
    python -m a0.fo_whatif
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import fcheck_eval as F  # noqa: E402

KEYS = ("y", "base", "A", "B", "core")
EDGES = (0, 1, 2, 3, 5, 8, 12, 10000)


def source(seed):
    d = ROOT / "results" / ("fcheck2" if seed == 115 else f"fcheck2_s{seed}")
    z = np.load(d / "fo_g66.npz")
    fo = json.loads((d / "fo_g66.json").read_text(encoding="utf-8"))
    if seed == 115:
        fz, fm = F.load("g66")
        return z, fo["events"], fm, [{k: fz[f"c{i}_{k}"] for k in (*KEYS, "dose")} for i in range(len(fm["meta"]))]
    return z, fo["events"], fo, [{k: z[f"c{i}_{k}"] for k in KEYS} for i in range(len(fo["meta"]))]


def curve(dose, fired):
    b = np.digitize(dose, EDGES) - 1
    return np.array([fired[b == i].mean() if (b == i).any() else 0.0 for i in range(len(EDGES) - 1)])


def apply(dose, cv):
    return cv[np.digitize(dose, EDGES) - 1]


def main():
    res = {}
    for seed in (115, 116):
        z, ev, m, cues = source(seed)
        ref = {tuple(int(q) for q in k.split("_")): set(v) for k, v in m["ref"].items()}
        visit_core = [set().union(*[ref.get((g, e["place"]), set()) for g in e["groups"]]) if e["groups"] else set() for e in ev]
        pos = {int(s): i for i, s in enumerate(z["st_syn"].tolist())}
        pre, post = z["st_pre"], z["st_post"]
        raises = [[] for _ in pos]
        for s, e in zip(z["log_syn"].tolist(), z["log_ev"].tolist()):
            if s in pos:
                raises[pos[s]].append(e)
        keep_core = np.array([any(int(p) in visit_core[e] for e in es) for p, es in zip(pre.tolist(), raises)])
        d = ROOT / "results" / ("fcheck2" if seed == 115 else f"fcheck2_s{seed}")
        run = json.loads(next(d.glob("r6a*_run.json")).read_text(encoding="utf-8"))
        c0 = 2964
        sch = [{int(k) - c0 for k in rec["scheduled"]} for rec in run["d36a"]["log"]]
        if len(sch) != len(ev) or any(rec["place"] != e["place"] for rec, e in zip(run["d36a"]["log"], ev)):
            raise SystemExit("schedule and raise log differ")
        ens = m["ens"]
        tag, mem_at = {}, []
        for rec in run["d36a"]["log"]:
            got = set()
            for grp in rec["groups"]:
                key = (grp["g"], rec["place"])
                tag.setdefault(key, set()).update(int(ens[grp["g"]][i]) for i, h in enumerate(grp["hit"]) if h)
                got |= tag[key]
            mem_at.append(got)
        keep_mem = np.array([any(int(p) in mem_at[e] for e in es) for p, es in zip(pre.tolist(), raises)])
        keep_co = np.array([any(int(p) in sch[e] for e in es) for p, es in zip(pre.tolist(), raises)])
        rows = []
        for x, c in zip(m["meta"], cues):
            n = len(c["y"])
            g, P = x["g"], x["P"]
            own = np.array([any(ev[e]["place"] == P and g in ev[e]["groups"] for e in es) for es in raises])
            in_a = np.isin(pre, c["A"])
            dose = np.bincount(post[in_a], minlength=n)
            if "dose" in c and not np.array_equal(dose, c["dose"]):
                raise SystemExit("dose differs from FC")
            core = np.zeros(n, bool)
            core[c["core"]] = True
            cue = np.zeros(n, bool)
            cue[c["A"]] = True
            nc = ~core
            B = c["B"]
            y = c["y"] > 0
            fired = (c["y"] > c["base"]) | (nc & y)
            pool = nc.copy()
            pool[B] = True
            cv = curve(dose[pool], fired[pool])
            row = {"seed": seed, **x, "observed": {"recruited": float(fired[B].mean()), "false": int((nc & y).sum())}, "curve_only": {"recruited": float(apply(dose[B], cv).mean()), "false": float(apply(dose[nc], cv).sum())}}
            for name, mask in (("oracle", own), ("in_core", keep_core), ("member", keep_mem), ("co_plateau", keep_co)):
                d2 = np.bincount(post[in_a & mask], minlength=n)
                row[name] = {"recruited": float(apply(d2[B], cv).mean()), "false": float(apply(d2[nc], cv).sum()), "dose_true": float(d2[B].mean()), "dose_true_before": float(dose[B].mean())}
                inside = len(c["A"]) + row[name]["recruited"] * len(B)
                row[name]["precision"] = inside / (inside + row[name]["false"])
                row[name]["allowed"] = inside / 9.0
            rows.append(row)
        res[str(seed)] = {"strong": int(len(pre)), "kept_in_core": float(keep_core.mean()), "kept_member": float(keep_mem.mean()), "kept_co_plateau": float(keep_co.mean()), "rows": rows}
    (ROOT / "results" / "fcheck2" / "whatif.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for s, v in res.items():
        print(s, "strong", v["strong"], "kept by in_core", round(v["kept_in_core"], 3), "member", round(v["kept_member"], 3), "co_plateau", round(v["kept_co_plateau"], 3))
        for dr in (0.75, 1.0):
            R = [r for r in v["rows"] if r["drive"] == dr]
            print(" drive", dr, "obs rec", round(np.mean([r["observed"]["recruited"] for r in R]), 3), "false", np.mean([r["observed"]["false"] for r in R]), "curve", round(np.mean([r["curve_only"]["recruited"] for r in R]), 3), round(np.mean([r["curve_only"]["false"] for r in R]), 1))
            for k in ("oracle", "in_core", "member", "co_plateau"):
                print("   ", k, {q: round(float(np.mean([r[k][q] for r in R])), 3) for q in ("recruited", "false", "precision", "allowed", "dose_true", "dose_true_before")})
    return 0


if __name__ == "__main__":
    sys.exit(main())
