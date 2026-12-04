"""Memory-level gate, estimated from saved logs (owner 2026-11-07), no run. Same method as the member-gate estimate (a0/s1_eval.py, a0/fo_whatif.py).
Visit-level member gate (a0/mg.py): pre must have had a plateau for ANY memory of this visit (at this place). Memory-level gate: pre must have had a plateau for the SAME memory
as the post cell's plateau in this window; two variants: that memory at this place, or that memory at any place. Post cells' plateau memories come from the schedule log
(per group, which ensemble cells hit). Reports recruited, false, strict and adjusted precision, and false cells split into same-visit memory, own other places and other.
    python -m a0.memgate_est [folder] [tag] [seed]
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

ARGV = sys.argv[1:]
sys.argv = sys.argv[:1]
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from cpm import world as W  # noqa: E402
from a0 import fcheck2_eval as F2, fo_whatif as WI  # noqa: E402

FOLDER = ARGV[0] if ARGV else "s12"
TAG = ARGV[1] if len(ARGV) > 1 else "r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_tcs3_nzig_c30_cap12"
SEED = int(ARGV[2]) if len(ARGV) > 2 else 115
KEYS = ("y", "base", "A", "B", "core")


def main():
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    wd = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    vis = [m for m in wd["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    b = ROOT / "results" / FOLDER / f"{TAG}_s{SEED}"
    z = np.load(f"{b}_keep.npz")
    k = json.loads(Path(f"{b}_keep.json").read_text(encoding="utf-8"))
    run = json.loads(Path(f"{b}_run.json").read_text(encoding="utf-8"))
    ens = [np.asarray(e) for e in k["ens"]]
    log = run["d36a"]["log"]
    if len(log) != len(k["events"]):
        raise SystemExit("schedule log and update log differ")
    tag_place, tag_any = {}, {}
    visit_member, post_groups, mem_place, mem_any = [], [], [], []
    for rec in log:
        P = rec["place"]
        hits = {}
        for grp in rec["groups"]:
            g = grp["g"]
            cells = ens[g][np.asarray(grp["hit"], bool)]
            hits[g] = set(cells.tolist())
            tag_place.setdefault((g, P), set()).update(hits[g])
            tag_any.setdefault(g, set()).update(hits[g])
        visit_member.append(set().union(*[tag_place[(grp["g"], P)] for grp in rec["groups"]]) if rec["groups"] else set())
        pg = {}
        for g, cells in hits.items():
            for c in cells:
                pg.setdefault(c, set()).add(g)
        post_groups.append(pg)
        mem_place.append({g: set(tag_place[(g, P)]) for g in hits})
        mem_any.append({g: set(tag_any[g]) for g in hits})
    idx = np.searchsorted(z["s3_id"], z["syn"])
    pre = z["s3_pre"][idx].astype(np.int64)
    post = z["s3_post"][idx].astype(np.int64)
    ev, up = z["ev"], z["up"]
    ok = {"member_visit": np.zeros(len(idx), bool), "memory_this_place": np.zeros(len(idx), bool), "memory_any_place": np.zeros(len(idx), bool)}
    for i, (e, p, q) in enumerate(zip(ev.tolist(), pre.tolist(), post.tolist())):
        ok["member_visit"][i] = p in visit_member[e]
        gs = post_groups[e].get(q, set())
        ok["memory_this_place"][i] = any(p in mem_place[e][g] for g in gs)
        ok["memory_any_place"][i] = any(p in mem_any[e][g] for g in gs)
    strong = z["w_s3"] > 1.5 * z["w_start"]
    sid = np.nonzero(strong)[0]
    pos = -np.ones(len(z["s3_id"]), np.int64)
    pos[sid] = np.arange(len(sid))
    ridx = pos[idx]
    spre, spost = z["s3_pre"][sid].astype(np.int64), z["s3_post"][sid].astype(np.int64)
    ref = F2.cores(k)
    res = {"raised_kept_share": {}, "estimates": {}}
    for name, cond in ok.items():
        sel = up & cond
        res["raised_kept_share"][name] = round(float(sel.sum() / max(up.sum(), 1)), 3)
    masks = {"none": np.ones(len(sid), bool)}
    for name, cond in ok.items():
        m = np.zeros(len(sid), bool)
        s = up & cond & (ridx >= 0)
        m[ridx[s]] = True
        masks[name] = m
    for name, mask in masks.items():
        for dr in (1.0, 0.75):
            acc = []
            for i, x in enumerate(k["meta"]):
                if x["f"] != 0.5 or x["drive"] != dr:
                    continue
                c = {q: z[f"c{i}_{q}"].astype(np.int64) for q in KEYS}
                n = len(c["y"])
                in_a = np.isin(spre, c["A"])
                dose = np.bincount(spost[in_a], minlength=n)
                core = np.zeros(n, bool)
                core[c["core"]] = True
                nc = ~core
                B = c["B"]
                fired = (c["y"] > c["base"]) | (nc & (c["y"] > 0))
                pool = nc.copy()
                pool[B] = True
                cv = WI.curve(dose[pool], fired[pool])
                d2 = np.bincount(spost[in_a & mask], minlength=n)
                pf = WI.apply(d2, cv)
                g, P = x["g"], x["P"]
                own = np.zeros(n, bool)
                own[list(set().union(*[v for (gg, pp), v in ref.items() if gg == g and pp != P]))] = True
                tk = F2.together(ref, g, P, vis)
                sv = np.zeros(n, bool)
                sv[list(set().union(*[ref[q] for q in tk if q[0] != g]) if tk else [])] = True
                rec_ = float(pf[B].mean())
                fal = float(pf[nc].sum())
                f_own = float(pf[nc & own].sum())
                f_sv = float(pf[nc & ~own & sv].sum())
                inside = len(c["A"]) + rec_ * len(B)
                acc.append((rec_, fal, inside / (inside + fal), fal - f_own - f_sv, inside / (inside + fal - f_own - f_sv), f_own, f_sv, inside / 9))
            a = np.array(acc)
            res["estimates"][f"{name}|{dr}"] = {k2: round(float(v), 3) for k2, v in zip(("recruited", "false", "precision_strict", "false_adjusted", "precision_adjusted", "false_own_other_places", "false_same_visit_memory", "allowed"), a.mean(0))}
    (ROOT / "results" / FOLDER / f"memgate_est_s{SEED}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
