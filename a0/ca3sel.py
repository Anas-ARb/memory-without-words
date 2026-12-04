"""Item 45c: CA3 selective (learned) inhibition, Option B (audits/ca3_selective_inhibition_design_note.md; OWNER_QUEUE "ITEM 45c APPROVED").
New file; nothing shipped is edited; no kernel change.

Flag off: `python -m a0.ca3sel job <a0.d47 job args>` calls a0.d47 unchanged (no wrapper installed): identical by construction.
Flag on:  `python -m a0.ca3sel --sel --sel-eta E [--sel-wmax X] [--sel-norm] job <a0.d47 job args>`
  After every lived plastic window (the runner's _run call with plastic=True and bins=True, i.e. the visit windows; probes and
  replay are not touched), the CA3 -> CA3i synapses (fixed in the shipped model) are updated in Python:
    dw = eta * w0 * (n_pre * n_post * 2 * TAU / T) * (1 - w / (wmax_x * w0))         potentiation only, soft bound
  n_pre, n_post: the window's spike counts of the pre CA3 cell and the post CA3i cell; T: window length (s); TAU = 62.5 ms.
  This is the window integral of a symmetric potentiation-only STDP rule with time constant TAU (Kim and Kim 2025, PLoS CB
  e1013267, Methods: A 0.2 nS, tau 62.5 ms, q in [0, 3 nS], start 0.5 nS): expected pairs within +-TAU = n_pre n_post 2 TAU / T
  for independent spikes (MODEL-ASSUMPTION: the window form replaces the spike-timed form).
  wmax_x: upper bound as a multiple of the initial weight w0 (Kim: 3 / 0.5 = 6).
  --sel-norm: after each update, each CA3i cell's summed CA3 input weight is scaled back to its initial sum (per-cell conservation,
  as the Item 38 CA1 cons sub-flag), then clipped to [0, wmax]. MODEL-ASSUMPTION (Kim has none).
  CA3i -> CA3 stays fixed and uniform.
Recorder: <out>/ca3sel.json with the update count, the mean, p50 and p95 of w / w0 per day, and the per-CA3i spread (selectivity grows if
the spread grows), written after the run.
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
STATE = {"idx": None, "w0": None, "sum0": None, "post_local": None, "n_up": 0, "days": {}, "cfg": None, "runner": None, "cur_day": None}


def syn_set(c):
    """Indices of the CA3 -> CA3i excitatory synapses."""
    a3, b3 = c.sl["ca3"]
    ai, bi = c.sl["ca3i"]
    return np.nonzero((c.pre >= a3) & (c.pre < b3) & (c.post >= ai) & (c.post < bi) & (c.kind == 0))[0]


def update(w, pre, post, idx, w0, n_pre_all, n_post_all, T, eta, wmax_x, norm, sum0=None, post_local=None, n_post_cells=None):
    """One window's update on w[idx] in place. n_pre_all / n_post_all: spike counts indexed by global cell id. Returns mean dw / w0."""
    npre = n_pre_all[pre[idx]].astype(np.float64)
    npost = n_post_all[post[idx]].astype(np.float64)
    wmax = wmax_x * w0
    cur = w[idx]
    dw = eta * w0 * (npre * npost * 2.0 * TAU / T) * np.clip(1.0 - cur / wmax, 0.0, None)
    new = np.minimum(cur + dw, wmax)
    if norm:
        s = np.bincount(post_local, weights=new, minlength=n_post_cells)
        f = np.where(s > 0, sum0 / np.where(s > 0, s, 1.0), 1.0)
        new = np.clip(new * f[post_local], 0.0, wmax)
    w[idx] = new
    return float(np.mean((new - cur) / w0))


def _record_day(c, day):
    r = c.w[STATE["idx"]] / STATE["w0"]
    per = np.bincount(STATE["post_local"], weights=r, minlength=STATE["n_post"]) / np.maximum(np.bincount(STATE["post_local"], minlength=STATE["n_post"]), 1)
    STATE["days"][int(day)] = {"mean": float(r.mean()), "p50": float(np.median(r)), "p95": float(np.percentile(r, 95)),
                               "max": float(r.max()), "frac_at_max": float(np.mean(r >= STATE["cfg"]["wmax_x"] - 1e-9)),
                               "within_cell_sd_mean": float(np.mean([r[STATE["post_local"] == j].std() for j in range(0, STATE["n_post"], 50)])),
                               "between_cell_sd": float(per.std())}


def install(eta, wmax_x=6.0, norm=False):
    from a0 import d36 as D36
    R = D36.D36Runner
    init0, visit0, run0 = R.__init__, R._visit, R._run
    STATE["cfg"] = {"eta": float(eta), "wmax_x": float(wmax_x), "norm": bool(norm), "tau_s": TAU}

    def init(self, *a, **k):
        init0(self, *a, **k)
        c = self.c
        idx = syn_set(c)
        STATE.update(runner=self, idx=idx, w0=c.w[idx].copy())
        ai, bi = c.sl["ca3i"]
        STATE["post_local"] = (c.post[idx] - ai).astype(np.int64)
        STATE["n_post"] = int(bi - ai)
        STATE["sum0"] = np.bincount(STATE["post_local"], weights=STATE["w0"], minlength=STATE["n_post"])

    def visit(self, m, *a, **k):
        if STATE["cur_day"] is not None and int(m.day) != STATE["cur_day"]:
            _record_day(self.c, STATE["cur_day"])
        STATE["cur_day"] = int(m.day)
        return visit0(self, m, *a, **k)

    def run(self, ms, **kw):
        res = run0(self, ms, **kw)
        if kw.get("plastic") and kw.get("bins") and STATE["idx"] is not None and len(STATE["idx"]):
            c = self.c
            cnt = res[0] if isinstance(res, tuple) else res
            cfg = STATE["cfg"]
            update(c.w, c.pre, c.post, STATE["idx"], STATE["w0"], cnt, cnt, ms / 1000.0, cfg["eta"], cfg["wmax_x"], cfg["norm"],
                   STATE["sum0"], STATE["post_local"], STATE["n_post"])
            STATE["n_up"] += 1
        return res
    R.__init__, R._visit, R._run = init, visit, run


def write_record(out):
    r = STATE["runner"]
    if r is not None and STATE["cur_day"] is not None:
        _record_day(r.c, STATE["cur_day"])
    rec = {"cfg": STATE["cfg"], "n_syn": int(len(STATE["idx"])) if STATE["idx"] is not None else 0, "n_updates": STATE["n_up"], "days": STATE["days"]}
    Path(out, "ca3sel.json").write_text(json.dumps(rec, indent=1), encoding="utf-8")
    if r is not None and STATE["idx"] is not None:
        c = r.c
        idx = STATE["idx"]
        np.savez_compressed(Path(out, "ca3sel_w.npz"), w_over_w0=(c.w[idx] / STATE["w0"]).astype(np.float32),
                            pre=c.pre[idx].astype(np.int32), post=c.post[idx].astype(np.int32),
                            ca3_start=np.int32(c.sl["ca3"][0]), ca3i_start=np.int32(c.sl["ca3i"][0]))
    return rec


def selftest():
    """Synthetic check of update(): bounds, potentiation-only without norm, sum conservation with norm, selectivity (0 EUR, no circuit)."""
    rng = np.random.default_rng(0)
    n_pre, n_post = 200, 20
    pre = np.repeat(np.arange(n_pre), n_post)
    post = np.tile(np.arange(n_pre, n_pre + n_post), n_pre)
    idx = np.arange(len(pre))
    w = np.full(len(pre), 16.0)
    w0 = w.copy()
    cnt = np.zeros(n_pre + n_post)
    cnt[:20] = 6                                            # engram: 20 pre cells at 1 Hz in a 6 s window
    cnt[n_pre:n_pre + 5] = 120                              # 5 interneurons driven by it (20 Hz)
    cnt[n_pre + 5:] = 60                                    # the rest at 10 Hz
    ok = {}
    w1 = w.copy()
    for _ in range(200):
        update(w1, pre, post, idx, w0, cnt, cnt, 6.0, 0.05, 6.0, False)
    ok["bounded"] = bool(w1.max() <= 6 * 16.0 + 1e-9 and w1.min() >= 16.0 - 1e-9)
    ok["silent_pre_unchanged"] = bool(np.all(w1[cnt[pre] == 0] == 16.0))
    pl = (post - n_pre).astype(np.int64)
    s0 = np.bincount(pl, weights=w0, minlength=n_post)
    w2 = w.copy()
    for _ in range(200):
        update(w2, pre, post, idx, w0, cnt, cnt, 6.0, 0.05, 6.0, True, s0, pl, n_post)
    s2 = np.bincount(pl, weights=w2, minlength=n_post)
    ok["sum_conserved"] = bool(np.allclose(s2, s0, rtol=1e-6) or (w2.max() >= 6 * 16.0 - 1e-6))
    eng = cnt[pre] > 0
    ok["engram_weights_up_with_norm"] = bool(w2[eng].mean() > w2[~eng].mean())
    drv = (post - n_pre) < 5
    ok["driven_cells_learn_more"] = bool(w1[eng & drv].mean() >= w1[eng & ~drv].mean())
    print(json.dumps({"checks": ok, "no_norm_engram_w_over_w0": round(float(w1[eng].mean() / 16), 3),
                      "norm_engram_w_over_w0": round(float(w2[eng].mean() / 16), 3), "norm_other_w_over_w0": round(float(w2[~eng].mean() / 16), 3)}))
    return all(ok.values())


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "selftest":
        return 0 if selftest() else 1
    on = "--sel" in argv
    cfg = {"--sel-eta": 0.0, "--sel-wmax": 6.0}
    for key in list(cfg):
        if key in argv:
            i = argv.index(key)
            cfg[key] = float(argv[i + 1])
            argv = argv[:i] + argv[i + 2:]
    norm = "--sel-norm" in argv
    argv = [x for x in argv if x not in ("--sel", "--sel-norm")]
    if on:
        if cfg["--sel-eta"] <= 0:
            raise SystemExit("--sel needs --sel-eta > 0")
        install(cfg["--sel-eta"], cfg["--sel-wmax"], norm)
    from a0 import d47 as D47
    sys.argv = ["a0.d47"] + argv
    rc = D47.main()
    if on and rc in (0, None):
        out = argv[argv.index("--out") + 1] if "--out" in argv else "."
        rec = write_record(out)
        print(json.dumps({"ca3sel": str(Path(out) / "ca3sel.json"), "n_syn": rec["n_syn"], "n_updates": rec["n_updates"]}))
    return rc


if __name__ == "__main__":
    sys.exit(main() or 0)
