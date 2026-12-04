"""D4 and D4b build checks: wiring, the theta rule, the D4b feedback interneurons and bin counter, and a 2-day smoke run
on seed 1 (circuit seed 101) compared with the neuro-auditor's numbers (audits/2026-10-30_d4b_design.md section 4).
No recall score is computed or read (no ev_hz is used anywhere here)."""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from cpm import circuit as C, encoder as E, run as R, world as W  # noqa: E402

OUT = Path(sys.argv[1])
fails = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (f"  [{info}]" if info else ""), flush=True)
    if not ok:
        fails.append(name)


p = C.default_params()
for k in ("w_ev_ca3", "rate_target_hz", "rate_scale_exp", "rate_scale_lo", "rate_scale_hi", "theta_active_hz"):
    check(f"param {k} deleted", k not in p)
check("w_ca3_ev = 40/12", abs(p["w_ca3_ev"] - 40.0 / 12) < 1e-12, f"{p['w_ca3_ev']:.4f}")
check("EV_ENS 12, p_ev_ca3 0.75", C.EV_ENS == 12 and p["p_ev_ca3"] == 0.75)
check("theta constants (D4, unchanged)", (p["theta_setpoint"], p["theta_avg"], p["theta_gain_mv"], p["theta_step_mv"],
                                          p["theta_bound_mv"]) == (0.10, 0.5, 10.0, 1.5, 5.0))
check("D4b constants: ca3i_rest -65, w_ca3_ca3i 16, p_ca3_ca3i 0.2, theta_bin_ms 300, int_rest -52",
      (p["ca3i_rest"], p["w_ca3_ca3i"], p["p_ca3_ca3i"], p["theta_bin_ms"], p["int_rest"]) == (-65.0, 16.0, 0.2, 300.0,
                                                                                               -52.0))

enc = E.Encoder(W.KINDS, W.N_ENC)
for seed in (101, 102):
    c = C.Circuit(enc.n, len(W.GROUPS), p, seed=seed)
    c0, c1 = c.sl["ca3"]
    e0, e1 = c.sl["ev"]
    # D4 adds or removes no cells: EC (encoder for 24 + 6 places) + POP + 9 x 20 event cells, as before D4
    check(f"s{seed} cell count unchanged by D4", c.N == enc.n + sum(C.POP.values()) + 9 * C.EV_CELLS and c.N == 4494,
          str(c.N))
    ens = c.ev_ca3
    check(f"s{seed} 9 ensembles of 12 distinct CA3 cells", len(ens) == 9 and all(len(set(x)) == 12 and
          x.min() >= c0 and x.max() < c1 for x in ens))
    union = len(set(np.concatenate(ens)))
    shared = sum(len(set(a) & set(b)) for i, a in enumerate(ens) for b in ens[i + 1:])
    m2 = c.plastic == 2
    check(f"s{seed} set-2 synapses: event pre, ensemble post, w = w_ec_ca3, cap 2x",
          np.all((c.pre[m2] >= e0) & (c.pre[m2] < e1)) and np.allclose(c.w[m2], p["w_ec_ca3"]) and
          np.allclose(c.wcap[m2], 2 * p["w_ec_ca3"]), f"n {int(m2.sum())} (expected about 1620)")
    ok = True
    for g, cells in enumerate(ens):
        grp = (c.pre >= e0 + g * 20) & (c.pre < e0 + (g + 1) * 20) & m2
        ok &= set(c.post[grp].tolist()) <= set(cells.tolist())
    check(f"s{seed} each group's set-2 targets lie in its own ensemble", ok)
    ret = (c.post >= e0) & (c.post < e1) & (c.pre >= c0) & (c.pre < c1)
    check(f"s{seed} return path 9 x 12 x 20 = 2160 fixed at 3.333 mV",
          int(ret.sum()) == 2160 and np.all(c.plastic[ret] == 0) and np.allclose(c.w[ret], 40 / 12),
          f"n {int(ret.sum())}")
    ok = True
    for g, cells in enumerate(ens):
        for ci in cells:
            k = ret & (c.pre == ci)
            ok &= set(c.post[k].tolist()) >= set(range(e0 + g * 20, e0 + (g + 1) * 20))
    check(f"s{seed} every ensemble cell reaches every cell of its group", ok)
    print(f"   s{seed}: union {union} cells, shared cells over 36 pairs {shared}, set-2 n {int(m2.sum())}, "
          f"plastic total {int((c.plastic > 0).sum())}, synapses {len(c.w)}")
    check(f"s{seed} sum targets equal the initial sums", np.allclose(c.target, c._plastic_sums()))
    # D4b wiring and resting levels
    i0, i1 = c.sl["ca3i"]
    m = (c.pre >= c0) & (c.pre < c1) & (c.post >= i0) & (c.post < i1)
    check(f"s{seed} D4b: CA3 -> ca3i all at 16 mV, fixed, excitatory, in-degree about 160",
          np.allclose(c.w[m], 16.0) and np.all(c.plastic[m] == 0) and np.all(c.kind[m] == 0),
          f"n {int(m.sum())}, mean in-degree {m.sum() / (i1 - i0):.1f}")
    pre_ca3i = np.unique(c.pre[(c.post >= i0) & (c.post < i1)])
    check(f"s{seed} D4b: ca3i excitatory input comes from CA3 only",
          np.all((pre_ca3i >= c0) & (pre_ca3i < c1)), f"{len(pre_ca3i)} distinct pre cells")
    check(f"s{seed} D4b: ca3i rest -65 (v_rest and v_rest0); ca1i -52; dgi and CA3 at v_rest -65; DG -70",
          np.all(c.v_rest[i0:i1] == -65.0) and np.all(c.v_rest0[i0:i1] == -65.0) and
          np.all(c.v_rest[slice(*c.sl["ca1i"])] == -52.0) and np.all(c.v_rest[slice(*c.sl["dgi"])] == p["v_rest"]) and
          np.all(c.v_rest[c0:c1] == p["v_rest"]) and np.all(c.v_rest[slice(*c.sl["dg"])] == p["dg_rest"]))

# D4b: no tonic ca3i. 1 s with CA3 input off and CA3 clamped silent (every synapse onto CA3 disabled, CA3 rest and V
# at -100 mV): CA3 interneurons must fire 0 spikes. Control: the D4 rest (-52 mV) fires tonically in the same test.
for label, rest in (("D4b ca3i_rest -65", -65.0), ("control D4 rest -52", -52.0)):
    q = dict(p, ca3i_rest=rest)
    c = C.Circuit(enc.n, len(W.GROUPS), q, seed=101)
    c0, c1 = c.sl["ca3"]
    i0, i1 = c.sl["ca3i"]
    c.enabled[(c.post >= c0) & (c.post < c1)] = False
    c.v_rest[c0:c1] = -100.0
    c.V[c0:c1] = -100.0
    c.set_place(None)
    c.set_events([])
    cnt = c.run(1000.0, plastic=False)
    n_ca3, n_i = int(cnt[c0:c1].sum()), int(cnt[i0:i1].sum())
    if rest == -65.0:
        check("D4b no tonic ca3i: CA3 silent for 1 s -> 0 ca3i spikes", n_ca3 == 0 and n_i == 0,
              f"CA3 spikes {n_ca3}, ca3i spikes {n_i}")
    else:
        print(f"   {label}: CA3 spikes {n_ca3}, ca3i spikes {n_i} ({n_i / (i1 - i0):.1f} Hz): tonic without CA3")

# D4b: bin count equals a record-based count on one real visit window (plasticity on, 1.7 s: 5 whole bins + 200 ms
# partial bin dropped)
w = W.build(1)
rn = R.Runner(w, C.default_params(), 101, {"sleep": "replay"})
mv = next(m for m in w["moments"] if m.dwell_min >= W.MIN_VISIT_MIN)
rn.c.set_place(rn.R[mv.place])
rn.c.set_events(rn._groups(mv.events))
ms = 1700.0
cnt, hits, nb, rec = rn.c.run(ms, plastic=True, bins=True, record=True)
BIN = int(round(300.0 / C.DT))
ref = rec[:nb * BIN].reshape(nb, BIN, rec.shape[1]).any(1).sum(0)
check("D4b bins: 1.7 s window -> 5 whole bins, partial bin dropped", nb == 5, str(nb))
check("D4b bins: kernel bin count equals the record-based count", np.array_equal(hits, ref),
      f"cells with a spike-bin {int((hits > 0).sum())}, total bin-hits {int(hits.sum())}")
check("D4b bins: counts within [0, n_bins] and record spikes equal the counts",
      hits.min() >= 0 and hits.max() <= nb and np.array_equal(rec.sum(0), cnt[slice(*rn.c.sl["ca3"])]))
real = R.window_ms(mv.dwell_min)
cnt, hits, nb, rec = rn.c.run(real, plastic=True, bins=True, record=True)
ref = rec[:nb * BIN].reshape(nb, BIN, rec.shape[1]).any(1).sum(0)
check(f"D4b bins: real window ({real:.0f} ms) kernel count equals record-based", np.array_equal(hits, ref) and
      nb == int(round(real / C.DT)) // BIN, f"n_bins {nb}")

# theta rule on synthetic participation (rule of D4, unchanged)
c = C.Circuit(enc.n, len(W.GROUPS), p, seed=101)
c0, c1 = c.sl["ca3"]
base = c.v_rest.copy()
n = c1 - c0
a = np.zeros(n); a[:100] = 1.0; a[100:200] = 0.10
c.excitability_homeostasis(a)
check("day 1: pbar = p", np.allclose(c.pbar, a))
check("day 1: silent cells +1.0 mV, always-active -1.5 (cap), at set point 0",
      np.allclose(c.theta[200:], 1.0) and np.allclose(c.theta[:100], -1.5) and np.allclose(c.theta[100:200], 0.0))
check("v_rest moved for CA3 only", np.allclose(c.v_rest[c0:c1], base[c0:c1] + c.theta) and
      np.allclose(np.delete(c.v_rest, np.arange(c0, c1)), np.delete(base, np.arange(c0, c1))))
c.excitability_homeostasis(np.zeros(n))
check("day 2: pbar running mean 0.5", np.allclose(c.pbar[:100], 0.5) and np.allclose(c.pbar[200:], 0.0))
for _ in range(10):
    c.excitability_homeostasis(np.zeros(n))
check("bound +5 mV", np.allclose(c.theta[200:], 5.0) and c.theta.max() <= 5.0 + 1e-12)
st = c.theta_stats()
check("theta_stats at bound", abs(st["theta_at_hi"] - (n - 0) / n) < 1e-9 or st["theta_at_hi"] > 0.7, json.dumps(st))

# 2-day smoke run: seed 1 world, circuit seed 101, main condition, the D4b rule live
rn = R.Runner(w, C.default_params(), 101, {"sleep": "replay"})
res = rn.run(OUT / "d4b_smoke_2days.json", days=2)
r = res["rates"]
check("smoke: 2 day records with D4 and D4b fields", len(r) == 2 and all(k in r[0] for k in
      ("theta_at_bound", "ca3_visit_active_frac", "n_visit_windows", "n_visit_bins", "ca3_visit_bin_frac",
       "ca3_bin_silent", "max1s_ca3", "silent_win_ca3")))
check("smoke: theta changed after day 1", any(abs(x) > 0 for x in rn.c.theta))
check("smoke: about 200 visit bins a day", all(150 <= x["n_visit_bins"] <= 260 for x in r),
      str([x["n_visit_bins"] for x in r]))
check("guard switch off by default: no place_theta_mean probes",
      not any(q["tag"] == "place_theta_mean" for q in res["probes"]))
# place cues after day 2 (weight-restored probes, as the auditor read them; CA3 and DG spike counts only)
qs = [rn._probe(place=pid, tag="d4b_check") for pid in range(24)]
cue3 = np.array([np.mean(np.array(q["ca3"]) >= 1) for q in qs])
cuedg = np.array([np.mean(np.array(q["dg"]) >= 1) for q in qs])

AUD = {  # audits/2026-10-30_d4b_design.md section 4, real 2-day smoke, circuit seed 101
    1: {"dg": 0.092, "dgi": 1.91, "ca3": 0.48, "ca3i": 8.95, "ca1": 0.65, "ca1i": 9.7, "ev": 0.83,
        "ca3_visit_bin_frac": 0.076, "ca3_bin_silent": 0.066, "theta_mean": 0.26, "theta_at_bound": 0.0},
    2: {"dg": 0.091, "dgi": 1.81, "ca3": 0.52, "ca3i": 10.7, "ca1": 0.73, "ca1i": 10.6, "ev": 1.21,
        "ca3_visit_bin_frac": 0.0625, "ca3_bin_silent": 0.161, "theta_mean": 0.58, "theta_at_bound": 0.0},
}
TOL = {"dg": 0.01, "dgi": 0.3, "ca3": 0.05, "ca3i": 1.5, "ca1": 0.1, "ca1i": 1.5, "ev": 0.3,
       "ca3_visit_bin_frac": 0.012, "ca3_bin_silent": 0.04, "theta_mean": 0.25, "theta_at_bound": 0.02}
print("\nSMOKE vs AUDITOR (built code | auditor | tolerance)")
for x in r:
    d = x["day"]
    for k, v in AUD[d].items():
        ok = abs(x[k] - v) <= TOL[k]
        print(f"   day {d} {k:20s} {x[k]:8.4f} | {v:8.4f} | +-{TOL[k]}  {'ok' if ok else 'OFF'}")
        check(f"smoke reproduces auditor: day {d} {k}", ok)
    print(f"   day {d} max1s dg/ca3/ca1/ev {x['max1s_dg']:.2f} {x['max1s_ca3']:.2f} {x['max1s_ca1']:.2f} "
          f"{x['max1s_ev']:.2f} (auditor day 1: 0.15 0.76 1.19 4.7; day 2: 0.15 0.84 1.35 4.8); silent windows "
          f"{[x[f'silent_win_{k}'] for k in ('dg', 'ca3', 'ca1', 'ev')]}; w_max_frac {x['w_max_frac']:.3f}; "
          f"window active frac {x['ca3_visit_active_frac']:.3f}")
print(f"   cues after day 2 CA3: mean {cue3.mean():.4f} min {cue3.min():.4f} max {cue3.max():.4f} below 5%: "
      f"{int((cue3 < 0.05).sum())} | auditor mean 0.0771 min 0.0512 max 0.101, 0 below 5%")
print(f"   cues after day 2 DG : mean {cuedg.mean():.4f} min {cuedg.min():.4f} max {cuedg.max():.4f} "
      f"| auditor mean 0.0288 min 0.0200 max 0.0356")
check("smoke reproduces auditor: CA3 cue mean (0.0771 +- 0.015)", abs(cue3.mean() - 0.0771) <= 0.015)
check("smoke reproduces auditor: CA3 cue min (0.0512 +- 0.01)", abs(cue3.min() - 0.0512) <= 0.01)
check("smoke reproduces auditor: DG cue mean (0.0288 +- 0.005)", abs(cuedg.mean() - 0.0288) <= 0.005)
check("smoke: interneurons 1 to 60 Hz, excitatory layers inside test 7 every day",
      all(1 <= x[k] <= 60 for x in r for k in ("dgi", "ca3i", "ca1i")) and
      all(0.05 <= x[k] <= 20 for x in r for k in ("ca3", "ca1", "ev")) and all(0.02 <= x["dg"] <= 2 for x in r))
check("smoke: weights within [0, w_max]", all(x["w_min"] >= 0 and x["w_max_ratio"] <= 1 + 1e-9 for x in r))

# guard code path with the probe stubbed out (the guard itself is not run now: owner)
th = rn.c.theta.copy()
vr = rn.c.v_rest.copy()
seen = []
c0, c1 = rn.c.sl["ca3"]


def stub(place=None, tag="", **kw):
    seen.append((tag, rn.c.v_rest[c0:c1].copy()))


rn._probe = stub
rn._theta_mean_probes(48)
check("guard path: 24 cues at mean theta, then theta and v_rest restored",
      len(seen) == 24 and all(t == "place_theta_mean" for t, _ in seen) and
      np.allclose(seen[0][1], rn.c.v_rest0[c0:c1] + th.mean()) and
      np.array_equal(rn.c.theta, th) and np.array_equal(rn.c.v_rest, vr))
check("ev_ensembles saved", len(res["ev_ensembles"]) == 9)

# plasticity off: theta stays 0
rn2 = R.Runner(w, C.default_params(), 101, {"sleep": "replay", "plasticity_off": True})
res2 = rn2.run(OUT / "d4b_smoke_plastoff_1day.json", days=1)
check("plasticity off: theta stays 0", not np.any(rn2.c.theta) and rn2.c.pbar is None)
print("peak MB", round(res2["peak_rss_mb"], 1), "smoke wall s", round(res["wall_s"], 1), "sim s", round(res["sim_s"], 1))
print("FAILED:" if fails else "ALL PASS", fails)
