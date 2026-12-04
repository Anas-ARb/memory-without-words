# Item 28a: a label-free later-cell lever for line 7, log-only. Declared before looking (2026-11-09 18:35 PC clock)

Approved by the review assistant (17:35, and at 18:30 to run in parallel with the 27b wave). Log-only, PC, 0 EUR. **This is a new knob chosen after looking** at 27a (K5 passes line 7, K6 passes line 5). [MODEL-ASSUMPTION: as the K6 arm, plus a plateau-history-dependent argmax threshold.]

## Rule ("mixed K", no memory label, no visit number)

- A raise q -> p for p's plateau of group g in window n passes if q is DG-tagged for (g, P), engram-tagged (1 day), AND q's group argmax is g with at least K_p inputs, strictly more than the second group.
- **K_p = 5 if p is young** (its first plateau ever, in any memory, is in window n), and **K_p = 6 if p is old** (it plateaued in an earlier window).
- The rule uses only the post cell's own plateau history: the same trace the engram tag uses, read as "first plateau now or before". It uses no memory label and no visit count.

## What the log can and cannot show

- Line 7's gap and line 5's strict precision are **recall outcomes**. They depend on the whole learning history, so a log of raises cannot compute them. The review's rule (queue a live wave only if the log shows gap <= 0.1 with strict >= 0.9) therefore cannot be applied literally.
- What the log CAN show, on the existing runs:
  - per class of post cell (cells first tagged on the memory's first visit against cells added on later visits), the share of the right raises each rule keeps;
  - the share of wrong raises each rule blocks.
- The rules compared: K5, K6, mixed. Data:
  - the live K5 runs (seeds 115 to 120), whose raises are those K5 let through, so K6 and mixed are scored as subsets (kept relative to K5);
  - the gate-off core-OFF run (seed 115), as the unbiased reference.
- **The live test on unseen seeds 121 to 124 is the only real test.** Item 26 showed the log stand-in was wrong at high K. I ask for that wave in the report instead of deciding from the log.

## Predictions

| Prediction | P |
|---|---|
| Mixed keeps a larger share of right raises onto later-visit cells than K6 (on the K5 runs) | 0.80 |
| Mixed keeps the later-visit share closer to the first-visit share than K6 does (smaller class gap in kept) | 0.60 |
| Mixed blocks at least 90% of the wrong raises K6 blocks (relative, on core-OFF) | 0.50 |

## Result (2026-11-09 18:50 PC clock; log-only, seconds per run, 0 EUR; a0/dg_tag6.py; results/<run>/dg_tag6.json)

### Summary

- **The log cannot decide 28a**, as declared. It shows the mixed rule doing what it was designed to do on the raise level, but the recall outcome needs the live test on unseen seeds 121 to 124. **I ask for that wave** (proposal below, not started).
- **On the six live K5 runs (seeds 115 to 120)**, scored relative to the raises K5 let through:
  - K6 keeps 0.713 of right raises onto first-visit cells and 0.697 onto later-visit cells, and blocks 0.676 of the wrong ones.
  - Mixed keeps 0.763 / **0.875**, and blocks 0.518.
  - K5 keeps 0.880 / 0.921 and blocks 0.342. These are raises K5 already passed live; the log rebuild disagrees with the live run here, as noted in Items 24 to 26.
- **Gate-off run (core-OFF, seed 115):**
  - K6 keeps 0.782 / 0.736, block 0.987;
  - mixed keeps 0.821 / 0.855, block 0.972;
  - K5 keeps 0.979 / 0.897, block 0.955.
- **A finding that changes the reading of line 7.** At K6 the gate keeps first-visit and later-visit raises almost equally (0.713 vs 0.697), but live recall of first-visit cells is much higher (0.681 vs 0.525, 27a). So the recency gap does not come from the gate dropping new cells' raises. It comes from first-visit cells being re-selected by the DG drive and raised again on every later visit.
- **What that means for the mixed rule:**
  - It raises the later-visit share well above K6 (0.875 vs 0.697), so it may narrow the gap.
  - It lets through about half of the leaks K6 blocks (0.518 vs 0.676 of those K5 passed), so strict will likely fall between K5 (0.880) and K6 (0.908).
  - Whether gap <= 0.1 and strict >= 0.9 can hold together is exactly what the live wave must show.

### Table (means over seeds 115 to 120 on the live K5 runs; per-seed values in each dg_tag6.json)

| Rule | Kept, first-visit cells | Kept, later-visit cells | Blocked (of the wrong raises K5 passed) |
|---|---|---|---|
| K5 | 0.880 | 0.921 | 0.342 |
| K6 | 0.713 | 0.697 | 0.676 |
| **mixed (K5 young / K6 old)** | 0.763 | **0.875** | 0.518 |

### Brier

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| Mixed keeps a larger share of right raises onto later-visit cells than K6 | 0.80 | 1 (0.875 vs 0.697) | 0.0400 |
| Mixed keeps the later-visit share closer to the first-visit share than K6 | 0.60 | 0 (K6 is nearly equal, 0.713 / 0.697; mixed favours later cells, 0.763 / 0.875) | 0.3600 |
| Mixed blocks at least 90% of what K6 blocks on core-OFF | 0.50 | 1 (0.972 vs 0.987, 98.5%) | 0.2500 |

Mean = 0.65 / 3 = 0.217.

### Proposal for the live test (needs approval; not started)

- **Build:** a new token in a0/dgt.py, `g5m6` (off by default): young post cells (first plateau in this window, kept per cell like the engram time) take the K5 argmax tag, older ones the K6 tag. Python only, flag off = identical; a 1-day check first.
- **Wave:**
  - mixed on the unseen seeds 121 to 124, plus mixed on 115 and 116 for a direct comparison with K5 and K6 on the same seeds;
  - g1 controls on 121 and 122;
  - 8 jobs on one cpx62 (12-job rule).
- **Cost:** at Item 26's speed about 1.2 h, about 0.3 EUR. At the current 2x speed (see the 27b slowdown), about 2.2 h, about 0.55 EUR.
- **Lines:** line 7 gap <= 0.1 and line 5 (recruited >= 0.5, strict >= 0.9) on 121 to 124, g1 quiet, G2 reported.
