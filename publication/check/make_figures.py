"""Figures of one real recall, drawn from the proof pack's raw saved outputs (Python 3 + numpy only; writes SVG).

    python make_figures.py <proof-pack folder> <output folder>

Run w1170 s119 (Item 67e, the working design) and its ungated baseline (L1). Nothing is simulated here; every mark is
a saved number. Writes:
  fig_recall_cells.svg   one cue trial, cell by cell: cued cells, held-back cells that came back, held-back cells that
                         stayed silent, and cells outside the memory that fired (wrong cells); without and with the gate
  fig_trials.svg         recall on every cue trial of the two strong memories, without and with the gate
  fig_synapses.svg       strength of CA3-to-CA3 synapses inside a memory vs into it vs elsewhere (weights saved at the end of the run)
  figure_facts.json      every number used in the captions (sizes, the trial shown, medians), for the PDF text
Definitions as in check_headline.py: completed = held-back cell whose recall count exceeds its baseline count;
wrong = cell outside the memory with any recall activity.
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

import numpy as np

W, S = 1170, 119
BLUE, AQUA, GREY, ORANGE, INK, INK2, RULE, BASE = "#2a78d6", "#1baf7a", "#d5d8de", "#eb6834", "#16181d", "#4a4f5a", "#e2e4e8", "#a3a8b3"
FONT = 'font-family="Segoe UI, Helvetica Neue, Arial, sans-serif"'


def load(d: Path):
    b = glob.glob(str(d / "*_keep.npz"))[0][: -len("_keep.npz")]
    z = np.load(b + "_keep.npz")
    keep = json.loads(Path(b + "_keep.json").read_text(encoding="utf-8"))
    mp = Path(b + ".json")
    main = json.loads(mp.read_text(encoding="utf-8")) if mp.exists() else None
    return z, keep, main


def arrays(z, i):
    return tuple(z[f"c{i}_{q}"].astype(np.int64) for q in ("A", "B", "core", "base", "y"))


def trial_stats(z, i):
    A, B, core, base, y = arrays(z, i)
    n = len(y)
    inc = np.zeros(n, bool)
    inc[core] = True
    cue = np.zeros(n, bool)
    cue[A] = True
    act = y > 0
    comp = B[y[B] > base[B]]
    wrong = np.nonzero(~inc & act)[0]
    inside = int((inc & (act | cue)).sum())
    return {"A": A, "B": B, "core": core, "completed": comp, "wrong": wrong, "n": n,
            "recall": float((y[B] > base[B]).mean()), "strict": inside / max(1, inside + len(wrong))}


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>'
            f'<rect width="{w}" height="{h}" fill="#ffffff"/>{body}</svg>')


def text(x, y, s, size=11, fill=INK, anchor="start", weight="400"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>'


def cell_panel(x0, y0, st, title, cols=26, sz=9, gap=2):
    out = [text(x0, y0, title, 12, INK, weight="700")]
    y = y0 + 12
    comp = set(st["completed"].tolist())
    cells = [("cue", c) for c in st["A"].tolist()] + [("comp" if c in comp else "miss", c) for c in st["B"].tolist()]
    color = {"cue": BLUE, "comp": AQUA, "miss": GREY}
    for k, (kind, _) in enumerate(cells):
        cx = x0 + (k % cols) * (sz + gap)
        cy = y + (k // cols) * (sz + gap)
        out.append(f'<rect x="{cx}" y="{cy}" width="{sz}" height="{sz}" rx="2" fill="{color[kind]}"/>')
    rows = (len(cells) + cols - 1) // cols
    y = y + rows * (sz + gap) + 16
    out.append(text(x0, y, f"Outside the memory, active at recall (wrong): {len(st['wrong'])}", 10.5, INK2))
    y += 8
    nw = min(len(st["wrong"]), cols * 4)
    for k in range(nw):
        cx = x0 + (k % cols) * (sz + gap)
        cy = y + (k // cols) * (sz + gap)
        out.append(f'<rect x="{cx}" y="{cy}" width="{sz}" height="{sz}" rx="2" fill="{ORANGE}"/>')
    y += ((nw + cols - 1) // cols) * (sz + gap)
    if len(st["wrong"]) > nw:
        y += 12
        out.append(text(x0, y, f"+ {len(st['wrong']) - nw} more", 10, INK2))
    y += 18
    out.append(text(x0, y, f"recall {st['recall']:.3f} &#183; precision {st['strict']:.3f}", 11, INK, weight="600"))
    return "".join(out), y


def fig_cells(zg, kg, jg, zl, facts, out: Path):
    meta = kg["meta"]
    log = jg["cue30"]["rgate"]["cue"] if jg else [{} for _ in meta]
    gated_recalls = [trial_stats(zg, i)["recall"] for i, m in enumerate(meta) if m["memory"].startswith("bite")]
    med = float(np.median(gated_recalls))
    cands = [i for i, m in enumerate(meta) if m["memory"].startswith("bite") and log[i].get("fire")]
    if not cands:
        cands = [i for i, m in enumerate(meta) if m["memory"].startswith("bite")]
    i = min(cands, key=lambda k: abs(trial_stats(zg, k)["recall"] - med))
    sl, sg = trial_stats(zl, i), trial_stats(zg, i)
    pl, yl = cell_panel(20, 30, sl, "Without the recall gate")
    pg, yg = cell_panel(330, 30, sg, "With the recall gate")
    leg_y = max(yl, yg) + 26
    leg = "".join([f'<rect x="{x}" y="{leg_y - 9}" width="9" height="9" rx="2" fill="{c}"/>' + text(x + 14, leg_y, t, 10.5, INK2)
                   for x, c, t in ((20, BLUE, "cued part of the memory"), (180, AQUA, "held back, came back"),
                                   (330, GREY, "held back, stayed silent"), (480, ORANGE, "outside the memory"))])
    body = text(20, 16, f"One cue trial ({meta[i]['memory']}, trial {i} of {len(meta)}), every cell of the memory", 11, INK2) + pl + pg + leg
    (out / "fig_recall_cells.svg").write_text(svg(640, leg_y + 12, body), encoding="utf-8")
    facts["recall_cells"] = {"trial": i, "memory": meta[i]["memory"], "n_ca3": sl["n"], "core_size": int(len(sl["core"])),
                             "cued": int(len(sl["A"])), "held_back": int(len(sl["B"])),
                             "L1": {"completed": int(len(sl["completed"])), "wrong": int(len(sl["wrong"])), "recall": sl["recall"], "strict": sl["strict"]},
                             "gated": {"completed": int(len(sg["completed"])), "wrong": int(len(sg["wrong"])), "recall": sg["recall"], "strict": sg["strict"]},
                             "gate_fired": bool(log[i].get("fire")), "bite_median_gated_recall": med}


def fig_trials(zg, kg, jg, zl, facts, out: Path):
    meta = kg["meta"]
    log = jg["cue30"]["rgate"]["cue"] if jg else [{} for _ in meta]
    mems = sorted({m["memory"] for m in meta})
    pw, ph, x0, gapx = 290, 150, 44, 30
    body = []
    facts["trials"] = {}
    for p, mem in enumerate(mems):
        idx = [i for i, m in enumerate(meta) if m["memory"] == mem]
        rl = [trial_stats(zl, i)["recall"] for i in idx]
        rg = [trial_stats(zg, i)["recall"] for i in idx]
        fire = [bool(log[i].get("fire")) for i in idx]
        ox = x0 + p * (pw + gapx)
        oy = 34
        body.append(text(ox, 18, mem, 12, INK, weight="700"))
        for v in (0.0, 0.5, 1.0):
            yy = oy + ph - v * ph
            body.append(f'<line x1="{ox}" y1="{yy:.1f}" x2="{ox + pw}" y2="{yy:.1f}" stroke="{RULE}"/>')
            body.append(text(ox - 6, yy + 4, f"{v:.1f}", 9.5, INK2, "end"))
        n = len(idx)
        xs = [ox + (k + 0.5) * pw / n for k in range(n)]
        for k in range(n):
            if fire[k]:
                body.append(f'<rect x="{xs[k] - pw / n / 2:.1f}" y="{oy}" width="{pw / n:.1f}" height="{ph}" fill="#e8f1fc"/>')
        for vals, col, r in ((rl, BASE, 2.6), (rg, BLUE, 3.0)):
            pts = " ".join(f"{x:.1f},{oy + ph - v * ph:.1f}" for x, v in zip(xs, vals))
            body.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="1.6"/>')
            body.extend(f'<circle cx="{x:.1f}" cy="{oy + ph - v * ph:.1f}" r="{r}" fill="{col}"/>' for x, v in zip(xs, vals))
        # group labels: consecutive trials with the same cue size and repeat form one group (cue strength varies inside)
        k0 = 0
        while k0 < n:
            k1 = k0
            key = (meta[idx[k0]].get("f"), meta[idx[k0]].get("rep"))
            while k1 + 1 < n and (meta[idx[k1 + 1]].get("f"), meta[idx[k1 + 1]].get("rep")) == key:
                k1 += 1
            gx = (xs[k0] + xs[k1]) / 2
            f = key[0]
            body.append(text(gx, oy + ph + 14, f"{round(100 * f)}%" if isinstance(f, (int, float)) else "?", 9, INK2, "middle"))
            if k1 + 1 < n:
                xb = (xs[k1] + xs[k1 + 1]) / 2
                body.append(f'<line x1="{xb:.1f}" y1="{oy + ph}" x2="{xb:.1f}" y2="{oy + ph + 5}" stroke="{INK2}"/>')
            k0 = k1 + 1
        body.append(text(ox + pw / 2, oy + ph + 28, f"share of the memory cued, per group of trials (n = {n})", 9.5, INK2, "middle"))
        facts["trials"][mem] = {"n": n, "mean_L1": float(np.mean(rl)), "mean_gated": float(np.mean(rg)), "gate_fired": int(sum(fire))}
    ly = 34 + ph + 50
    body.append(f'<circle cx="{x0}" cy="{ly - 4}" r="3" fill="{BASE}"/>' + text(x0 + 8, ly, "without the gate", 10, INK2))
    body.append(f'<circle cx="{x0 + 130}" cy="{ly - 4}" r="3" fill="{BLUE}"/>' + text(x0 + 138, ly, "with the gate", 10, INK2))
    body.append(f'<rect x="{x0 + 240}" y="{ly - 9}" width="10" height="10" fill="#e8f1fc"/>' + text(x0 + 256, ly, "gate fired (completion boosted)", 10, INK2))
    body.append(text(12, 34 + ph / 2, "recall", 10, INK2, "middle").replace("<text", f'<text transform="rotate(-90 12 {34 + ph / 2})"', 1))
    (out / "fig_trials.svg").write_text(svg(x0 + 2 * pw + gapx + 10, ly + 10, "".join(body)), encoding="utf-8")


def fig_synapses(zg, kg, facts, out: Path):
    keys = set(zg.files)
    if not {"w_s3", "s3_pre", "s3_post"} <= keys:
        facts["synapses"] = {"skipped": "w_s3 / s3_pre / s3_post not saved"}
        return
    w, pre, post = zg["w_s3"].astype(float), zg["s3_pre"].astype(np.int64), zg["s3_post"].astype(np.int64)
    if not (len(w) == len(pre) == len(post)):
        facts["synapses"] = {"skipped": f"length mismatch w {len(w)} pre {len(pre)} post {len(post)}"}
        return
    meta = kg["meta"]
    n = len(zg["c0_y"])
    i0 = next(i for i, m in enumerate(meta) if m["memory"].startswith("bite"))
    core = zg[f"c{i0}_core"].astype(np.int64)
    lo = int(min(pre.min(), post.min()))
    if pre.max() - lo >= n or post.max() - lo >= n:
        facts["synapses"] = {"skipped": f"synapse indices (min {lo}, max {int(max(pre.max(), post.max()))}) do not fit CA3 size {n}"}
        return
    pre, post = pre - lo, post - lo
    inc = np.zeros(n, bool)
    inc[core] = True
    groups = [("inside the memory (core to core)", inc[pre] & inc[post], BLUE),
              ("into the memory (outside to core)", ~inc[pre] & inc[post], AQUA),
              ("all other CA3 to CA3", ~inc[post], BASE)]
    # log axis from the smallest 5th percentile to the largest 95th percentile of the three groups, so no group is cut
    pcts = [np.percentile(w[m], [5, 95]) for _, m, _ in groups if m.any()]
    lo_w = max(1e-3, 0.8 * float(min(p[0] for p in pcts)))
    hi_w = 1.25 * float(max(p[1] for p in pcts))
    x0, x1 = 230, 600
    llo, lhi = np.log10(lo_w), np.log10(hi_w)
    sx = lambda v: x0 + (np.log10(min(max(v, lo_w), hi_w)) - llo) / (lhi - llo) * (x1 - x0)
    body, facts["synapses"] = [], {"memory": meta[i0]["memory"], "core_size": int(len(core)), "n_ca3": n, "n_set3": int(len(w)), "index_offset": lo, "groups": {}}
    for g, (name, m, col) in enumerate(groups):
        v = w[m]
        y = 40 + g * 46
        body.append(text(x0 - 10, y + 4, name, 10.5, INK, "end"))
        body.append(text(x0 - 10, y + 17, f"{int(m.sum())} synapses", 9.5, INK2, "end"))
        if len(v):
            q5, q25, q50, q75, q95 = np.percentile(v, [5, 25, 50, 75, 95])
            body.append(f'<line x1="{sx(q5):.1f}" y1="{y}" x2="{sx(q95):.1f}" y2="{y}" stroke="{col}" stroke-width="1.5"/>')
            body.append(f'<rect x="{sx(q25):.1f}" y="{y - 7}" width="{max(1.5, sx(q75) - sx(q25)):.1f}" height="14" rx="3" fill="{col}"/>')
            body.append(f'<line x1="{sx(q50):.1f}" y1="{y - 9}" x2="{sx(q50):.1f}" y2="{y + 9}" stroke="{INK}" stroke-width="2"/>')
            body.append(text(sx(q95) + 6, y + 4, f"median {q50:.2f}", 10, INK2))
            facts["synapses"]["groups"][name] = {"n": int(m.sum()), "p5": q5, "p25": q25, "median": q50, "p75": q75, "p95": q95}
    ya = 40 + 3 * 46 - 10
    body.append(f'<line x1="{x0}" y1="{ya}" x2="{x1}" y2="{ya}" stroke="{RULE}"/>')
    ticks = [v for v in (0.5, 1, 2, 3, 5, 10, 20, 30, 50, 100, 200) if lo_w <= v <= hi_w]
    for v in ticks:
        body.append(f'<line x1="{sx(v):.1f}" y1="{ya}" x2="{sx(v):.1f}" y2="{ya + 4}" stroke="{INK2}"/>')
        body.append(text(sx(v), ya + 15, f"{v:g}", 9.5, INK2, "middle"))
    body.append(text((x0 + x1) / 2, ya + 30, "synaptic weight as saved at the end of the run (model units, log scale)", 10, INK2, "middle"))
    body.append(text(20, 16, f"CA3 recurrent synapses, memory {meta[i0]['memory']} ({len(core)} cells); box = middle half, line = 5th to 95th percentile", 10.5, INK2))
    (out / "fig_synapses.svg").write_text(svg(680, ya + 40, "".join(body)), encoding="utf-8")


def main():
    pack, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    root = pack / "data" / "headline_67e"
    zg, kg, jg = load(root / "gated" / f"w{W}_s{S}")
    zl, _, _ = load(root / "L1" / f"w{W}_s{S}")
    facts = {"run": f"w{W}_s{S}", "arrays_in_keep": sorted({k if not k.startswith("c") or "_" not in k else "c*_" + k.split("_", 1)[1] for k in zg.files})}
    errors = {}
    for name, fn in (("cells", lambda: fig_cells(zg, kg, jg, zl, facts, out)), ("trials", lambda: fig_trials(zg, kg, jg, zl, facts, out)),
                     ("synapses", lambda: fig_synapses(zg, kg, facts, out))):
        try:
            fn()
        except Exception as e:                       # reported, never hidden
            errors[name] = repr(e)
    facts["errors"] = errors
    (out / "figure_facts.json").write_text(json.dumps(facts, indent=1, default=float), encoding="utf-8")
    print(json.dumps({"errors": errors, "written": sorted(p.name for p in out.glob("*"))}))
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
