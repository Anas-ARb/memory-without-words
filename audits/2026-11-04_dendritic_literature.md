# Dendritic step: CA3 two-compartment cells, NMDA spike thresholds, completion by branch nonlinearity (2026-11-04)

Literature only. No simulation run, no code changed. Fact ids F1433 to F1457 added today; earlier rows reused are cited, not
duplicated. Searches: Europe PMC REST (search, lite/core), NCBI efetch (PMC JATS), PMC article HTML where JATS had no body.
No email parameter sent to any service. Tags: VERIFIED (full text read, place given), ABSTRACT-ONLY, DERIVED (arithmetic shown),
NOT VERIFIED, NOT FOUND. MINE marks my mapping onto the model.

## (a) CA3 two- and multi-compartment models

| Model | What defines the dendrite | Numbers | Fact, tag |
|---|---|---|---|
| Pinsky and Rinzel 1994 | soma: Na, K-DR; dendrite: Ca, K-AHP, K-C; one coupling conductance gc; NMDA + AMPA in network | 2 compartments, 8 variables; bursting only at intermediate gc; dendritic steady input bursts at 8 to 20 Hz vs < 8 Hz somatic | F1441 ABSTRACT-ONLY |
| PR as reimplemented (Saetra 2020, from Sterratt Box 8.1) | same | gc default 10.5 mS/cm2 (2.26 in their Fig 5A); gNa 30, gDR 15, gCa 11.8, gAHP 0.8, gC 15 mS/cm2; cm 3 uF/cm2 | F1442 VERIFIED (secondary); original 1994 gc 2.1 mS/cm2, p 0.5: NOT VERIFIED (memory) |
| Humphries, Mellor, O'Donnell 2022 (CA3, NMDA spikes) | soma 500 um2 + dendrite 1 x 200 um; Ra 150 Ohm cm; Rm 14 / 7 kOhm cm2; NMDA synapse 1 nS, tau 4 / 42 ms, Mg block | max slope of nonlinearity at 12 x 1 nS (8 with K reduced) | F1439 VERIFIED (Methods, Tables 1-2) |
| Same, reconstructed 943-compartment CA3 cell | AMPA 0.585 nS + NMDA 1.17 nS (tau 5 / 16 ms), synapses 1 um apart, synchronous | see (b) | F1440 VERIFIED |
| Jahnke, Timme, Memmesheimer 2015 (hippocampal replay, LIF) | one nonlinear dendrite: if summed exc conductance in dT = 2 ms > theta_b = 8.65 nS, inject a fixed 3-exponential current pulse (A 55, B 64, C 9 nA; tau 0.2 / 0.3 / 0.7 ms) after 2.7 ms; dendrite refractory 5 ms | LIF C 400 pF, gL 25 nS, Vth -45 mV; N_ex 2500, p 0.08; eps0 1 nS | F1443 VERIFIED (Methods) |
| Kaifosh and Losonczy 2016 (CA3/CA1, binary) | proximal and distal compartments, each thresholded 0/1; recall drive sum (W - WI)(1 + b x_distal) x | CA3 sd 0.5, sp 0.05; 16,384 units | F1446 VERIFIED |
| Kim and Kim 2025 (CA3 completion) | point Izhikevich cells, no dendrite | | F1341 (earlier) |
| Traub 1991, Hummos 2014, Wu and Mel, Breuer 2014 | | | NOT CHECKED (time); Breuer cited by Jahnke for "several dendrites raise the supralinear effect" |

CA3 dendritic spike biophysics: Na spikes, probability near 1 beyond 100 um, threshold falls with distance, crossing the axosomatic
threshold at about 125 um (F1436 VERIFIED, Kim 2012 Results, Fig 3c). Fast dendritic Ca spike 25.4 +- 1.7 mV, half-width
6.43 ms, threshold -27.2 mV, giving single APs; slow Ca spikes give bursts (F1438 VERIFIED, Mago 2021). Ca spikes in burst-prone
cells from 15 to 20 clustered spines x 5 at 40 to 50 Hz (F1334, earlier). NMDA spike does not need Na or Ca channels; a Ca
spike needs 20 to 30% more drive, beyond -30 mV (F1435 VERIFIED).

## (b) Thresholds and unitary sizes

| Quantity | Value | Fact, tag |
|---|---|---|
| CA3 thin dendrite NMDA supralinearity | +5.35 mV over linear (50 to 100%) at 5 to 8 mV expected; 20 to 40 uncaged inputs in 6 to 12 ms; reliable at 1 to 2 ms ISI, much less at 5 ms; APs in 26.7% of dendrites | F1331, F1332 VERIFIED (Makara and Magee 2013) |
| CA3 NMDA spike probability vs Vm | 45.6% at -60.5 mV vs 6.1% at -74.2 mV | F1333 VERIFIED |
| CA3 rCA3 + MF pairing | supralinear in 34.3% of pairings, +96.9% over linear; NMDAR-blocked; no LTP below 10% supralinear | F1433 VERIFIED (Brandalise and Gerber 2014, Fig 3) |
| Unitary recurrent input vs bulk | one CA3 axon (< 10 synapses, cited) never gave NMDA spike or LTP (n 4); bulk did | F1434 VERIFIED |
| CA3 model synapse count for nonlinearity | SR (recurrent) 10.3 +- 0.9 synapses (8.5 with ACh); SLM 2.5 (1.9) | F1440 VERIFIED (model) |
| CA3 Na dendritic spike current threshold | example step at about 700 pA (5 ms, 133 um) = about 40 unitary EPSCs of 17.3 pA (order only) | F1436 VERIFIED; F1437 DERIVED |
| CA1 oblique branch | about 20 inputs within about 6 ms; asynchronous input sums linearly | F1039, F0591 ABSTRACT-ONLY |
| Cortex (context) | 9 to 43 synapses for an NMDA spike | F1455 VERIFIED (as cited by Brandalise 2014) |
| Unitary CA3-CA3 EPSP | 0.56 mV (22 C), 0.27 mV (34 C); failures 37 to 55%; 1 contact in 58%, 2 in 42% | F0198, F0199, F1318, F1319 VERIFIED |
| Unitary CA3-CA3 (guinea pig) | 1 to 2 mV; 3 to 5 spike bursts give 2 to 4 mV | F0463, F1327 ABSTRACT-ONLY |

Window: fast (Na-like) events need 1 to 2 ms synchrony (F1332); NMDA plateaus integrate trains (5 x 40 to 50 Hz, F1334, F1438).
Distance: CA3 thresholds fall distally (F1436, F1440: SLM about 4x lower than SR).

## (c) Do dendritic spikes let a partial or weak cue complete?

- Kaifosh and Losonczy 2016: with a multiplicative dendritic gain (1 + b), a larger b raises the probability of converging to the
  cued attractor and shortens convergence; noisy cues do not move the fixed point (F1446 VERIFIED; binary, not spiking). Here
  the boost is a gate from EC distal input on recurrent drive, not a recurrent-branch spike.
- Jahnke 2015: replay (sequence completion from a stimulated subset of 50 of 2,500 cells) is carried mainly by dendritic spikes,
  threshold about 9 reference inputs in 2 ms (F1443 VERIFIED, F1444 DERIVED); sub-threshold input rarely fires the cell.
- Legenstein and Maass 2011: branch spike at 7 mV passive branch potential, 25 mV x branch strength; a winner-take-all
  competition makes one branch store one pattern (F1445 VERIFIED; CA1/cortex).
- Poirazi and Mel 2001: thresholded subunits give much larger capacity (F1454 ABSTRACT-ONLY, no number).
- Experiment, CA3: recurrent bulk input evokes NMDA spikes that drive LTP (F1433, F1434), Ca spikes drive complex bursts
  (F1334); in vivo CA3 dendrites act as independent units, cotuned ones stay coordinated in SWRs (F1452 ABSTRACT-ONLY), plateaus
  occasionally make new fields (F1453 ABSTRACT-ONLY). NOT FOUND: a CA3 experiment showing a partial cue completes via
  dendritic spikes.

## (d) Clustered plasticity

- Clustered potentiation emerges when plasticity factors are branch-local: clusters of 3 to 5 potentiated synapses in a few
  branches (local PRPs) vs 2 to 3 spread widely (somatic) (F1447 VERIFIED, generic model).
- Cluster scale about 20 um; co-active assemblets of 2 to 12 synapses < 10 um apart (F1448 VERIFIED, review). Neighbours
  < 16 um more often co-active, activity and NMDAR dependent (F1450 ABSTRACT-ONLY); adjacent spines receive convergent input
  from presynaptic assemblies (F1449 ABSTRACT-ONLY, subregion not stated). Single-spine STC range < 70 um on one branch (F1409).
- Branch-strength potentiation stores which branch drives the soma (F1451 ABSTRACT-ONLY, CA1).
- NOT FOUND: a CA3 recurrent-specific measure of how many assembly inputs share one branch. Makara 2020 not found.

## What this means for the model (MINE)

Minimal form (on top of the existing point neuron, no new compartment voltage):
- Each CA3 cell gets B branches (B 4 to 8). Each recurrent synapse is assigned to one branch at build time.
- Per branch a filtered drive x_b: sum of presynaptic spikes x contacts, low-pass with tau_b (2 ms for a Na-like event,
  Jahnke F1443; 20 to 40 ms for an NMDA-like plateau, F1439/F1440 NMDA kinetics).
- If x_b > theta_b and soma V above an Mg-like gate (about -65 mV, F1333), add a stereotyped somatic current (Jahnke pulse, or a
  plateau 20 to 50 ms long giving about 5 to 10 mV at soma, F1331), then branch refractory (5 ms Na-like, longer for plateau).
- theta_b about 10 contacts (anchors: 8.5 to 10.3 SR synapses F1440, about 9 inputs F1444; Makara's 20 to 40 uncaged inputs
  F1331 is the conservative end).
- Plasticity places assembly synapses on the same branch: branch-local LTP boost (Kastellakis-like, F1447) or a rule that
  favours synapses on the branch that spiked (Legenstein, F1445).

Supply from a 3 to 5% core with 12 to 20 own-core inputs (F1457 DERIVED): 1.42 contacts per connection gives 17 to 28 own-core
contacts per cell.
- Random placement over 8 branches: 2.1 to 3.6 per branch. Poisson P(branch >= 10) = 0.00007 to 0.004; any of 8 branches
  0.06% to 3%. So without clustering the dendritic step adds nothing for a full cue.
- All own-core contacts on 2 branches: 8.5 to 14 per branch at full cue (at threshold); 50% cue 4 to 7 (below).
- On 1 branch: full cue 17 to 28 (well above); 50% cue 8.5 to 14 (at or just above theta_b 10).
- Steady cue: with an NMDA-like window of 40 ms and inputs at 10 Hz, effective coincident count = contacts x rate x window =
  14 x 10 x 0.04 = 5.6 for the best 50% case: below threshold. Bursts (6 spikes at 4.9 ms, F1324) put 6 events in 30 ms per
  input, so a burst cue crosses easily. This matches the present result (only the strongest burst cue completes).

Verdict: a dendritic step can let a 50% cue complete only if (i) own-core inputs are concentrated on one or two branches by
clustered plasticity, and (ii) the integration window is NMDA-like (tens of ms) or the cue cells fire above about 20 Hz. A steady
low-rate cue still falls short. Main risks: (1) runaway, since a branch spike is all-or-none and recurrent assemblies can keep
re-igniting it; needs branch refractoriness and dendrite-targeting inhibition (F1125); (2) loss of specificity, since clustered
non-core inputs or overlapping assemblies sharing a branch would trigger the same boost; with B small, cross-assembly sharing
grows; (3) the threshold numbers are from slices and models (F1440 is a model), at fixed synchrony, so theta_b is a tuned
parameter, not a measured one.
