"""Item 38 aggregates: arm means +- SE for i38 vs i36b (stability, CA3), and per-memory drive numbers from the ca1rec json."""
import glob
import json
import math
import sys

d = json.load(open(sys.argv[1]))
out = {}


def ms(x):
    x = [v for v in x if v is not None]
    m = sum(x) / len(x)
    sd = math.sqrt(sum((v - m) ** 2 for v in x) / (len(x) - 1)) if len(x) > 1 else 0
    return [round(m, 4), round(sd / math.sqrt(len(x)), 4), len(x)]


for run in ("i38", "i36b"):
    for arm in ("L1", "g1"):
        rows = {k: v for k, v in d.items() if isinstance(v, dict) and k.startswith(run + ":") and (k.split(":")[1].startswith(arm))}
        rows = {k: v for k, v in rows.items() if "ca1_ratio" in v}
        res = {}
        for f in ("ca1_ratio", "ca1i_ratio", "ca1_d2", "ca1_d5", "ca3_d5", "recruited", "strict", "false_strict"):
            vals = [v.get(f) for v in rows.values()]
            if any(x is not None for x in vals):
                res[f] = ms(vals)
        res["n_potentiated"] = ms([v["learn"]["n_potentiated"] for v in rows.values()])
        out[f"{run}:{arm}"] = res
cmp = {}
for f in ("recruited", "strict", "false_strict", "ca3_d5", "ca1_ratio"):
    a, b = out["i38:L1"].get(f), out["i36b:L1"].get(f)
    if a and b:
        dd = a[0] - b[0]
        se = math.sqrt(a[1] ** 2 + b[1] ** 2)
        cmp[f] = {"i38": a[0], "i36b": b[0], "d": round(dd, 4), "se": round(se, 4), "within_2se": abs(dd) <= 2 * se}
out["L1_i38_vs_i36b"] = cmp
# drive numbers
dr = {}
for fn in sorted(glob.glob("D:/PP/cell-place-memory-a0/results/i38_cloud/results/i38/*/*_ca1rec.json")):
    job = fn.replace("\\", "/").split("/")[-2]
    if job.startswith("gate"):
        continue
    R = json.load(open(fn))
    for name, m in R["mem"].items():
        x = m.get("drive")
        if not x:
            continue
        p = x["plateau_cells"] or x["all_cells"]
        dr[f"{job}:{name}"] = {"n_plateau": (x["plateau_cells"] or {}).get("n"), "core_p50": p["core_mv_p50_p95"][0], "gain_p50": p["core_learned_gain_mv_p50_p95"][0],
                                "coremax_p50": p["coremax_mv_p50"], "ecP": p["ec_P_mv_p50"], "ecQ": p["ec_Q_mv_p50"], "theta": p["theta_mv"],
                                "f_core_ecQ": p["frac_core_plus_ecQ_supra"], "f_core_ecP": p["frac_core_plus_ecP_supra"],
                                "f_coremax_ecQ": p["frac_coremax_plus_ecQ_supra"], "f_ecQ": p["frac_ecQ_alone_supra"], "core_hz": x["core_rate_hz_mean"]}
summ = {}
for arm in ("L1", "g1"):
    rows = [v for k, v in dr.items() if k.startswith(arm)]
    if rows:
        summ[arm] = {f: ms([r[f] for r in rows]) for f in rows[0]}
out["drive_per_memory"] = dr
out["drive_summary"] = summ
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "drive_per_memory"}, indent=1))
