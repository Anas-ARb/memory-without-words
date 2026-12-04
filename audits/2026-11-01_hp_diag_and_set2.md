# (h') diagnostic and set-2 literature: report-only, with one recommendation (2026-11-01)

Owner request (verbatim): "Package stays paused for building. Two report-only items, no rule or gate changes: 1. (h') diagnostic: re-run with independent noise seeds per run and with the P-A hand-back included as D31 declares; report whether the low reads are noise, the missing hand-back, or a real bias. 2. Literature first (standing rule): in vivo drive of CA3 cells by event/object input ... Say plainly whether set 2 is above biology, and if so by how much. Then one recommendation covering both, before anything is built."

Nothing was built or gated. Diagnostic code: a0/d35_hp_diag.py (8db82e4), run on neura-1 because the PC was at 75% RAM from its own apps (4 min, about 0.02 EUR, server deleted). Result: results/d35_hpdiag_cloud/results/pkg/diag/hp_diag.json ("diagnostic, not a result"). Literature: audits/2026-11-01_set2_literature.md.

## 1. (h') diagnostic

Setup: the (h') cell and constants unchanged (input 12.23 Hz, kappa_S 0.0315, lambda 1.60e-4, r_I,ref 16.8 Hz); 4 starts (H x exp(+-0.1), w4 x exp(+-0.1)); 6 independent seed sets per start and condition; reads of 1,000 s (read SE about 4.5%) at the end of day 6. Conditions: "declared" (as the (h') check: no hand-back) and "handback" (D31 item 4 at every day advance from day 2, w* = 3.0 mV, tau_H 2 days).

| Measure (Hz, target 0.5) | Mean +- SE | Label |
|---|---|---|
| Reference, H 1, w4 3.0, no plasticity (6 reads) | 0.515 +- 0.009 | IN: the calibration is unbiased |
| Declared, all 24 runs | 0.483 +- 0.017 (-3.3%) | IN (within 2 SE) |
| Declared, per start H+ / H- / w4+ / w4- | 0.499 / 0.489 / 0.473 / 0.472 | all IN 20% |
| Declared, run-to-run SD (from SE x sqrt 6) | about 0.06 to 0.12 Hz (12 to 24%) | state wander, larger than read noise |
| Hand-back, H+ / H- | 0.755 / 0.291 | OUT (+51% / -42%) |
| Hand-back, w4+ / w4- | 0.509 / 0.430 | IN / IN |

Verdict:
- **The original low reads were mostly noise.** All four original reads used one read seed (179,000), so one noise draw moved them together. With independent seeds the declared harness sits at -3.3 +- 3.3%: no real bias. Single runs still wander 12 to 24%, so a 20% band per run can fail by chance.
- **The missing hand-back is a real gap, not the cause of the low reads.** Without it, O1 restores the rate quickly and the E/I split stays where it lands (w4 3.46 against 2.59 mV after an H start).
- **With the hand-back as D31 declares, H-started cells are not recovered by day 6** (0.76 and 0.29 Hz). The hand-back undoes O1's compensation each day, so only S can fix an excitatory offset, and S is slow for this cell: its gain is about 7.6 (from ln(0.755 / 0.5) over the residual ln H of about 0.054), so K_S = 7.6 / (15.9 x 2) is about 0.24 per day, half the reference cell's 0.5. Predicted residual after 5 days of S: 0.1 x exp(-1.2) = 0.03 in ln H; observed about 0.054 (same order; this cell's own G is not measured directly, so the number is approximate). This is the D34 property "cells with lower G return more slowly" made visible by the hand-back.

## 2. Set 2 against biology (from audits/2026-11-01_set2_literature.md; verified items only unless marked)

| Measure | Model | Biology | Factor | Label |
|---|---|---|---|---|
| In-event CA3 rate | 22 to 45 Hz | median peak 7.0 Hz (Komorowski 2013), in-field mean 5.1 to 7.1 Hz (Mizuseki 2012) | 3x to 9x | OUT, above |
| Ensemble mean over a waking day | about 4 Hz | CA3 mean 0.50 Hz; top 13% of a lognormal fit about 1.9 Hz | 2.1x to 8x | OUT, above |
| Share of CA3 spikes from 13% of cells | 72 to 75% | at most 49% (if the top cells), 13% if random | 1.5x to 5.8x | OUT, above |
| Event-cell rate during events | 40 Hz | LEC 0.6 Hz median, 2.1 Hz during object sampling | 19x to 67x | OUT, above |
| Synapses per cell carrying the event | about 15 | 113 to 495 (PP share, estimate) | 7.5x to 33x fewer | OUT (fewer, larger) |
| Peak PSP per synapse | 0.73 mV | PP 0.3 +- 0.1 mV (range 0.1 to 0.8) | 2.4x | at the top of the range |
| Mean drive per event | 13.5 mV | 0.8 to 34.7 mV, central 6.3 mV (estimate) | about 2.1x the centre | UNCERTAIN, likely above |
| Ensemble fraction of CA3 | 13% | 7.5 to 17.5% | 1 | IN |

Plainly: **yes, set 2 is above biology.** Its outputs are 2x to 9x too high (in-event rate, mean rate, spike share). On the input side, the event-cell rate is 19x to 67x the verified LEC averages, carried by 7.5x to 33x fewer, larger synapses. The mean drive itself (13.5 mV, about 90% of the 15 mV gap) is about 2x the central biological estimate, inside a wide range. The firing excess comes from few large, high-rate inputs holding the cell near threshold for the whole event.

## 3. One recommendation covering both

Keep the package paused and fix set 2 first, as one declared deviation (D36, drafted by the neuro-auditor from audits/2026-11-01_set2_literature.md, owner-approved before code). The aim: the event input becomes many weak, low-rate inputs (LEC-like counts, PSP sizes and rates), so that event-responsive CA3 cells fire in the in vivo range (in-event about 5 to 7 Hz, a waking mean near 1 to 2 Hz for the top cells, at most about half of CA3 spikes). Then re-run (f'), (g') and (h') on the new operating point, with (h') run as D31 declares (P-A hand-back included) and with independent seeds, under the existing gates.

Why this order:
- The 4 Hz ensemble cells are the cells that broke O1 in D34 (g), and their gains set G_ref,S (p90 of the single-cell gains). Every measured gain and kappa is a property of that operating point, so tuning the package on it now would calibrate to an above-biology state.
- With set 2 at biology, the ensemble cells sit lower on their f-I curve. Their gains and the spread between high-G and low-G cells will change, and so will how slowly the hand-back leaves the low-G cells. The (h') hand-back result (H pairs at 0.76 and 0.29 Hz on day 6) has to be judged on that new state, not this one.
- The diagnostic shows no bias in the rules themselves (the declared harness reads -3.3 +- 3.3%), so nothing in the package needs changing before set 2.

What it would not settle: whether a 6-day window is long enough for low-G cells under the hand-back (that is a gate question, the owner's), and the uncertain biology items (LEC share of PP synapses, object-cell peak rates, in vivo PSP size).
