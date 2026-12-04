"""S1 evaluation (DEVIATIONS MG and S1). Reads the keep files of the cap 8 jobs, seeds 115 and 116.
1. Separation: AUC of the near-plateau trace peak, member against non-member presynaptic cells, per seed. Clear separation: at least 0.80 on both seeds (fixed before the run).
2. Estimates as a0/fo_whatif.py, no model run: burst thresholds, member, and Li-style depotentiation across visits.
    python -m a0.s1_eval [folder under results] [tag without _s<seed>] [seeds, comma separated]
The S12 run (owner 2026-11-07): python -m a0.s1_eval s12 r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_tcs3_nzig_c30_cap12 115
Also reports association-adjusted false cells: the same estimate summed only over non-core cells outside the cores of the cued memory elsewhere and of memories in its visits.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from a0 import fcheck_eval as F, fo_whatif as WI, r34_eval as E  # noqa: E402

ARGV = sys.argv[1:]
D = ROOT / "results" / (ARGV[0] if ARGV else "s1")
TAG = ARGV[1] if len(ARGV) > 1 else "r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_tcs3_nzig_c30_cap8"
SEEDS = tuple(int(x) for x in ARGV[2].split(",")) if len(ARGV) > 2 else (115, 116)
THRESHOLDS = (0.25, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.5)
CUE_F = 0.5


def members(run, ens):
    tag, out = {}, []
    for rec in run["d36a"]["log"]:
        got = np.zeros(8000, bool)
        for grp in rec["groups"]:
            key = (grp["g"], rec["place"])
            t = tag.setdefault(key, np.zeros(8000, bool))
            t[np.asarray(ens[grp["g"]])[np.asarray(grp["hit"], bool)]] = True
            got |= t
        out.append(got)
    return out


EXCL = {}


def estimate(pre, post, mask, cues, meta, out, name):
    for i, x in enumerate(meta):
        if x["f"] != CUE_F or x["drive"] not in (0.75, 1.0):
            continue
        c = {k: cues[f"c{i}_{k}"] for k in ("y", "base", "A", "B", "core")}
        n = len(c["y"])
        in_a = np.isin(pre, c["A"])
        dose = np.bincount(post[in_a], minlength=n)
        core = np.zeros(n, bool)
        core[c["core"]] = True
        nc = ~core
        B = c["B"]
        fired = (c["y"] > c["base"]) | (nc & (c["y"] > 0))
        pool = nc.copy()
        pool[B] = True
        cv = WI.curve(dose[pool], fired[pool])
        d2 = np.bincount(post[in_a & mask], minlength=n)
        rec = float(WI.apply(d2[B], cv).mean())
        fal = float(WI.apply(d2[nc], cv).sum())
        ex = np.zeros(n, bool)
        ex[list(EXCL.get((x["g"], x["P"]), set()))] = True
        fal_a = float(WI.apply(d2[nc & ~ex], cv).sum())
        inside = len(c["A"]) + rec * len(B)
        key = (name, x["drive"])
        out.setdefault(key, []).append((x["memory"], rec, fal, inside / (inside + fal), inside / 9.0, fal_a, inside / (inside + fal_a)))


def main():
    res = {"separation_line": 0.80, "seeds": {}}
    import pickle
    from cpm import world as W
    from a0 import fcheck2_eval as F2
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    wd = pickle.loads((ROOT / "results" / "worlds" / "w1001.pkl").read_bytes())
    vis = [m for m in wd["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    for seed in SEEDS:
        z = np.load(D / f"{TAG}_s{seed}_keep.npz")
        k = json.loads((D / f"{TAG}_s{seed}_keep.json").read_text(encoding="utf-8"))
        run = json.loads((D / f"{TAG}_s{seed}_run.json").read_text(encoding="utf-8"))
        jr = json.loads((D / f"{TAG}_s{seed}.json").read_text(encoding="utf-8"))["cue30"]["rows"]
        f34 = E.D / f"{TAG}_s{seed}.json"
        r34 = json.loads(f34.read_text(encoding="utf-8"))["cue30"]["rows"] if f34.exists() else []
        out = {"identity_rows": [sum(a == b for a, b in zip(jr, r34)), len(r34)]}
        ref = F2.cores(k)
        EXCL.clear()
        for key in ref:
            tk = F2.together(ref, key[0], key[1], vis)
            EXCL[key] = set().union(*[ref[q] for q in tk]) if tk else set()
        obs = {}
        for i, x in enumerate(k["meta"]):
            if x["f"] == CUE_F and x["drive"] in (0.75, 1.0):
                c = {q: z[f"c{i}_{q}"].astype(np.int64) for q in ("y", "base", "A", "B", "core")}
                obs.setdefault(x["drive"], []).append(F2.scores(c, ref, EXCL[(x["g"], x["P"])]))
        out["observed"] = {str(dr): {q: round(float(np.mean([r[q] for r in v])), 3) for q in ("recruited", "precision_strict", "precision_adjusted", "false_strict", "false_adjusted", "allowed_at_0.9")} for dr, v in obs.items()}
        s3 = z["s3_id"]
        idx = np.searchsorted(s3, z["syn"])
        pre_all, post_all = z["s3_pre"].astype(np.int64), z["s3_post"].astype(np.int64)
        pre = pre_all[idx]
        mem = members(run, k["ens"])
        is_mem = np.array([mem[e][p] for e, p in zip(z["ev"].tolist(), pre.tolist())])
        near = z["near"]
        out["rows"] = {"member": int(is_mem.sum()), "non_member": int((~is_mem).sum())}
        out["near_median"] = {"member": float(np.median(near[is_mem])), "non_member": float(np.median(near[~is_mem]))}
        out["near_p90"] = {"member": float(np.percentile(near[is_mem], 90)), "non_member": float(np.percentile(near[~is_mem], 90))}
        out["auc"] = F.auc(near[is_mem], near[~is_mem])
        strong = z["w_s3"] > 1.5 * z["w_start"]
        sid = np.nonzero(strong)[0]
        est = {}
        spre, spost = pre_all[sid], post_all[sid]
        pos = -np.ones(len(s3), np.int64)
        pos[sid] = np.arange(len(sid))
        raised = z["up"]
        ridx = pos[idx]
        # member: any raise of the synapse with a member pre
        ensv = [np.isin(np.arange(8000), np.concatenate([np.asarray(k["ens"][g]) for g in e["groups"]])) if e["groups"] else np.zeros(8000, bool) for e in k["events"]]
        in_ens = np.array([ensv[e][p] for e, p in zip(z["ev"].tolist(), pre.tolist())])
        out["ensemble_share"] = {"member_in_ensemble": float(in_ens[is_mem].mean()), "non_member_in_ensemble": float(in_ens[~is_mem].mean())}
        for name, cond in [("member", is_mem), ("ensemble", in_ens), ("ensemble&near>=1.0", in_ens & (near >= 1.0)), ("ensemble&near>=0.5", in_ens & (near >= 0.5))] + [(f"near>={t}", near >= t) for t in THRESHOLDS]:
            m = np.zeros(len(sid), bool)
            sel = raised & cond & (ridx >= 0)
            m[ridx[sel]] = True
            estimate(spre, spost, m, z, k["meta"], est, name)
            if name.startswith("near"):
                out.setdefault("kept_by_threshold", {})[name] = {"member": float((near[is_mem] >= float(name[6:])).mean()), "non_member": float((near[~is_mem] >= float(name[6:])).mean()), "strong_kept": float(m.mean())}
        # Li-style depotentiation across visits (paper): on a plateau of the post cell, a strong input whose pre was active (at least 3 spikes) in a neighbouring visit
        # and is not near that plateau goes to W = 0, unless raised again later. Replay in event order.
        evs, vis = k["events"], k["visits"]
        vi, j = [], 0
        for e in evs:
            while not (vis[j]["place"] == e["place"] and vis[j]["day"] == e["day"] and vis[j]["groups"] == e["groups"]):
                j += 1
            vi.append(j)
        vc = z["visit_counts"]
        active = vc >= 3
        last_raise = -np.ones(len(sid), np.int64)
        s = raised & (ridx >= 0)
        np.maximum.at(last_raise, ridx[s], z["ev"][s])
        near_at = set(zip(ridx[ridx >= 0].tolist(), z["ev"][ridx >= 0].tolist()))
        plat_events = {}
        for e, rec in enumerate(run["d36a"]["log"]):
            for cell in rec["scheduled"]:
                plat_events.setdefault(int(cell) - 2964, []).append(e)
        keep = np.ones(len(sid), bool)
        for i, (p, q) in enumerate(zip(spre.tolist(), spost.tolist())):
            for e in plat_events.get(q, []):
                if e > last_raise[i] and (i, e) not in near_at:
                    v = vi[e]
                    if (v > 0 and active[v - 1, p]) or (v + 1 < len(vc) and active[v + 1, p]):
                        keep[i] = False
                        break
        out["depot_removed_share"] = float((~keep).mean())
        estimate(spre, spost, keep, z, k["meta"], est, "depot")
        estimate(spre, spost, np.ones(len(sid), bool), z, k["meta"], est, "curve_only")
        combo = {}
        out["estimates"] = {}
        for (name, dr), rows in est.items():
            a = np.array([r[1:] for r in rows])
            out["estimates"][f"{name}|{dr}"] = {"recruited": round(float(a[:, 0].mean()), 3), "false": round(float(a[:, 1].mean()), 1), "precision": round(float(a[:, 2].mean()), 3), "allowed": round(float(a[:, 3].mean()), 1), "false_adjusted": round(float(a[:, 4].mean()), 1), "precision_adjusted": round(float(a[:, 5].mean()), 3)}
        res["seeds"][str(seed)] = out
        print(seed, "observed", out["observed"])
        print(seed, out["identity_rows"], out["rows"], "AUC", round(out["auc"], 3), out["near_median"], out["near_p90"], "depot removed", round(out["depot_removed_share"], 3))
        for k2, v in out["estimates"].items():
            print("  ", k2, v)
        print("  ", out["kept_by_threshold"])
    res["separates"] = all(res["seeds"][s]["auc"] >= 0.80 for s in res["seeds"])
    (D / "evaluate_s1.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("separates", res["separates"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
