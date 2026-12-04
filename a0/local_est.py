"""Local membership rules, estimated from saved logs (owner 2026-11-07, non-oracle study), no run. Same method as a0/memgate_est.py on the S12 logs
(no gate, cap 12, seed 115): keep a strong set-3 synapse only if at least one of its raises passes the rule, then read the new dose through the cue's
measured dose-to-firing curve. Ignores recurrent spread, inhibition changes, and any raise a rule would add later. Overstates at cap 12
(member gate, seed 115: recruited x 1.15, false x 1.54).
Rules use only: the raise's near-plateau trace peak (pre firing), the post plateau, per-cell plateau history and per-cell synapse counts. No labels.
The oracle (memory-level gate, labels) and no rule are scored the same way, so each rule's share of the oracle's precision gain is method-internal.
    python -m a0.local_est
"""
from __future__ import annotations

import json
import pickle
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from cpm import world as W  # noqa: E402
from a0 import fcheck2_eval as F2, fo_whatif as WI  # noqa: E402

FOLDER = sys.argv[1] if len(sys.argv) > 1 else "s12"     # "w1a": step 1a logger run (window spike counts in the keep file)
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 115   # w1c (owner 2026-11-07): seeds 116 and 117 too
WORLD = int(sys.argv[3]) if len(sys.argv) > 3 else 1001   # owner queue 2026-11-08 item 1: second world
SUF = sys.argv[4] if len(sys.argv) > 4 else ""            # e.g. "_rb4" (reuse-bias schedule variant)
TAG = f"r6a_q10_q5_q6_a36_cfg66_w{WORLD}_d5_pc1_rp_il_tcs3_nzig_c30_cap12{SUF}"
XT = "" if (WORLD == 1001 and not SUF) else f"_w{WORLD}{SUF}"     # default names unchanged
KEYS = ("y", "base", "A", "B", "core")


def main():
    # safe: w1001.pkl is the project's own PC-built world (a0/world_repeat.py), sha256 in results/worlds/manifest.json
    wd = pickle.loads((ROOT / "results" / "worlds" / f"w{WORLD}.pkl").read_bytes())
    vis = [m for m in wd["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
    b = ROOT / "results" / FOLDER / f"{TAG}_s{SEED}"
    z = np.load(f"{b}_keep.npz")
    k = json.loads(Path(f"{b}_keep.json").read_text(encoding="utf-8"))
    run = json.loads(Path(f"{b}_run.json").read_text(encoding="utf-8"))
    ens = [np.asarray(e) for e in (k["ens"] or run["ev_ensembles"])]   # a world with no cue30 cue saves no ensembles in the keep file
    if XT:                                            # owner queue 2026-11-08 step 2 runs: cores from this run's own schedule log, because the
        # reference replay ignores --reuse-bias and a world with no cue has none (equal to the reference within 1 to 2 of 1,440 cells on w1c)
        k["ref"] = {}
        for rec_ in run["d36a"]["log"]:
            for grp_ in rec_["groups"]:
                h_ = ens[grp_["g"]][np.asarray(grp_["hit"], bool)]
                if len(h_):
                    k["ref"].setdefault(f'{grp_["g"]}_{rec_["place"]}', set()).update(int(x) for x in h_)
        k["ref"] = {kk: sorted(v) for kk, v in k["ref"].items()}
    log = run["d36a"]["log"]
    assert len(log) == len(k["events"])
    n_ev = len(log)
    # plateau history per event (schedule; a cell knows only that it had a plateau, not for what)
    plat_now, tag_place = [], {}
    mem_place, post_groups = [], []
    for rec in log:
        P, hits, now = rec["place"], {}, set()
        for grp in rec["groups"]:
            g = grp["g"]
            cells = set(ens[g][np.asarray(grp["hit"], bool)].tolist())
            hits[g] = cells
            now |= cells
            tag_place.setdefault((g, P), set()).update(cells)
        plat_now.append(now)
        pg = {}
        for g, cells in hits.items():
            for c in cells:
                pg.setdefault(c, set()).add(g)
        post_groups.append(pg)
        mem_place.append({g: set(tag_place[(g, P)]) for g in hits})
    plat_upto = []
    acc = set()
    for e in range(n_ev):
        acc = acc | plat_now[e]
        plat_upto.append(set(acc))
    day = [int(e["day"]) for e in k["events"]]
    plat_day = [set().union(*[plat_now[j] for j in range(e + 1) if day[j] == day[e]]) for e in range(n_ev)]
    idx = np.searchsorted(z["s3_id"], z["syn"])
    pre = z["s3_pre"][idx].astype(np.int64)
    post = z["s3_post"][idx].astype(np.int64)
    ev, near = z["ev"].astype(np.int64), z["near"].astype(np.float64)
    R = len(idx)
    oracle = np.array([any(p in mem_place[e][g] for g in post_groups[e].get(q, ())) for e, p, q in zip(ev.tolist(), pre.tolist(), post.tolist())])
    ens_set = [set(e.tolist()) for e in ens]
    same_event = np.array([any(p in ens_set[g] for g in post_groups[e].get(q, ())) for e, p, q in zip(ev.tolist(), pre.tolist(), post.tolist())])  # F: pre driven by the same event as the post plateau
    hist_ever = np.array([p in plat_upto[e] for e, p in zip(ev.tolist(), pre.tolist())])
    hist_day = np.array([p in plat_day[e] for e, p in zip(ev.tolist(), pre.tolist())])
    # per (event, post) rank of near among that post's eligible inputs
    key = ev * 100000 + post
    order = np.lexsort((-near, key))
    rank = np.empty(R, np.int64)
    ks = key[order]
    start = np.r_[0, np.nonzero(np.diff(ks))[0] + 1]
    grp_len = np.diff(np.r_[start, R])
    rank[order] = np.arange(R) - np.repeat(start, grp_len)
    gmax = np.zeros(R)
    gmax[order] = np.repeat(np.maximum.reduceat(near[order], start), grp_len)
    n_in = np.zeros(R, np.int64)
    n_in[order] = np.repeat(grp_len, grp_len)

    def budget(m, cap):
        """Pre-side budget: each pre cell may make at most cap new strong outputs (first raises in time order); later ones refused."""
        out = np.zeros(R, bool)
        used, made = {}, set()
        for i in np.argsort(ev, kind="stable"):
            if not m[i]:
                continue
            s = int(idx[i])
            if s in made:
                out[i] = True
                continue
            p = int(pre[i])
            if used.get(p, 0) < cap:
                used[p] = used.get(p, 0) + 1
                made.add(s)
                out[i] = True
        return out

    def post_budget(m, cap):
        """Post-side budget: each post cell may hold at most cap strong inputs over its life (first come)."""
        out = np.zeros(R, bool)
        used, made = {}, set()
        for i in np.argsort(ev, kind="stable"):
            if not m[i]:
                continue
            s = int(idx[i])
            if s in made:
                out[i] = True
                continue
            q = int(post[i])
            if used.get(q, 0) < cap:
                used[q] = used.get(q, 0) + 1
                made.add(s)
                out[i] = True
        return out

    # which core each raised pre cell belongs to, against the post plateau's memory (final reference cores, as FC/FO)
    ref0 = F2.cores(k)
    evg = [set(e["groups"]) for e in k["events"]]
    cat_ = np.empty(R, object)
    for i, (e, p_, q) in enumerate(zip(ev.tolist(), pre.tolist(), post.tolist())):
        P, gs = k["events"][e]["place"], post_groups[e].get(q, set())
        if any(p_ in ref0.get((g, P), ()) for g in gs):
            cat_[i] = "same_memory_core"
        elif any(p_ in v for (g, PP), v in ref0.items() if g in gs and PP != P):
            cat_[i] = "own_other_place"
        elif any(p_ in ref0.get((h, P), ()) for h in evg[e] - gs):
            cat_[i] = "same_visit_memory"
        elif any(p_ in v for v in ref0.values()):
            cat_[i] = "other_core"
        else:
            cat_[i] = "no_core"
    CATS = ("same_memory_core", "own_other_place", "same_visit_memory", "other_core", "no_core")
    day1 = np.array([day[e] == 1 for e in ev.tolist()])
    allr = np.ones(R, bool)
    rules = {"none": allr, "oracle_memory_level": oracle,
             "A_topk10": rank < 10, "A_topk20": rank < 20, "A_topk40": rank < 40,
             "A_rel0.5": near >= 0.5 * gmax, "A_rel0.7": near >= 0.7 * gmax,
             "B_hist_ever": hist_ever, "B_hist_day": hist_day,
             "C_preout20": budget(allr, 20), "C_preout40": budget(allr, 40),
             "D_postin40": post_budget(allr, 40), "D_postin80": post_budget(allr, 80),
             "E_hist_ever_T1.0": hist_ever & (near >= 1.0), "E_hist_ever_T1.5": hist_ever & (near >= 1.5),
             "E_hist_day_topk20": hist_day & (rank < 20), "E_hist_ever_topk20": hist_ever & (rank < 20),
             "T1.5": near >= 1.5,
             "F_same_event": same_event, "F_same_event_hist": same_event & hist_ever, "F_same_event_T1.0": same_event & (near >= 1.0),
             "F_same_event_T1.25": same_event & (near >= 1.25), "F_same_event_T1.5": same_event & (near >= 1.5), "F_same_event_rel0.5": same_event & (near >= 0.5 * gmax)}
    # label-free anti-tag (owner queue 2026-11-08 item 1, step 1): block a raise if the pre cell had any plateau in an earlier event, with weight
    # exp(-dt / N) summed to at least 0.5; N = 12, 24, 48 h. Uses only the cell's own plateau times, no labels. Estimate only; nothing is built.
    from a0.id2_3a import event_hours
    th = event_hours(k, WORLD)
    p_times = {}
    for j, cells_j in enumerate(plat_now):
        for c_ in cells_j:
            p_times.setdefault(c_, []).append(j)
    for Nh in (12.0, 24.0, 48.0):
        A = np.zeros(R)
        for i, (e, p_) in enumerate(zip(ev.tolist(), pre.tolist())):
            for j in p_times.get(p_, ()):
                if j < e:
                    A[i] += np.exp(-(th[e] - th[j]) / Nh)
        rules[f"AT_anti_N{int(Nh)}"] = A < 0.5
    if "w142" in z.files:
        for wm in (50, 142, 300, 1000):
            cw = z[f"w{wm}"].astype(np.int64)
            for nmin in (1, 2, 3, 4):
                rules[f"R1_w{wm}_n{nmin}"] = cw >= nmin
            rules[f"R1_w{wm}_n2_T1.0"] = (cw >= 2) & (near >= 1.0)
    screen = {}
    for name, cond in rules.items():
        e1 = {}
        for lab, sel in (("day1", day1), ("all_days", np.ones(R, bool))):
            o, no = sel & oracle, sel & ~oracle
            e1[lab] = {"same_memory_kept": round(float((cond & o).sum() / max(o.sum(), 1)), 3), "others_kept": round(float((cond & no).sum() / max(no.sum(), 1)), 3),
                       **{f"kept_{c_}": round(float((cond & sel & (cat_ == c_)).sum() / max((sel & (cat_ == c_)).sum(), 1)), 3) for c_ in CATS}}
            e1[lab]["passes_screen"] = e1[lab]["same_memory_kept"] >= 0.60 and e1[lab]["others_kept"] <= 0.15
        screen[name] = e1
    strong = z["w_s3"] > 1.5 * z["w_start"]
    sid = np.nonzero(strong)[0]
    pos = -np.ones(len(z["s3_id"]), np.int64)
    pos[sid] = np.arange(len(sid))
    ridx = pos[idx]
    spre, spost = z["s3_pre"][sid].astype(np.int64), z["s3_post"][sid].astype(np.int64)
    ref = F2.cores(k)
    # per-raise dump for the identity tests (owner 2026-11-07, 1b/2/3a); output only, the estimates above and below are unchanged
    np.savez_compressed(ROOT / "results" / FOLDER / f"local_est_raises{XT}_s{SEED}.npz", cat=cat_.astype(str), ev=ev, pre=pre, post=post, near=near,
                        day=np.array([day[e] for e in ev.tolist()]), oracle=oracle, same_event=same_event,
                        **{w: z[w] for w in ("w50", "w142", "w300", "w1000", "wc5", "wcov5", "wc10", "wcov10", "wwp") if w in z.files})
    if not k["meta"]:                                 # no cue30 cue in this world: dump only, no precision estimate
        print("no cues in this run: per-raise dump written, estimate skipped")
        return
    rk = np.argsort(np.argsort(near)) + 1.0                     # Mann-Whitney AUC
    n1, n0 = int(oracle.sum()), int((~oracle).sum())
    auc = float((rk[oracle].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))
    res = {"seed": SEED, "raises_by_category": {c_: int((cat_ == c_).sum()) for c_ in CATS}, "raises_day1": int(day1.sum()), "auc_near_oracle_vs_not": round(auc, 3), "raises": int(R), "eligible_inputs_per_post_event_median": float(np.median(grp_len)), "rules": {}}
    for name, cond in rules.items():
        mask = np.zeros(len(sid), bool)
        s = cond & (ridx >= 0)
        mask[ridx[s]] = True
        ent = {"raises_kept": round(float(cond.mean()), 3), "oracle_raises_kept": round(float((cond & oracle).sum() / max(oracle.sum(), 1)), 3),
               "non_oracle_raises_kept": round(float((cond & ~oracle).sum() / max((~oracle).sum(), 1)), 3)}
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
                pf = WI.apply(np.bincount(spost[in_a & mask], minlength=n), cv)
                g, P = x["g"], x["P"]
                own = np.zeros(n, bool)
                own[list(set().union(*[v for (gg, pp), v in ref.items() if gg == g and pp != P]))] = True
                tk = F2.together(ref, g, P, vis)
                sv = np.zeros(n, bool)
                sv[list(set().union(*[ref[q] for q in tk if q[0] != g]) if tk else [])] = True
                rec_ = float(pf[B].mean())
                fal = float(pf[nc].sum())
                f_own, f_sv = float(pf[nc & own].sum()), float(pf[nc & ~own & sv].sum())
                inside = len(c["A"]) + rec_ * len(B)
                # calibrated as the member gate on this seed: recruited / 1.15, false / 1.54
                rc, fc = rec_ / 1.15, fal / 1.54
                inside_c = len(c["A"]) + rc * len(B)
                acc.append((rec_, fal, inside / (inside + fal), inside / (inside + fal - f_own - f_sv), f_own, f_sv, fal - f_own - f_sv, rc, inside_c / (inside_c + fc)))
            a = np.array(acc).mean(0)
            ent[str(dr)] = {q: round(float(v), 3) for q, v in zip(("recruited", "false", "precision_strict", "precision_adjusted", "false_own_other_places", "false_same_visit", "false_other", "recruited_cal", "precision_strict_cal"), a)}
        ent["screen"] = screen[name]
        res["rules"][name] = ent
    p0, po = res["rules"]["none"]["0.75"]["precision_strict"], res["rules"]["oracle_memory_level"]["0.75"]["precision_strict"]
    for name, e in res["rules"].items():
        e["share_of_oracle_gain_0.75"] = round((e["0.75"]["precision_strict"] - p0) / (po - p0), 3)
    (ROOT / "results" / FOLDER / f"local_est{XT}_s{SEED}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("AUC near (oracle vs not)", res["auc_near_oracle_vs_not"], "raises", R, "median eligible inputs per post per window", res["eligible_inputs_per_post_event_median"])
    print("raises by category", res["raises_by_category"], "day 1", res["raises_day1"])
    print(f"{'rule':22s} kept  orc_kept non_orc | x0.75 rec  false  strict adj  own  sv  other | share | cal rec strict | x1.0 rec strict")
    for name, e in res["rules"].items():
        a, b1 = e["0.75"], e["1.0"]
        print(f"{name:22s} {e['raises_kept']:.2f}  {e['oracle_raises_kept']:.2f}  {e['non_oracle_raises_kept']:.2f}  | {a['recruited']:.3f} {a['false']:6.1f} {a['precision_strict']:.3f} {a['precision_adjusted']:.3f} {a['false_own_other_places']:5.1f} {a['false_same_visit']:5.1f} {a['false_other']:5.1f} | {e['share_of_oracle_gain_0.75']:+.2f} | {a['recruited_cal']:.3f} {a['precision_strict_cal']:.3f} | {b1['recruited']:.3f} {b1['precision_strict']:.3f}")
    print("screen (day 1 | all days): same-memory kept, others kept, own-other-place kept, same-visit kept, PASS")
    for name, e in res["rules"].items():
        d1, da = e["screen"]["day1"], e["screen"]["all_days"]
        print(f"  {name:22s} {d1['same_memory_kept']:.2f} {d1['others_kept']:.2f} {d1['kept_own_other_place']:.2f} {d1['kept_same_visit_memory']:.2f} {'PASS' if d1['passes_screen'] else '-':4s} | {da['same_memory_kept']:.2f} {da['others_kept']:.2f} {da['kept_own_other_place']:.2f} {da['kept_same_visit_memory']:.2f} {'PASS' if da['passes_screen'] else '-'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
