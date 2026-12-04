# Salience and capture: how much does novelty, dopamine, noradrenaline or arousal raise consolidation? (2026-11-05)

Literature only. No simulation, no code change. Question (owner, option b): an effect size usable as a multiplier on the
model's capture probability (now 0.30; captured changes decay with tau 42 d to a 20% floor, uncaptured with tau 1 d), its
time window, and whether it acts on the whole cell or on one branch.

Method. Grepped facts/facts.csv first (existing rows cited, not duplicated: F0231, F0612, F1307 to F1313, F1405 to F1424,
F1431, F1432). New sources found with PubMed E-utilities (esearch, esummary, efetch abstracts). Full text from PMC BioC
(Duszkiewicz 2019, Brzosko 2015, Hagena 2016 review) or PMC article pages through the page-reading tool (others, as tagged).
No email was sent to any service. Rows added: F1458 to F1487. Mappings to the model are MINE.

Short answer. Across slice, in vivo LTP and behaviour, salience does not nudge persistence by a few percent: it decides
whether a weak change persists at all. Where a ratio can be read, it is about 2x (1.86 to 2.03, F1485). With D1/D5 blocked,
late LTP and 6 h memory are lost (F1459, F1463), so the baseline 0.30 already assumes ordinary dopamine tone.

## 1. Effect on persistence / share of LTP that becomes late-LTP

| finding | number | id | tag |
|---|---|---|---|
| D2-type antagonist at tetanus: LTP falls from control about 4 h, baseline by 7 to 8 h | 4 h; 7-8 h | F1458 | ABSTRACT-ONLY |
| D1 antagonist SCH23390 during tetanus prevents late LTP (> 1-2 h); given right after tetanus: no effect over 3 h | 1-2 h | F1459 | ABSTRACT-ONLY |
| D1/D5 agonist alone: slow potentiation > 6 h, protein-synthesis dependent, occludes 3-train late-LTP | > 6 h | F1460 | ABSTRACT-ONLY |
| D1/D5-LTP needs NMDAR co-activation; DA and NMDA must coincide in a common pool of neurons | qualitative | F1461, F1462 | ABSTRACT-ONLY |
| LC-TH axon stimulation doubles theta-burst LTP at 45 min (29% vs 59%), D1/D5-dependent | 2.03x DERIVED | F1312, F1485 | VERIFIED (earlier) |
| Freely moving CA1: SCH23390 stops LTP beyond about 3 h (n 14); agonist turns weak HFS into LTP > 4 h (n 7); novel empty holeboard turns STP into LTP, blocked by SCH23390 | 3 h; > 4 h | F1465 | VERIFIED (magnitudes in figures not read) |
| DG: water reward or foot shock reinforces LTP; efficacy ends about 1 h after tetanus; propranolol blocks | 1 h | F1466 | ABSTRACT-ONLY |
| DG: BLA stimulation 5 or 15 min after weak tetanus: LTP to 8 h (n 11) instead of decay in 4 to 8 h (n 18) | see section 2 | F1467 | VERIFIED |
| DG: novelty 15 or 30 min before weak tetanus: early to late LTP; 60 min before: none | 15-30 min | F1469 | ABSTRACT-ONLY |
| Retroactive DA on STDP (CA1 slice): DA within 1 min after pairing turns t-LTD into t-LTP 169 +- 16% (n 6); 10 min: 94 +- 9% (n 12); 30 min: no effect (59 +- 12%, n 6) | minutes | F1480 | VERIFIED |
| Field share at reward: LC opto 1.86x (F1307); reward-end fields 1.92x (F1309) | about 1.9x DERIVED | F1485 | VERIFIED inputs |
| Reference for protocol strength (not salience): DG stable LTP 1 of 6 (20T) vs 8 of 12 (50T) | 17% vs 67% | F1421 | VERIFIED (earlier) |

No source gives the share of individual potentiated synapses that become persistent with versus without a salient event.
That number is NOT FOUND. The single-spine share (about 25%, F1410) was measured without neuromodulator manipulation.

## 2. Behavioural tagging success rates and time windows

| task / prep | works | fails | id | tag |
|---|---|---|---|---|
| Inhibitory avoidance (Moncada and Viola 2007) | novelty 1 h before; 15 min after (strong), 1 h after (moderate) | 30 min or 2 h before; 0 min or 2 h after; familiar arena | F1417, F1418 | VERIFIED (earlier) |
| Spatial object recognition (Ballarini 2009) | 1 h before; 15 min to 2 h after | 2 h or 4 h before; 0 min or 4 h after; familiar | F1471 | VERIFIED |
| Weak contextual fear (Ballarini 2009) | novel open field 1 h before (n 13) | familiar | F1471 | VERIFIED |
| Everyday place memory (Wang 2010) | 30 min after; 1 h before (even under SCH23390 at encoding) | 6 h after; familiar | F1419, F1473 | VERIFIED |
| Share of rats with the good-poor-rescued pattern (Wang 2010) | 14 of 16 (87.5% DERIVED) | | F1473 | VERIFIED |
| LC-TH stimulation 30 min after weak encoding (Takeuchi 2016) | 24 h memory 52.2% (chance 20%) | | F1313 | VERIFIED (earlier) |
| BLA stimulation, DG LTP (Frey 2001) | 5 to 30 min before (decaying); 5 and 15 min after | simultaneous | F1467 | VERIFIED |
| Reward or shock, DG LTP (Seidenbecher 1997) | up to about 1 h after | later | F1466 | ABSTRACT-ONLY |

Behavioural tagging is close to all-or-none in these designs: weak training alone gives no 24 h memory, the paired novelty
gives clear memory. Memory scores are mostly in figures only (Moncada latencies, Ballarini percentages: NOT read).

Two limits on the effect:
- Specificity. A novel open field 1 h before the first of two object tasks 3 h apart rescued only the first (F1472). Novelty
  that engages the hippocampus does not rescue an insular-cortex taste memory, and the reverse (F1472).
- Too much salience harms. Unrestricted novelty from 2 min after weak DG LTP reversed it; 1 min of novelty prolonged it
  (F1468). A strong foot shock 5 min after water-maze training cut long-term memory (F1475). Emotional effects depend on
  intensity, duration and controllability (F1484, review).

## 3. Dopamine / noradrenaline dependence (blockers)

- D1/D5 is the common gate for novelty and LC effects in CA1 and in hippocampus-dependent behaviour: SCH23390 blocks
  behavioural tagging (F1417, F1419), LC-TH effects (F1311 to F1313), LC-dopamine SOR (F1474: index -0.11 vs 0.48 saline),
  novelty LTP in vivo (F1465), late LTP in slices (F1459). Propranolol does not block the LC effect in mice (F1313, F1474).
- D1/D5 is needed at encoding, not afterwards: SCH23390 before one-trial encoding blocks 6 h memory (trial-2 path 112% of
  trial 1 vs about 60% vehicle), while the same drug 15 min after encoding has no effect (F1463). Same in slices (F1459).
- Noradrenaline (beta-AR) is the gate in DG: novelty reinforcement (F1469), reward and shock reinforcement (F1466) and BLA
  reinforcement (F1467: propranolol and atropine block, SCH23390 does not; route through LC and medial septum, F1470).
- Arousal and fear act through the BLA, which modulates consolidation via noradrenaline and acetylcholine (F1483, review;
  F1467, F1470).
- Source of hippocampal dopamine: mostly LC-TH axons, denser than VTA (F1474: LC lesion cut tissue DA 72.7%; F1481,
  opinion). Hippocampal novelty signals reach VTA by the subiculum-accumbens-pallidum loop (F1482, review).

## 4. Cell-wide vs branch-local

- The signal is broad. LC-TH release is described as global within the hippocampus and as strengthening unrelated memories
  that fall in the grace period (F1481, an opinion, not a measurement). Behavioural tagging rescues an unrelated weak memory
  encoded up to 1 h earlier or 2 h later (F1471), so the effect is not limited to synapses active at the salient moment.
- The capture is not broad. Only tagged synapses gain persistence, and late-LTP needs DA and NMDA activity in the same neurons
  (F1462). At single spines, capture is branch-biased: barely detectable 70 um away on the same branch and absent on a sister
  branch (F1409); spines compete for limited PRPs (F1410).
- No hippocampal study was found that varied dopamine on one branch and measured capture on another. Branch-local versus
  cell-wide action of the neuromodulator itself: NOT FOUND.

## 5. CA3 data

- LC to CA3 (not to CA1 or DG) is needed during encoding for one-trial novel-context learning (Wagatsuma 2018: F(1,12) =
  6.543, P < 0.05; DG and CA1 terminals no effect). Silencing made CA3 place fields more variable. A D1-like antagonist in CA3
  blocked learning; propranolol did not (supplement, numbers NOT read) (F1476).
- Mossy fibre to CA3, freely moving rats: novelty-facilitated LTP and LTD need beta-AR; isoproterenol turns STP into LTP
  (F1477); persistent MF-CA3 plasticity needs D1/D5, not D2/D3 (F1478).
- Review: beta-AR sensitivity DG > CA3 > CA1; beta-AR activation strengthens weak potentiation at MF-CA3 and AC-CA3 in vivo;
  strong CA3 LTP is resistant to beta-AR (F1479; the primary AC-CA3 study was NOT read).
- AC-CA3 LTP in vivo has an anisomycin-sensitive late phase from about 30 min (F1428, earlier).
- CA3 rates do not change with novelty (F0243, F0425), so the salience effect in CA3 would act on plasticity, not on firing.
- A capture probability or late-LTP share at CA3 recurrent synapses with versus without salience: NOT FOUND.

## What this means for the model (MINE)

1. Multiplier (F1486). On a salient event, multiply the capture probability of potentiations in the window by 2.0
   (central), range 1.5 to 3.0: p_capture 0.30 becomes 0.60 (range 0.45 to 0.90, capped at 1.0). Basis: the three ratios
   that can be read, 2.03, 1.92 and 1.86 (F1485), and the near all-or-none behavioural tagging (F1417 to F1419, F1471), which
   argues for the upper half of the range for strong novelty. With D1/D5 blocked the data give persistence near 0 (F1459,
   F1463), so a salience-free state below the 0.30 baseline is defensible but not needed now.
2. Window (F1487). Apply the multiplier to tagged potentiations from about 1 h before to about 1 to 2 h after the salient
   event. Effective points: 1 h before, 15 min to 2 h after (F1417, F1418, F1471); 30 min after (F1419); fails at 2 h or
   more before and 4 to 6 h after (F1471, F1419). The event's own potentiations count only if the signal is present at
   encoding (F1463). The window fits inside our tag window (about 2 h before to 1.5 h after, F1431); it stays within one
   lived day.
3. Scope. Make the salience signal region-wide in CA3 (all cells, F1476, F1481) but let it act only on synapses that carry
   a tag, keeping the per-cell or per-branch PRP competition we already plan (F1409, F1410). Do not make the neuromodulator
   itself branch-local: no data for it.
4. Risk. A 2x to 3x multiplier over a 2 to 3 h window keeps every potentiation of that period, including weak incidental
   ones. With a 20% floor and tau 42 d, a salient day then leaves many more persistent weights, raising overlap between cores
   and pulling recall towards that day (over-consolidation, loss of specificity). The data also show limits we should copy:
   rescue is window-bound and structure-bound (F1472), too much novelty erases (F1468), strong stress impairs (F1475). Use
   the central 2.0, cap p at 1.0, tie the multiplier to discrete salient events (not to running novelty), and add a check in
   the next study that core overlap and wrong-core recall do not rise on salient days.

Gaps: CA3 recurrent salience data (NOT FOUND); magnitudes inside figures for Moncada, Ballarini, Lemon, Wagatsuma (not read);
Li 2003 window length (abstract only).
