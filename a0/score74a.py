"""Item 74 Step 0a (audits/2026-12-04_item74a_declared.md): where do the day-10 wrong cells come from? Read only, numpy only.
    python -m a0.score74a <out json> [<repo root>]
Day 5: results/i68a_cloud/results/i68a/rm_<w>_<s>; day 10: results/i71s2_cloud/results/i71s2/{c,t}_<w>_<s>.
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

import numpy as np

OUT = sys.argv[1]
ROOT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parents[1]
D5 = ROOT / "results" / "i68a_cloud" / "results" / "i68a"
D10 = ROOT / "results" / "i71s2_cloud" / "results" / "i71s2"
SEEDS = [(1170, 117), (1170, 119), (1001, 128)]
HIGH = ("bite", "danger")


def base_of(d: Path) -> str:
    c = [x for x in glob.glob(str(d / "*_keep.npz")) if "smoke" not in x]
    assert len(c) == 1, (d, c)
    return c[0][: -len("_keep.npz")]


def recset(y, base, A):
    s = y > base
    s[A] = True
    return s


def load(d: Path):
    b = base_of(d)
    z = np.load(b + "_keep.npz")
    k = json.loads(Path(b + "_keep.json").read_text(encoding="utf-8"))
    rz = np.load(b + "_keep_replay.npz")
    rm = json.loads(Path(b + "_keep_replay.json").read_text(encoding="utf-8"))
    n = int(z["c0_y"].shape[0])
    trials, cores = [], {}
    for i, m in enumerate(k["meta"]):
        A, core = z[f"c{i}_A"].astype(np.int64), z[f"c{i}_core"].astype(np.int64)
        R = recset(z[f"c{i}_y"].astype(np.int64), z[f"c{i}_base"].astype(np.int64), A)
        trials.append({"memory": m["memory"], "A": A, "R": R})
        cores.setdefault(m["memory"], set()).update(core.tolist())
    for jx, nm in enumerate(rm.get("neutral", [])):
        if "skipped" in nm:
            continue
        cores.setdefault(f"{nm['group']}@{nm['P']}", set()).update(rz[f"n{jx}_core"].astype(np.int64).tolist())
    return z, n, trials, cores


def mask(n, idx):
    m = np.zeros(n, bool)
    m[np.fromiter(idx, np.int64) if not isinstance(idx, np.ndarray) else idx] = True
    return m


def one(d: Path):
    z, n, trials, cores = load(d)
    w = z["w_s3"].astype(np.float64)
    pre, post = z["s3_pre"].astype(np.int64), z["s3_post"].astype(np.int64)
    out = {"n_s3": int(len(w)), "mean_w_s3": float(w.mean())}
    if "w_start" in z.files and len(z["w_start"]) == len(w):
        ws = z["w_start"].astype(np.float64)
        out["potentiated"] = int((w >= 1.5 * ws).sum())
        out["mean_w_start"] = float(ws.mean())
    else:
        out["potentiated"] = None
    cm = {k: mask(n, v) for k, v in cores.items()}
    any_core = np.zeros(n, bool)
    for v in cm.values():
        any_core |= v
    neutral = np.zeros(n, bool)
    for k, v in cm.items():
        if k not in HIGH:
            neutral |= v
    w4, p4 = z["w_s4"].astype(np.float64), z["w_s4_post"].astype(np.int64)
    inh = np.bincount(p4, weights=w4, minlength=n)
    out["core_size"] = {k: int(v.sum()) for k, v in cm.items()}
    out["mem"] = {}
    for h in HIGH:
        if h not in cm:
            continue
        C = cm[h]
        other = any_core & ~C
        oh = [x for x in HIGH if x != h and x in cm]
        sel = C[pre]
        r = {"w_within": float(w[sel & C[post]].mean()),
             "w_to_other_strong": float(w[sel & cm[oh[0]][post]].mean()) if oh else None,
             "w_to_neutral": float(w[sel & neutral[post] & ~C[post]].mean()) if (sel & neutral[post] & ~C[post]).any() else None,
             "w_to_noncore": float(w[sel & ~any_core[post]].mean())}
        inp = np.bincount(post[sel], weights=w[sel], minlength=n)
        nw, share, in_w, in_sil, ih_w, ih_c = [], [], [], [], [], []
        for t in (t for t in trials if t["memory"] == h):
            cue = mask(n, t["A"])
            act = t["R"] & ~cue
            wrong = act & ~C
            sil = ~t["R"] & ~any_core & ~cue
            nw.append(int(wrong.sum()))
            share.append(float((wrong & other).sum() / max(1, wrong.sum())))
            if wrong.any():
                in_w.append(float(inp[wrong].mean()))
                ih_w.append(float(inh[wrong].mean()))
            in_sil.append(float(inp[sil].mean()))
            ih_c.append(float(inh[C].mean()))
        r.update({"trials": len(nw), "wrong_per_trial": float(np.mean(nw)) if nw else None,
                  "share_wrong_in_other_core": float(np.mean(share)) if share else None,
                  "input_from_core_wrong": float(np.mean(in_w)) if in_w else None,
                  "input_from_core_silent": float(np.mean(in_sil)) if in_sil else None,
                  "inh_onto_wrong": float(np.mean(ih_w)) if ih_w else None,
                  "inh_onto_core": float(np.mean(ih_c)) if ih_c else None})
        out["mem"][h] = r
    return out, cores, (pre, post)


def main():
    res = {"seeds": {}}
    for w_, s in SEEDS:
        key = f"w{w_}_s{s}"
        r, wires, cs = {}, {}, {}
        for tag, d in (("d5", D5 / f"rm_{w_}_{s}"), ("d10c", D10 / f"c_{w_}_{s}"), ("d10t", D10 / f"t_{w_}_{s}")):
            if d.exists():
                r[tag], cs[tag], wires[tag] = one(d)
        if "d5" in wires:
            r["same_wiring"] = {t: bool(np.array_equal(wires["d5"][0], v[0]) and np.array_equal(wires["d5"][1], v[1])) for t, v in wires.items() if t != "d5"}
            r["core_jaccard_d5_d10c"] = {h: (len(cs["d5"][h] & cs["d10c"][h]) / max(1, len(cs["d5"][h] | cs["d10c"][h]))) for h in HIGH if h in cs.get("d5", {}) and h in cs.get("d10c", {})}
        res["seeds"][key] = r
    S = res["seeds"]

    def all3(f):
        try:
            return all(f(v) for v in S.values())
        except (KeyError, TypeError):
            return None
    res["pred"] = {
        "P1_potentiated_up20": all3(lambda v: v["d10c"]["potentiated"] >= 1.2 * v["d5"]["potentiated"]),
        "P2_wrong_up": all3(lambda v: all(v["d10c"]["mem"][h]["wrong_per_trial"] > v["d5"]["mem"][h]["wrong_per_trial"] for h in HIGH)),
        "P3_mean_share_other_ge_0.5": float(np.mean([v["d10c"]["mem"][h]["share_wrong_in_other_core"] for v in S.values() for h in HIGH])),
        "P4_input_wrong_up": all3(lambda v: all(v["d10c"]["mem"][h]["input_from_core_wrong"] > v["d5"]["mem"][h]["input_from_core_wrong"] for h in HIGH)),
        "P5_seeds_inh_lags": int(sum(all((v["d10c"]["mem"][h]["inh_onto_wrong"] / v["d5"]["mem"][h]["inh_onto_wrong"]) < (v["d10c"]["mem"][h]["input_from_core_wrong"] / v["d5"]["mem"][h]["input_from_core_wrong"]) for h in HIGH) for v in S.values())),
    }
    Path(OUT).write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
