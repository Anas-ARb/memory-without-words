"""FO, origin check (owner 2026-11-07, DEVIATIONS FO). Harness only: the FC g66 job (cap 8, seed 115, TC s3, base i, live noise, cue30) rerun with a read-only log of every set-3 raise:
synapse id and the visit it happened in (place, groups, day). At the probe it keeps the strong set-3 synapses (pre, post, w). The 48 cue30 rows and the per-cell spikes must equal FC.
    python -m a0.fcheck2 [scale]
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    scale = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    os.environ.setdefault("NEURA_WORLD_DIR", str(ROOT / "results" / "worlds"))
    from a0 import cue30 as C30, d36 as D36, d47, q6b as QB
    days = int(sys.argv[2]) if len(sys.argv) > 2 else 5       # days < 5: recorder test only
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 115
    out = ROOT / "results" / (("fcheck2" if seed == 115 else f"fcheck2_s{seed}") if scale == 1.0 and days == 5 else "fcheck2_smoke")
    ctx = {"place": None, "groups": [], "day": None}
    log = {"syn": [], "ev": [], "events": [], "installed": False, "strong": None, "y": [], "cues": [], "meta": [], "ref": None, "ens": None}

    def install():
        upd0 = QB._update

        def upd(cc, qst, by_post, hits, rec, nn, c0):
            cells = [k for k in sorted(hits) if k in by_post]
            syn = np.concatenate([by_post[k] for k in cells]) if cells else np.zeros(0, np.int64)
            before = cc.w[syn].copy()
            res = upd0(cc, qst, by_post, hits, rec, nn, c0)
            if len(syn):
                up = cc.w[syn] > before * (1 + 1e-12)
                if up.any():
                    log["syn"].append(syn[up].astype(np.int64))
                    log["ev"].append(np.full(int(up.sum()), len(log["events"]), np.int32))
                    log["events"].append({"place": ctx["place"], "groups": list(ctx["groups"]), "day": ctx["day"]})
            return res
        QB._update = upd
        log["installed"] = True

    class Probe(D36.D36Runner):
        def _visit(self, m):
            if not log["installed"]:
                install()
            ctx.update(place=int(m.place), groups=[int(g) for g in self._groups(m.events)], day=int(m.day))
            try:
                return super()._visit(m)
            finally:
                ctx.update(place=None, groups=[], day=None)
    D36.D36Runner = Probe

    def hook(r, name, g, P, f, rep, dr, A, B, core, cnt, base, ref):
        if f != 0.5 or dr not in (0.75, 1.0):
            return
        c, q = r.c, r.q6b
        c0, c1 = c.sl["ca3"]
        log["meta"].append({"memory": name, "g": int(g), "P": int(P), "rep": int(rep), "drive": float(dr)})
        log["cues"].append({"y": np.asarray(cnt[c0:c1], np.int16), "base": np.asarray(base[c0:c1], np.int16), "A": np.asarray(A - c0), "B": np.asarray(B - c0), "core": np.asarray(core - c0)})
        if log["ref"] is None:
            log["ref"] = {f"{k[0]}_{k[1]}": sorted(int(x) - c0 for x in v) for k, v in ref.items()}
            log["ens"] = [(np.asarray(x) - c0).tolist() for x in c.ev_ca3]
        if dr != 0.75:
            return
        s3 = q["s3"]
        if log["strong"] is None:
            k = c.w[s3] > 1.5 * q["w_start"]
            log["strong"] = {"syn": s3[k], "pre": c.pre[s3][k] - c0, "post": c.post[s3][k] - c0, "w_x": (c.w[s3] / q["w_start"])[k]}
        log["y"].append(np.asarray(cnt[c0:c1], np.int16))

    C30.HOOK = hook
    if scale < 1.0:             # smoke only: 1% cores are too small for cue30
        from a0 import cp_probe as CP
        CP.reference_cores = lambda r, gains: {(C30.W.GROUPS.index(m), P): set(range(r.c.sl["ca3"][0] + 20 * i, r.c.sl["ca3"][0] + 20 * i + 20)) for i, (m, P) in enumerate(C30.TEST.items())}
    d47.job("r6a", seed, scale, out, trigger="d36a", cf="g66", world=1001, days=days, pc1=True, rp=True, iltd=True, tc="s3", noise="zig", cue30=True, cap=8)
    if log["strong"] is None:
        print("hook never fired")
        return 1
    arr = {f"st_{k}": np.asarray(v) for k, v in log["strong"].items()}
    arr["log_syn"] = np.concatenate(log["syn"]) if log["syn"] else np.zeros(0, np.int64)
    arr["log_ev"] = np.concatenate(log["ev"]) if log["ev"] else np.zeros(0, np.int32)
    arr["y"] = np.stack(log["y"])
    for i, x in enumerate(log["cues"]):
        arr.update({f"c{i}_{k}": v for k, v in x.items()})
    np.savez_compressed(out / "fo_g66.npz", **arr)
    (out / "fo_g66.json").write_text(json.dumps({"events": log["events"], "meta": log["meta"], "ref": log["ref"], "ens": log["ens"]}), encoding="utf-8")
    print("saved", len(arr["log_syn"]), "raises,", len(log["events"]), "updates,", len(arr["st_syn"]), "strong")
    return 0


if __name__ == "__main__":
    sys.exit(main())
