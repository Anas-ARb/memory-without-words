"""D21 (DEVIATIONS.md D21): set-1 pair STDP off on a cell from its plateau onset to the end of that visit window (O5a),
on D18 through the D20 recording kernel (cpm/circuit_d21.py). Report-only; licenses nothing (D11). A lived pairing is
"detected" or "not detected"; never recall.

    python -m a0.d21 check-c0
    python -m a0.d21 check-cell                      # first test (D21 item 3): gate and BTSP anchors, single cell
    python -m a0.d21 run --seed 101 --arm B          # B: gated BTSP; T: twin (BTSP inert)
    python -m a0.d21 evaluate
"""
from __future__ import annotations

import argparse
import hashlib
import inspect
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from a0 import d18 as D18, d19 as D19, d20 as D20  # noqa: E402
from a0 import guards as G, runner as A  # noqa: E402
from cpm import world as W  # noqa: E402
from cpm import circuit_d20 as C20, circuit_d21 as C21  # noqa: E402
from cpm.circuit import DT  # noqa: E402

RT = D18.RT
PARAMS_FILE = ROOT / "a0" / "params_d21.json"
VERSION_FILES = D20.VERSION_FILES + ("cpm/circuit_d21.py", "a0/d21.py")
D18_DIR, D20_VERSION = D20.D18_DIR, "684c598cfaa26915ea0244ac2256cfcb3fd6d0858590a185ba4a658d2129df10"
D20_DIR = ROOT / "results" / "d20" / D20_VERSION
D19_FILE = ROOT / "results" / "d19" / "d19_aacbc48d.json"
BANNER = ["Stage A0. Mechanism only, synthetic data. Not a Stage A result.",
          "D21 (set-1 pair STDP off from plateau onset to window end), report-only; licenses nothing (D11)"]
ECI_LINE = ("ECi during read cues in D18: max 106.9 Hz over the 146 detected P cues (mean 39.4, 22 of 146 above 60 Hz; "
            "seed 101; other seeds max 50 to 62.5 Hz)")


def load_params():
    p = json.loads(PARAMS_FILE.read_text(encoding="utf-8"))
    sha = hashlib.sha256(A.canonical(p)).hexdigest()
    p18, sha18, p16, sha16 = D18.load_params()
    if {k: v for k, v in p.items() if k != "d21_gate"} != p18 or p.get("d21_gate") is not True:
        raise SystemExit("D21 parameter file is not params_d18 plus d21_gate true")
    return p, sha, p18, sha18


def version() -> str:
    _, sha, _, _ = load_params()

    def fsha(f):
        return hashlib.sha256((ROOT / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    text = "".join(f"{f} {fsha(f)}\n" for f in VERSION_FILES) + f"params {sha}\n"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def check_c0() -> bool:
    a = [ln for ln in inspect.getsource(C21._kernel_d21.py_func).splitlines() if not ln.endswith("# D21 gate")]
    a = [ln.replace("_kernel_d21", "_kernel_d20").replace("cnt_on,  # D20 rec", "cnt_on):  # D20 rec") for ln in a]
    return a == inspect.getsource(C20._kernel_d20.py_func).splitlines()


# ---------------------------------------------------------------- the single-cell check (item 3)
def k21(*args, gate=True, rec=None):
    """_kernel_d18's argument list (D19's call) plus the D20 recording arrays and the D21 gate."""
    n, V, w = args[0], args[1], args[13]
    N, M = len(V), len(w)
    r = rec if rec is not None else {}
    r.setdefault("acc_ltd", np.zeros(M))
    r.setdefault("acc_ltp", np.zeros(M))
    r.setdefault("acc_btsp", np.zeros(M))
    C21._kernel_d21(*args, r["acc_ltd"], r["acc_ltp"], r["acc_btsp"], np.full(M, -1, np.int8),
                    np.zeros((n // 400 + 1, 6, 3)), np.full(N, -1, np.int8), np.zeros((n // 40 + 1, 4), np.int64),
                    np.full(N, -1, np.int64), np.zeros(N), np.zeros(N, np.int64), gate)


def gate_sim(gate, seed=7):
    """One CA3 cell that spikes (v_th -58), 20 EC inputs at 40 Hz (set 1, w 2 mV), pair STDP on (D16 a+ a- tau), a
    forced plateau at t = 0 through the real trigger; -2 s to +3 s. Returns W at onset, W at end, and the set-1 LTP and
    LTD accumulated after onset, and the post spikes after onset."""
    p = D18.load_params()[2]
    n = 20
    N = n + 2
    trg, ca3 = n, n + 1
    pre = np.concatenate([np.arange(n), [trg]]).astype(np.int32)
    post = np.full(n + 1, ca3, np.int32)
    w = np.concatenate([np.full(n, 2.0), [0.0]])
    w0 = np.concatenate([np.full(n, 2.0), [1.0]])
    plastic = np.concatenate([np.ones(n), [2]]).astype(np.int8)
    kind, enabled = np.zeros(n + 1, np.int8), np.ones(n + 1, np.bool_)
    ptr = np.arange(N + 1, dtype=np.int64)
    ptr[n + 1:] = n + 1
    pl_idx = np.arange(n + 1, dtype=np.int64)
    pl_ptr = np.zeros(N + 1, np.int64)
    pl_ptr[ca3 + 1:] = n + 1
    wcap = np.concatenate([3.0 * w0[:n], [1.0]])
    wstep = np.concatenate([2.0 * w0[:n], [1.0]])
    V, Ie, Ii, ref = np.full(N, -65.0), np.zeros(N), np.zeros(N), np.zeros(N)
    tau, ref_t = np.full(N, 20.0), np.full(N, 2.0)
    inhib, is_input = np.zeros(N, np.bool_), np.zeros(N, np.bool_)
    is_input[:n + 1] = True
    ev_drive, xpre, ypost, alpha = np.zeros(N), np.zeros(N), np.zeros(N), np.zeros(N)
    counts, v_rest, layer = np.zeros(N, np.int64), np.full(N, -65.0), np.full(N, -1, np.int8)
    inh4, i4_ptr, i4_idx = np.zeros(n + 1, np.bool_), np.zeros(N + 1, np.int64), np.zeros(0, np.int64)
    et, isg, plat_t, plat_done = np.zeros(N), np.zeros(N), np.zeros(N), np.zeros(N, np.bool_)
    thr = np.zeros(N)
    thr[ca3] = 1.0
    ring, cnt, ring_pos = np.zeros((200, 1), np.int32), np.zeros(1, np.int32), np.zeros(1, np.int64)
    c = D19.json.loads(D19.PARAMS_FILE.read_text(encoding="utf-8"))["d18"]
    lam_is = 1.0 / (1.0 - math.exp(-300.0 / (c["tau_is_s"] * 1000.0)))
    rng = np.random.default_rng(seed)
    out = {"post_spikes_after": 0}
    trig_step = 0
    after = {"acc_ltd": np.zeros(n + 1), "acc_ltp": np.zeros(n + 1), "acc_btsp": np.zeros(n + 1)}
    for s, k in D19.schedule(-2000.0, 3000.0, [0.0]):
        rates = np.zeros(N)
        rates[:n] = 40.0
        if s == trig_step:
            rates[trg] = 1.0 / (DT * 1e-3)
        if s == trig_step:
            out["W_at_onset"] = (w[:n] / w0[:n]).copy()
        c_before = int(counts[ca3])
        rec = after if s >= trig_step else None
        k21(k, V, Ie, Ii, ref, tau, ref_t, inhib, is_input, rates, ev_drive, ptr, post, w, kind, plastic, enabled,
            pl_ptr, pl_idx, pre, xpre, ypost, counts, v_rest, -58.0, -65.0, p["tau_e"], p["tau_i"], 0.0, DT, True,
            p["a_plus"], p["a_minus"], p["tau_plus"], p["tau_minus"], wcap, 1.0, int(rng.integers(1, 2**62)),
            np.zeros((0, 0), np.bool_), ca3, 0.0, layer, np.zeros((k // 4000, 6), np.int64), 4000,
            np.zeros(0, np.int64), np.zeros(0, np.int64), 1200, 0, inh4, i4_ptr, i4_idx, alpha, 0.0, 0.0, 15.0,
            True, wstep, w0, et, isg, plat_t, plat_done, thr, ring, cnt, ring_pos, np.zeros(N, np.int64), 0, n, 1,
            1.0 / 40.0, c["tau_et_s"] * 1000.0, lam_is, c["tau_is_s"] * 1000.0, 300.0, c["wmax"], c["kp"], c["km"],
            c["ap"], c["bp"], c["am"], c["bm"], gate=gate, rec=rec)
        if s >= trig_step:
            out["post_spikes_after"] += int(counts[ca3]) - c_before
    out["W_end"] = (w[:n] / w0[:n]).copy()
    out["ltp_after"] = float(np.abs(after["acc_ltp"][:n]).sum())
    out["ltd_after"] = float(np.abs(after["acc_ltd"][:n]).sum())
    out["btsp_after"] = float(after["acc_btsp"][:n].sum())
    out["plateau_done"] = bool(plat_done[ca3])
    return out


def check_cell():
    rows = []
    g1, g0 = gate_sim(True), gate_sim(False)
    rows.append(("W before onset equal (gated vs ungated)", bool(np.array_equal(g1["W_at_onset"], g0["W_at_onset"]))))
    rows.append(("post cell spikes after onset (test is live)", g1["post_spikes_after"] > 0 and g0["post_spikes_after"] > 0))
    rows.append(("gated: set-1 LTP and LTD after onset exactly 0", g1["ltp_after"] == 0.0 and g1["ltd_after"] == 0.0))
    rows.append(("ungated: set-1 LTP and LTD after onset not 0", g0["ltp_after"] > 0.0 and g0["ltd_after"] > 0.0))
    rows.append(("plateau happened in both", g1["plateau_done"] and g0["plateau_done"]))
    ref = json.loads(D19_FILE.read_text(encoding="utf-8"))["arms"]
    D19._kernel_d18 = lambda *a: k21(*a, gate=True)
    P = json.loads(D19.PARAMS_FILE.read_text(encoding="utf-8"))
    Gd = D19.grids(P["fitted"], P["d18"], P["single_spike"])
    anchors = {}
    for nm in ("S_sat_d18", "S_d18timing_d18_on30", "S_d18timing_d18_on50", "S_d18timing_d18_on100",
               "S_d18timing_d18_on500"):
        g, c, ta, tb, _ = Gd[nm]
        r = D19.run_kernel(g, c, ta, tb, 0.0)
        d = float(np.max(np.abs(r["W"] - np.array(ref[nm]["W_kernel"]))))
        anchors[nm] = {"W": r["W"].tolist(), "max_abs_vs_D19": d}
        rows.append((f"BTSP anchor {nm} equals D19 to 1e-9", d <= 1e-9))
    ok = all(v for _, v in rows)
    res = {"rows": [{"check": n_, "pass": v} for n_, v in rows], "pass": ok, "anchors": anchors,
           "gated": {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in g1.items()},
           "ungated": {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in g0.items()}}
    out = ROOT / "results" / "d21_logs"
    out.mkdir(parents=True, exist_ok=True)
    (out / "check_cell.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    for r_ in res["rows"]:
        print(json.dumps(r_))
    print(json.dumps({"check_cell_pass": ok, "gated_ltp_ltd_after": [g1["ltp_after"], g1["ltd_after"]],
                      "ungated_ltp_ltd_after": [g0["ltp_after"], g0["ltd_after"]],
                      "post_spikes_after": [g1["post_spikes_after"], g0["post_spikes_after"]]}))
    return ok


# ---------------------------------------------------------------- the runner with the two metric fixes (item 5)
class D21Runner(D20.D20Runner):
    def _visit(self, m):
        c = self.c
        c.keep_rec = None
        super()._visit(m)
        rec = c.keep_rec
        c.keep_rec = None
        ww = self.windows[-1] if self.windows else None
        if rec is None or ww is None or "d20" not in ww:
            return
        g = ww["d20"]["G"]
        ens_g = self.ens[g]
        on = rec["onset"][ens_g]
        sc, tc = rec["sc"], rec["tc"]
        n_ca3i = c.sl["ca3i"][1] - c.sl["ca3i"][0]
        pre = []
        for o in on.tolist():
            b = o // 40 if o >= 0 else -1
            nb = b - max(b - 5, 0) if b > 0 else 0
            pre.append(float(sc[b - nb:b, 2].sum() / (n_ca3i * nb * 0.01)) if nb > 0 else None)
        d = {"ca3i_before_onset_hz_fixed": pre, "ca3i_bins_counted": [min(o // 40, 5) if o >= 0 else 0 for o in on.tolist()]}
        if np.any(on >= 0):
            first, last = int(on[on >= 0].min()), int(on[on >= 0].max())
            b2 = int((first * DT + 2000.0) // 100.0)
            stdp0 = tc[:, 0, 0] + tc[:, 0, 1]
            d["stdp_before_onset_plus_2s"] = float(stdp0[:b2].sum())
            d["stdp_after_onset_plus_2s"] = float(stdp0[b2:].sum())
            d["btsp_before_onset_plus_2s"] = float(tc[:b2, 0, 2].sum())
            d["btsp_after_onset_plus_2s"] = float(tc[b2:, 0, 2].sum())
            lb = last // 400 + 1
            d["gate_check_set1_stdp_into_ensG_after_last_onset_bin"] = float(np.abs(tc[lb:, 0:5, 0:2]).sum())
        ww["d21"] = d


def run_seed(seed, arm, scale):
    p21, sha21, p18, _ = load_params()
    V = version()
    if arm == "B":
        params, sha = p21, sha21
    else:
        params = dict(p18, btsp_wmax=2.0, d20_trig_off=True)
        sha = hashlib.sha256(A.canonical(params)).hexdigest()
    if params.get("eci_to_event") is not False:
        raise SystemExit("D21 needs D16 (eci_to_event false): refusing")
    params = A.apply_time_scale(scale, params)
    dry = scale != 1.0
    out_dir = ROOT / "results" / ("d21_dry" if dry else "d21") / V
    out_path = out_dir / f"w1_s{seed}_{arm}.json"
    if out_path.exists() and not dry:
        raise SystemExit(f"{out_path} exists: refusing to overwrite")
    RT.RouteCircuit = C21.D21Circuit
    world = W.build(1)
    by_day = {}
    for m in world["moments"]:
        by_day.setdefault(m.day, []).append(m)
    t0 = time.perf_counter()
    r = D21Runner(world, params, seed)
    a0 = r.out["a0"]
    a0.update({"world": 1, "circuit_version": V, "d18_version": D18.D18_VERSION if hasattr(D18, "D18_VERSION") else
               D20.D18_VERSION, "time_scale": scale, "dry_run": dry, "arm": arm, "params_sha256": sha,
               "eci_to_event": params.get("eci_to_event"), "n_dropped_eci_to_event": getattr(r.c, "n_dropped", None),
               "btsp": bool(r.c.btsp), "d21_gate": bool(getattr(r.c, "gate", False)),
               "label": " ".join(BANNER) + (" DRY RUN: NOT A RESULT." if dry else "")})
    rounds = D18.choose_rounds(seed, world, r.ens)
    try:
        rr = r._live_day(1, by_day)
        gp, gn = r._guard_cues(1)
        g1 = G.g1_day(rr, gp, gn, r.c)
        g1["day"] = 1
        a0["g1"].append(g1)
        r._day_probes(1)
        r._advance(D18.READ_T)
        c = r.c
        set4_ok = bool(np.all(c.w[c.inh4] == 3.0))
        s1 = c.plastic == 1
        max_w1 = float(np.max(c.w[s1] / c.w0[s1]))
        levels = [{**rd, **r.read_level(rd)} for rd in rounds]
        r.out["d18"] = {"rounds": rounds, "levels": levels, "windows": r.windows, "set4_all_3mV_at_freeze": set4_ok,
                        "max_set1_W_at_freeze": max_w1, "day1_rates": rr}
        if not set4_ok:
            raise A.HarnessFault("D21 gate: set 4 is not exactly 3.0 mV at the freeze")
        if max_w1 > params.get("btsp_wmax", 2.0) + 1e-9:
            raise A.HarnessFault(f"D21 gate: a set-1 weight is above the cap ({max_w1:.4f} x w0)")
        r._freeze(1, False)
        r.battery_d18(1, rounds, "B" if arm == "B" else "T", world)
        a0["status"] = "complete"
    except A.HarnessFault as e:
        a0["status"] = "harness_fault"
        a0["fault"] = str(e)
    a0["n_hash_checks"] = r.n_hash_checks
    r.out["sim_s"], r.out["wall_s"] = r.sim_s, time.perf_counter() - t0
    r.out["peak_rss_mb"] = A.R.peak_rss_mb()
    r.out["ev_ensembles"] = [(cells - r.c.sl["ca3"][0]).tolist() for cells in r.c.ev_ca3]
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_suffix(".tmp")
    tmp.write_text(json.dumps(r.out, default=str), encoding="utf-8")
    tmp.replace(out_path)
    print(json.dumps({"seed": seed, "arm": arm, "status": a0["status"], "fault": a0.get("fault"),
                      "levels": [round(x["read_level"], 3) for x in r.out.get("d18", {}).get("levels", [])],
                      "wall_s": round(r.out["wall_s"], 1)}), flush=True)


# ---------------------------------------------------------------- evaluation
def evaluate(seeds=D18.SEEDS):
    V = version()
    out_dir = ROOT / "results" / "d21" / V
    world = W.build(1)
    per, pb, pt, gates, wins = [], [], [], [], []
    eci_det = []
    for s in seeds:
        B = json.loads((out_dir / f"w1_s{s}_B.json").read_text(encoding="utf-8"))
        T = json.loads((out_dir / f"w1_s{s}_T.json").read_text(encoding="utf-8"))
        oT = json.loads((D18_DIR / f"w1_s{s}_T.json").read_text(encoding="utf-8"))
        b20 = json.loads((D20_DIR / f"w1_s{s}_B.json").read_text(encoding="utf-8"))
        rows = []
        for lv in B["d18"]["levels"]:
            rd = {k: lv[k] for k in ("round", "P", "G", "Pc", "Gc")}
            rb = D18.row_for(B, world, rd, "learned", "a0b")
            r0 = D18.row_for(B, world, rd, "L0", "d6f")
            rt = D18.row_for(T, world, rd, "learned", "a0b")
            counts = bool(rb["g2_pass"] and r0["g2_pass"] and rt["g2_pass"])
            gain = float(np.mean(rb["ens_intact"]) / np.mean(rb["ens_cut"])) if np.mean(rb["ens_cut"]) > 0 else None
            gain_t = float(np.mean(rt["ens_intact"]) / np.mean(rt["ens_cut"])) if np.mean(rt["ens_cut"]) > 0 else None
            rows.append({"round": rd, "counts": counts, "hit": rb["hit"], "twin_hit": rt["hit"], "L0_hit": r0["hit"],
                         "control_false": rb["control_false"], "cross1": rb["cross_P_read_Gc"],
                         "cross2": rb["cross_Pc_read_G"], "read_level": lv["read_level"], "loop_gain": gain,
                         "loop_gain_twin": gain_t, "extras": rb["extras"]})
            eci_det += [e for e, h in zip(rb["eci_read"], rb["hit"]) if h]
            if counts:
                pb += rb["hit"]
                pt += rt["hit"]
        for w, w20 in zip([x for x in B["d18"]["windows"] if "d20" in x], [x for x in b20["d18"]["windows"] if "d20" in x]):
            c0 = w["d20"]["classes"]["EC(P)"]
            r100, r100o = w["d20"]["rate100_hz"], w20["d20"]["rate100_hz"]
            wins.append({"seed": s, "P": w["d20"]["P"], "G": w["d20"]["G"], "W_end_pre": c0["W_end_pre"],
                         "W_end_post": c0["W_end_post"], "btsp": c0["btsp"], "stdp_net": c0["ltp"] + c0["ltd"],
                         "accounting": w["d20"]["accounting_max_abs"], "btsp_outside": w["d20"]["btsp_outside_set1"],
                         "btsp_nonplat": w["d20"]["btsp_on_non_plateau_cells"], "d21": w.get("d21", {}),
                         "ca3i_win": float(np.mean(r100["2"])), "ca3i_win_d20": float(np.mean(r100o["2"])),
                         "eci_win": float(np.mean(r100["3"])), "eci_win_d20": float(np.mean(r100o["3"]))})
        hb = [x for r_ in rows if r_["counts"] for x in r_["hit"]]
        dr_b, dr_t = B["d18"]["day1_rates"], T["d18"]["day1_rates"]
        g = {"seed": s, "status": [B["a0"]["status"], T["a0"]["status"]],
             "eci_ok": max(dr_b["eci"], dr_t["eci"]) <= 60.0, "ca3i_ok": max(dr_b["ca3i"], dr_t["ca3i"]) <= 60.0,
             "loop_gain_ok": all(x is not None and x <= 2.0 for r_ in rows for x in (r_["loop_gain"], r_["loop_gain_twin"])),
             "fields_ok": all(F["a0"].get(k) is not None for F in (B, T) for k in ("params_sha256", "eci_to_event",
                                                                                 "n_dropped_eci_to_event")),
             "set4_ok": B["d18"]["set4_all_3mV_at_freeze"] and T["d18"]["set4_all_3mV_at_freeze"],
             "cap_ok": B["d18"]["max_set1_W_at_freeze"] <= 3.0 + 1e-9, "C1_T_vs_D18_twin": D20.c1(T, oT)["pass"],
             "day1": {"eci_B": dr_b["eci"], "ca3i_B": dr_b["ca3i"]}}
        g["pass"] = all(v for k, v in g.items() if k.endswith("_ok") or k == "C1_T_vs_D18_twin") and \
            g["status"] == ["complete", "complete"]
        gates.append(g)
        per.append({"seed": s, "hit": float(np.mean(hb)) if hb else None, "rows": rows})
    mc = D18.mcnemar_one_sided(pb, pt)
    a1 = D18.PC.rule([p["hit"] for p in per], lambda v: v >= 0.80)
    c3 = all(w_["accounting"] <= 1e-9 and w_["btsp_outside"] == 0 and w_["btsp_nonplat"] == 0 for w_ in wins)
    gate0 = all(w_["d21"].get("gate_check_set1_stdp_into_ensG_after_last_onset_bin", 1.0) == 0.0 for w_ in wins)

    def rg(key):
        v = [w_[key] for w_ in wins]
        return [float(min(v)), float(max(v))]
    lv = [r_["read_level"] for p in per for r_ in p["rows"]]
    pred = [("EC(P) W end pre-scale", rg("W_end_pre"), "1.96 to 2.08", lambda v: v[0] >= 1.96 and v[1] <= 2.08),
            ("EC(P) W after scaling", rg("W_end_post"), "1.87 to 1.99", lambda v: v[0] >= 1.87 and v[1] <= 1.99),
            ("read level", [min(lv), max(lv)], "1.74 to 1.86", lambda v: v[0] >= 1.74 and v[1] <= 1.86),
            ("A1", a1["pass"], "fails", lambda v: v is False),
            ("twin unchanged (C1 vs D18 twin)", all(g["C1_T_vs_D18_twin"] for g in gates), "bit-identical", lambda v: v),
            ("CA3i in-window lower than D20 B", [sum(w_["ca3i_win"] < w_["ca3i_win_d20"] for w_ in wins), len(wins)],
             "lower in every window", lambda v: v[0] == v[1]),
            ("ECi in-window lower than D20 B", [sum(w_["eci_win"] < w_["eci_win_d20"] for w_ in wins), len(wins)],
             "lower in every window", lambda v: v[0] == v[1])]
    res = {"banner": BANNER, "version": V, "eci_carry_line": ECI_LINE,
           "primary_mcnemar_btsp_vs_twin": mc,
           "primary_verdict": "detected above the twin" if mc["p_one_sided"] < 0.05 else "not detected above the twin",
           "pooled_hit": [int(sum(pb)), len(pb)], "pooled_twin": [int(sum(pt)), len(pt)], "A1_reported": a1,
           "gates": gates, "gates_all_pass": all(g["pass"] for g in gates), "C3_all": c3, "gate_zero_after_onset": gate0,
           "eci_read_detected": {"max": float(np.max(eci_det)) if eci_det else None,
                                 "mean": float(np.mean(eci_det)) if eci_det else None,
                                 "n_above_60": int(np.sum(np.array(eci_det) > 60)), "n": len(eci_det)},
           "predictions": [{"quantity": q, "value": v, "prediction": t, "scored": "MATCHED" if f(v) else "MISSED"}
                           for q, v, t, f in pred], "windows": wins, "per_seed": per}
    (out_dir / "d21_record.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("primary_mcnemar_btsp_vs_twin", "primary_verdict", "pooled_hit", "pooled_twin",
                                          "gates_all_pass", "C3_all", "gate_zero_after_onset", "eci_read_detected")},
                     default=str))
    print(json.dumps({"A1": {k: a1[k] for k in ("per_seed", "mean", "n_seeds_ok", "pass")}}, default=str))
    for p_ in res["predictions"]:
        print(json.dumps(p_, default=str))
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for nm in ("check-c0", "check-cell", "version", "evaluate"):
        sub.add_parser(nm)
    rp = sub.add_parser("run")
    rp.add_argument("--seed", type=int, required=True)
    rp.add_argument("--arm", choices=("B", "T"), required=True)
    rp.add_argument("--time-scale", type=float, default=1.0)
    a = ap.parse_args(argv)
    if a.cmd == "check-c0":
        print(json.dumps({"C0_D21_vs_D20": check_c0(), "D20_C0": D20.check_c0()}))
        return 0
    if a.cmd == "version":
        print(version())
        return 0
    if a.cmd == "check-cell":
        return 0 if check_cell() else 1
    if a.cmd == "evaluate":
        evaluate()
        return 0
    from a0 import d13 as D
    if a.time_scale == 1.0 and D.busy():
        raise SystemExit(f"{D.busy()} running: close AION2 and Unreal first")
    if not (check_c0() and D20.check_c0()):
        raise SystemExit("D21 C0 failed: refusing")
    A.below_normal()
    run_seed(a.seed, a.arm, a.time_scale)
    return 0


if __name__ == "__main__":
    sys.exit(main())
