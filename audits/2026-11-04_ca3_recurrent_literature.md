# CA3 to CA3 recurrent drive: literature check against the 11 x gap (2026-11-04)

Report only. No model code and no facts.csv edited. No .env or secret read. No email sent to any service (Europe PMC
only, which takes no email). Fact library grepped first; existing ids cited. Full texts read this session: Guzman
2016 (facts/papers/text/guzman_16.txt), Luboeinski dissertation (facts/papers/text/Dissertation_Luboeinski.txt),
and via Europe PMC fullTextXML: Kowalski 2016 (PMC5019144), Makara and Magee 2013 (PMC3878388), Brandalise 2016
(PMC5116082), Ecker 2022 (PMC8865846), Raus Balind 2019 (PMC6478939). Abstracts only: Miles and Wong 1986,
Debanne 1996 J Physiol, Debanne 1999, Pavlidis and Madison 1999, Kim 2012. Mizuseki 2012 full text failed (HTTP 500
from Europe PMC); not used.

Model facts used for comparison (not literature): LIF, tau_m 20 ms, gap 15 mV, current-based tau_e 5 ms, unitary
peak 0.1576 x W (checked numerically this session), W start 2.98 (0.47 mV), cap 4 x (1.9 mV), about 8 own-core
inputs per cell at about 5 Hz asynchronous, 1.3 mV mean against 15 mV.

## 1. Numbers table

| # | Quantity | Value | Source | DOI / PMID | Location | Tag | Fact id |
|---|---|---|---|---|---|---|---|
| 1 | CA3-CA3 unitary EPSP peak, about 22 C | 0.56 +- 0.01 mV (n 40); decay tau 80.1 +- 6.2 ms; latency 2.3 ms | Guzman 2016 Science | 10.1126/science.aaf1836 ; PMID 27609885 | p. 1117, Fig. 1E-F, Table S1 | VERIFIED | F0198, F0124 |
| 2 | Same at about 34 C | 0.27 +- 0.1 mV (n 5); decay 54.4 ms; failures 55% | Guzman 2016 | same | Table S1 (read in s10c audit) | VERIFIED (via s10c full-text reading) | F0199; new F1318 for decay and failures |
| 3 | Failures at 22 C; release probability; release sites | failures 37 +- 3%; Pr 0.37 +- 0.04 (2 mM Ca); 3.2 +- 0.8 sites; 1 or 2 contacts | Guzman 2016 | same | p. 1118, Fig. 3E-F, Table S2 | VERIFIED | new F1319 |
| 4 | Connection probability (slice) | 0.92% (146 / 15,930) | Guzman 2016 | same | p. 1117-1118, Fig. 2 | VERIFIED | F0119, F0200, F0495 |
| 5 | Temporal summation, 5 pulses, EPSPmax/EPSP1 | 1.58 (20 Hz), 2.25 (50 Hz), 5.17 (100 Hz) (n 3, 10, 4), about 22 C | Guzman 2016 | same | p. 1119, Fig. 4D | VERIFIED | new F1320 |
| 6 | Coactive inputs to fire, slice; in vivo estimate | 7.3 +- 1.9 inputs each firing a 50 Hz train (rest -68.2, AP threshold -36.1 mV); 3.3 in vivo (citing ref 29, Kowalski 2016) | Guzman 2016 | same | p. 1119, Fig. 4E-F | VERIFIED | F0120, F0201 |
| 7 | Depolarisation per input train implied by row 6 | (68.2 - 36.1) / 7.3 = 4.40 mV per input (= 7.85 x the 0.56 mV unitary EPSP) | arithmetic on Guzman | same | from row 6 | DERIVED | new F1321 |
| 8 | Spatial summation of two unitary inputs | "almost indistinguishable from the arithmetic sum" (linear) | Guzman 2016 | same | p. 1119, Fig. 4D | VERIFIED | (note in F1320) |
| 9 | Short-term plasticity at physiological temperature | "pseudo-linear" at 33 to 36 C; depression present at room temperature (Ecker quoting Guzman fig. S5) | Ecker 2022 eLife; Guzman 2016 fig. S5 | 10.7554/eLife.71850 ; PMID 35040779 | Ecker Discussion | VERIFIED (Ecker text); Guzman fig. S5 not read | new F1322 |
| 10 | CA3 in vivo (anaesthetised rat), whole cell | rest -56.9 +- 0.7 mV; AP threshold -42.3 +- 0.4 mV (gap 14.6 mV); R_in 186 +- 8 MOhm; tau_m 50 +- 4 ms (n 9) | Kowalski, Gan, Jonas, Pernia-Andrade 2016 Hippocampus 26:668 | 10.1002/hipo.22550 ; PMID 26605995 ; PMC5019144 | Table 1; Results | VERIFIED | new F1323 |
| 11 | CA3 in vivo firing pattern | about 3 to 6 Hz, mostly bursts; 6.4 +- 0.4 APs per burst; intraburst ISI 4.9 +- 0.2 ms; interburst 0.76 +- 0.17 s | Kowalski 2016 | same | Results, Fig. 2E-J | VERIFIED | new F1324 |
| 12 | CA3 in vivo spontaneous EPSPs | 16.8 +- 2.3 Hz, 1.2 +- 0.1 mV, decay 10.7 +- 1.6 ms (n 6); time-averaged EPSP depolarisation 1.3 +- 0.1 mV | Kowalski 2016 | same | Table 1, Fig. 3F | VERIFIED | new F1325 |
| 13 | In vivo estimate of 3.3 reproduced | 14.6 mV / 4.40 mV per input = 3.32 | rows 7 and 10 | as above | arithmetic | DERIVED | new F1326 |
| 14 | Unitary EPSP, guinea pig slice; burst summation | 1 to 2 mV; second EPSP at 5 to 10 ms "facilitation about 0.6"; 3 to 5 spike bursts give 2 to 4 mV and "could cause a post-synaptic neurone to discharge" | Miles and Wong 1986 J Physiol 373:397 | 10.1113/jphysiol.1986.sp016055 ; PMID 3018233 | abstract | ABSTRACT-ONLY | F0463 (amplitude); new F1327 (facilitation) |
| 15 | Paired-pulse at unitary CA3 synapses (culture) | PPF when first EPSC small, PPD when large; PPF max at 70 ms ISI, gone by 500 ms; PPD recovers within 5 s | Debanne, Guerineau, Gahwiler, Thompson 1996 J Physiol 491:163 | 10.1113/jphysiol.1996.sp021204 ; PMID 9011608 | abstract | ABSTRACT-ONLY | new F1328 |
| 16 | CA3-CA3 pairs (culture), 50 ms pairs | mean EPSC about 34 pA, 20-fold range; average "usually dominated by depression" | Pavlidis and Madison 1999 J Neurophysiol 81:2787 | 10.1152/jn.1999.81.6.2787 ; PMID 10368397 | abstract | ABSTRACT-ONLY | new F1329 |
| 17 | LTP range at unitary connections (culture, CA3-CA1 and CA3-CA3) | max 13-fold, mean 250%; 24% not potentiable | Debanne, Gahwiler, Thompson 1999 J Neurosci 19:10664 | 10.1523/JNEUROSCI.19-24-10664.1999 ; PMID 10594050 | abstract | ABSTRACT-ONLY | new F1330 |
| 18 | NMDA dendritic supralinearity, CA3 thin dendrites | +5.35 +- 0.43 mV over linear (about 50 to 100% increase) at 5 to 8 mV expected; apical 8.16, basal 4.83 mV; 20 to 40 inputs in 6 to 12 ms; AP5 or MK801 abolish | Makara and Magee 2013 Neuron 80:1438 | 10.1016/j.neuron.2013.10.033 ; PMID 24360546 ; PMC3878388 | Results, Fig. 1D-E, Fig. 3 | VERIFIED | new F1331 |
| 19 | Same: somatic output and synchrony window | APs in 26.7% of dendrites (8/30) at 5 to 8 mV expected from -68 to -72 mV (0/9 with AP5); NMDA spikes reliable at 1 to 2 ms ISI, much smaller at 5 ms ISI | Makara and Magee 2013 | same | Results, Fig. 3H, Fig. 4G-H | VERIFIED | new F1332 |
| 20 | NMDA spike probability vs membrane potential (rCA3 + MF pairing) | 45.6 +- 2.9% at -60.5 mV vs 6.1 +- 1.5% at -74.2 mV (n 7); LTP only when NMDA spikes occur | Brandalise et al. 2016 Nat Commun 7:13480 | 10.1038/ncomms13480 ; PMID 27848967 | Results, Fig. 2d-h | VERIFIED | new F1333 (F0354, F0355, F0950 cover other parts) |
| 21 | NMDA share at recurrent C/A to CA3 synapse | 27.5 +- 3% control; 3.0 +- 1% in CA3-NR1 KO | Nakazawa 2002 Science | 10.1126/science.1071795 ; PMID 12040087 | Fig. 3 | VERIFIED | F0772, F0773 |
| 22 | Dendritic Ca spikes and complex bursts in CA3 | CSBs driven by dendritic Ca spikes; 15 to 20 clustered spines x 5 at 40 to 50 Hz trigger CSBs in burst-prone cells only; carbachol about 5-fold Ca spike halfwidth | Raus Balind 2019 Nat Commun 10:1859; Kis 2024 PNAS | 10.1038/s41467-019-09767-w ; PMID 31015414 (rat) ; Kis: F1314 | Results Fig. 4 (Raus Balind) | VERIFIED | F1314, F1315; new F1334 |
| 23 | Recall-event synchrony in vivo | SPW bursts start in CA3a-b; more than 10% of CA3 firing within 100 ms needed to move CA1 | Csicsvari 2000 Neuron | PMID 11144366 | abstract | ABSTRACT-ONLY | F1162, F0593 |
| 24 | Luboeinski and Tetzlaff 2021 LIF network | tau_mem 10 ms, tau_syn 5 ms, V_rest -65, V_th -55 mV (10 mV gap), R 10 MOhm, I0 0.15 nA, p 0.1, 1,600 E, h0 0.420075 nC (4.20075 mV in Lehr table); recall cue 50% of assembly | Luboeinski dissertation (tables 2.1, 3.1) | 10.1038/s42003-021-01778-y ; PMID 33658641 | Table 2.1, 3.1 | VERIFIED (columns scrambled in text; read by row order) | F0069; new F1335 |
| 25 | Luboeinski h0 as unitary EPSP peak | same current-based form as our model: peak = W x (0.5 - 0.25) = 0.25 x 4.20 = 1.05 mV | arithmetic | as row 24 | | DERIVED | new F1336 |
| 26 | Ecker 2022 spiking CA3 | 8,000 PC, AdEx, conductance AMPA only (no NMDA), p 0.1, STDP-learned weights from 0.1 nS, few strong (> 1 nS); PC-PC x 0.8 gives no replay | Ecker 2022 eLife | 10.7554/eLife.71850 ; PMID 35040779 | Results Fig. 1C, 3; Methods | VERIFIED | F0509, F0224 |
| 27 | Kopsick 2024 spiking CA3 | Izhikevich, PC-PC p 0.025, g 0.55 nS, tau_d 7.55 ms, U 0.27 (Tsodyks-Markram STP) | Kopsick 2024 J Comput Neurosci | 10.1007/s10827-024-00881-3 | Fig. 1a, Table 2 | VERIFIED | F0491, F0493, F0494, F0317 |
| 28 | Guzman model | binary units, 330,000, p 1 to 3%, clipped Hebbian, threshold set to 3 inputs, not spiking, no mV weights | Guzman 2016 | as row 1 | p. 1120, Fig. 5 | VERIFIED | F0122 |

## 2. Short answers

**a. Unitary EPSP, failures, coactive inputs.** Rat slice: 0.56 mV at 22 C, 0.27 mV at 34 C, failures 37% and 55%,
Pr 0.37 at about 3 release sites (rows 1 to 3). Guinea pig: 1 to 2 mV (row 14). The model's 0.47 mV start lies
between the two Guzman means; its 1.9 mV cap sits at the top of Miles and Wong and far below Debanne's 13-fold maximum
LTP (row 17). The mean unitary EPSP already includes failures, so failures change only the variance.
The 7.3 inputs are not single spikes. Each input fires a 50 Hz train (Fig. 4E-F), and each train adds about 4.4 mV
at the soma, 7.85 x one unitary EPSP. The slow 80 ms EPSP decay and little depression carry that summation (row 7).
The in vivo 3.3 is the same per-input train depolarisation divided into Kowalski's in vivo gap: 14.6 / 4.40 = 3.32
(row 13). So it assumes (i) a depolarised rest (-56.9 mV) and a lower threshold (-42.3 mV), (ii) each input firing a
50 Hz train, (iii) linear summation, as measured. It does not assume dendritic boosting, and it ignores in vivo
shunting and inhibition. The model's 15 mV gap already equals the in vivo gap (14.6 mV), so the gap is not the problem.

**b. Dendritic integration.** Thin CA3 dendrites are strongly supralinear for synchronous clustered input: +5.35 mV
over the linear sum at 5 to 8 mV expected, about 1.5 to 2 x, NMDA-dependent (row 18). It needs 20 to 40 inputs
within 6 to 12 ms (uncaging), reliable at 1 to 2 ms ISI, much weaker at 5 ms ISI. From near rest it turned
subthreshold input into APs in 26.7% of dendrites (row 19). NMDA spikes depend strongly on voltage: 46% at -60 mV vs
6% at -74 mV (row 20). In vivo rest (-57 mV) favours them. Distributed input along 50 to 80 um still gave the
nonlinearity in 5 of 11 dendrites. Dendritic Ca spikes drive complex bursts in a burst-prone subset (row 22). Unitary
recurrent pairs summed linearly in Guzman (row 8). The gain shows only when many inputs on one branch arrive together.
A number of synchronous unitary recurrent inputs needed for an NMDA spike was NOT FOUND (uncaging used 20 to 40
spines).

**c. Bursts, synchrony, short-term plasticity.** In vivo CA3 cells fire mostly in bursts of about 6 spikes at about
200 Hz, a burst every 0.76 s, about 5 Hz mean (row 11). Presynaptic bursts of 3 to 5 spikes give 2 to 4 mV and can
fire the target (row 14). Short-term plasticity: summation of 1.58, 2.25 and 5.17 x for 5 pulses at 20, 50 and
100 Hz at 22 C (row 5); "pseudo-linear" at physiological temperature (row 9); paired-pulse facilitation or depression
depending on the first response in culture (rows 15, 16). Recall-like events (SPW) need more than 10% of CA3 to fire
within 100 ms (row 23). CA3 SPW in-event rates and burst-to-burst transmission probability: NOT FOUND this session.

**d. Spiking models with completion.** Guzman's model is binary, not spiking (row 28). Luboeinski 2021: current-based
LIF in the same form as ours. Unitary peak 1.05 mV (DERIVED), 10 mV gap, background 1.5 mV mean (I0 x R = 0.15 nA x
10 MOhm, DERIVED). About 15 assembly inputs per cell, 7 to 8 from a 50% cue (F1226 and the 2026-11-03 audit). The
cue neurons are driven by 100 Hz stimulation. One synchronous volley of 7.5 x 1.05 = 7.9 mV is 0.79 of the gap before
LTP (DERIVED). Kopsick 2024: Izhikevich, conductance, PC-PC p 0.025, g 0.55 nS, STP with U 0.27, no NMDA listed in
the rows; completion with assemblies of 150 to 600 (F0317). Ecker 2022: AdEx, AMPA only, p 0.1, a long-tailed learned
weight distribution with a few > 1 nS synapses; replay fails at 0.8 x the weights (row 26). None of the checked
spiking models uses NMDA or dendrites for recall. They get there with stronger per-volley drive (Luboeinski) or a few
strong learned synapses plus synchronous population events (Ecker). Rolls and Hunsaker spiking parameters were not
checked.

## 3. What could close an 11 x gap within published values

All folds are DERIVED in the model's own current-based LIF (tau_m 20, tau_e 5; script psp.py in the session
scratchpad, not in the repository). They are computed at W 6.5 mV, the weight implied by the measured 1.3 mV mean
(1.3 = 8 inputs x 5 Hz x W x 5 ms, so W = 6.5). Key point: the 1.3 mV versus 15 mV comparison is a mean against a
threshold. Real CA3 reaches threshold on transients (bursts, synchrony). Kowalski's in vivo cells themselves get
only 1.3 mV time-averaged EPSP drive (row 12), yet they fire at 5 Hz from a 14.6 mV gap.

| Mechanism | Published basis | Fold on peak drive (DERIVED unless noted) | Notes |
|---|---|---|---|
| Synchrony: the 8 core inputs fire within a few ms instead of asynchronously | rows 19, 23 | 8 x 0.1576 x 6.5 = 8.2 mV; 8.2 / 1.3 = 6.3 x | at the 4 x cap (W 11.92): 15.0 mV, exactly threshold (11.5 x) |
| Bursts: each input fires 6 spikes at 4.9 ms ISI instead of 1 (same mean rate if a burst every 0.76 s) | row 11, row 14 | one input: 4.73 mV vs 1.02 mV = 4.6 x | 8 synchronous bursts: 37.9 mV = 29 x the mean; more than enough even at W 2.98 (17.4 mV) |
| Slow EPSP decay (80 ms at 22 C, 54 ms at 34 C) vs model 20 ms | rows 1, 2, 7 | 50 Hz 10-train: real 7.85 x EPSP1 vs model 1.84 x (1.88 / 1.02); 4.3 x at 22 C | 34 C fold NOT FOUND (needs the 34 C train data); probably smaller |
| Weight to the existing 4 x cap | row 17 (max 13-fold, mean 2.5 x) | mean 2.38 / 1.3 = 1.8 x | raising the cap is within published single-pair LTP but beyond multi-unit means (175%) |
| NMDA dendritic supralinearity | rows 18 to 21 | 1.5 to 2 x (VERIFIED range, not derived) | only for synchronous (1 to 2 ms) clustered input; stronger near -60 mV; needs NMDA and branches the model lacks |
| Longer membrane tau (50 ms in vivo) | row 10 | depends on how W is set: with W fixed in mV of current, peak halves (0.0774 vs 0.1576 per W); with unitary peak held at 0.47 mV, summation rises | not a clean gain in this synapse form; see row 7 for the real effect |
| Depolarised rest | row 10 | 0 x: the model gap (15 mV) already equals in vivo (14.6 mV) | already used |

Reading: synchrony alone gives about 6 x, and synchrony with the cap gives 11.5 x. Bursts with synchrony give up to
29 x. So the two published firing features (bursting, event-locked synchrony) can close 11 x within published values,
with no new synapse physics, if the cued half fires as synchronous bursts during a recall event. NMDA gain (1.5 to
2 x) and the slow EPSP decay (up to 4.3 x at 22 C) would add margin but need new model physics. Caveats: inhibition
during SPW and gamma is not counted (it will cut these folds), and the folds assume a fully synchronous core. Whether
the model's cued half can be made to burst together is a separate question. Kowalski's bursts are intrinsic
(anaesthetised); Raus Balind shows only a subset of cells is burst-prone (row 22).

## 4. New rows for facts.csv (not added; for the owner or builder)

```
F1318,CA3-CA3 unitary EPSP decay and failures at about 34 C,"decay 54.4 ms; failures 55% (EPSP 0.27 +- 0.1 mV, n 5)",ms / %,CA3,rat,slice,Guzman 2016 Science,doi:10.1126/science.aaf1836 ; PMID 27609885,Table S1,VERIFIED,"agent 2026-11-04 (via s10c full-text reading, audits/2026-11-01_s10c_literature_check.md section 2)",2026-11-04,2026-11-04_ca3_recurrent_literature.md,companion to F0199
F1319,CA3-CA3 failures; release probability; release sites,"failures 37 +- 3% (22 C); Pr 0.37 +- 0.04 at 2 mM Ca; 3.2 +- 0.8 functional sites; 1 contact in 58%, 2 in 42%",% / sites,CA3,rat,slice,Guzman 2016 Science,doi:10.1126/science.aaf1836 ; PMID 27609885,"p. 1118, Fig. 3C, 3E-F, Tables S1-S2",VERIFIED,agent 2026-11-04 (full text guzman_16.txt),2026-11-04,2026-11-04_ca3_recurrent_literature.md,failures from Table S1 via s10c; Pr and sites read in main text
F1320,CA3-CA3 temporal summation 5 pulses EPSPmax/EPSP1,"1.58 +- 0.28 (20 Hz, n 3); 2.25 +- 0.49 (50 Hz, n 10); 5.17 +- 2.50 (100 Hz, n 4)",ratio,CA3,rat,slice,Guzman 2016 Science,doi:10.1126/science.aaf1836 ; PMID 27609885,"p. 1119, Fig. 4D",VERIFIED,agent 2026-11-04 (full text guzman_16.txt),2026-11-04,2026-11-04_ca3_recurrent_literature.md,about 22 C; two-input spatial summation near arithmetic sum (linear); minimal depression (fig. S5 not read)
F1321,Depolarisation per input 50 Hz train implied by 7.3 inputs,"(68.2 - 36.1) / 7.3 = 4.40 mV per input (7.85 x 0.56 mV)",mV,CA3,rat,slice,Derived from Guzman 2016,doi:10.1126/science.aaf1836 ; PMID 27609885,"p. 1119 arithmetic",DERIVED,agent 2026-11-04,2026-11-04,2026-11-04_ca3_recurrent_literature.md,each of the 7.3 inputs fires a 50 Hz train (Fig. 4E-F); not single spikes
F1322,CA3-CA3 short-term plasticity at physiological temperature,"pseudo-linear at 33 to 36 C; depression at room temperature",qualitative,CA3,rat,slice,Ecker 2022 eLife quoting Guzman 2016 fig. S5,doi:10.7554/eLife.71850 ; PMID 35040779,Ecker Discussion,VERIFIED,agent 2026-11-04 (Ecker full text PMC8865846),2026-11-04,2026-11-04_ca3_recurrent_literature.md,Guzman fig. S5 itself not read
F1323,CA3 pyramidal passive and threshold in vivo,"rest -56.9 +- 0.7 mV (n 41); AP threshold -42.3 +- 0.4 mV (20 V/s); R_in 186 +- 8 MOhm; tau_m 50 +- 4 ms (n 9)",mV / MOhm / ms,CA3,rat,in vivo (anaesthetised),"Kowalski, Gan, Jonas, Pernia-Andrade 2016 Hippocampus 26:668",doi:10.1002/hipo.22550 ; PMID 26605995 ; PMC5019144,Table 1,VERIFIED,agent 2026-11-04 (full text PMC5019144),2026-11-04,2026-11-04_ca3_recurrent_literature.md,gap 14.6 mV; Guzman's ref 29
F1324,CA3 pyramidal firing pattern in vivo,"about 3 to 6 Hz; mostly bursts; 6.4 +- 0.4 APs per burst; intraburst ISI 4.9 +- 0.2 ms; interburst 0.76 +- 0.17 s",Hz / spikes / ms,CA3,rat,in vivo (anaesthetised),Kowalski 2016 Hippocampus,doi:10.1002/hipo.22550 ; PMID 26605995 ; PMC5019144,"Results, Fig. 2E-J",VERIFIED,agent 2026-11-04 (full text),2026-11-04,2026-11-04_ca3_recurrent_literature.md,
F1325,CA3 spontaneous EPSPs in vivo,"16.8 +- 2.3 Hz; 1.2 +- 0.1 mV; decay 10.7 +- 1.6 ms; time-averaged EPSP depolarisation 1.3 +- 0.1 mV (n 6)",Hz / mV / ms,CA3,rat,in vivo (anaesthetised),Kowalski 2016 Hippocampus,doi:10.1002/hipo.22550 ; PMID 26605995 ; PMC5019144,"Table 1, Fig. 3F",VERIFIED,agent 2026-11-04 (full text),2026-11-04,2026-11-04_ca3_recurrent_literature.md,compound spontaneous events, not unitary
F1326,Guzman in vivo 3.3 inputs reproduced,"14.6 mV in vivo gap / 4.40 mV per input train = 3.32",inputs,CA3,rat,derived,Derived from Guzman 2016 and Kowalski 2016,PMID 27609885 ; PMID 26605995,arithmetic,DERIVED,agent 2026-11-04,2026-11-04,2026-11-04_ca3_recurrent_literature.md,assumes trains per input and linear summation; no dendritic boost; no in vivo shunting
F1327,CA3-CA3 second EPSP at 5 to 10 ms and burst summation,"mean facilitation of second EPSP about 0.6; third and later reduced; 3 to 5 spike bursts give 2 to 4 mV, can fire the target",ratio / mV,CA3,guinea pig,slice,Miles and Wong 1986 J Physiol 373:397,doi:10.1113/jphysiol.1986.sp016055 ; PMID 3018233,abstract,ABSTRACT-ONLY,agent 2026-11-04 (Europe PMC abstract),2026-11-04,2026-11-04_ca3_recurrent_literature.md,"0.6 meaning (ratio or increment) not clear from abstract; see F0463"
F1328,Paired-pulse at unitary CA3 synapses (culture),"PPF if first EPSC small, PPD if large; PPF max at 70 ms ISI, recovered by 500 ms; PPD recovers within 5 s",qualitative / ms,CA3,rat,slice culture,"Debanne, Guerineau, Gahwiler, Thompson 1996 J Physiol 491:163",doi:10.1113/jphysiol.1996.sp021204 ; PMID 9011608,abstract,ABSTRACT-ONLY,agent 2026-11-04 (Europe PMC abstract),2026-11-04,2026-11-04_ca3_recurrent_literature.md,postsynaptic CA1 or CA3
F1329,CA3-CA3 pair EPSC and paired-pulse (culture),"mean EPSC about 34 pA, 20-fold range; at 50 ms pairs average usually depression",pA,CA3,rat,slice culture,Pavlidis and Madison 1999 J Neurophysiol 81:2787,doi:10.1152/jn.1999.81.6.2787 ; PMID 10368397,abstract,ABSTRACT-ONLY,agent 2026-11-04 (Europe PMC abstract),2026-11-04,2026-11-04_ca3_recurrent_literature.md,
F1330,LTP range at unitary connections (culture),"max 13-fold, mean 250%; 24% not potentiable; multi-unit mean 175%",fold / %,CA3 and CA1,rat,slice culture,"Debanne, Gahwiler, Thompson 1999 J Neurosci 19:10664",doi:10.1523/JNEUROSCI.19-24-10664.1999 ; PMID 10594050,abstract,ABSTRACT-ONLY,agent 2026-11-04 (Europe PMC abstract),2026-11-04,2026-11-04_ca3_recurrent_literature.md,CA3-CA1 and CA3-CA3 pairs pooled in abstract
F1331,NMDA supralinearity in CA3 thin dendrites,"+5.35 +- 0.43 mV over linear (about 50 to 100%) at 5 to 8 mV expected (n 57 dendrites); apical 8.16 +- 1.45, basal 4.83 +- 0.40 mV; 20 to 40 inputs in 6 to 12 ms; abolished by AP5 or MK801",mV / %,CA3,rat,slice (33 to 35 C),Makara and Magee 2013 Neuron 80:1438,doi:10.1016/j.neuron.2013.10.033 ; PMID 24360546 ; PMC3878388,"Results, Fig. 1D-E, Fig. 3",VERIFIED,agent 2026-11-04 (full text PMC3878388),2026-11-04,2026-11-04_ca3_recurrent_literature.md,glutamate uncaging; supralinear integrator defined as > 2 mV
F1332,CA3 dendritic NMDA spike output and synchrony window,"APs in 26.7% of dendrites (8/30) at 5 to 8 mV expected from -68 to -72 mV; 0/9 with AP5; reliable at 1 to 2 ms ISI, much smaller at 5 ms ISI; distributed 50 to 80 um input nonlinear in 5/11",% / ms,CA3,rat,slice (33 to 35 C),Makara and Magee 2013 Neuron 80:1438,doi:10.1016/j.neuron.2013.10.033 ; PMID 24360546 ; PMC3878388,"Results, Fig. 3H, Fig. 4",VERIFIED,agent 2026-11-04 (full text),2026-11-04,2026-11-04_ca3_recurrent_literature.md,
F1333,NMDA spike probability vs membrane potential in CA3,"45.6 +- 2.9% of pairings at -60.5 mV vs 6.1 +- 1.5% at -74.2 mV (n 7); LTP 58.1% at -60 mV, none at -74 mV",% ,CA3,rat,slice,Brandalise et al. 2016 Nat Commun 7:13480,doi:10.1038/ncomms13480 ; PMID 27848967 ; PMC5116082,"Results, Fig. 2d-h",VERIFIED,agent 2026-11-04 (full text PMC5116082),2026-11-04,2026-11-04_ca3_recurrent_literature.md,rCA3 + MF pairing (ITDP)
F1334,CA3 complex spike bursts from clustered input,"CSBs driven by dendritic Ca spikes; 15 to 20 clustered spines x 5 at 40 to 50 Hz near AP threshold trigger CSBs in CSB-prone cells, not in regular-spiking cells unless combined with proximal depolarisation",qualitative,CA3,rat,slice,Raus Balind et al. 2019 Nat Commun 10:1859,doi:10.1038/s41467-019-09767-w ; PMID 31015414 ; PMC6478939,"Abstract; Results, Fig. 4",VERIFIED,agent 2026-11-04 (full text PMC6478939),2026-11-04,2026-11-04_ca3_recurrent_literature.md,adult male Wistar rats
F1335,Luboeinski and Tetzlaff 2021 neuron and network parameters,"tau_mem 10 ms; tau_syn 5 ms; V_rest -65, V_reset -70, V_th -55 mV; R 10 MOhm; refractory 2 ms; I0 0.15 nA; p 0.1; 1,600 E / 400 I; h0 0.420075 nC (4.20075 mV); w_ei 2 h0; stim 100 Hz; recall 50% of assembly",mixed,CA3-like,model,model,Luboeinski dissertation Table 2.1 and 3.1 (Luboeinski and Tetzlaff 2021),doi:10.1038/s42003-021-01778-y ; PMID 33658641,"Dissertation Table 2.1, 3.1",VERIFIED,agent 2026-11-04 (dissertation text; columns scrambled, read by row order),2026-11-04,2026-11-04_ca3_recurrent_literature.md,check against the paper's own table before use
F1336,Luboeinski h0 as unitary EPSP peak,"0.25 x 4.20 mV = 1.05 mV (tau_m 10, tau_s 5, current-based); 7.5 cued inputs x 1.05 = 7.9 mV = 0.79 of the 10 mV gap",mV,CA3-like,model,derived,Derived from Luboeinski tables,doi:10.1038/s42003-021-01778-y ; PMID 33658641,arithmetic,DERIVED,agent 2026-11-04,2026-11-04,2026-11-04_ca3_recurrent_literature.md,assumes R x I jump = 4.20 mV as in Lehr table
F1337,Model folds on peak drive (own LIF),"at W 6.5: 8 synchronous single spikes 8.2 mV (6.3 x the 1.3 mV mean); 8 synchronous 6-spike 4.9 ms bursts 37.9 mV (29 x); one-input burst 4.6 x one EPSP; 50 Hz 10-train 1.84 x EPSP1 vs Guzman 7.85 x",mV / fold,CA3,model,derived,project arithmetic (psp.py, session scratchpad),,arithmetic,DERIVED,agent 2026-11-04,2026-11-04,2026-11-04_ca3_recurrent_literature.md,W 6.5 implied by 1.3 = 8 x 5 Hz x W x 5 ms; no inhibition
```
