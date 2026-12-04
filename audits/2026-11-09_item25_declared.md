# Item 25: online group-argmax gate at K = 5, tested on unseen seeds. Declared before running (2026-11-09 13:00 PC clock)

Approved by the review assistant (OWNER_QUEUE.md, after Item 24): Python, flag off = identical, server wave allowed, cap 2 EUR, server rules unchanged. **K = 5 was picked after looking at the Item 24 log, which is why seeds 119 and 120, never used in Items 19 to 24, decide the pass.** [MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells; a day-long engram priming trace; a winner-take-all over event groups in the visit window.]

## Build (`a0/dgt.py`, new token `gK`; every earlier spec unchanged)

- `--dg-gate hard:p5:gK`: the 23b gate (DG tag top 5% AND engram 1 day, hard) AND the group argmax.
- **Group argmax:** in each plastic window, a whole-window DG probe gives each CA3 cell its active-granule input count from each event group of the visit.
  - The probe is the `a0/dgi.py` probe, with plasticity off and all state restored.
  - The map from granule cell to group is `c.ev_dg_own`.
  - A cell's group is the one with the most inputs, if that count is at least K and strictly more than the second group's.
- **Rule:** a raise q -> p for p's plateau of group g passes only if q has had group g in some visit of (g, P) so far. Tags persist, as the DG tag does.
- This is the Item 24 log rule, run online. The DG tag still comes from the 6 s probe, as in 23b; the argmax uses the whole window, as the log did.
- Files touched: `a0/dgt.py` only.
- A 1-day full-scale check on the PC (`hard:p5:g5`, seed 115) must show the counters moving with no traceback before launch.

## Arms (DG cores 1.7 + CA3i x 1.5, `--dg-e3`, cap 12, TC s3, cue30, PC1, RP, iLTD, world 1001, 5 days, exact stream)

| Server | Jobs |
|---|---|
| neura-1 (8) | K5 on seeds 115, 116, 117, 118, 119, 120; K4 on 115, 116 |
| neura-2 (8) | K6 on 115, 116; g1 controls (`--cf g1 --ref-arm g66d50`, same gate K5) on 115 to 120 |

- 16 jobs on 2 cpx62 servers (the two-server rule: over 8 jobs). Memory is about 1.5 GB per job, so 12 GB of 32.
- **Time and cost:** Item 23 ran 5 jobs in 45 min. With 8 jobs and the extra whole-window probe (up to about +40%), allow about 65 min for the jobs, plus 10 min boot and 5 min copy, so about 80 min per server. 2 x 1.33 h x 0.2452 = about 0.65 EUR (cap 2). Today's total would go from 2.70 to about 3.35.

## Lines (x 0.75, f 0.5)

- **Pass**, as set by the reviewer: strict >= 0.85, recruited >= 0.5 and g1 quiet (recruited <= 0.10, false strict <= 20) on the unseen seeds 119 and 120, AND on seeds 115 to 118 (each seed).
- **Reported beside:** G1, G2 (N of 12), CA3 x D50, false strict, mean and SD over 6 seeds, and the gate counters.
- **Cliff check:** K4 and K6 on seeds 115 and 116, against K5 on the same seeds.
- **If it fails:** the CA3 stage is written as "passes with the oracle, about 0.75 without; ceiling set by truly shared cells", and I stop for the owner.

## Predictions

| Prediction | P |
|---|---|
| 1-day check passes | 0.90 |
| K5 strict >= 0.85 on both 119 and 120 | 0.35 |
| K5 strict >= 0.85 on all 6 seeds | 0.20 |
| K5 recruited >= 0.5 on all 6 seeds | 0.80 |
| g1 control quiet on all 6 seeds | 0.55 |
| K5 mean strict above 23b's 0.746 | 0.80 |
| K6 recruited lower than K5 on both cliff seeds | 0.75 |
| The whole item passes | 0.15 |

**Change before launch (13:00):**
- Claude Code stopped the 1-day check on the PC for low memory. Under the owner's server rule (08:31), each server now runs the same 1-day check first (`hard:p5:g5`, seed 115) and refuses its wave unless:
  - rc is 0;
  - there is no traceback;
  - the counters show gK 5, gtag_frac_mean > 0 and checked > 0.
- That adds about 8 min per server, so the estimate is 2 x 1.5 h x 0.2452 = about 0.74 EUR.
- **13:05:** Hetzner refused neura-2 (shared-core limit). Half 2 runs on neura-1 after half 1, in sequence. Same cost, ETA about 16:05.
- **13:12:** the half-1 launcher died (I edited its script while it ran). Half 2 runs first (13:09), then half 1 reruns; ETA about 16:15.

## Interim result, half 2 (2026-11-09 14:30 PC clock; neura-1 13:09 to about 14:30, 8 jobs plus the 1-day check, 0 tracebacks; results/i25_cloud/results/i25_2)

- **1-day check passed:** gK 5, gtag_frac_mean 0.26 over 5 windows, 2,266 raises passed.
- **K = 6, the cliff check (x 0.75):** precision reaches the oracle's level, with lower recall, as the Item 24 log predicted (the cliff in kept raises).

| K6 seed | Recruited | Strict | Adjusted | False strict | CA3 x D50 max | G1 | G2 |
|---|---|---|---|---|---|---|---|
| 115 | 0.683 | 0.897 | 0.981 | 23.75 | 1.06 | 0.59 0.39 | 0.95 0.99 |
| 116 | 0.568 | 0.905 | 0.983 | 21.0 | 1.04 | 0.53 0.36 | 1.19 1.00 |

- **The g1 control with the K5 gate is quiet on all 6 seeds:** recruited 0.056 / 0.057 / 0.062 / 0.081 / 0.076 / 0.064, false strict 2.0 / 2.5 / 4.25 / 2.0 / 1.75 / 7.5 (seeds 115 to 120; lines 0.10 and 20).
- Half 1 (K5 on seeds 115 to 120, K4 on 115 and 116) starts now on neura-1; ETA about 15:55. The pass decision needs half 1.

## Result (2026-11-09 16:10 PC clock; half 2 on neura-1 13:09 to 14:30, half 1 on neura-1 14:32 to 15:54; 16 jobs plus 2 one-day checks, 0 tracebacks; results/i25_cloud/results, results/i25_cloud/score25.json)

### Summary

- **Item 25 PASSES its declared line.** The online group-argmax gate at K = 5 (DG tag top 5% AND engram 1 day AND group argmax, no memory labels) gives strict >= 0.85, recruited >= 0.5 and g1 quiet on every seed, the unseen 119 and 120 included.
  - **K5 over seeds 115 to 120:** recruited 0.779 (SD 0.025), strict 0.880 (SD 0.013, range 0.867 to 0.899), adjusted 0.962, false strict 30.5.
  - **Unseen seeds:** 119 gives 0.794 / 0.894; 120 gives 0.797 / 0.867.
  - **g1 controls with K5:** quiet on 6 of 6 (recruited 0.056 to 0.081, false strict 1.75 to 7.5).
- **K was picked after looking** (Item 24 log, exploratory). Seeds 119 and 120 were never used before and pass, so the choice holds out of sample. The pass line itself (strict 0.85) is below the checklist's 0.9.
- **Against the other arms:** 23b, the same gate without the argmax, gave 0.746 strict and false strict 84.1. The oracle gate on the same cores gave 0.914 / 21.2. The argmax closes 0.134 of the 0.168 gap (80%).
- **G2 is reported beside, not as a line:** 5 of 8 on seeds 115 to 118 (OUT: seed 116 1.69, seed 117 2.51, seed 118 1.43). The oracle arm had 6 of 8. Seeds 119 and 120 have no IL reference run, so G2 and G1 cannot be computed there. G1 is 8 of 8 IN. CA3 is at most 1.07 x D50.
- **Cliff check:**
  - K4 (seeds 115, 116) gives 0.760 / 0.882, G2 2 of 4.
  - K6 gives 0.625 / 0.901, G2 4 of 4: higher precision, lower recall.
  - The usable window is K 4 to 6, not one input wide as the log suggested.
  - **The log and the live run disagree at high K** (review 14:30). The log predicted kept 0.63 to 0.82 at K6 and a collapse by K8; live K6 still recruits 0.57 to 0.68. The log's whole-visit stand-in is not reliable at high K.

### Table (x 0.75, f 0.5)

| Arm / seed | 115 | 116 | 117 | 118 | 119 (unseen) | 120 (unseen) | Mean (SD) |
|---|---|---|---|---|---|---|---|
| K5 recruited | 0.804 | 0.736 | 0.768 | 0.778 | 0.794 | 0.797 | 0.779 (0.025) |
| K5 strict | 0.899 | 0.870 | 0.880 | 0.872 | 0.894 | 0.867 | **0.880 (0.013)** |
| K5 false strict | 24.75 | 32.5 | 31.5 | 33.0 | 26.25 | 35.0 | 30.5 |
| K5 G2 | 0.86 0.67 | **1.69** 1.24 | 1.09 **2.51** | **1.43** 1.17 | n/a | n/a | 5 of 8 |
| K4 recruited / strict | 0.765 / 0.903 | 0.756 / 0.861 | | | | | 0.760 / 0.882 |
| K6 recruited / strict | 0.683 / 0.897 | 0.568 / 0.905 | | | | | 0.625 / 0.901 |
| g1 K5: recruited / false strict | 0.056 / 2.0 | 0.057 / 2.5 | 0.062 / 4.25 | 0.081 / 2.0 | 0.076 / 1.75 | 0.064 / 7.5 | quiet 6 of 6 |

### Brier

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| 1-day check passes | 0.90 | 1 | 0.0100 |
| K5 strict >= 0.85 on both 119 and 120 | 0.35 | 1 | 0.4225 |
| K5 strict >= 0.85 on all 6 seeds | 0.20 | 1 | 0.6400 |
| K5 recruited >= 0.5 on all 6 seeds | 0.80 | 1 | 0.0400 |
| g1 control quiet on all 6 seeds | 0.55 | 1 | 0.2025 |
| K5 mean strict above 23b's 0.746 | 0.80 | 1 | 0.0400 |
| K6 recruited lower than K5 on both cliff seeds | 0.75 | 1 (0.683 < 0.804; 0.568 < 0.736) | 0.0625 |
| The whole item passes | 0.15 | 1 | 0.7225 |

Mean = 2.14 / 8 = 0.268. I was far too pessimistic about the argmax gate online: the log, the stand-in, underrated it.

### Cost

- Half 2: 1.28 h, about 0.31 EUR. Half 1: 1.33 h, about 0.33 EUR.
- The lost first half-1 attempt cost about 0.03 EUR and the refused neura-2 about 0.01 EUR.
- Item 25 total: about 0.68 EUR. Today about 3.38 EUR, with Item 26 now running.
