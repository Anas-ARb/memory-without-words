"""B (owner 2026-11-07): why a memory's own cores link across places under the member gate, cap 12. Saved MG12 keep files only (per-core membership is in each keep file).
For every memory with cores at 2 or more places, per seed:
- sharing between its own cores, against chance within its event ensemble (cores are drawn from the ensemble) and against chance in all of CA3;
- other-memory-only share of the test cores, and the independent union of all other cores;
- cross-place strong-link density: strong set-3 synapses from one own core to another (shared cells left out), over all set-3 synapses between them; within-core and between-memory densities beside it.
Across memories, density is compared with core size, number of places and shared fraction, which is the only way two test memories can be told apart from their sizes.
    python -m a0.b_links
"""
from __future__ import annotations

import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from cpm import world as W  # noqa: E402

ARGV = sys.argv[1:]
D = ROOT / "results" / (ARGV[0] if ARGV else "mg1212_cloud/full/mg12")
TAG = ARGV[1] if len(ARGV) > 1 else "r6a_q10_q5_q6_a36_cfg66_w1001_d5_pc1_rp_il_tcs3_nzig_c30_cap12_mg_s{}"
SEEDS = tuple(int(x) for x in ARGV[2].split(",")) if len(ARGV) > 2 else (115, 116, 117, 118, 119, 120, 121, 122)
N = 8000


def density(src, dst, pre, post, strong):
    s, d = np.zeros(N, bool), np.zeros(N, bool)
    s[list(src)] = True
    d[list(dst)] = True
    m = s[pre] & d[post]
    return int(m.sum()), int((m & strong).sum())


def main():
    rows, mems = [], []
    for seed in SEEDS:
        b = D / TAG.format(seed)
        z = np.load(f"{b}_keep.npz")
        k = json.loads(Path(f"{b}_keep.json").read_text(encoding="utf-8"))
        ref = {tuple(int(q) for q in kk.split("_")): set(v) for kk, v in k["ref"].items()}
        ens = [set(e) for e in k["ens"]]
        pre, post = z["s3_pre"].astype(np.int64), z["s3_post"].astype(np.int64)
        strong = z["w_s3"] > 1.5 * z["w_start"]
        groups = sorted({g for g, _ in ref})
        for g in groups:
            own = {P: v for (gg, P), v in ref.items() if gg == g}
            others = set().union(*[v for (gg, _), v in ref.items() if gg != g]) if len(groups) > 1 else set()
            n_ens = len(ens[g])
            for P, A in own.items():
                elsewhere = set().union(*[v for Q, v in own.items() if Q != P]) if len(own) > 1 else set()
                p_other = [len(v) / N for (gg, _), v in ref.items() if gg != g]
                rows.append({"seed": seed, "g": g, "memory": W.GROUPS[g], "place": P, "n": len(A), "n_places": len(own), "ens": n_ens,
                             "share_own_elsewhere": len(A & elsewhere) / len(A), "share_other_memory_only": len(A & (others - elsewhere)) / len(A),
                             "share_other_memory_any": len(A & others) / len(A), "chance_other_independent_union": 1.0 - float(np.prod([1 - q for q in p_other])),
                             "union_others_frac_ca3": len(others) / N})
            for (P, A), (Q, B) in combinations(own.items(), 2):
                a, bb = A - B, B - A
                n1, s1 = density(a, bb, pre, post, strong)
                n2, s2 = density(bb, a, pre, post, strong)
                nw, sw = density(A, A, pre, post, strong)
                mems.append({"seed": seed, "g": g, "memory": W.GROUPS[g], "pair": [P, Q], "n_a": len(A), "n_b": len(B), "n_places": len(own), "ens": n_ens,
                             "shared": len(A & B), "shared_chance_in_ens": len(A) * len(B) / n_ens, "shared_chance_in_ca3": len(A) * len(B) / N,
                             "cross_density": (s1 + s2) / max(n1 + n2, 1), "cross_synapses": n1 + n2, "within_density_a": sw / max(nw, 1)})
        for g, h in combinations(groups, 2):
            A = set().union(*[v for (gg, _), v in ref.items() if gg == g])
            B = set().union(*[v for (gg, _), v in ref.items() if gg == h])
            n1, s1 = density(A - B, B - A, pre, post, strong)
            mems.append({"seed": seed, "g": g, "h": h, "between_memories": True, "density": s1 / max(n1, 1)})
    res = {"cores": rows, "pairs": mems}
    (D / "b_links.json").write_text(json.dumps(res), encoding="utf-8")
    pairs = [m for m in mems if not m.get("between_memories")]
    between = [m["density"] for m in mems if m.get("between_memories")]
    print("cores", len(rows), "own-core pairs", len(pairs), "between-memory density median", round(float(np.median(between)), 4))
    by = {}
    for m in pairs:
        by.setdefault(m["memory"], []).append(m)
    for name, v in sorted(by.items()):
        print(f"{name:12s} places {v[0]['n_places']} ens {v[0]['ens']} pairs/seed {len(v) // len(SEEDS)} shared {np.mean([x['shared'] for x in v]):.1f} chance-in-ens {np.mean([x['shared_chance_in_ens'] for x in v]):.1f} chance-in-ca3 {np.mean([x['shared_chance_in_ca3'] for x in v]):.2f} cross density {np.mean([x['cross_density'] for x in v]):.4f} within {np.mean([x['within_density_a'] for x in v]):.4f}")
    byc = {}
    for r in rows:
        byc.setdefault((r["memory"], r["place"]), []).append(r)
    for (name, P), v in sorted(byc.items()):
        print(f"  core {name}@{P}: n {np.mean([x['n'] for x in v]):.0f} own-elsewhere {np.mean([x['share_own_elsewhere'] for x in v]):.3f} other-memory-only {np.mean([x['share_other_memory_only'] for x in v]):.3f} other-any {np.mean([x['share_other_memory_any'] for x in v]):.3f} chance(indep union) {np.mean([x['chance_other_independent_union'] for x in v]):.3f}")
    X = np.array([[np.mean([m["n_a"], m["n_b"]]), m["n_places"], m["shared"] / min(m["n_a"], m["n_b"])] for m in pairs])
    y = np.array([m["cross_density"] for m in pairs])
    for i, name in enumerate(("mean core size", "places", "shared fraction")):
        print(f"  corr(cross density, {name}) = {np.corrcoef(X[:, i], y)[0, 1]:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
