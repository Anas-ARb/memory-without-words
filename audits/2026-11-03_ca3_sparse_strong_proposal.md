# Proposal (not declared, not built): move model CA3 toward the real sparse/strong pattern (2026-11-03)

Evidence: `audits/2026-11-03_ca3_sparse_strong_literature.md` (agent; facts F1263 to F1289), `audits/2026-11-03_ca3_drive_and_sessions.md` (model drive), `audits/2026-11-03_b1r_scale_declaration.md` (hc-3 rates, set-5 scale). Pre-build calculations: `a0/ca3_drive_from_maps.py` (`results/ca3_drive_from_maps.json`).

## The gap is in the tail, not the mean

| CA3 at a place | Model (A36 s115, 24 places, visit rates) | Real (hc-3 ec013.978, 50 cells x 50 positions) |
|---|---|---|
| Mean rate | 0.47 Hz | 0.49 Hz |
| Share of cells at or above 3 Hz | 4.0% | 3.1% |
| Share of cells at or above 7 Hz | 0.8% | 1.6% |
| Share active per 300 ms / spikes per active cell | 12.4% / 1.36 | 3.4% / 2.6 |

The real pattern has twice the strong cells at the same mean: fewer marginal cells, more strong ones.

## Pre-build effect on set-5 learning and CA1r drive (standing rule)

With set 5's declared 12.4 Hz scale, one plateau at place P, each CA3 input's W from its rate at P (B1R integration); CA1r drive per 20 ms from 800 random CA3 inputs at 0.9 mV (rough: no inhibition, no EC input to CA1r):

| | Model pattern | Real pattern |
|---|---|---|
| Drive before learning | 6.8 mV | 7.0 mV |
| Drive at the memory's place after one plateau: mean (p10 to p90) | 8.4 (5.9 to 9.8) | 10.3 (4.8 to 18.3) |
| Gain at the place | +1.6 mV | **+3.3 mV** |
| Drive at other places: mean / p90 | 6.9 / 8.8 | 7.7 / 13.1 |
| **Places reaching the 15 mV threshold at their own place** | **0%** | **24%** |
| Other places reaching 15 mV (false recall) | 0% | 3.8% |

- **Reading:** with the real CA3 pattern, one plateau would give recall at about a quarter of places with few false crossings; with the model's pattern, none. Moving CA3 toward the real tail is worth more than any change to the readout rule alone. This rests on one real session (50 cells); the second session (owner's go) would firm it up.

## Mechanisms the literature supports (tags from the literature record)

| Option | What it changes | Support | Cost to build |
|---|---|---|---|
| **P1: mossy-fibre feedforward inhibition** | add DG to CA3i connections, so inhibition follows place-locked DG activity instead of a tonic about 22 Hz | mossy fibre contacts on interneurons outnumber those on pyramids about 10 to 1 (Acsady 1998, ABSTRACT-ONLY, F1270); mossy-fibre inhibition does not facilitate while excitation does, and blocking it gives plateaus and repeated firing (Torborg 2010, VERIFIED, F1275, F1276) | a new connection set and parameters (no kernel change); declared model change |
| **P2: mossy-fibre detonation by bursts** | DG bursts with presynaptic facilitation | one granule spike fires CA3 with P 0.12, a 3-spike 50 Hz burst with P 0.82 (Vyleta 2016, VERIFIED, F0462, F1264, F1265); granule cells sparse, 9 to 14% active (GoodSmith 2017, Diamantaki 2016, VERIFIED, F1277, F1279) | short-term facilitation in the kernel (code change) plus DG burst firing |
| **P3: recurrent BTSP (Q6b, Li 2024)** | strengthens the plateau cells' fields | VERIFIED (Li 2024 binary rule); plateau cells already fire about 11 to 12 Hz at their place in A36 | the Q6b build (Methods S1 to read first) |

- **Caution from Li 2024 (VERIFIED, F1286, F1289):** inhibiting DG did not change CA3 BTSP field formation (4.17 against 4.57 mV, p = 0.95); EC drives updating. So DG shapes which CA3 cells fire strongly at most, not whether fields form; P1 and P2 act on the activity pattern, not on the plasticity.

## Recommendation

**P1 first, as a report-only parameter sweep before any declaration:** add DG to CA3i feedforward inhibition at a few strengths (with the CA3i tonic drive reduced to keep the CA3 layer mean near 0.5 Hz), on the A36 base, one lived day with plasticity off, and measure the tail directly (share at or above 3 and 7 Hz at a place, share active per 300 ms, spikes per active cell) plus T1 and the H1 to H6 rates. Then recompute the table above from the measured pattern before declaring anything. P2 only if P1 cannot move the tail (it needs a kernel change).

- **Expected effect on T1 and H1 to H6 (to be measured, not assumed):** a heavier tail raises the in-event rates of the strongest CA3 cells, so T1 (CA3 in-event median, band 5 to 7 Hz, F0219, MODEL-ASSUMPTION from Mizuseki) may rise toward or past 7 Hz; the H1 to H6 layer-rate filters (CA3 0.05 to 20 Hz, CA3i 1 to 60 Hz) should stay inside if the layer mean is held near 0.5 Hz.
- **Cost of the sweep:** PC, one lived day per strength at S10c with plasticity off; the A36 day-1 time on the server was about 7 min per day under load, so 4 strengths plus a control are about 30 to 40 min on the PC, 0 EUR (estimate; PC day time at S10c not measured for this form).
- **Predictions (MINE, on record if approved):** P1 can raise the share at or above 7 Hz from 0.8% to at least 1.5% while keeping the layer mean within 0.4 to 0.6 Hz, P 0.4; T1 stays in 5 to 7 Hz at that setting, P 0.5.
