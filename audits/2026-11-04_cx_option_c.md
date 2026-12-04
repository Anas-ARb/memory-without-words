# CX option (c): why base ii full-cue recall fell, and the unpotentiated own-core pairs (analysis only, no run)

Owner order 2026-11-04. Files only: the CX and IL day-5 run files (`results/cx_cloud/full/cx`, `results/il_cloud/full/il`). The wiring was rebuilt for the pair check; no simulation was run. All on the PC, 0 EUR. Scripts: `a0/cx_rr_analysis.py` (-> `results/cx_rr_analysis.json`) and `a0/cx_pair_timing.py` (-> `results/cx_pair_timing.json`).

## 1. The RR drop in base ii (8 of 8 in IL ii -> 5 of 8 in CX ii)

All three failures are **danger** (seeds 115, 116, 117). Bite passes on all 4 seeds.

**CA1r(G) for danger at its place (smithy_1) is not lower; the background at the other places is higher:**

| Seed | CX ii danger: rate at P / median at other places / ratio | IL ii danger: rate at P / median / ratio | Day-5 CA3 vs day 2 (CX ii) | RR |
|---|---|---|---|---|
| 115 | 10.2 / 9.6 / 1.06 | 12.4 / 3.8 / 3.26 | +33% | fail |
| 116 | 12.3 / 7.7 / 1.61 | 9.7 / 2.9 / 3.29 | +32% | fail |
| 117 | 13.6 / 8.3 / 1.63 | 10.9 / 2.6 / 4.15 | +31% | fail |
| 118 | 13.3 / 5.7 / 2.32 | 8.7 / 2.2 / 4.03 | +22% | pass |

Rates are in Hz (CA1r(G), day-5 guard probes; the pass needs a ratio of at least 2 and a rise of at least 1 Hz). Bite in CX ii: median at other places 2.7 to 4.7 Hz, against 1.5 to 1.8 in IL ii; ratios 2.2 to 3.5, still passing.

**Cause, from the full-cue probe (PC1 f = 0):**
- **The core fires at places it does not belong to.** Danger core rate at the other places (median) is 0.95 to 1.50 Hz in CX ii, against 0.45 to 0.65 in IL ii (2.1 to 2.5 x). Bite: 0.64 to 0.90, against 0.28 to 0.35. The rate at its own place rises less: danger 2.7 to 3.6, against 2.3 to 2.7.
- **CA3i at the place rises:** 23 to 35 Hz in CX ii, against 13 to 24 in IL ii.
- **The drift days are network-wide growth:** all 4 CX ii seeds drift on day 4 or 5 (CA3 +22 to +37% against day 2), and the daily CA1r mean doubles (1.2 to 1.3 Hz on day 1, 2.2 to 2.8 on day 5). IL ii stays flat (CA1r 1.4 to 1.7 on day 5).
- **The failures coincide with the largest day-5 rise:** the 3 failing seeds have day-5 CA1r 2.68 to 2.81 Hz and CA3 +31 to +33%. The passing seed 118 has 2.18 Hz and +22%. This is n = 4, so the link is suggestive, not shown.
- **Why danger:** its core is larger (320 to 358 cells against 219 to 233) and has more own-core synapses (5,700 to 7,400 against about 2,840). With those held at W 1 and no decay, it re-excites itself wherever part of it is active.

**Consequence for the base choice (important):**
- **The 4.9% false recall in base ii is not better specificity.** False recall is scored by the same ratio rule (at least 2 x the median of the other places). When every place's background rises, fewer places reach 2 x, so the share falls. In absolute terms, CA1r(G) is higher almost everywhere.
- **Base i (normalisation on) keeps place specificity:** core rate at other places 0.37 to 0.59 Hz (about IL), RR ratios 4.1 to 6.6 (the best so far), and only small drift. But it does not complete.
- So in CX, base ii buys completion by losing specificity, the trade we have seen since NR. The owner's stated reason for making base ii the default ("base ii false recall 4.9%") does not hold as stated.

## 2. The about 25% of own-core pairs that were never potentiated

The wiring was rebuilt per seed (no simulation). Own-core pair counts equal the run's own counts exactly (2,843; 7,375; 3,128; 6,350; 2,841; 6,579; 2,840; 5,672).

| Measure (8 memories) | Range |
|---|---|
| Own-core pairs marked (potentiated and kept), measured | 74 to 78% |
| Pairs whose two plateaus fell in the same window within 2.3 s (sure potentiation, since the pre cell bursts) | 22 to 27% |
| Same window, onsets more than 2.3 s apart | 12 to 24% |
| Pre and post never plateaued in the same window | 52 to 62% |

**Reading:**
- Plateau coincidence explains only about a quarter of the pairs. Most marked pairs (about 50% of all) were potentiated by the presynaptic cell's place firing near the post cell's plateau, not by its own plateau.
- So the unmarked 22 to 26% are not "pairs whose plateaus were too far apart". They are pairs whose presynaptic cell fired under about 3 Hz within 2 s of the post cell's plateau. Most must sit among the 52 to 62% that never shared a window.
- A per-pair attribution needs per-cell spike timing inside the plastic windows, which the runs did not store.

**Are they the cells that stay silent under the partial cue?** Not answerable from the files: PC1 stores only core and non-core means, not per-cell responses. Answering it needs one probe-only rerun of one seed (CX ii g66) with per-cell recording of the plastic windows and the PC1 probe. That is about 1 h on the PC at 0 EUR (one job; 57 to 59 min was measured per job on the server), or the next server wave. Not run (owner: analysis only).

## 3. What this means for option (a)

- Holding changes without decay grows network-wide activity day by day in base ii. A realistic consolidation (about 30% kept with tau at least 42 d, the rest at tau about 1 d) keeps less, so it should drift less but also complete less.
- **A cumulative-weight risk remains in base ii.** Without the normalisation, consolidated weights only ever add up across days and memories.
- The decisive measure should be absolute, not only ratio-based. Proposal for the (a) declaration: report CA1r(G) and the core rate at non-memory places in Hz, against the same seed's IL ii (or day-1) level, next to the ratio rule.
- **Decision for the owner before (a) is declared:**
  - keep base ii as the default (completion, but specificity lost), or
  - keep base i and add consolidation there (specificity, no completion so far), or
  - run (a) on both bases.
