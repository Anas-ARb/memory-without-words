# Branch count, capture-driven clustering, CA3 recurrent clustering data (2026-11-05)

Literature only. No simulation run, no model code changed. Fact ids F1488 to F1517 added today (append only). Earlier rows
reused are cited, not duplicated (F0119 to F0123, F0271, F0351, F1319, F1331 to F1334, F1408 to F1410, F1433 to F1457).
Searches: Europe PMC REST (search, core, fullTextXML, supplementaryFiles), NCBI efetch (PMC JATS), NeuroMorpho.org API
(neuron/select and public CNG SWC files). No email parameter was sent to any service. Tags: VERIFIED (full text read, place
given), ABSTRACT-ONLY, DERIVED (arithmetic shown), NOT VERIFIED, NOT FOUND. MINE marks my mapping onto the model.

Two scratch scripts (not in the repo, not simulations): morph.py counts tips, branch points and segment lengths in the SWC
files; occ.py does exact multinomial occupancy arithmetic. Both are in the session scratchpad only.

## (1) CA3 pyramidal dendritic morphology for a branch count

### Lengths and laminar shares

| Quantity | Value | Fact, tag |
|---|---|---|
| Total dendritic length (slice fills, n 20) | 9,300 um near DG to 15,800 um near CA2 | F1488 ABSTRACT-ONLY (Ishizuka 1995) |
| Laminar share of length | SO 42 to 51%, SR about 34%; SLM from none (cells inside the DG limbs) to about the SR share (distal CA3) | F1488 ABSTRACT-ONLY |
| CA3b apical / basal length (n 8) | 6,332 +- 1,029 / 5,062 +- 1,397 um | F1489 ABSTRACT-ONLY (Henze 1996) |
| In vivo fills | CA3a 19.8, CA3b 19.1, ventral 26.8, CA3c 10.4 mm; half the cells have more than one main apical | F1490 ABSTRACT-ONLY (Turner 1995) |
| Electrotonic length | basal and oblique 0.2 to 0.3 lambda, tufts 0.4 to 0.7; steady-state tip efficacy > 93% (basal, oblique) | F1491 ABSTRACT-ONLY (Major 1994) |
| Whole-cell electrotonic length in vivo | 0.30 to 0.45 lambda | F1490 ABSTRACT-ONLY |
| Transient attenuation | up to 95% for fast EPSPs; length constants 195 um (apical), 147 um (basal) | F1489 ABSTRACT-ONLY |

Branch numbers are measured in Ishizuka 1995 but are not in the abstract, and the full text is paywalled. I therefore counted
them from the same cells, which are public on NeuroMorpho.org (Amaral archive, reference PMID 8576427):

| Archive (cells) | n | Total length (um) | Apical tips | Basal tips | Total tips | Terminal segment median | Fact, tag |
|---|---|---|---|---|---|---|---|
| Amaral (Ishizuka 1995, adult slice) | 24 | 13,191 +- 3,145 | 42 +- 11 | 41 +- 10 | 83 +- 16 (58 to 110) | 103 um apical, 114 um basal; >= 50 um in 90 to 94% | F1492 DERIVED |
| Turner (in vivo fills) | 16 | 18,581 +- 8,885 | 40 +- 16 | 43 +- 20 | 82 +- 28 | 132 / 148 um | F1493 DERIVED |
| Jonas (Guzman 2016, P15 to 24 slices) | 13 | 6,940 +- 1,695 | 35 +- 8 | 24 +- 9 | 59 +- 14 | 53 / 71 um | F1494 DERIVED (cut branches, lower bound) |

Check: the Amaral mean length (13,191 um) falls inside the Ishizuka abstract range (9,300 to 15,800), so the archive matches
the paper. Primary stems: apical 2 +- 1, basal 4 +- 1 (F1492).

### Where recurrent synapses land

- CA3 axon collaterals innervate SO and SR of CA3 (and CA1); boutons about every 7 um (F1496 ABSTRACT-ONLY, Ishizuka 1990).
  One in vivo CA3c axon: about 40,000 boutons, 27.6% of the collaterals recurrent within CA3, terminals randomly placed
  (F1497 ABSTRACT-ONLY, Wittner 2007, n 1).
- Paired recordings: CA3-CA3 putative contacts on basal dendrites 9 of 17 (53%), apical 8 of 17 (47%) (F1495 VERIFIED, Guzman
  2016 p. 1117, Fig. 3C). 1 contact per connection in 58%, 2 in 42% (F0123, F1319).
- About 12,000 recurrent synapses per cell (F0271 VERIFIED via Treves and Rolls 1992 quoting Amaral 1990). No per-stratum
  synapse count was found; Megias 2001 (CA1, about 30,000 excitatory synapses, F0586) is the only whole-cell census on file.
- Spine density for CA3: NOT FOUND as a measured number in this pass (Major 1994 counted spines; full text not retrievable).
  DERIVED lower bound for recurrent synapse density: 12,000 / ((0.76 to 0.85) x 13,191 um) = 1.07 to 1.20 per um of SO+SR
  dendrite (F1498).

### Recurrent-receiving branches per cell (DERIVED, F1498)

- SO holds the basal tree: 41 tips. SR holds the oblique and proximal apical part; SWC files carry no stratum labels, so I
  assume half to all of the 42 apical tips end in SR (distal CA3 cells put a share into SLM, F1488).
- Terminal branches available to recurrent input: 41 + 21 to 42 = 62 to 83 per cell.
- Recurrent synapses per terminal unit: 12,000 / 62 to 83 = 145 to 195 (upper bound, since all parent-segment length is
  assigned to the tips).

### Are these branches independent units?

- Polsky 2004: inputs on the same thin branch sum sigmoidally, inputs on different branches sum linearly (F1499 ABSTRACT-ONLY,
  neocortex). Branco and Hausser 2010: the single branch as the unit of integration, plasticity and local translation
  (F1500 ABSTRACT-ONLY). CA3 specific: hyperpolarising one segment blocks NMDA spikes and LTP on that branch only (F1501
  ABSTRACT-ONLY, Brandalise 2022); CA3 dendrites act as independent units in vivo (F1452).
- Length: CA3 terminal segments have a median of about 100 to 150 um, and 83 to 94% are >= 50 um (F1492, F1493). That is
  longer than a 20 um cluster (F1448) and longer than the single-spine capture range, which barely reaches 70 um and does not
  cross to a sister branch (F1409). So a terminal branch can hold a capture domain of its own.
- Electrotonic length 0.2 to 0.3 lambda for basal and oblique dendrites (F1491) means steady-state voltage spreads well, so
  slow signals are shared across the tree. Branch independence for NMDA spikes comes from local input impedance and Mg
  unblock, not from steady-state isolation. So the independence claim rests on Polsky (cortex) and Brandalise (CA3), not on
  cable length. A sister pair sharing a short parent can be partly coupled: Weber 2016 found different spike strengths in
  sister branches (F1511 context, CA1).

Recommended count (MINE): about 64 functional recurrent branches per cell (range 60 to 80): about 40 basal in SO plus about
24 obliques and SR terminals. This is what the anatomy supports. See "What this means" for why a reduced model may still use
fewer, and what that costs.

## (2) Models linking tagging and capture (or local PRPs) to clustering

### Kastellakis, Silva and Poirazi 2016 (verified from the full text and supplement)

What the model assumes:
- 400 excitatory cells (and 100 inhibitory), each with 20 dendritic subunits. A branch is one compartment with no spatial
  extent (F1502 VERIFIED, Table S2).
- Branch spike when branch depolarisation (EPSPs of 4 mV each, tau 20 ms, plus a 30 mV bAP) exceeds 30 mV; the branch then
  jumps to 50 mV (F1502 VERIFIED, Table S1).
- Synaptic Ca from NMDA-like voltage dependence sets tag sign and size (calcium control). The tag decays with tau 1 h
  (F1503 VERIFIED).
- PRPs are all-or-none. Local mode: a branch makes PRPs when its total Ca exceeds P_dend = 2.0, and only that branch can use
  them. Somatic mode: summed Ca > P_soma = 18.0 makes PRPs for all branches. PRP time course is alpha-like (somatic: 20 min
  onset, 30 min constant as printed; the dendritic constants are garbled in the extraction: NOT VERIFIED). Consolidation
  rate 6.7 min; weights clipped to [0, 1]; synaptic scaling tau 7 days (F1503 VERIFIED).
- No capture radius. The branch is the PRP domain: in local mode, PRPs reach every synapse on the branch and nothing beyond.
- Input placement is random and fixed. Each memory uses 6 input neurons (30 Hz, 4 s) and 12,800 plastic synapses on
  random branches. That is 12,800 / (400 x 20) = 1.6 synapses per branch per memory, 32 per cell (F1504 VERIFIED +
  DERIVED). No rewiring and no new synapses.

What came out:
- Number of exposures: one encoding of 4 s, recall at 24 h; pairs of memories 1 to 24 h apart (F1504).
- Potentiated synapses (w > 0.7) per branch: local 3.9 +- 0.9, somatic and S&L 2.8 +- 1.0. Per neuron: somatic 32.4, local
  10.9, S&L 17.4. Local mode potentiates groups of >= 3 (F1505 VERIFIED; extends F1447).
- Pairing window: weak memory rescued from -5 to +2 h with excitability change, -2 to +2 h without (F1506 VERIFIED).
- Dendritic spikes matter: without them, afferent synapses must rise 2.36-fold to get the same engram (F1506 VERIFIED).

So did clustering come from capture alone? No (MINE, from the methods). In local mode the "clusters" are the synapses that
random placement already put on a branch which got enough coincident Ca, through summed EPSPs or a branch spike, to cross
the branch PRP threshold. Two branch-local thresholds therefore act together: the Ca threshold for PRP production, which
needs coactivity on that branch, and the dendritic spike threshold that boosts Ca. Capture then consolidates the tagged
synapses on those branches. Nothing moves synapses, so the cluster size cannot exceed what random placement put there; 3.9
per branch is close to the tail of a 1.6-per-branch random draw for a memory's inputs. Somatic mode with no branch
threshold gives 2.8, which is not clearly clustered.

### Other models

| Model | Capture or local rule | Clustering result | Exposures / window | Fact, tag |
|---|---|---|---|---|
| O'Donnell and Sejnowski 2014 | PRPs confined to the dendrite where made; chance two synapses share one: p = c_dend + (1 - c_dend)/d; d 10 to 50 | clustering is an input (c_dend imposed), not an outcome; selective consolidation needs c_dend high and many dendrites | 1 weak + 1 strong pattern; tag and PRP tau 30 min (about 90 min window); LTP about 40% | F1507 VERIFIED |
| Sehgal et al. 2025 (Kastellakis-derived) | p_LTP = 0.29 + X_dend x N_s/2: a branch that already holds potentiated synapses tags new ones more often; branch excitability +10% | memories 5 h apart share branches with >= 3 potentiated per memory; 7 days apart do not | 2 encodings, 4 s at 35 Hz, 5 h / 2 d / 7 d apart | F1508 VERIFIED |
| Limbacher and Legenstein 2020 | dendritic-spike-gated plasticity + stochastic rewiring, cap 20 synapses per branch | most of 12 branches carry one assembly; 5 to 8 of 8 assemblies clustered | 17 min, about 2,040 activations (about 255 per assembly) | F1510 VERIFIED (+ DERIVED count) |
| Legenstein and Maass 2011 | branch-strength potentiation, winner-take-all across branches | one branch per pattern | many presentations | F1445 (earlier) |
| Bono and Clopath 2017 | voltage-based rule, NMDA spikes give distal LTP | clustering imposed by hand, then compared to distributed | 15 x 5 pairings | full text read; no fact row (context only) |
| Govindarajan 2006 hypothesis | local translation + STC within a branch | proposed, no model | n/a | F1512 ABSTRACT-ONLY |

Experimental anchors:
- Single-spine STC: capture < 70 um on one branch, none on a sister branch (F1409); tag about 120 min, PRP about 90 min
  (F1408); L-LTP only when 12 or more spines are stimulated (F1410).
- PRP competition is winner-take-all among recently potentiated inputs (F1513 ABSTRACT-ONLY, Sajikumar 2014).
- Cooperative LTP of 4 clustered spines within 3 to 6 um at distal sites, 139 +- 10%, with no dendritic spike; none
  proximally (F1511 VERIFIED, Weber 2016, CA1).
- Branch-strength potentiation (F1451 ABSTRACT-ONLY, Losonczy 2008).
- Clustered spine addition in vivo within 5 um, put on the same segments for memories 5 h apart (F1509 VERIFIED, RSC).

Answer to (2): every model on file that ends with clustered potentiation relies on (a) placement that is already
correlated (O'Donnell: imposed; Kastellakis: the random-draw tail), or (b) a branch-local threshold or bias (Kastellakis:
branch PRP threshold plus branch spikes; Sehgal: p_LTP rises with potentiated neighbours), or (c) structural rewiring
(Limbacher; Poirazi and Mel F1454). None gets clustering from capture alone with fixed random placement.

## (3) Are CA3 recurrent assembly synapses clustered on branches?

NOT FOUND for CA3-CA3 recurrent synapses, in vivo or in slices. Searched Europe PMC titles and abstracts for CA3 plus
spine or synapse plus cluster, coactive, synchronised or dendritic segment, 2012 to 2026, and checked the 2019 and 2026
reviews (F1448, Sung 2026 PMC12980114). No "Kim 2023" CA3 clustering paper and no Makara 2020 paper was found. Nearest
evidence:
- CA3 to CA1, in vivo: new CA3-engram to CA1-engram synapses form next to existing ones, so they cluster after fear learning
  (F1514 ABSTRACT-ONLY, Lee 2023). Spines that respond to CA3 input sit closer together, but the authors say these are not
  anatomical clusters (F1515 VERIFIED, Rais and Wiegert 2026).
- CA3 single cells: one CA3 axon makes 1 or 2 contacts per target (F0123), so a single presynaptic cell cannot form a
  cluster. Distributed input over 50 to 80 um was nonlinear in 5 of 11 dendrites (F1332). Unitary input never gave an NMDA
  spike; bulk input did (F1434).
- Hippocampal slice cultures (developing): neighbours < 16 um are more often coactive (F1450 ABSTRACT-ONLY; CA3 vs CA1 not
  stated). Takahashi 2012 assemblets (2 to 12 synapses < 10 um) are from barrel cortex per the 2019 review (F1448, F1449).
- CA3 connectomics (Zheng 2026, 1,815 pyramidal cells) reports mossy fibre inputs only in its abstract; not checked for
  recurrent clustering.

## What this means for the model (MINE)

### Branches per cell for recurrent inputs

- Anatomy gives 62 to 83 recurrent-receiving terminal branches (F1498). Each is long enough (median about 100 um, F1492) to
  be a capture domain (F1409) and a sigmoidal subunit (F1499, F1501). Faithful choice: B_rec about 64.
- The cost of B 64: with 17 to 28 own-core contacts per cell (F1457), random placement gives 0.27 to 0.44 per branch. The
  fullest branch holds on average 2.1 to 2.5, and P(any branch >= 6) < 0.001 (F1516 DERIVED). No branch ever reaches
  theta_b 10.
- The same holds in biology: in a Guzman-like network (about 10 own-ensemble inputs, F0204, x 1.42 contacts = 14) over
  about 64 branches, a single assembly almost never puts 10 contacts on one branch by chance. So a dendritic step from
  own-assembly input alone needs strongly correlated wiring, which is not shown in CA3 ((3) NOT FOUND).
- B 8 (the 2026-11-04 choice, F1457) is coarse-grained: one model branch stands for about 8 real terminal branches. That is
  not biological, because inputs on different branches sum linearly (F1499) and capture does not cross to a sister branch
  (F1409). A threshold of 10 contacts pooled over 8 real branches is not an NMDA spike. If B 8 is kept, label it a
  MODEL-ASSUMPTION and treat theta_b as a tuned parameter.
- Recommendation: B_rec = 64 if the dendritic step is meant to be biological, paired with a structural (rewiring) rule. Use
  B 8 to 16 only as an explicit coarse model; with B 16 to 20, Kastellakis' choice, the fullest branch holds 2.9 to 4.4
  (F1516), so even that needs clustering.

### Can branch-local capture alone cluster an assembly's synapses?

No. Capture changes weights, not locations. With fixed random placement, the most own-core contacts any branch can hold is
the occupancy maximum (F1516): 4.4 to 6.4 at B 8 and 2.1 to 2.5 at B 64. Capture with branch-local PRPs (Kastellakis local
mode) can make those few contacts strong and leave other branches weak; that is weight clustering. Whether they then cross
theta_b depends on the units of theta_b:
- If theta_b counts contacts at baseline weight (10), full potentiation of 178% (F0351) means 10 / 1.78 = 5.6 potentiated
  contacts are enough. At B 8 the fullest branch holds 4.4 to 6.4, so it is borderline. At B 64 (2.1 to 2.5) it never
  crosses.
- To reach theta_b, the wiring itself must be correlated. Using O'Donnell's p formula and 1 + (K - 1) p >= m (F1517 DERIVED):
  c_dend 0.50 (K 17) or 0.24 (K 28) at B 8 and m 10; 0.56 / 0.32 at B 64. With m 5.6 after full LTP: 0.19 / 0.05 at B 8 and
  0.28 / 0.16 at B 64.
- Ways to get that correlation in the literature: rewiring (Limbacher, about 255 activations per assembly; spine turnover
  1 to 2 weeks, F1426); a bias toward branches that already hold potentiated synapses (Sehgal p_LTP); or branch-strength
  potentiation (F1445, F1451). Each is an added rule, not capture.

### Estimate method: own-core contacts per branch after E exposures

1. At build: n_b ~ Multinomial(K_own, 1/B), or with wiring correlation p = c_dend + (1 - c_dend)/B (F1507). Without
   rewiring, n_b is fixed for good. Fullest-branch statistics come from F1516.
2. Per exposure e, branch b makes PRPs if its coincident drive crosses the branch PRP threshold. Model that as
   pi_b = P(coincident own-core count >= theta_PRP), where coincident count = n_b x cue fraction x P(release) (about 0.63
   at 22 C from 37% failures, F1319; 0.45 at 34 C, F1318) x P(cue spike in the window). Tags exist only on contacts active
   in that exposure (probability q).
3. A contact is potentiated after E exposures with probability P_pot = 1 - (1 - q pi_b)^E. This holds only if exposures fall
   inside one tag and PRP window (tag about 2 h, PRP about 1.5 h, F1408). Exposures a day apart do not combine through
   capture (F1431). Each exposure must then reach the branch PRP threshold by itself.
4. Effective branch drive at recall: D_b = n_b x cue fraction x (1 + g P_pot), with g up to 0.78 (F0351). A branch spike
   happens if D_b >= theta_b (10 baseline contacts).
5. With rewiring at rate r per day (spine lifetime 1 to 2 weeks, F1426) and stabilisation only next to potentiated
   contacts (Sehgal, Limbacher), add dn_b/dt = r (n_b x stabilisation bias - n_b x loss). This is the only term that raises
   n_b.

Worked case (DERIVED, same numbers as F1516): K 28, B 8, fullest branch n = 6, full cue, every contact potentiated
(P_pot 1, g 0.78): D = 6 x 1.78 = 10.7, just over 10. At a 50% cue: 3 x 1.78 = 5.3, below. At B 64 (n = 2 or 3): 3.6 to
5.3 at full cue, below. So with fixed random wiring, the dendritic step gives no completion gain from a 50% cue at any B.
That agrees with the 2026-11-04 verdict and adds that capture cannot fix it. Only added structural or bias rules can.

Main uncertainties: SR vs SLM tip split (not in SWC; assumed half to all of the apical tips); all CA3 thresholds come from
slices and models (F1440 is a model); the Kastellakis dendritic PRP constants are not readable in the extraction; there is
no CA3-CA3 clustering data at all.
