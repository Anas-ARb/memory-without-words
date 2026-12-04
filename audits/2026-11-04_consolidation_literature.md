# Consolidation literature: synaptic tagging and capture, late-LTP, lasting spines (2026-11-04)

Literature only. No simulation was run and no code was changed. Roadmap item: "memory lasts 6 days".

Method: fact library grepped first (facts/facts.csv, papers/INDEX.md). Existing rows used: F0231, F0612 (Frey
and Morris 1997, tag decays in under 3 h, ABSTRACT-ONLY), F1311 to F1313 (Takeuchi 2016 LC dopamine), F0401
(BTSP timescale seconds), F1241 (model tau_forget 6 days), F0343 (PP-CA3 associative LTP). Searches through
Europe PMC REST (search, EXT_ID lookups) and PubMed efetch; full text from PMC efetch JATS or the PMC article HTML
page. No email was sent to any service. New rows F1405 to F1432 added to facts.csv today.

Full text could not be read for: Frey and Morris 1997 (Nature, PMID 9020359, not in PMC), Frey and Morris 1998
(PMID 9704995), Redondo and Morris 2011 review (PMID 21170072, not in PMC), Abraham 2003 review (PMC1693170 is a
scanned PDF the server would not serve). These are ABSTRACT-ONLY. Attardo 2015: the PMC XML has Methods and
Extended Data only, so its numbers are ABSTRACT-ONLY.

Tags: VERIFIED = read in full text at the location given; ABSTRACT-ONLY; DERIVED = our arithmetic; MINE = my
mapping to the model, not from any paper.

## (a) Capture time window

| finding | number | fact | tag |
|---|---|---|---|
| Tag lifetime, slice CA1 | decays in under 3 h | F0231, F0612 | ABSTRACT-ONLY |
| Weak before strong, slice | weak 5 min or 1 h before strong: captured; 2 h and 4 h: weaker or none | F1405 | ABSTRACT-ONLY |
| Tag and PRP half-life | several minutes up to a few hours; LFS 5 min after weak induction resets the tag | F1406 | ABSTRACT-ONLY |
| Single spine, PRP side (strong first) | capture only if the weak spine is hit within 90 min after the strong one | F1408 (Results) | VERIFIED |
| Single spine, tag side (weak first) | full capture at 90 min, none at 3 h; tag lifetime about 120 min, PRP about 90 min | F1408 (Results) | VERIFIED |
| Spatial reach | barely any capture at 70 um on the same branch; none at 50 um or more on a sister branch | F1409 | VERIFIED |
| Slice, strong then weak 20 min later | weak path keeps late-LTP for 10 h | F1416 | VERIFIED |
| In vivo (urethane) CA1 | weak 30 min before strong: rescued LTP stable at 4 to 5 h | F1415 | VERIFIED |
| Behavioural tagging, novelty before | 1 h before: works; 30 min or 2 h before: does not | F1417 | VERIFIED |
| Behavioural tagging, novelty after | 15 min after: works; 1 h after: moderate; 0 min or 2 h after: none | F1418 | VERIFIED |
| Everyday place memory | novelty 30 min after encoding works; 6 h after does not | F1419 | VERIFIED |
| LC dopamine after encoding | post-encoding LC-TH stimulation gives 24 h memory, D1/D5-dependent | F1311 to F1313 | VERIFIED (earlier) |

Summary: the window is about 1 to 2 h on each side of the strong event, asymmetric (a tag set first lasts a bit
longer, about 2 h, than the PRPs made first, about 1.5 h). Nothing is captured across 3 h or more in any study read.

## (b) What makes a change last

- Protein synthesis at or near induction. Anisomycin or cycloheximide block late-LTP and late spine growth, not
  early LTP: Bosch 2014 Phase III (over 60 min) only (F1413, VERIFIED); Shires 2012 in vivo, LTP under anisomycin
  lasts about 3 h (F1414, VERIFIED); Govindarajan 2011 (F1408). In CA3 in vivo, translation blockers stop AC-CA3
  LTP from about 30 min on (F1428, VERIFIED).
- A tag at the synapse plus PRPs made by a strong event in the same cell, near on the same branch (F1408, F1409).
  PRPs are shared between LTP and LTD (cross-tagging, F1407, ABSTRACT-ONLY).
- Dopamine or novelty. D1/D5 block stops novelty-driven capture (F1417, F1419, VERIFIED) and LC-TH dopamine
  (F1311 to F1313). Familiar arenas do not work (F1417).
- Strong, repeated or spaced induction. In vivo dentate: stable LTP in 0 of 6 animals (5 trains), 1 of 6 (20
  trains), 3 of 6 (20 trains spaced 10 min), 8 of 12 (50 trains) (F1421, VERIFIED). Small spines consolidate far
  more than large ones (55% vs 5%, F1412, VERIFIED).
- Sleep. 5 h of sleep deprivation stops capture at weak synapses, which then decay within 2 h; strong-input LTP
  is spared (F1420, VERIFIED).
- Competition. Spines on one branch compete for limited PRPs (F1410, VERIFIED).

## (c) Share that consolidates vs reverts

| measure | share | fact | tag |
|---|---|---|---|
| Stimulated single spines with enlargement lasting at least 100 min | 30% | F1412 | VERIFIED |
| Long-lasting enlargement, small vs large spines | 55% vs 5% | F1412 | VERIFIED |
| Stimulated spines expressing L-LTP (multi-spine, branch) | about 25% | F1410 | VERIFIED |
| In vivo DG, robust LTP (at least 15% at 1 h) that became stable | 12 of 21 = 57% | F1423, F1432 | VERIFIED; share DERIVED |
| Same, weak protocol (5 trains) | 0 of 6 | F1421 | VERIFIED |
| Motor cortex learning: spines keeping the AS-PaRac1 label 24 h | "majority" kept potentiation at least 48 h; no percent given | F1427 | VERIFIED (qualitative) |

No study read gives a share of potentiated synapses that stay enlarged for days in hippocampus in vivo: NOT FOUND.
The days-scale numbers are field-level (DG, F1421) or whole-spine turnover (CA1, F1426).

## (d) Decay: consolidated vs unconsolidated

Unconsolidated (early-LTP, uncaptured):
- Slice: weak early-LTP lasts under about 3 h (F0231); 25% at 2 h, gone by 6 to 10 h (F1416, VERIFIED).
- Single spines: E-LTP spines stable 120 min, then revert 120 to 180 min (F1411, VERIFIED).
- In vivo urethane CA1: weak tetanus, decays in about 3 h (F1414, VERIFIED).
- In vivo awake DG, decremental LTP: tau 0.7 d (5 trains, gone in 48 h), 1.0 d (20 trains), 3.3 d (spaced, the
  ones that failed), 32 d (50 trains with short test periods) (F1422, VERIFIED). Fit: y = y0 + a exp(-t/tau) from
  day 1.

Consolidated:
- In vivo DG stable LTP: asymptote 21 +- 3% (vs 0.4 +- 1% for decremental, matched 30% start); kept 42 to 119 d;
  one animal 369 d with tau 127 d to a floor of 10%; lateral path tau 42 d to 24% (F1423, VERIFIED). So
  consolidated LTP is a slow decay to a nonzero floor, not a plain exponential to zero.
- Loss of consolidated LTP is caused by experience: enriched environment from day 14 reverses it; at about 90 d
  it no longer does (F1424, VERIFIED). The literature points to interference, not passive decay.
- CA1 spines in vivo: one population, mean lifetime about 1 to 2 weeks, near full turnover in 2 to 3 times that
  (F1426, ABSTRACT-ONLY). Stable spines keep a steady volume over 21 to 46 d (Extended Data, same row).
- Review: decremental LTP lasts hours to weeks, stable LTP months (F1425, ABSTRACT-ONLY).

## (e) CA3-specific data

- AC-CA3 (the recurrent pathway) and MF-CA3 LTP in freely moving rats last over 24 h. At AC-CA3, translation
  blockers spare early LTP and stop it from about 30 min; at MF-CA3 they stop early and late (F1428, VERIFIED).
  Recordings ended at 24 h.
- MPP-CA3 LTP in awake young rats lasted 7 days (at least 7 to 8 d); aged rats 3 days (F1429, VERIFIED). This is
  perforant path to CA3, not CA3 to CA3.
- MF-CA3 population spike potentiation with maze learning, stable after day 4 (F1430, ABSTRACT-ONLY).
- PP-CA3 LTP is associative with MF input (F0343, ABSTRACT-ONLY, earlier row).
- Synaptic tagging and capture tested at CA3 recurrent or MF synapses: NOT FOUND. The nearest is CA3 Schaffer
  input to CA2 (Benoy 2022, PMID 38596711, serotonin cross-tagging; slice; not added as a row). CA3 recurrent LTP
  followed in vivo for days: NOT FOUND. Spine imaging in CA3 in vivo: NOT FOUND in this search.

## What this means for the model

Model now (F1241, MODEL-ASSUMPTION): every set-3 (CA3 to CA3) change and every set-4 iLTD change decays toward its
start with one exponential, tau_forget 6 days; exposures are once per lived day for 4 days; potentiation is
plateau-gated (BTSP-like).

1. One tau for all changes does not match the data (MINE). The data show two populations: uncaptured changes
   that vanish in hours (slice, F1411, F1416) to about 1 day (in vivo DG, tau 0.7 to 1.0 d, F1422), and captured
   changes that hold a floor for weeks to months (tau 42 to 127 d, F1423). A 6 d tau is slower than every
   unconsolidated value except one odd protocol (32 d), and much faster than consolidated LTP. Arithmetic (DERIVED):
   after 1 day, tau 6 d leaves exp(-1/6) = 0.85 of a change, tau 1 d leaves exp(-1) = 0.37; after 4 days, 0.51 vs
   0.018.
2. Which changes should be exempt (MINE): set-3 potentiation that was tagged and captured, meaning the synapse
   was potentiated within the capture window of a PRP event in the same postsynaptic cell. Give these a floor
   (no decay toward start), or a slow tau of at least 42 d to a floor, per F1423. Their loss should come from
   interference (later depression from new learning, F1424), not from the clock. Uncaptured changes keep a fast
   decay.
3. Capture window relative to a plateau (MINE, F1431): treat the plateau as the strong event (PRP source). A
   synapse potentiated or tagged up to about 2 h before or about 1.5 h after a plateau in the same cell can be
   captured (F1408); none past 3 h (F0231, F1405). In game time this window is far shorter than the 1 day between
   exposures, so capture can only link changes within one lived day, never across days. Novelty or dopamine
   (F1417, F1419, F1311 to F1313) makes the PRP event; a familiar place does not (F1417), which fits a stronger
   first-day effect. Branch locality (F1409) is below the model's resolution: whole cell is the unit, an
   assumption.
4. Plausible consolidated share (MINE, F1432): 25 to 60% of potentiated synapses per strong event, central 30%
   (F1410 25%, F1412 30%, F1423 57% for strong protocols, 0% for weak ones, F1421). With 4 daily exposures, a
   synapse re-potentiated each day gets four chances: at 30% each, 1 - 0.7^4 = 0.76 by day 4 (DERIVED, assumes
   independent chances). Since all set-3 potentiation is plateau-gated, every change has a PRP source at
   induction; the share should come from competition per cell for PRPs (F1410), novelty (F1417) and change size
   (small spines consolidate more, F1412), not a fixed coin.
5. Decay constants for the unconsolidated remainder (MINE): hours to 1 day. In vivo, awake, the best match is tau
   0.7 to 1.0 d (F1422, DG); slice and spine data suggest about 2 to 3 h (F1411, F1414). Within one lived day the
   hours-scale value matters only if recall is tested the same day; across days, tau about 1 d makes uncaptured
   changes nearly gone by the next exposure (0.37 left after 1 d).
6. Set-4 iLTD: no data on tagging, capture or days-scale persistence of inhibitory plasticity were found in this
   search (NOT FOUND). Cross-tagging (F1407) is excitatory LTD. Keep the present decay for set 4 until a source is
   found, and say so in DEVIATIONS (to be done by the main session).
7. Sleep (F1420): if the model has sleep between lived days, capture of weak changes could need it. Open.
8. "Memory lasts 6 days" (roadmap): the only CA3 in vivo days-scale number is MPP-CA3 LTP lasting 7 days in young
   rats (F1429), a population average that mixes captured and uncaptured changes. A two-population rule (fast
   loss of the uncaptured part, a floor for the captured part) would give a memory that lasts well past 6 days
   while most single changes fade within a day, which is what the DG and spine data show. Whole-spine turnover in
   CA1 (lifetime about 1 to 2 weeks, F1426) sets an upper limit of weeks for hippocampal storage if CA3 behaves like
   CA1 (an assumption; no CA3 data found).

## Sources read (full text unless marked)

- Frey U, Morris RG 1997 Nature 385:533. PMID 9020359. ABSTRACT-ONLY.
- Frey U, Morris RG 1998 Neuropharmacology 37:545. PMID 9704995. ABSTRACT-ONLY.
- Frey U, Morris RG 1998 Trends Neurosci 21:181. PMID 9610879. ABSTRACT-ONLY (no number used).
- Redondo RL, Morris RG 2011 Nat Rev Neurosci 12:17. PMID 21170072. ABSTRACT-ONLY (no number used).
- Sajikumar S, Frey JU 2004 Neuroscience 129:503 (PMID 15501607) and Neurobiol Learn Mem 82:12 (PMID 15183167).
  ABSTRACT-ONLY.
- Govindarajan A et al. 2011 Neuron 69:132. PMC3032443.
- Matsuzaki M et al. 2004 Nature 429:761. PMC4158816 (author manuscript HTML).
- Bosch M et al. 2014 Neuron 82:444. PMC4281348.
- Shires KL et al. 2012 Nat Commun 3:1246. PMC3705498.
- Redondo RL et al. 2010 J Neurosci 30:4981. PMC6632790 (HTML).
- Moncada D, Viola H 2007 J Neurosci 27:7476. PMC6672624 (HTML).
- Wang SH, Redondo RL, Morris RG 2010 PNAS 107:19537. PMC2984182 (HTML).
- Vecsey CG, Huang T, Abel T 2018 Neurobiol Learn Mem 154:136. PMC6454544.
- Abraham WC et al. 2002 J Neurosci 22:9626. PMC6758050 (HTML).
- Abraham WC 2003 Phil Trans R Soc B 358:735. PMC1693170. ABSTRACT-ONLY.
- Attardo A et al. 2015 Nature 523:592. PMC4648621. ABSTRACT-ONLY plus Extended Data legends.
- Hayashi-Takagi A et al. 2015 Nature 525:333. PMC4634641.
- Hagena H, Manahan-Vaughan D 2013 Front Integr Neurosci 7:10. PMC3585440.
- Dieguez D, Barea-Rodriguez EJ 2004 Synapse 52:53. PMC1913478 (author manuscript HTML).
- Mitsuno K et al. 1994 Physiol Behav 55:633. PMID 8190787. ABSTRACT-ONLY.
- Takeuchi T et al. 2016 Nature 537:357 (earlier rows F1311 to F1313).
