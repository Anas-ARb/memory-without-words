"""Item 49 (declared in audits/2026-11-13_item49_declared.md): why w1170 s117 danger G2 rises under every se variant. Saved files only.
    python -m a0.g2_cause49 <out json>
Measures M1 to M5 per (world, seed, memory, arm) against the L1 reference of the same seed.
"""
from __future__ import annotations

import glob
import json
import pickle
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
_ARGV = list(sys.argv)
sys.argv = ["score47c", "/dev/null", str(ROOT / "results" / "c2se_47c_cloud" / "results" / "c2se_47c")]   # score47c reads argv at import
import numpy as np  # noqa: E402
def spearmanr_np(a, b):                                          # Spearman with average ranks (no scipy in the venv)
    def rk(x):
        o = np.argsort(x, kind="mergesort"); r = np.empty(len(x)); r[o] = np.arange(len(x), dtype=float)
        for v in np.unique(x):
            m = x == v; r[m] = r[m].mean()
        return r
    return float(np.corrcoef(rk(a), rk(b))[0, 1])
from cpm import world as W  # noqa: E402
from cpm.run import window_ms  # noqa: E402
from a0 import score47c as S7, tc_eval as TE  # noqa: E402

RES = ROOT / "results"
W47D = RES / "c2sd_47d_cloud" / "results" / "c2sd_47d"
W48 = RES / "ii48_s1_cloud" / "results" / "ii48_s1"
CASES = [(1170, 117), (1170, 119), (1170, 120), (1001, 119), (1001, 128)]
GI = {n: i for i, n in enumerate(W.GROUPS)}


def nm(wid, pre, s):
    return f"{pre}_L1_{s}" if wid == 1001 else f"{pre}_L1w_{s}"


def arm_dirs(wid, s):
    dse, dref, ild, iltag = S7.RUNS[(wid, s)]
    sd = RES / "c2sd_47d_pc" / "sd_L1w_120" if (wid, s) == (1170, 120) else W47D / nm(wid, "sd", s)
    out = {"ref": dref, "se": dse, "sd50": sd, "ii6.25": W48 / nm(wid, "ii", s)}
    return {k: v for k, v in out.items() if glob.glob(str(v / "*_keep.npz"))}, ild, iltag


def load(d):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    z = np.load(b + "_keep.npz")
    k = json.loads(Path(b + "_keep.json").read_text(encoding="utf-8"))
    j = json.loads(Path(b + ".json").read_text(encoding="utf-8"))
    return z, k, j


def durations(visits, moments):
    out, i = [], 0
    for v in visits:
        while not (moments[i].place == v["place"] and moments[i].day == v["day"]):
            i += 1
        out.append(window_ms(moments[i].dwell_min))
        i += 1
    return np.array(out, float)


def share_top(x, n):
    pos = np.clip(np.asarray(x, float), 0, None)
    tot = pos.sum()
    return float(np.sort(pos)[::-1][:n].sum() / tot) if tot > 0 else None


def rho(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if len(a) < 4 or np.all(a == a[0]) or np.all(b == b[0]):
        return None
    return spearmanr_np(a, b)


def main(out):
    worlds = {}
    res, err = {}, {}
    for wid, s in CASES:
        if wid not in worlds:
            # safe: the project's own PC-built world file (results/worlds, sha256 in its manifest)
            w = pickle.loads((RES / "worlds" / f"w{wid}.pkl").read_bytes())
            mom = [m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN and m.day <= 5]
            worlds[wid] = (mom, {n: sorted({m.place for m in mom if n in m.events}) for n in TE.TEST})
        mom, memp = worlds[wid]
        dirs, ild, iltag = arm_dirs(wid, s)
        ilj = json.loads((ild / f"r6a_q10_q5_q6_a36_{iltag}_s{s}.json").read_text(encoding="utf-8"))
        zr, kr, jr = load(dirs["ref"])
        places = np.array([v["place"] for v in kr["visits"]])
        days = np.array([v["day"] for v in kr["visits"]])
        ms = durations(kr["visits"], mom)
        vcr = zr["visit_counts"].astype(float)
        ref_cores = {tuple(int(q) for q in kk.split("_")): set(v) for kk, v in kr["ref"].items()}
        wr = zr["w_s3"] > 1.5 * zr["w_start"]
        pre_all, post_all = zr["s3_pre"].astype(np.int64), zr["s3_post"].astype(np.int64)
        for mem, P in TE.TEST.items():
            g = GI[mem]
            core = np.array(sorted(ref_cores[(g, P)]), np.int64)
            assert core.max() < vcr.shape[1]
            inc = np.zeros(vcr.shape[1], bool)
            inc[core] = True
            pi = {(x["group"], x["f"]): x for x in ilj["pc1"]["rows"]}
            ilQ = {int(q): v for q, v in pi[(mem, 0.0)]["core_Q"].items()}
            prr = {(x["group"], x["f"]): x for x in jr["pc1"]["rows"]}
            refQ = {int(q): v for q, v in prr[(mem, 0.0)]["core_Q"].items()}
            qs = sorted(refQ)
            # seed cells at Q: core cells with rate >= 1 Hz in the reference's real visits to Q (days 1 to 5)
            seed = {}
            for q in qs:
                m = places == q
                seed[q] = core[(vcr[m][:, core].sum(0) / max(ms[m].sum() / 1000.0, 1e-9)) >= 1.0] if m.any() else np.array([], np.int64)
            shared_q = {q: len(set(core.tolist()) & set().union(*[v for (kg, kp), v in ref_cores.items() if kp == q and kg != g] or [set()])) for q in qs}
            cc_ref = int((wr & inc[pre_all] & inc[post_all]).sum())
            off = ~np.isin(places, memp[mem])
            d5 = off & (days == 5)
            rate5_ref = vcr[d5].sum(0) / max(ms[d5].sum() / 1000.0, 1e-9)
            # incoming strong-from-core count and w sum ratio per core cell (reference)
            def incoming(z):
                st = z["w_s3"] > 1.5 * z["w_start"]
                pre, post = z["s3_pre"].astype(np.int64), z["s3_post"].astype(np.int64)
                sel = inc[pre] & inc[post]
                cnt = np.bincount(post[st & sel], minlength=vcr.shape[1])[core]
                ws = np.bincount(post[sel], weights=z["w_s3"][sel], minlength=vcr.shape[1])[core]
                w0 = np.bincount(post[sel], weights=z["w_start"][sel], minlength=vcr.shape[1])[core]
                return cnt, ws / np.maximum(w0, 1e-9), st, pre, post
            cnt_r, wsr_r, _, _, _ = incoming(zr)
            p95c, p95w = np.percentile(cnt_r, 95), np.percentile(wsr_r, 95)
            for arm, d in dirs.items():
                if arm == "ref":
                    continue
                key = f"w{wid}_s{s}_{mem}_{arm}"
                try:
                    za, ka, ja = load(d)
                    pa = {(x["group"], x["f"]): x for x in ja["pc1"]["rows"]}
                    aQ = {int(q): v for q, v in pa[(mem, 0.0)]["core_Q"].items()}
                    g2 = float(np.median(list(aQ.values())) / np.median(list(ilQ.values())))
                    g2r = float(np.median(list(refQ.values())) / np.median(list(ilQ.values())))
                    e = {q: aQ[q] - refQ[q] for q in qs}
                    top3 = sorted(qs, key=lambda q: -e[q])[:3]
                    cnt_a, wsr_a, sa, prea, posta = incoming(za)
                    cc_a = int((sa & inc[prea] & inc[posta]).sum())
                    # added strong out-synapses from Q's seed cells onto the rest of the core
                    bridge = {}
                    for q in qs:
                        sq = np.zeros(vcr.shape[1], bool)
                        sq[seed[q]] = True
                        rest = inc & ~sq
                        bridge[q] = int((sa & sq[prea] & rest[posta]).sum()) - int((wr & sq[pre_all] & rest[post_all]).sum())
                    vca = za["visit_counts"].astype(float)
                    rate5_a = vca[d5].sum(0) / max(ms[d5].sum() / 1000.0, 1e-9)
                    xs = (rate5_a - rate5_ref)[core]
                    ntop = max(1, int(round(0.1 * len(core))))
                    over = (cnt_a > p95c) | (wsr_a > p95w)
                    pos = np.clip(xs, 0, None)
                    res[key] = {
                        "G2_ref": round(g2r, 3), "G2_arm": round(g2, 3), "n_core": int(len(core)),
                        "M1_e": {q: round(e[q], 3) for q in qs}, "M1_top3": top3, "M1_top3_share": share_top(list(e.values()), 3),
                        "M2_seed_n": {q: int(len(seed[q])) for q in qs}, "M2_shared_n": shared_q,
                        "M2_rho_e_seed": rho([e[q] for q in qs], [len(seed[q]) for q in qs]),
                        "M3_core_core_strong": {"ref": cc_ref, "arm": cc_a},
                        "M3_bridge_added": bridge,
                        "M3_rho_e_bridge": rho([e[q] for q in qs], [bridge[q] for q in qs]),
                        "M3_rho_e_seedxbridge": rho([e[q] for q in qs], [len(seed[q]) * max(bridge[q], 0) for q in qs]),
                        "M4_offplace_d5_mean_diff": float(xs.mean()), "M4_top10pct_share": share_top(xs, ntop),
                        "M5_over_frac": float(over.mean()), "M5_over_excess_share": float(pos[over].sum() / pos.sum()) if pos.sum() > 0 else None,
                        "M5_in_count_mean": {"ref": float(cnt_r.mean()), "arm": float(cnt_a.mean())},
                        "M5_in_wratio_mean": {"ref": float(wsr_r.mean()), "arm": float(wsr_a.mean())},
                        "M2M4_rate_excess_by_seedness": {
                            "multi_place_cells": float(xs[np.isin(core, np.concatenate([seed[q] for q in qs]))].mean()) if any(len(seed[q]) for q in qs) else None,
                            "single_place_cells": float(xs[~np.isin(core, np.concatenate([seed[q] for q in qs]))].mean()) if any(len(seed[q]) for q in qs) else None}}
                except Exception as ex:  # reported, never hidden
                    err[key] = repr(ex)
    Path(out).write_text(json.dumps({"cases": res, "errors": err}, indent=1, default=float), encoding="utf-8")
    for k, v in res.items():
        print(k, "G2", v["G2_ref"], "->", v["G2_arm"], "| top3", v["M1_top3"], round(v["M1_top3_share"] or 0, 2),
              "| rho seed", v["M2_rho_e_seed"] and round(v["M2_rho_e_seed"], 2), "bridge", v["M3_rho_e_bridge"] and round(v["M3_rho_e_bridge"], 2),
              "seedxbr", v["M3_rho_e_seedxbridge"] and round(v["M3_rho_e_seedxbridge"], 2),
              "| cc", v["M3_core_core_strong"], "| top10%", v["M4_top10pct_share"] and round(v["M4_top10pct_share"], 2),
              "| over", round(v["M5_over_frac"], 2), v["M5_over_excess_share"] and round(v["M5_over_excess_share"], 2))
    print("errors", err)


if __name__ == "__main__":
    main(_ARGV[1])
