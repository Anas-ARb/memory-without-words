# Event path into DG: fact lookup (2026-11-08, queue Item 4)

Research and writing only. Nothing built or run, 0 EUR.
- **Lookup:** a Sonnet agent; its notes are in the session scratchpad as `event_path_facts_notes.md`.
- **Opus check:** every number that feeds the design was matched by Opus against the raw PMC page text, not the agent's summarising fetch.
- **Fact library:** F1761 to F1770 added.

**CORRECTION 2026-11-08 (Item 6, `audits/2026-11-08_mossy_check.md`):** this report read the model's weights w as millivolts. In the kernel a weight is a current kick that gives a peak PSP of 0.162 w at DT 0.25 ms. So the model's mossy synapse peaks at 4.06 mV, 0.42 x the biological 9.6 mV (not 2.6 x), and EC to DG peaks at 0.65 mV, 1.5 x the LPP 0.43 mV (not about 9 x). The mossy weight sized from 9.6 mV is w = 59. The model's mossy synapse has no facilitation, so the risk for the timing test is too little synchrony, not too much. The rows below are kept as written; the numbers from the papers stand.

## Summary

- **DG target:**
  - 9% of granule cells are active in a given environment, with about one field each (GoodSmith 2017).
  - The upper bounds are 14 to 15% (Diamantaki 2016; Neunuebel and Knierim 2012).
  - The mean rate is about 0.1 Hz (sleep), with an in-field peak of about 6.4 Hz.
  - The event path must keep DG inside this range. Each place×event conjunction gets its own small subset; it is not added on top of the place code.
- **LPP weight:**
  - The measured unitary LPP EPSP onto granule cells is 0.43 mV (MPP 0.47 mV; Nozaki 2016).
  - The model's EC to DG weight of 4.0 mV is about 9x that, so it is an effective weight standing for several co-active real synapses.
  - w_ev_dg should use the same convention, with the same ratio to the unitary value, so LPP and MPP stay matched as in the data.
- **The biggest mismatch is the mossy fibre:**
  - The real unitary EPSP is 9.6 mV, and one EPSP fires a CA3 cell with probability only 0.12. The third spike of a 50 Hz burst reaches 0.82 (Vyleta 2016). In vivo, 45 of 48 pairs needed at least 2 granule spikes (Henze 2002).
  - The model's 25 mV, from a rest 15 mV below threshold, should fire a CA3 cell on one spike, unlike the data. Not checked in a run.
  - This matters for the design's main test. The few-ms synchrony readout depends on how a shared granule cell drives its about 15 CA3 targets. A single-spike "detonator" makes synchrony too easy, and a biological weight may make it too rare.
  - **The build should report the main test at both the current 25 mV and a weight sized from 9.6 mV.**
- **Counts:**
  - A CA3 cell gets about 50 granule-cell inputs and a granule cell contacts about 15 CA3 cells (Vyleta 2016, citing anatomy). This agrees with F0272 (46).
  - The model gives 20 per CA3 cell at the 1,600-cell DG scale. This has to be checked at full scale before the build.
- **Feedforward inhibition:**
  - The IPSC follows the EPSC by 3.17 ms, carried by PV soma-targeting cells (Lee 2016).
  - In vivo inhibition is 4 to 7x excitation, but this is measured for MPP only (Pofahl 2025).
  - No LPP-specific number was found. p_ev_dgi and w_ev_dgi copy the EC to DGI path (ASSUMPTION).

## What each number sets

| Design parameter | Number used | Source (read level) | Status |
|---|---|---|---|
| DG active fraction target per environment | 9% (range to 15%) | GoodSmith 2017 (full text, Opus-checked); Neunuebel 2012 (full text, checked); Diamantaki 2016 (full text, agent only) | VERIFIED |
| DG rate target | about 0.1 Hz mean; in-field peak about 6 Hz | GoodSmith 2017 (full text, checked) | VERIFIED (sleep mean) |
| w_ev_dg | 0.43 mV unitary x the model's EC to DG ratio (about 9x) | Nozaki 2016 (full text, checked) | VERIFIED unitary; ratio is MODEL-ASSUMPTION |
| p_ev_dg | not set by data: about 4,700 perforant synapses per granule cell (5,600 spines x 85%, Amaral 2007, full text), but no LEC share was found | Amaral 2007 (full text, agent only) | Calibrate to the active-fraction target; LEC share NOT VERIFIED |
| p_ev_dgi, w_ev_dgi | copy EC to DGI; 3 ms lag is built in by the synaptic delay | Lee 2016 (checked); Ewell and Jones 2010 (agent only) | ASSUMPTION for LPP |
| Mossy weight check | 9.6 mV unitary, p 0.12 single, 0.82 by the third burst spike | Vyleta 2016 (full text, checked); Henze 2002 (PDF, agent only) | model 25 mV is 2.6x; report both |
| Mossy count check | about 50 in per CA3 cell, about 15 out per granule cell | Vyleta 2016 (Discussion, secondary for anatomy); F0272 | check at full scale |

## Gaps (NOT VERIFIED)

- LEC share of perforant synapses on granule cells (Patton and McNaughton 1995 not read).
- An LPP-specific feedforward inhibition number.
- The Arc figure of about 2% (secondary citation only).
- Jung and McNaughton 1993.
- Acsady 1998 divergence of 11 to 15 (abstract via a search tool only).
- **Zucca 2017** is J Neurosci, not Nat Commun. Its in vivo 0.2 to 0.5 mV are light-evoked population EPSPs, not unitary, so they are not used.

## Effect on the design's predictions

Unchanged, with one addition. The mossy weight is a known confound for the timing test, so the build must report the timing AUC at 25 mV and at the 9.6 mV-sized weight. A pass at 25 mV only would count as model-made, not as evidence.
