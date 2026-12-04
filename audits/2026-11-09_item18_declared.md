# Item 18: E3 noise seeds, CA3 safety, and the DG-made tag (log-only). Declared before running (2026-11-09 00:50)

Approved by the review assistant at 00:40. E3 is the DG-stage reference arm: each granule cell takes event input from 1 of 9 event groups (p 0.2, w 4.5), and the event-to-interneuron path is removed. Its DG3 (5.03% vs 5%) is accepted as near-line. **[MODEL-ASSUMPTION: LEC-like event input. The DG code carries the memory because the event input does.]**

PC only, 0 EUR. New code, all off by default:
- `--dg-e3` in `a0/d47.py` bundles Item 7's event path with E3's settings.
- `dg_rec` in `a0/keep.py` saves granule counts per visit and the mossy wiring in keep.npz. It adds only new keys when on.
- The mossy path stays as built (1,600 granule cells, p 0.0125, so 100 CA3 cells per granule cell and about 20 granule inputs per CA3 cell; w 25).

## 18a: noise seeds and CA3 safety

- **E3, seeds 116 and 117:** DG1, DG2 (6 s read) and DG3 (300 ms read) with `a0/evdg_check.py`, as in 17b.
  - Lines: separation >= 0.1, repeat Jaccard >= 0.5, active 1 to 5% (near-line accepted).
  - Reported: the mean and SD over seeds 115 to 117.
- **DG6, CA3 safety:** job J1 = g66d50 (memory gate, cap 12, TC s3, cue30, world 1001, 5 days, exact stream) plus `--dg-e3`, seed 115. Lines:
  - no runaway guard fault and no traceback;
  - CA3 rate on each day within 2 x D50's (same seed);
  - G1, G2 and G3 as D50, against the existing IL of world 1001. That IL has no E3, so this is approximate: it measures what E3 adds against the same reference D50 used.
  - Reported beside: recruited and strict precision at x 0.75 for seed 115, against D50.

## 18b: DG-made tag, scored like 14c (DG7)

- **Job J2:** g66d50 with **no gate** (cap 12, TC s3, cue30, world 1001, 5 days) plus `--dg-e3`, seed 115. With no gate, wrong raises are present to be blocked. This is the 14a/14c no-gate set, now with E3.
- **Tag:** CA3 cell q is tagged in visit v if at least 1 spike reached it from >= 2 different granule cells during that visit. That is read from the visit's granule counts and the mossy wiring: the number of distinct pre granule cells with count >= 1 is at least 2.
  - The tag has no memory label. It carries identity only because the granule cells active in a visit depend on its event (17b).
- **Gate rule scored:** a plateau of p at window n may raise q -> p only if q was tagged in a visit v with 0 <= t_n - t_v <= tau_t, and that visit had p's plateau memory event (same event group at the same place).
  - Without the "same event" condition the tag is a recency tag (14c's failure), so the condition is part of D3: the tag belongs to the visit's DG code.
  - tau_t: 30 min, 1 h, 2 h, 6 h, 1 day, and also unlimited.
- **Scored as 14c:** block (the share of wrong raises blocked) and kept (the share of right raises passed), per 14a group, using `a0/taup_sweep.py`'s definitions.
- **Line DG7:** block >= 0.90 and kept >= 0.9 at some tau_t.
- **18c:** if DG7 fails because too few CA3 cells get >= 2 granule spikes, that is reported with the numbers: the tagged share of right pre cells, and spikes per visit reaching each CA3 cell. That is the case for D2 (bursts and facilitation), which the owner approved at 22:43, conditional on this.

## PC plan and time

- J1 and J2 run in parallel (about 31 min each for 5 days; E3 adds about 0.3 million synapses).
- The 18a DG checks for seeds 116 and 117 run as a third process (2 x about 17 min).
- About 40 to 45 min in all, 3 processes, which is within the PC's 3-job rule.

## Predictions

| Prediction | P |
|---|---|
| E3 over seeds 115 to 117: separation >= 0.5 and repeat Jaccard >= 0.7 on every seed | 0.85 |
| DG6: no runaway, CA3 rate within 2 x D50 on every day | 0.70 |
| DG6: G1 to G3 pass | 0.50 |
| DG7: some tau_t gives block >= 0.90 and kept >= 0.9 | 0.30 |
| Kept is limited by tagging (>= 2 granule inputs) rather than by tau_t | 0.55 |

## Result (2026-11-09 00:11 to 00:55 PC clock, 0 EUR; results/i18, results/evdg; `a0/dg_tag.py`)

### Summary

- **18a PASSES. E3 is stable across seeds, and it is safe for CA3 [MODEL-ASSUMPTION: LEC-like event input].**
  - Seeds 115 / 116 / 117 at the 6 s visit window:
    - separation 0.823 / 0.823 / 0.819 (mean 0.822, SD 0.002);
    - repeat Jaccard 0.841 / 0.845 / 0.840;
    - active at 300 ms 5.03 / 5.05 / 5.17%, near-line, as accepted.
  - DG6 with E3 in the reference arm (seed 115):
    - CA3 rate 1.02 to 1.03 x D50 on every day;
    - G1 0.739 / 0.777 and G2 0.875 / 1.017, IN; G3 provisional IN;
    - recall 0.521 (D50 0.512), strict 0.928 (0.933).
  - No traceback.
- **18b: the DG-made tag FAILS DG7. It blocks only 0.06 to 0.08 of wrong raises,** against the 0.90 line. It keeps 0.91 to 0.94 of right raises, which is IN.
- **18c: the failure is breadth, not weak transfer.**
  - In each event visit, 84% of CA3 cells receive spikes from >= 2 active granule cells; the mean is 3.3 distinct active granule inputs per CA3 cell.
  - So "tagged for this memory's visit" holds for almost every pre cell, wrong ones included.
  - The tag counts arriving mossy spikes, so the weak mossy transfer (w 25: p 0.0136 per spike, 0.11 x biology) does not enter at all.
  - Where the breadth comes from: about 10% of granule cells are active per visit (6 s), and about 20 granule cells reach each CA3 cell. A CA3 cell gets about 20 x 0.10 = 2.0 active granule inputs on average, plus the place-only cells, giving the measured 3.3.
- **What this means for D2.** In biology a single granule spike seldom fires CA3 (p 0.12), while a burst does (0.82 by the 3rd spike). The selective signal is therefore "this CA3 cell was detonated by a granule burst", not "it received granule spikes".
  - That signal needs bursts and facilitation, so it is D2. A Python-only stricter count (for example >= 3 granule inputs) would be a new tuning of the tag rule, so it was not done.
  - **Case: FOR D2, as the one remaining biological lever,** but with an honest estimate that it may not be enough:
    - with E3, a CA3 cell gets about 2 to 3 active granule inputs per visit;
    - the tag's selectivity would then come from how many of those inputs burst. In vivo 65% of firing events are bursts, so if granule bursting is not itself event-specific, a burst tag could stay broad too.
  - **A cheaper log-only bound, before D2 (needs approval as a new check):** score a tag of "a granule cell that fired >= 2 spikes within 20 ms reaches q" using the existing E3 run. This needs per-spike DG times, which the run did not keep. It is one more PC job with a raster flag.

### Table: the DG-made tag on the no-gate E3 run (seed 115; 23,751 wrong and 4,981 right raised inputs)

| tau_t | Block (DG7 >= 0.90) | Kept (DG7 >= 0.9) |
|---|---|---|
| 30 min to 6 h | 0.076 OUT | 0.907 IN |
| 1 day | 0.068 OUT | 0.934 IN |
| unlimited | 0.063 OUT | 0.943 IN |

- **Block per 14a group at 30 min:**
  - same window 0.041;
  - same memory, later 0.079;
  - near in time 0.076;
  - shared cell 0.074;
  - other memory, far 0.098;
  - never tagged 0.052.
- Every right raise's pre cell was tagged in at least one visit (1.000).

### Predictions, scored

| Prediction | P | Outcome | (P - outcome)^2 |
|---|---|---|---|
| E3 seeds 115 to 117: separation >= 0.5 and repeat >= 0.7 on every seed | 0.85 | TRUE | 0.0225 |
| DG6: no runaway, CA3 within 2 x D50 | 0.70 | TRUE (1.02 to 1.03 x) | 0.09 |
| DG6: G1 to G3 pass | 0.50 | TRUE | 0.25 |
| DG7 passes | 0.30 | FALSE (block 0.076) | 0.09 |
| Kept limited by tagging rather than tau_t | 0.55 | FALSE (kept is 0.91 to 0.94; block is the problem) | 0.3025 |

Brier = 0.755 / 5 = **0.151**.
