"""Standing resource ledger (owner 2026-11-06): what one brain costs, region by region. Harness only, no model change.
Re-run at every stage and whenever a region is added; record changes in DEVIATIONS. The clean-export preflight runs
--check, so a model change that raises RAM shows up before a wave launches.

Builds seed 115's circuit (no simulation) in the job form (CF g66, Q6c, RP, Q6b binary, IL, TC s3) and writes
results/resource_ledger.json plus a table:
1. per region and per connection set: cells (E, I, input), synapses, in-degree, measured p, bytes per synapse, total MB,
   live and research bytes, and the scaling rule (800-cell p against the current p);
2. speed and cost, from finished runs if their files are present (never invented; GPU and VRAM empty until measured);
3. projection for the full brain: every planned region a row, MEASURED rows never mixed with ESTIMATE rows.

Array classes: LIVE arrays are the ones the kernel or a plastic rule reads (a0 kernel argument list, cpm/circuit_d36.py);
RESEARCH arrays exist for lesion restore, reports and checks. The split is by reading the code and is proven only when
the lean mode is built and shown identical.

    python -m a0.resource_ledger                write the ledger
    python -m a0.resource_ledger --check        compare with a0/resource_ledger_baseline.json (preflight)
    python -m a0.resource_ledger --set-baseline write the baseline from this build
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
MB = 1024.0 * 1024.0
BASE = ROOT / "a0" / "resource_ledger_baseline.json"
RATE_EUR_H = 0.2452
RAISE_WARN = 0.05                                       # relative change in live MB or synapses that prints a warning
REGION = {"ca3": "CA3", "ca3i": "CA3", "dg": "DG", "dgi": "DG", "ec": "EC", "ec5": "EC", "eci": "EC", "ca1": "CA1", "ca1i": "CA1",
          "ca1r": "CA1", "ev": "event input", "eli": "event input"}
LIVE = {"w0_orig": "pkg rescale base (pkg.py reads it; per set in value)", "wcap_orig": "pkg rescale base", "wstep_orig": "pkg rescale base", "pre": "rules, CSR build", "post": "kernel", "w": "kernel", "w0": "kernel, decay (one per set today in value)", "wcap": "kernel (per set in value)",
        "wstep": "kernel BTSP (per set in value)", "plastic": "kernel", "kind": "kernel", "enabled": "lesions", "inh4": "kernel", "is_route": "reads", "sc_mask": "normalisation"}
RESEARCH = {"cls": "D20 class accounting (lean kernel does not read it)", "_pm": "report mask", "in_cohort": "report mask",
            "_s1": "report mask", "_s2": "report mask", "_s3": "report mask", "cap": "TC harness mark", "fast": "TC harness mark"}
# lean formats: static sets keep post and a set id; weights, caps and steps are per-set constants; plastic sets keep pre, post, w and flags
FORMATS = {"current": None, "lean_identical": {"static": 5, "plastic": 18}, "lean_f32": {"static": 5, "plastic": 14}}
# planned regions (owner list + latency-lab/specs/brain_build_roadmap.md). kind: ROADMAP = sized in the roadmap; ESTIMATE = assumed here
RAT_CA3, RAT_CA1 = 270000.0, 311500.0                   # F0006 midpoint, F0588
DEFAULT_CELLS, DEFAULT_K = 20000, 300                   # MINE: one default for systems the roadmap has not sized
PLANNED = [("CA1 at function size", "ESTIMATE", round(8000 * RAT_CA1 / RAT_CA3 * 1.1), None, "CA3 cells x rat CA1/CA3 (F0588, F0006), + 10% I; in-degree = measured CA3 mean"),
           ("DG at 10 x EC", "ESTIMATE", 13000, 250, "expansion at least 5 to 10 x EC II (roadmap size rule); K = measured EC->DG"),
           ("CA2", "ESTIMATE", 900, None, "MINE: 10% of CA3; no source yet"),
           ("Fear and threat (amygdala)", "ROADMAP", 7300, 1210000 / 7300, "roadmap: built elsewhere, 7,300 cells, 1.21 M synapses"),
           ("Hearing", "ROADMAP", 32684, 5700000 / 32684, "roadmap: auditory spec v2.1, 5.7 M synapses"),
           ("Touch, pain, body sense", "ESTIMATE", DEFAULT_CELLS, DEFAULT_K, "default: roadmap not sized"),
           ("Vision", "ESTIMATE", DEFAULT_CELLS, DEFAULT_K, "default: roadmap not sized"),
           ("Basal ganglia", "ESTIMATE", DEFAULT_CELLS, DEFAULT_K, "default: roadmap not sized"),
           ("Motor and body", "ESTIMATE", DEFAULT_CELLS, DEFAULT_K, "default: roadmap not sized"),
           ("Prefrontal, social, self", "ESTIMATE", DEFAULT_CELLS, DEFAULT_K, "default: roadmap not sized"),
           ("Language", "ESTIMATE", DEFAULT_CELLS, DEFAULT_K, "default: roadmap not sized"),
           ("Drives, sleep, body state", "ESTIMATE", DEFAULT_CELLS, DEFAULT_K, "default: roadmap not sized"),
           ("Smell and taste", "ESTIMATE", DEFAULT_CELLS, DEFAULT_K, "default: roadmap not sized")]


def build():
    from a0.cx_pair_timing import build as bld
    from a0 import rp as RPM, iltd as IL, tc as TCM, q6b as QB
    r = bld(115)
    RPM.install(r)
    QB.attach(r)
    r.q6b["binary"] = True
    IL.attach(r)
    TCM.attach(r, "s3")
    return r


def ledger(r):
    from a0.mem_inventory import walk
    c = r.c
    n_syn = len(c.w)
    arrs = []
    walk(r, "r", set(), arrs)
    syn_live, syn_res, syn_other = {}, {}, {}
    other_mb = {}
    for path, nb, dt, shape in arrs:
        name = path.split(".")[-1].split("[")[-1].strip("']")
        if shape and shape[0] == n_syn and len(shape) == 1:
            b = np.dtype(dt).itemsize
            (syn_live if name in LIVE else syn_res if name in RESEARCH else syn_other)[name] = b
        else:
            other_mb[path] = nb / MB
    b_live, b_res = sum(syn_live.values()) + sum(syn_other.values()), sum(syn_res.values())
    pops = [k for k in c.sl if k in REGION]
    cells = {}
    per_cell = sum(a.nbytes for k, a in vars(c).items() if isinstance(a, np.ndarray) and a.shape and a.shape[0] == c.N) / c.N
    for k in pops:
        a, b = c.sl[k]
        n = int(b - a)
        kind = "I" if bool(np.mean(c.inhib[a:b]) > 0.5) else ("input" if bool(np.mean(c.is_input[a:b]) > 0.5) else "E")
        cells[k] = {"region": REGION[k], "n": n, "type": kind, "mb": round(n * per_cell / MB, 2)}
    bounds = sorted((int(a), int(b), k) for k, (a, b) in c.sl.items())
    edges = np.array([b[0] for b in bounds] + [bounds[-1][1]])
    names = [b[2] for b in bounds]
    pi, qi = np.searchsorted(edges, c.pre, side="right") - 1, np.searchsorted(edges, c.post, side="right") - 1
    key = pi.astype(np.int64) * 1000 + qi
    sets = []
    for code in np.unique(key):
        m = key == code
        a, b = int(code // 1000), int(code % 1000)
        pre, post = names[a], names[b]
        n = int(m.sum())
        npre, npost = bounds[a][1] - bounds[a][0], bounds[b][1] - bounds[b][0]
        ww = c.w0[m]
        codes = sorted(int(x) for x in np.unique(c.plastic[m]))
        plastic = any(x > 0 for x in codes) or (pre == "ca3i" and post == "ca3")
        row = {"set": f"{pre}->{post}", "region": REGION.get(post, post), "n_syn": n, "in_degree": round(n / npost, 1), "p": round(n / (npre * npost), 5),
               "plastic_codes": codes, "plastic": plastic, "w0_distinct": int(len(np.unique(ww))), "mb_current": round(n * (b_live + b_res) / MB, 1), "mb_live_current": round(n * b_live / MB, 1), "mb_research": round(n * b_res / MB, 1)}
        for f, v in FORMATS.items():
            if v:
                row[f"mb_{f}"] = round(n * v["plastic" if plastic else "static"] / MB, 1)
        sets.append(row)
    sets.sort(key=lambda x: -x["n_syn"])
    rules = {}
    p800 = None
    try:
        from a0 import d36 as D36
        p800, _ = D36.R.load_cand()
    except Exception:  # noqa: BLE001
        p800 = {}
    pmap = {"ca3->ca3": "p_ca3_ca3", "ca3->ca3i": "p_ca3_ca3i", "ca3i->ca3": "p_ca3i_ca3", "ec->ca3": "p_ec_ca3", "dg->ca3": "p_dg_ca3", "ca3->ca1": "p_ca3_ca1", "ec->ca1": "p_ec_ca1",
            "ec->dg": "p_ec_dg", "ec->dgi": "p_ec_dgi", "dg->dgi": "p_dg_dgi", "dgi->dg": "p_dgi_dg", "ca1->ca1i": "p_ca1_ca1i", "ca1i->ca1": "p_ca1i_ca1", "eli->ca3": "p_eli_ca3", "ev->ca3": "p_ev_ca3"}
    for row in sets:
        k = pmap.get(row["set"])
        now = c.p.get(k) if k else None
        base = p800.get(k) if k else None
        if k is None or now is None:
            row["scaling"] = "fixed construction (labelled line or block): not a p rule; check by hand when the set grows"
        elif base is None or abs(float(base) - float(now)) < 1e-12:
            row["scaling"] = f"fixed p {now}: synapses grow as N_pre x N_post, so in-degree grows with N_pre"
        else:
            row["scaling"] = f"p changed by a stage ({base} in the candidate, {now} now): treat as set per stage; at fixed p, N_pre x N_post"
    other_top = dict(sorted(((k, round(v, 1)) for k, v in other_mb.items() if v >= 1.0), key=lambda kv: -kv[1])[:14])
    live_syn_mb = n_syn * b_live / MB
    return {"seed": 115, "n_syn": n_syn, "n_cells": int(c.N), "per_cell_bytes": round(per_cell, 1), "bytes_per_synapse": {"live": b_live, "research": b_res, "total": b_live + b_res},
            "synapse_arrays_live": syn_live, "synapse_arrays_research": syn_res, "synapse_arrays_unclassified": syn_other, "live_reasons": LIVE, "research_reasons": RESEARCH,
            "cells": cells, "sets": sets, "non_synapse_arrays_mb": other_top, "non_synapse_total_mb": round(sum(other_mb.values()), 1),
            "totals_mb": {"synapses_live": round(live_syn_mb, 1), "synapses_research": round(n_syn * b_res / MB, 1), "cells": round(c.N * per_cell / MB, 1), "non_synapse_all": round(sum(other_mb.values()), 1)}}


def speed():
    rows = []
    for name, d, parallel, tag in (("TC wave, cpx62, 8 at a time", ROOT / "results/tc_merged/tc", 8, "cfg66_w1001_d5_pc1_rp_il_tcs3"),
                                   ("memory wave control, cpx62, 4 at a time", ROOT / "results/memroot_cloud/full/memroot/control", 4, "cfg66_w1001_d5_pc1_rp_il_tcs3"),
                                   ("PC (game running part of the time), 1 job", ROOT / "results/mem_trace", 1, "cfg66_w1001_d5_pc1_rp_il_tcs3")):
        fs = sorted(d.glob(f"r6a_q10_q5_q6_a36_{tag}_s11?_run.json")) if d.exists() else []
        if not fs:
            continue
        v = [json.loads(f.read_text(encoding="utf-8")) for f in fs]
        wall = float(np.mean([x["wall_s"] for x in v]))
        sim = float(np.mean([x["sim_s"] for x in v]))
        peak = float(np.max([x.get("peak_rss_mb", 0) for x in v]))
        per_day = wall / 5.0
        cloud = "cpx62" in name
        rows.append({"source": name, "n_runs": len(v), "s_per_lived_day": round(per_day), "wall_over_sim_s": round(wall / sim, 2), "sim_s_per_lived_day": round(sim / 5.0, 1), "cpu_cores": 1, "peak_rss_mb": round(peak),
                     "eur_per_lived_day": round(per_day / 3600.0 * RATE_EUR_H / parallel, 5) if cloud else None, "gpu": None, "vram_mb": None})
    return rows


def modes():
    """Measured speed by mode and job memory by arm, from the 2026-11-06 files when present (never invented)."""
    out = {}
    for key, name in (("modes", "speed_modes.json"), ("recall", "speed_recall.json"), ("rng", "speed_rng.json"), ("idle", "speed_idle.json")):
        p = ROOT / "results" / name
        if p.exists():
            out[key] = json.loads(p.read_text(encoding="utf-8"))
    mem = {}
    srv = ROOT / "results" / "memroot_cloud" / "full" / "memroot"
    for arm, d in (("control (server)", srv / "control"), ("trim (server)", srv / "trim"), ("env (server)", srv / "env"), ("masks dropped (PC)", ROOT / "results/memroot_pc/lean"),
                   ("lean2 (PC)", ROOT / "results/memroot_pc/lean2"), ("lean3 (PC)", ROOT / "results/memroot_pc/lean3")):
        p = d / "mem.json"
        if p.exists():
            m = json.loads(p.read_text(encoding="utf-8"))
            mem[arm] = {"peak_mb": round(max(x["hwm"] for x in m["days"])), "peak_after_build_mb": round(max((c[4] for c in m["calls"]), default=0)), "rss_end_day5_mb": round(m["days"][-1]["rss_end"]), "wall_s": m.get("wall_s")}
    out["job_memory"] = mem
    return out


def project(L, sp):
    ca3_k = sum(s["n_syn"] for s in L["sets"] if s["set"].endswith("->ca3")) / L["cells"]["ca3"]["n"]
    ec_dg = next((s["in_degree"] for s in L["sets"] if s["set"] == "ec->dg"), 250.0)
    rows, built = [], {}
    for s in L["sets"]:
        rg = built.setdefault(s["region"], {"n_syn": 0, "plastic_syn": 0})
        rg["n_syn"] += s["n_syn"]
        rg["plastic_syn"] += s["n_syn"] if s["plastic"] else 0
    for rg, v in built.items():
        cells = sum(x["n"] for x in L["cells"].values() if x["region"] == rg)
        rows.append({"region": rg, "status": "MEASURED", "cells": cells, "n_syn": v["n_syn"], "plastic_share": round(v["plastic_syn"] / max(v["n_syn"], 1), 3), "note": "built, this ledger"})
    plastic_share = sum(s["n_syn"] for s in L["sets"] if s["plastic"]) / L["n_syn"]
    for name, st, cells, k, note in PLANNED:
        kk = ca3_k if k is None else (ec_dg if name.startswith("DG") else k)
        rows.append({"region": name, "status": st, "cells": cells, "n_syn": int(cells * kk), "plastic_share": round(plastic_share, 3), "note": f"{note}; K {kk:.0f}",
                     "replaces": {"CA1 at function size": "CA1", "DG at 10 x EC": "DG"}.get(name)})
    gone = {r.get("replaces") for r in rows}
    for r in rows:
        r["in_full_brain"] = r["region"] not in gone
    b = L["bytes_per_synapse"]
    cell_b = L["per_cell_bytes"]
    # index and rule arrays that are not per-synapse today, spread per synapse; lean formats assume int32 and no duplicates (half, ESTIMATE)
    idx = L["non_synapse_total_mb"] * MB / L["n_syn"]
    fmts = {"current": (b["live"] + b["research"] + idx, b["live"] + b["research"] + idx), "live_only_current_format": (b["live"] + idx, b["live"] + idx),
            "lean_identical": (FORMATS["lean_identical"]["static"] + idx / 2, FORMATS["lean_identical"]["plastic"] + idx / 2), "lean_f32": (FORMATS["lean_f32"]["static"] + idx / 2, FORMATS["lean_f32"]["plastic"] + idx / 2)}
    out = {}
    for f, (st, pl) in fmts.items():
        meas, full = 0.0, 0.0
        for r in rows:
            mb = (r["n_syn"] * ((1 - r["plastic_share"]) * st + r["plastic_share"] * pl) + r["cells"] * cell_b) / MB
            r[f"mb_{f}"] = round(mb, 1)
            full += mb if r["in_full_brain"] else 0.0
            meas += mb if r["status"] == "MEASURED" else 0.0
        out[f] = {"measured_rows_mb": round(meas, 1), "full_brain_mb": round(full, 1)}
    overhead_mb, reserve_gb = 300.0, 2.0                # MINE: one process per character (imports, numba code); OS reserve
    keep = [r for r in rows if r["in_full_brain"]]
    disk = sum(r["n_syn"] * r["plastic_share"] for r in keep) * 4 / MB + sum(r["cells"] for r in keep) * 48 / MB
    for f, v in out.items():
        for gb in (32, 64):
            v[f"live_characters_{gb}gb"] = int(((gb - reserve_gb) * 1024) // (v["full_brain_mb"] + overhead_mb))
        v["live_characters_32gb_built_regions_only"] = int(((32 - reserve_gb) * 1024) // (v["measured_rows_mb"] + overhead_mb))
    syn_all = sum(r["n_syn"] for r in keep)
    meas_s = sp[0]["s_per_lived_day"] if sp else None
    upd_now = sum(v["n"] for v in L["cells"].values() if v["region"] != "event input")
    upd_all = sum(r["cells"] for r in keep if r["region"] != "event input")
    res = {"rows": rows, "formats": out, "assumptions": {"process_overhead_mb": overhead_mb, "os_reserve_gb": reserve_gb, "ca3_mean_in_degree": round(ca3_k), "default_unsized_system": [DEFAULT_CELLS, DEFAULT_K],
                                                          "sleeping": "saved to disk, 0 GB RAM while asleep; the count fitting in RAM is then limited by how many are awake", "disk_mb_per_sleeping_character": round(disk, 1),
                                                          "disk_formula": "plastic synapses x 4 bytes + cells x 48 bytes (float32 weights and 6 state values; ESTIMATE, lossless float64 is about 2 x)"},
           "speed_estimate": {"total_synapses": syn_all, "updated_cells_now": upd_now, "updated_cells_full_brain": upd_all, "cells_ratio": round(upd_all / upd_now, 1),
                              "measured_built_circuit": {"recall_exact": 2.71, "recall_live_noise": 0.96, "whole_job_exact_16_at_once": 3.99, "whole_job_live_noise_16_at_once": 2.06},
                              "full_brain_recall_one_core_exact": round(2.71 * upd_all / upd_now, 1), "full_brain_recall_one_core_live": round(0.96 * upd_all / upd_now, 1), "full_brain_recall_16_cores_live_ideal": round(0.96 * upd_all / upd_now / 16, 2),
                              "full_brain_job_one_core_exact": round(3.99 * upd_all / upd_now, 1), "full_brain_job_one_core_live": round(2.06 * upd_all / upd_now, 1), "full_brain_job_16_cores_live_ideal": round(2.06 * upd_all / upd_now / 16, 2),
                              "note": "ESTIMATE: scales with updated cells; assumes rates and noise like CA3 today in every region, and ideal parallel for the 16-core rows (no parallel code exists). Recall may need only the hippocampal cells, already 0.96 x. No GPU figure until measured. The 37 x and the 43 x figures are withdrawn"}}
    return res


def table(L, sp, P, M):
    t = [f"synapses {L['n_syn']:,}  cells {L['n_cells']:,}  bytes per synapse: live {L['bytes_per_synapse']['live']} + research {L['bytes_per_synapse']['research']}  per cell {L['per_cell_bytes']}",
         "", f"{'set':14s}{'region':12s}{'synapses':>11s}{'K':>8s}{'p':>9s} {'pl':3s}{'MB now':>8s}{'live':>7s}{'research':>9s}{'lean id':>8s}{'lean f32':>9s}"]
    for s in L["sets"]:
        t.append(f"{s['set']:14s}{s['region']:12s}{s['n_syn']:11,d}{s['in_degree']:8.1f}{s['p']:9.4f} {'yes' if s['plastic'] else 'no':3s}{s['mb_current']:8.1f}{s['mb_live_current']:7.1f}{s['mb_research']:9.1f}{s['mb_lean_identical']:8.1f}{s['mb_lean_f32']:9.1f}")
    t += ["", "speed (measured):"] + [f"  {x['source']}: {x['s_per_lived_day']} s per lived day, {x['wall_over_sim_s']} x slower than simulated time, {x['cpu_cores']} core, peak {x['peak_rss_mb']} MB, EUR per lived day {x['eur_per_lived_day']}, GPU {x['gpu']}, VRAM {x['vram_mb']}" for x in sp]
    t += ["", "projection (MB per character):", f"{'region':30s}{'status':10s}{'cells':>8s}{'synapses':>12s}{'now':>9s}{'live':>8s}{'lean id':>9s}{'lean f32':>9s}"]
    for r in P["rows"]:
        t.append(f"{r['region'] + ('' if r['in_full_brain'] else ' (replaced)'):30s}{r['status']:10s}{r['cells']:8,d}{r['n_syn']:12,d}{r['mb_current']:9.0f}{r['mb_live_only_current_format']:8.0f}{r['mb_lean_identical']:9.0f}{r['mb_lean_f32']:9.0f}")
    t.append("")
    for f, v in P["formats"].items():
        t.append(f"{f:26s} built regions {v['measured_rows_mb']:8.0f} MB ({v['live_characters_32gb_built_regions_only']} live in 32 GB) | full brain {v['full_brain_mb']:8.0f} MB: live {v['live_characters_32gb']} in 32 GB, {v['live_characters_64gb']} in 64 GB")
    a = P["assumptions"]
    t.append(f"sleeping: {a['disk_mb_per_sleeping_character']:.0f} MB on disk per character, 0 RAM while asleep. ESTIMATE rows are assumptions, not measurements.")
    e = P["speed_estimate"]
    m = e["measured_built_circuit"]
    t.append(f"MEASURED, built circuit, x real time: recall exact {m['recall_exact']}, live noise {m['recall_live_noise']}; whole job, 16 at once, exact {m['whole_job_exact_16_at_once']}, live noise {m['whole_job_live_noise_16_at_once']}")
    t.append(f"ESTIMATE, full brain ({e['updated_cells_full_brain']:,} updated cells, {e['cells_ratio']} x today), one core: recall {e['full_brain_recall_one_core_exact']} x exact, {e['full_brain_recall_one_core_live']} x live; whole job {e['full_brain_job_one_core_exact']} x exact, {e['full_brain_job_one_core_live']} x live")
    t.append(f"ESTIMATE, full brain on 16 cores, live noise, ideal parallel: recall {e['full_brain_recall_16_cores_live_ideal']} x, whole job {e['full_brain_job_16_cores_live_ideal']} x. Transient window memory is not in these rows; job running peak on Linux is 1.64 GB.")
    if M.get("modes"):
        t += ["", "times real time, one job alone, PC (lean kernel unless named): GPU and VRAM empty until measured"]
        for k, v in M["modes"]["modes"].items():
            t.append(f"  {k:20s} study {v['study']['x_slower_than_real_time']:6.2f}   lean {v['lean']['x_slower_than_real_time']:6.2f}")
    if M.get("idle"):
        xs = [r["x_slower"] for r in M["idle"]["plain"]]
        t.append(f"  long idle, 16 s:     {min(xs)} to {max(xs)}")
    if M.get("rng"):
        t.append(f"  recall without the normal draw (timing only, spikes differ): {M['rng']['timing']['D1 no normal']['x_slower_than_real_time']} (with it {M['rng']['timing']['lean']['x_slower_than_real_time']})")
    if M.get("job_memory"):
        t += ["", "job memory (MB):"] + [f"  {k:22s} peak {v['peak_mb']:5d}  peak after build {v['peak_after_build_mb']:5d}  end {v['rss_end_day5_mb']:5d}  wall {v['wall_s']}" for k, v in M["job_memory"].items()]
    return "\n".join(t)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--set-baseline", action="store_true")
    a = ap.parse_args(argv)
    import os
    os.environ.setdefault("NEURA_WORLD_DIR", str(ROOT / "results" / "worlds"))
    r = build()
    L = ledger(r)
    key = {"n_syn": L["n_syn"], "n_cells": L["n_cells"], "bytes_per_synapse": L["bytes_per_synapse"], "live_mb": L["totals_mb"]["synapses_live"] + L["totals_mb"]["cells"], "total_mb": sum(L["totals_mb"].values()),
           "sets": {s["set"]: s["n_syn"] for s in L["sets"]}}
    if a.set_baseline:
        BASE.write_text(json.dumps(key, indent=1), encoding="utf-8")
        print("baseline written")
    if a.check:
        if not BASE.exists():
            print("ledger: no baseline yet")
            return 0
        b = json.loads(BASE.read_text(encoding="utf-8"))
        msgs = []
        for k in ("n_syn", "n_cells", "live_mb", "total_mb"):
            ch = key[k] / b[k] - 1.0
            if abs(ch) > RAISE_WARN:
                msgs.append(f"{k} {b[k]:.0f} -> {key[k]:.0f} ({100 * ch:+.1f}%)")
        new = sorted(set(key["sets"]) ^ set(b["sets"]))
        if new:
            msgs.append(f"connection sets changed: {new}")
        print("ledger: LEDGER CHANGED: " + "; ".join(msgs) + " (record in DEVIATIONS)" if msgs else f"ledger: unchanged within {100 * RAISE_WARN:.0f}% ({key['n_syn']:,} synapses, {key['live_mb']:.0f} MB live, {key['total_mb']:.0f} MB in arrays)")
        return 0
    sp = speed()
    P = project(L, sp)
    M = modes()
    doc = {"label": "resource ledger; MEASURED rows from the built circuit, ESTIMATE rows are assumptions", "ledger": L, "speed": sp, "speed_and_memory_measured": M, "projection": P}
    (ROOT / "results" / "resource_ledger.json").write_text(json.dumps(doc, indent=1, default=str), encoding="utf-8")
    t = table(L, sp, P, M)
    (ROOT / "results" / "resource_ledger.txt").write_text(t + "\n", encoding="utf-8")
    print(t)
    return 0


if __name__ == "__main__":
    sys.exit(main())
