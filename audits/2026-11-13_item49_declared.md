# Item 49: why does w1170 s117 danger G2 rise under every se variant? Declared before looking (0 EUR, PC, saved files only)

Written 2026-11-13 (PC clock, see AGENT_LOG). Authority: "ITEM 49 APPROVED (0 EUR, PC only, existing files, no run, no server)". The guard is fixed (owner decision 13 Nov). Nothing is tuned and nothing is run.

## What G2 measures (from a0/pc1.py, so the measures below fit it)
- The danger core is the reference core of (danger, place 1) from keep.json "ref" (s117: about 300 CA3 cells).
- On day 5 the network is probed with the full place input of each non-memory place Q (f = 0). core_Q = the core's mean probe rate at Q. G2 = median over Q of core_Q, divided by the same for the no-learning IL run.
- So a high G2 means: the input of OTHER places drives the danger core.

## Cases
- **Main:** w1170 s117 danger. Arms: L1 reference (45c), se (47c), sd50 (47d), ii6.25 (48). G2 1.48 / 1.64 / 1.93 on the three se variants.
- **Comparison danger cases:** w1170 s119 (fails), w1170 s120 (fails under sd50 only), w1001 s119 (fails under se), w1001 s128 (fails under se; no ii6.25 file).
- **Contrast:** bite on the same seeds (mostly passes).

## Measures
- **M1 places:** e_Q = core_Q(arm) - core_Q(reference), per non-memory place Q. Share of the positive excess carried by the top 3 places.
- **M2 (question a) which cells:**
  - For each Q, the "seed cells" = danger-core cells that are place cells at Q: rate >= 1 Hz in the reference run's day 1 to 5 real visits to Q (keep visit_counts). Also the number of core cells shared with another memory's core at Q.
  - Spearman over Q between e_Q and the seed-cell count.
- **M3 (question b) which synapses:**
  - Strong recurrent synapse = w_s3 > 1.5 x w_start (the binary raise).
  - Count of strong core -> core synapses, arm vs reference.
  - For each Q: strong synapses from Q's seed cells onto the rest of the core ("bridge out-degree"), arm minus reference. Spearman over Q between e_Q and (seed cells x their added strong out-synapses).
- **M4 (question c) few cells or spread:**
  - Per-cell proxy (as a0/g2_split.py): each core cell's day-5 rate in real visits to non-memory places, arm minus reference.
  - Share of the positive per-cell excess carried by the top 10% of core cells. "Few cells" if that share is > 0.5.
- **M5 (question d) overshoot:**
  - Per core cell, the incoming strong-synapse count from core cells and the incoming w_s3 sum / w_start sum.
  - Arm vs reference: the fraction of core cells above the reference's 95th percentile, and the share of the M4 excess those cells carry.

## Decision rule for the ONE named cause (fixed now)
- **"Seed completion through new bridges":** the input at Q fires the core's own Q place cells, and the waiver's new core synapses spread that to the whole core.
  - Named if, on s117 under se, the Spearman of e_Q with (seed cells x added strong out-synapses) >= 0.5 AND the same sign holds on >= 3 of the 4 comparison danger cases.
- **"Overshoot on already recalled cells":** named if the M5 cells carry > 0.5 of the excess, and that share is >= 1.5 x the same share on bite.
- **"Spread excitability":** if neither holds (as Item 14d found for gain).
- If two hold, both are reported. The one with the larger excess share is named first.
- **At most ONE candidate fix aimed at the named cause,** with lines and cost. A paid run only if the cause is evidence-based, cost <= EUR 0.40 for the 7 Item 48 seeds with the early look.
- Candidate shapes, not chosen yet:
  - a per-post-cell cap or normalisation of incoming raised weight (BTSP models: bounded and conserved);
  - a cap on waived raises per post cell;
  - not raising from pre cells that are place cells at another place.
  - The sd50 rule did a version of the last one (it depressed only pairs whose pre cell plateaued elsewhere), and it did not move G2. The M2 test uses place firing, not plateaus.

## Predictions (Brier after the report)

| # | Prediction | P |
|---|---|---|
| 1 | The top 3 places carry > 0.5 of the s117 se excess | 0.65 |
| 2 | Spearman(e_Q, seed cells) >= 0.5 on s117 se | 0.45 |
| 3 | Seed-completion cause named | 0.40 |
| 4 | Few cells (top 10% carry > 0.5) on s117 se | 0.35 |
| 5 | Overshoot cause named | 0.25 |
| 6 | Spread excitability (no single cause) | 0.35 |
| 7 | A paid fix run is proposed and launched under this item | 0.35 |
