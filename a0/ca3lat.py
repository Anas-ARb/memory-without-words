"""Item 45d: CA3 LATERAL learned inhibition (audits/ca3_lateral_inhibition_design_note.md; OWNER_QUEUE "ITEM 45d APPROVED").
New file; nothing shipped is edited; no kernel change. Builds on a0.ca3sel (Item 45c, E->I learning).

Flag off: `python -m a0.ca3lat job <a0.d47 job args>` -> a0.ca3sel with no flag -> a0.d47 unchanged (identical by construction).
Flag on:  `python -m a0.ca3lat --lat --lat-eta E [--lat-wmax X] [a0.ca3sel flags] job <a0.d47 job args>`
  After every lived plastic window (as a0.ca3sel), the CA3i -> CA3 synapses (fixed and uniform in the shipped model) are updated:
    dw = -eta * (n_pre * n_post * 2 * TAU / T) * w                     co-activity depression (multiplicative, w >= 0)
  then each CA3 cell's summed CA3i input weight is scaled back to its initial sum (per-CA3-cell conservation = the FLOOR:
  total inhibition weight onto any CA3 cell stays at the L1 level), then clipped to [0, wmax_x * w0].
  Effect: a CA3i cell co-active with a core (because the core drives it) loses weight onto that core's cells, and every
  CA3 cell's input weight moves toward CA3i cells NOT co-active with it, so learned inhibition becomes lateral
  (a CA3i cell driven by core A inhibits cells outside A and spares A). MODEL-ASSUMPTION: window co-activity form;
  anti-Hebbian I->E plasticity with input normalisation (Vogels et al. 2011 is the spike-timed analogue; not reimplemented).
Recorder: <out>/ca3lat.json (cfg, n updates, per-day w/w0 stats, min per-cell sum ratio) and <out>/ca3lat_w.npz (final w/w0, pre, post).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

TAU = 0.0625
ST = {"idx": None, "w0": None, "sum0": None, "pl": None, "n_post": None, "n_up": 0, "days": {}, "cfg": None, "runner": None,
      "cur_day": None, "min_sum_ratio": 1.0}


def syn_set(c):
    """Indices of the CA3i -> CA3 inhibitory synapses."""
    a3, b3 = c.sl["ca3"]
    ai, bi = c.sl["ca3i"]
    return np.nonzero((c.pre >= ai) & (c.pre < bi) & (c.post >= a3) & (c.post < b3) & (c.kind == 1))[0]


def update(w, pre, post, idx, w0, cnt, T, eta, wmax_x, sum0, pl, n_post):
    """One window: depression by co-activity, per-postsynaptic-cell sum conservation, clip. Returns min sum ratio after clip."""
    cur = w[idx]
    co = cnt[pre[idx]].astype(np.float64) * cnt[post[idx]].astype(np.float64) * 2.0 * TAU / T
    new = cur * np.clip(1.0 - eta * co, 0.0, None)
    s = np.bincount(pl, weights=new, minlength=n_post)
    f = np.where(s > 0, sum0 / np.where(s > 0, s, 1.0), 1.0)
    new = np.clip(new * f[pl], 0.0, wmax_x * w0)
    w[idx] = new
    s2 = np.bincount(pl, weights=new, minlength=n_post)
    ok = sum0 > 0
    return float(np.min(s2[ok] / sum0[ok])) if ok.any() else 1.0


def _record_day(c, day):
    r = c.w[ST["idx"]] / ST["w0"]
    ST["days"][int(day)] = {"mean": float(r.mean()), "p05": float(np.percentile(r, 5)), "p50": float(np.median(r)),
                            "p95": float(np.percentile(r, 95)), "max": float(r.max()), "frac_below_half": float(np.mean(r < 0.5))}


def install(eta, wmax_x=6.0):
    from a0 import d36 as D36
    R = D36.D36Runner
    init0, visit0, run0 = R.__init__, R._visit, R._run
    ST["cfg"] = {"eta": float(eta), "wmax_x": float(wmax_x), "tau_s": TAU, "floor": "per-CA3 sum conserved"}

    def init(self, *a, **k):
        init0(self, *a, **k)
        c = self.c
        idx = syn_set(c)
        a3, b3 = c.sl["ca3"]
        ST.update(runner=self, idx=idx, w0=c.w[idx].copy())
        ST["pl"] = (c.post[idx] - a3).astype(np.int64)
        ST["n_post"] = int(b3 - a3)
        ST["sum0"] = np.bincount(ST["pl"], weights=ST["w0"], minlength=ST["n_post"])

    def visit(self, m, *a, **k):
        if ST["cur_day"] is not None and int(m.day) != ST["cur_day"]:
            _record_day(self.c, ST["cur_day"])
        ST["cur_day"] = int(m.day)
        return visit0(self, m, *a, **k)

    def run(self, ms, **kw):
        res = run0(self, ms, **kw)
        if kw.get("plastic") and kw.get("bins") and ST["idx"] is not None and len(ST["idx"]):
            c = self.c
            cnt = res[0] if isinstance(res, tuple) else res
            m = update(c.w, c.pre, c.post, ST["idx"], float(ST["w0"].mean()), cnt, ms / 1000.0, ST["cfg"]["eta"], ST["cfg"]["wmax_x"],
                       ST["sum0"], ST["pl"], ST["n_post"])
            ST["min_sum_ratio"] = min(ST["min_sum_ratio"], m)
            ST["n_up"] += 1
        return res
    R.__init__, R._visit, R._run = init, visit, run


def write_record(out):
    r = ST["runner"]
    if r is not None and ST["cur_day"] is not None:
        _record_day(r.c, ST["cur_day"])
    rec = {"cfg": ST["cfg"], "n_syn": int(len(ST["idx"])) if ST["idx"] is not None else 0, "n_updates": ST["n_up"],
           "min_sum_ratio": ST["min_sum_ratio"], "days": ST["days"]}
    Path(out, "ca3lat.json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
    if r is not None and ST["idx"] is not None:
        c, idx = r.c, ST["idx"]
        np.savez_compressed(Path(out, "ca3lat_w.npz"), w_over_w0=(c.w[idx] / ST["w0"]).astype(np.float32),
                            pre=c.pre[idx].astype(np.int32), post=c.post[idx].astype(np.int32),
                            ca3_start=np.int32(c.sl["ca3"][0]), ca3i_start=np.int32(c.sl["ca3i"][0]))
    return rec


def selftest():
    """Synthetic: 2 cores (A, B) of CA3 cells; CA3i half driven by A, half by B; all-to-all I->E. Checks lateral, floor, bounds."""
    nA, nB, nO, nI = 20, 20, 160, 20
    n3 = nA + nB + nO
    pre = np.repeat(np.arange(n3, n3 + nI), n3)            # CA3i ids n3..n3+nI-1
    post = np.tile(np.arange(n3), nI)
    idx = np.arange(len(pre))
    w0 = 6.0
    w = np.full(len(pre), w0)
    pl = post.astype(np.int64)
    sum0 = np.bincount(pl, weights=w, minlength=n3)
    T = 6.0
    for k in range(100):
        cnt = np.zeros(n3 + nI)
        if k % 2 == 0:                                       # A window: core A fires, CA3i 0..9 driven
            cnt[:nA] = 30; cnt[n3:n3 + 10] = 120; cnt[n3 + 10:] = 30
        else:                                                # B window
            cnt[nA:nA + nB] = 30; cnt[n3 + 10:] = 120; cnt[n3:n3 + 10] = 30
        cnt[nA + nB:n3] = 1
        mn = update(w, pre, post, idx, w0, cnt, T, 0.005, 6.0, sum0, pl, n3)
    ia = (pre - n3) < 10                                     # A-driven CA3i
    toA = post < nA
    toB = (post >= nA) & (post < nA + nB)
    s = np.bincount(pl, weights=w, minlength=n3)
    ok = {"lateral_A_cells_spared": bool(w[ia & toA].mean() < w[ia & toB].mean()),
          "lateral_B_cells_spared": bool(w[~ia & toB].mean() < w[~ia & toA].mean()),
          "floor_sums_kept": bool(np.allclose(s, sum0, rtol=1e-6)),
          "bounds": bool(w.min() >= 0 and w.max() <= 6 * w0 + 1e-9)}
    print(json.dumps({"checks": ok, "A_to_A": round(float(w[ia & toA].mean() / w0), 3), "A_to_B": round(float(w[ia & toB].mean() / w0), 3),
                      "min_sum_ratio_last": round(mn, 6)}))
    return all(ok.values())


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "selftest":
        return 0 if selftest() else 1
    on = "--lat" in argv
    cfg = {"--lat-eta": 0.0, "--lat-wmax": 6.0}
    for key in list(cfg):
        if key in argv:
            i = argv.index(key)
            cfg[key] = float(argv[i + 1])
            argv = argv[:i] + argv[i + 2:]
    argv = [x for x in argv if x != "--lat"]
    if on:
        if cfg["--lat-eta"] <= 0:
            raise SystemExit("--lat needs --lat-eta > 0")
        install(cfg["--lat-eta"], cfg["--lat-wmax"])
    from a0 import ca3sel as SEL
    rc = SEL.main(argv)
    if on and rc in (0, None):
        out = argv[argv.index("--out") + 1] if "--out" in argv else "."
        rec = write_record(out)
        print(json.dumps({"ca3lat": str(Path(out) / "ca3lat.json"), "n_syn": rec["n_syn"], "n_updates": rec["n_updates"],
                          "min_sum_ratio": rec["min_sum_ratio"]}))
    return rc


if __name__ == "__main__":
    sys.exit(main() or 0)
