# Lesion suite: literature verification (2026-11-02)

Scope: confirm the printed spared and impaired pattern for four lesions before any becomes a gating test. Printed numbers and statements only. Tags: VERIFIED (full text read), VERIFIED-ABSTRACT, VERIFIED-RECORD, NOT FOUND. No model code changes are recommended here.

## Retrieval summary

- Access date: 2026-11-02. Skill: paper-lookup.
- Sources used: Europe PMC REST search (lite and core), NCBI E-utilities efetch (PubMed abstracts, PMC JATS), PMC article HTML pages (author manuscripts), Semantic Scholar paper lookup (OA status only), OpenAlex work lookup (OA status only).
- Not used: Unpaywall or any service needing an email. No .env or secret file was read.
- Blocked and not bypassed: science.org (Cloudflare "Just a moment" challenge) for Brun 2002 and McHugh 2007; cell.com PDF and sciencedirect.com (challenge pages) for Nakazawa 2003; PMC supplement PDF for Nakazawa 2002 Materials and Methods ("Preparing to download" bot check); the UNIGE archive copy of McHugh 2007 is marked "Restricted".

| Paper | Identifiers | What was read | Tag |
|---|---|---|---|
| Nakazawa et al. 2002 Science 297:211 | PMID 12040087, PMC2877140, doi 10.1126/science.1071795 | Full author manuscript (PMC HTML; JATS efetch had no body). Main text, Fig. 1 to 7 legends, Table 1. Supplement not reachable. | VERIFIED |
| Brun et al. 2002 Science 296:2243 | PMID 12077421, doi 10.1126/science.1071089 | Abstract only (PubMed). OA status closed (OpenAlex, Semantic Scholar). | VERIFIED-ABSTRACT |
| Nakazawa et al. 2003 Neuron 38:305 | PMID 12718863, doi 10.1016/s0896-6273(03)00165-x | Abstract only (publisher copy behind challenge page). | VERIFIED-ABSTRACT |
| McHugh et al. 2007 Science 317:94 | PMID 17556551, doi 10.1126/science.1140263 | Abstract only; UNIGE repository record says access "Restricted". | VERIFIED-ABSTRACT |
| Hitti and Siegelbaum 2014 Nature 508:88 | PMID 24572357, PMC4000264, doi 10.1038/nature13028 | Full author manuscript (PMC HTML main text plus Extended Data legends; JATS for Methods). | VERIFIED |

---

## 1. Nakazawa et al. 2002: CA3 pyramidal cell NR1 knockout (VERIFIED, full text)

### What the lesion is
- NR1 deleted in CA3 pyramidal cells by KA-1 promoter Cre (line G32-4) crossed to floxed NR1.
- Timing (section "CA3 NMDA receptor knockout mice", Fig. 2 legend): NR1 mRNA normal until about 5 weeks, then falls, "nearly completely deleted by 18 weeks". Protein "normal for the first 7 weeks after birth", gone from CA3 by week 18. Mice tested at "18- to 24-week-old" (Fig. 5 legend). So the knockout is present during both training and recall.
- Authors say so (Discussion): "CA3 NR function is absent during both memory formation and retrieval". They argue, citing intrahippocampal AP5 work, for "a primary deficit in NR-dependent memory formation in CA3".
- Specificity: lacZ recombination in "about 10% of dentate gyrus" and cerebellar granule cells and about 50% of facial nucleus cells. But NR1 mRNA was intact there: "no indication of deletion of the NR1 gene elsewhere". No recombination in CA1 or subiculum. Interneurons largely spared (minimal beta-gal and GAD67 overlap).
- Cytoarchitecture normal: PSD-95, GluR1, calbindin and Nissl normal; Golgi showed no difference in dendritic length, branch points or spine density at 24 weeks.

### Synaptic checks (section "NMDA receptor activation", Fig. 3, Fig. 4)
- NMDA (DNQX-insensitive) fraction at the recurrent C/A to CA3 synapse: control 27.5 +/- 3% (n = 10), mutant 3.0 +/- 1% (n = 5), P < 0.0001.
- Spared: MPP to DG 15.8 +/- 7% vs 16.7 +/- 2.3% (P = 0.96). SC to CA1 26.7 +/- 6% vs 29.3 +/- 4% (P = 0.78).
- LTP at C/A to CA3: control 202 +/- 28% (n = 5); mutant 101 +/- 11% (n = 11). It was "nearly absent ... in 9 out of 11" mutants; 2 showed LTP, possibly from voltage-gated calcium channels.
- Spared LTP: mossy fiber to CA3 265 +/- 39% vs 259 +/- 45%. SC to CA1 232 +/- 37% vs 219 +/- 53%.
- Intrinsic properties of CA3 and CA1 pyramidal cells (RMP, input resistance) did not differ.

### Behaviour: standard (full-cue) water maze, SPARED (Fig. 5A to F)
- Training: mutant n = 44, fNR1 n = 37, Cre n = 14, wild type n = 11. No genotype difference in escape latency, path length, swim speed or wall time. Each measure: F(3,102) < 2.5, P > 0.05; genotype x trial P > 0.05.
- Probe trials on day 2 (P1), day 7 (P2) and day 13 (P3). The authors print "no difference in the acquisition rate" across the four genotypes.
- P3 target-quadrant preference: mutant F(3,172) = 163.4, fNR1 F(3,144) = 130.4, both P < 0.0001.
- P3 absolute platform occupancy (subsets: Cre 14, fNR1 20, mutant 23): mutant F(3,88) = 35.5, P < 0.0001.
- Authors' summary: "no detectable effect on the animal's ability to form and retrieve spatial memory" in the standard task.

### Behaviour: partial-cue recall, IMPAIRED (section "Partial cue removal", Fig. 5F to I)
- Cue definition: on day 14 (P4), in the same pool, "three out of the four extramaze cues had been removed". So recall was tested with 1 of 4 distal cues. The day-13 extra training block (4 trials, 1 h after P3) was given "to counteract any extinction".
- Relative target-quadrant occupancy:

  | Group | Full cue (P3) | Partial cue (P4) | Paired t (P3 vs P4) |
  |---|---|---|---|
  | Cre | 63.0 +/- 4% | 55.8 +/- 5% | P > 0.2 |
  | fNR1 | 65.9 +/- 4% | 58.8 +/- 5% | P > 0.2 |
  | Mutant | 66.4 +/- 4% | 44.6 +/- 5% | P < 0.002 |

- Absolute platform occupancy: Cre and fNR1 "similar recall under partial-cue conditions" (paired t, P > 0.9 each); mutants impaired (paired t, P < 0.01) (Fig. 5G).
- Relative recall index (RRI, the per-animal ratio of partial-cue or no-cue platform occupancy to full-cue occupancy): fNR1 n = 18, mutant n = 22. Partial cue: P < 0.009 (Mann-Whitney). No cue (P5, all cues removed): P = 0.9 (Fig. 5I legend).
- No-cue trial: "robust recall deficits in fNR1 control and mutant mice". With zero cues both groups fail equally, so the mutant deficit is specific to the partial-cue condition.
- Spatial histograms (Fig. 5H): under partial cues, mutants spent "the majority of the time at or near the release site".
- Size of the impairment: degraded, not abolished. The authors note the "residual search preference" shows "degradation rather than the complete loss" of recall.

### Controls that rule out other explanations
- Faster forgetting ruled out: with full cues restored after P4, mutants found the platform as fast as controls (latency P = 0.32; path length and wall time P > 0.4).
- Cue perception ruled out: with training and probe using one platform-distal cue, mutants learned (F(3,36) = 5.5, P < 0.005), as did controls (F(3,36) = 17.7).

### CA1 place cells, familiar open field, full cues (Table 1)
Recordings: mutant 188 pyramidal cells and 9 interneurons (5 mice, 24 sessions); fNR1 155 and 8 (3 mice, 19 sessions). Values are mean +/- SEM.

| Measure | fNR1 | Mutant | Result |
|---|---|---|---|
| Mean rate, pyramidal (Hz) | 1.175 +/- 0.097 | 1.179 +/- 0.082 | spared |
| Place field size (pixels > 1 Hz) | 125.6 +/- 8.28 | 133.1 +/- 7.27 | spared |
| Integrated firing [sum(Hz/pixel)] | 549.5 +/- 48.2 | 544.7 +/- 40.0 | spared |
| Covariance coefficient (co-firing of overlapping fields) | 0.0359 +/- 0.007 | 0.0410 +/- 0.005 | spared |
| Spike width; spike attenuation | 328.5; 90.44 | 326.8; 90.45 | spared |
| Complex spike index | 24.26 +/- 1.21 | 16.84 +/- 0.83 | reduced, P < 10^-4 |
| Burst spike frequency (%) | 52.93 +/- 1.17 | 42.18 +/- 1.28 | reduced, P < 10^-4 |
| Interneuron mean rate (Hz) | 30.96 +/- 5.27 | 12.62 +/- 1.73 | reduced, P < 0.003 |

- Authors' reading: the burst reduction "may reflect a decrease in excitatory input from CA3". The lower interneuron rate "may compensate" for it. These are hypotheses, printed as such.
- So even under full cues the knockout is not silent at the circuit level. It leaves a measurable signature (less bursting, less CA1 interneuron firing) while place coding stays intact.

### CA1 place cells, partial-cue removal (Fig. 6)
- Protocol: 20 to 30 min exploration with 4 distal cues. Then a 2 h delay. Then return with 4 cues ("4 to 4") or with 3 of 4 removed ("4 to 1").
- Cells: fNR1 28 (4 to 4, 5 sessions) and 26 (4 to 1, 5 sessions); mutant 43 (6 sessions) and 47 (6 sessions), from 3 control and 5 mutant mice.
- Relative change index (RCI) = difference in firing between two conditions divided by their sum. Only the mutant 4 to 1 group fell, vs all three other groups (Fisher post hoc P < 0.05):
  - burst spike frequency: F(3,140) = 4.16, P < 0.007
  - place field size: F(3,140) = 2.68, P < 0.049
  - integrated firing: F(3,140) = 3.20, P < 0.025
- Spared: field centre location did not shift for any group, F(3,140) = 2.15, P = 0.097. Running speed did not differ (Kruskal-Wallis P = 0.70). Mutant 4 to 4 showed "no significant changes".
- Controls under 4 to 1 kept their place cell output: "net output from CA1 was maintained".
- Note: the printed figure legends give F values and directions. The mean RCI values are only shown as bars, so no printed magnitude exists for the RCI drop.

### Caveats the authors print
- The knockout acts during both learning and recall, so the paper cannot separate the two. The authors favour an encoding deficit, but that is argued, not tested.
- Perforant path to CA3 synapses also lose NMDA plasticity. They "cannot exclude" a perforant path contribution, but favour the recurrent system.
- 2 of 11 mutants kept C/A LTP.
- Possible homeostatic compensation: reduced CA1 inhibition.
- Field recordings were made in CA1 only; CA3 itself was not recorded.

### Later papers that qualify this (abstracts, VERIFIED-ABSTRACT)
- Nakazawa et al. 2003 Neuron (PMID 12718863), same mouse:
  - Mutants are "impaired in rapidly acquiring the memory of novel hidden platform locations" in a delayed matching-to-place water maze, "but are normal when tested with previously experienced platform locations".
  - CA1 place fields were "significantly larger in novel environments, but normal in familiar environments". No numbers in the abstract.
  - So the same lesion has a second printed deficit: one-trial encoding of a novel place.
- Cravens et al. 2006 Eur J Neurosci (PMID 17004940): mutants "were unable to discriminate conditioned and no-shock contexts 3 h after one-trial" training.
  - Not evident at 24 h, or after multi-trial training. Overall freezing was similar. "Fear memory to foot-shock is acquired without CA3 NMDA receptors."
  - The deficit vanished when the post-shock period was extended to 3 min.
- Kishimoto et al. 2006 J Neurosci (PMID 16452679): trace eyeblink conditioning was acquired.
  - But mutants "were impaired in the formation of an adaptively timed CR during the first five trials". Extinction was impaired on day 1.
- Christian et al. 2011 Neuroscience (PMID 21108993): chronic stress-induced dendritic retraction "was not evident" in CA3 or CA1 of mutants. This is a non-memory effect.
- Fellini et al. 2009 Learn Mem (PMID 19470655): local AP5 in CA3 (pharmacological, not genetic). CA3 NMDA receptors are "not implicated in a standard situation but are crucial during both acquisition and long-term memory retrieval in pattern completion". This partly qualifies the "encoding only" reading.
- Gold and Kesner 2005 Hippocampus (PMID 16010664): neurotoxic CA3 lesions (cells removed, not NMDA receptors).
  - Rats were trained before the lesion; 0 to 4 cues were removed at choice.
  - Lesioned rats showed "a linear increase in errors as the number of available cues is reduced". Controls stayed excellent.
- Wintzer et al. 2014 J Neurosci (PMID 24553945): in CA3-NR1 KO and DG-NR1 KO mice, CA3 activity is "uncoupled from the animal's sensory environment", and "the CA2 response becomes uncoupled from CA1 and CA3".

---

## 2. Brun et al. 2002: CA3 to CA1 input removed, "isolated CA1" (VERIFIED-ABSTRACT only)

### What the abstract prints (PubMed 12077421)
- Lesion: "we removed all input from areas CA3 to CA1, thus isolating the CA1 area". The abstract does not name the method.
- Spared:
  - "Pyramidal cells in the isolated CA1 area developed sharp and stable place fields."
  - Rats "showed normal acquisition of an associative hippocampal-dependent spatial recognition task."
- Impaired: "Spatial recall was impaired."
- Authors' conclusion: "the direct entorhinal-CA1 system is sufficient for recollection-based recognition memory, but recall depends on intact CA3-CA1 connectivity."

### NOT FOUND (full text unreachable: closed access, publisher challenge page)
- Lesion method and its completeness (histology, percent of CA3 removed, whether DG was affected).
- Definition of the "spatial recognition task" and of the "spatial recall" task.
- Any place field numbers: spatial information, field size, peak or mean rate, stability, n cells or rats.
- Behavioural effect sizes and statistics.
- Authors' caveats.

### Secondary descriptions found in open full text (not a substitute; they disagree)
- These are other authors' paraphrases. They are recorded only to show why the primary text is needed.
- O'Reilly et al. 2014 Front Behav Neurosci (PMC4148030), Introduction: "CA3 lesions do not significantly modify CA1 activity features despite associated impairment in spatial recall". The same paper's Discussion says CA3 lesions "reduce the spatial selectivity of CA1 activity". That is internally inconsistent.
- Cholvin et al. 2021 Neuron (PMC8516433): "blockade of CA3 outputs indicates mild influences on place field tuning".
- Bostelmann et al. 2018 Front Psychol (PMC6212566): "disrupting the CA3 input to CA1 results in decreased spatial tuning of CA1 place cells". This cites Brun 2002 together with Nakashiba 2008.
- Rolls 2013 (PMC3691555) and Rolls 2018 (PMC6132650): "CA3 lesioned rats are not impaired during recall of a previously learned water maze task". This seems to conflict with the abstract's "Spatial recall was impaired", unless the recall test differed from retention of a pre-lesion water maze.
- Cheng 2013 (PMC3644677): "only a small deficit in water maze learning".
- Ito and Schuman 2008 (PMC2622745): "deficits in recall of remote spatial locations".
- Moser, Kropff and Moser 2008 Annu Rev Neurosci (same lab; read the PDF): "spatial firing persisted in CA1 neurons after removal of intrahippocampal inputs from ... CA3".

Conclusion for gating: the spared and impaired direction is printed by the authors (abstract). The size of each effect, the task definitions and the lesion completeness are NOT FOUND. Secondary sources disagree on whether CA1 tuning is "intact" or "mildly reduced". This lesion should not be a quantitative gate until the full text is read, for example through a library copy the owner can supply.

### Related primary results (abstracts, VERIFIED-ABSTRACT)
- Nakashiba et al. 2008 Science (PMID 18218862): transgenic tetanus toxin block of CA3 output. EC to CA1 transmission was kept.
  - Spared: "incremental spatial learning".
  - Impaired: CA3 output is "required for rapid one-trial contextual learning, for pattern completion-based memory recall, and for spatial tuning of CA1 cells".
  - This is the genetic analogue of the Brun lesion. Its abstract states that CA1 spatial tuning is affected.
- Brun et al. 2008 Neuron (PMID 18215625): the complementary lesion, EC layer III removed (gamma-acetylenic GABA). "Firing fields in CA1 became larger and more dispersed", while "CA3 cells ... still had sharp firing fields".

---

## 3. McHugh et al. 2007: DG granule cell NR1 knockout (VERIFIED-ABSTRACT; for later)

- Abstract (PubMed 17556551):
  - NR1 lacking "specifically in dentate gyrus granule cells".
  - Spared: mutants "performed normally in contextual fear conditioning".
  - Impaired: they were "impaired in the ability to distinguish two similar contexts".
  - Physiology: "A significant reduction in the context-specific modulation of firing rate was observed in the CA3 pyramidal cells" on transfer between contexts.
- Task definition, from Nakashiba et al. 2012 Cell (PMC3319279, full text, describing the McHugh 2007 protocol it reused):
  - The safe context B "shared nearly all features with A, except that the sidewalls in B sloped inward at a 60° angle".
  - Mice got one footshock in A per day over repeated trials. The text states DG-NR1 mice "are known to be impaired" in this task.
  - The same paper says the McHugh deficits "could be due to the inhibition of synaptic plasticity in young GCs because the POMC promoter is active in" them. So the Cre driver is POMC-Cre, and the young versus old granule cell question is open.
- NOT FOUND (full text restricted): freezing values, number of days to discriminate, CA3 rate-remapping index values, n, knockout timing and other Cre-positive regions.
- Qualifiers (abstracts):
  - Nakashiba 2012: "pattern separation requires adult-born young GCs but not old GCs"; old GCs "contribute to the rapid recall by pattern completion".
  - Kheirbek et al. 2013 Neuron (PMID 23473324): dorsal DG granule cells "control exploratory drive and encoding, not retrieval, of contextual fear memories".

---

## 4. Hitti and Siegelbaum 2014: dorsal CA2 pyramidal output silenced (VERIFIED, full text; for later)

### What the lesion is
- Amigo2-Cre mice plus a Cre-dependent AAV for tetanus toxin light chain (CA2-TeNT), injected bilaterally in dorsal hippocampus of adult mice (> 8 weeks). Controls got YFP (CA2-YFP). Tests ran 2 to 4 weeks after injection (Methods).
- Targeting:
  - YFP+ cells co-stained for RGS14: 97.38 +/- 0.31% (n = 4 mice, 2546 cells).
  - YFP+ cells that were GABA+: 0.16 +/- 0.16%.
  - Coverage: 82.33 +/- 2.37% of RGS14+ dorsal CA2 cells were YFP+.
  - Ventral CA2 was not transduced (Extended Data Fig. 2a).
- Efficacy: with TeNT, CA1 showed "little or no synaptic response" to light-driven CA2 axons over a wide range of intensities (Fig. 3e, f). CA2 cells still fired, so TeNT "did not inhibit excitability".
- The experimenter was blind; groups were randomised within cage.

### Spared (Extended Data Fig. 5 to 9, Fig. 4a, 4d)
- Open field distance: YFP 53.14 +/- 4.62 m (n = 8), TeNT 47.04 +/- 3.70 m (n = 10), P = 0.31. Rearing P = 0.55.
- Elevated plus maze: open-arm entries 14.00 vs 14.00 (P > 0.99); open-arm time P = 0.68.
- Water maze (YFP n = 8, TeNT n = 10):
  - Path length: treatment F(1,70) = 2.85, P = 0.10. Latency P = 0.10.
  - Probe, target quadrant: 33.00 +/- 2.66% vs 38.6 +/- 4.79% (P = 0.36).
  - Reversal probe: 36.38 vs 36.40% (P > 0.99).
  - The text notes "a trend for the CA2-inactivated mice to learn the task more slowly".
- Contextual fear (YFP n = 11, TeNT n = 8):
  - Day 2 freezing in context A: 24.09 +/- 2.88% vs 26.00 +/- 4.10%. Treatment F(1,17) = 0.13, P = 0.73.
  - Context B: 6.55 vs 4.00%, so no generalisation.
  - Tone freezing: 35.82 vs 34.63%.
- Novel object recognition, two protocols, both groups prefer the novel object:
  - Protocol 1: object F(1,28) = 48.46, P < 0.0001; treatment P = 0.32.
  - Protocol 2: novel 21.49 vs 22.73 s, familiar 13.74 vs 16.53 s.
- Sociability, three-chamber: both groups prefer the littermate (YFP P = 0.0083, TeNT P = 0.0055). Treatment x chamber F(1,44) = 0.013, P = 0.91.
- Direct interaction with two different novel mice: no difference (P = 0.93).
- Olfaction:
  - Buried food latency 63.93 vs 67.06 s (P = 0.81).
  - Odour habituation/dishabituation, social and non-social: treatment F(1,27) = 0.08, P = 0.78.

### Impaired (Fig. 4b, c, e)
- Social novelty, three-chamber (YFP n = 11, TeNT n = 13):
  - YFP prefers the novel mouse (P = 0.0012); TeNT does not (P = 0.3593).
  - Treatment x chamber F(1,44) = 11.25, P = 0.0016.
  - Difference score lower in TeNT (P = 0.0109).
- Direct interaction, same mouse after a 1 h interval (YFP n = 15, TeNT n = 16):
  - YFP decreases investigation (P < 0.0001); TeNT does not (P = 0.1499).
  - Treatment x trial F(1,29) = 24.23, P < 0.0001.
  - Social memory "was fully suppressed by CA2 inactivation".
- 5-trial habituation/dishabituation (YFP n = 15, TeNT n = 14):
  - TeNT showed "no significant habituation" and no dishabituation.
  - Treatment x trial F(4,108) = 7.26, P < 0.0001.

### Caveats the authors print
- The results "do not rule out the possibility that CA2 may participate more generally" in hippocampal memory.
- Other regions "may be able to compensate". CA2 may be needed for "more demanding non-social memory tasks".
- The silencing is chronic (weeks) and dorsal only.
- The rabies tracing did not find vasopressin input from the paraventricular nucleus.

### Later papers that qualify this (abstracts, VERIFIED-ABSTRACT)
- Meira et al. 2018 Nat Commun (PMID 30301899): acute, reversible silencing shows that dorsal CA2 "is critical for encoding, consolidation, and recall phases of social memory". It acts through ventral CA1.
- Okuyama et al. 2016 Science (PMID 27708103): ventral CA1 neurons and their projections to nucleus accumbens shell are "necessary and sufficient" for social memory. CA2 is therefore not the only node.
- Boehringer et al. 2017 Neuron (PMID 28472661): chronic shutdown of CA2 synaptic transmission "results in increased excitability of the recurrent CA3 network". It also produced "spatially triggered episodes of network-wide hyperexcitability". This is a printed extra effect of CA2 loss on CA3. It bears directly on the "no more" half of the owner's rule.
- Alexander et al. 2016 Nat Commun (PMID 26806606): a social stimulus or novel object "induces global remapping of place fields in CA2". This did not occur in CA1.
- Wintzer et al. 2014 (see section 1): the CA2 ensemble is "more sensitive than CA1 and CA3 to small changes in overall context".

---

## Synthesis table

| Lesion | Model analogue | Spared (printed size) | Impaired (printed size) | What a model test should check ("no more, no less") | Gaps |
|---|---|---|---|---|---|
| CA3 NR1 KO (Nakazawa 2002), VERIFIED | CA3 recurrent (and PP to CA3) plasticity off during learning and recall. CA3 still transmits (AMPA intact). MF to CA3 and SC to CA1 plasticity kept. | Full-cue water maze acquisition and probe: P3 target quadrant 66.4 +/- 4% vs fNR1 65.9 +/- 4%; latency F(3,102) < 2.5, P > 0.05. CA1 full-cue place fields: size 133.1 vs 125.6 px, integrated rate 544.7 vs 549.5, mean rate 1.179 vs 1.175 Hz, co-firing 0.0410 vs 0.0359 (all ns). Field centre stable after cue removal (P = 0.097). One-cue-trained learning intact. Recall with 0 cues equally poor in both genotypes (RRI P = 0.9). | Partial-cue (1 of 4 cues) recall: target quadrant 66.4 to 44.6% (paired P < 0.002); controls 65.9 to 58.8% (P > 0.2). RRI vs control P < 0.009. Degraded, not abolished. CA1 4 to 1: field size, integrated rate and burst RCI drop (F(3,140) = 2.68 to 4.16, P < 0.049 to 0.007). Full-cue CA1 signature: complex spike index 24.26 to 16.84, bursts 52.93 to 42.18%, interneuron rate 30.96 to 12.62 Hz. C/A LTP 202 to 101%. | Model trained with recurrent plasticity off. Full-cue recall and CA1 field size, rate and centre must match intact within noise. With 1 of 4 cues, recall must fall clearly below intact but stay above chance. Intact must lose little with 1 of 4 cues. With 0 cues both fail equally. CA1 fields shrink and weaken but do not move under 4 to 1, only in the lesioned model. Allowed extras: lower CA1 bursting and interneuron rate. Not allowed: changes in full-cue place-field properties or field location. | Mean RCI magnitudes not printed (bars only). CA3 not recorded. Learning vs recall not separated (both off). Supplement (RRI method, cue layout, n per cue) not reachable. Nakazawa 2003 novel-place and larger novel fields: abstract only, no numbers. |
| CA3 to CA1 removed, isolated CA1 (Brun 2002), VERIFIED-ABSTRACT | CA3 to CA1 (Schaffer) cut, EC to CA1 kept. | Printed: "sharp and stable place fields" in CA1; "normal acquisition" of a spatial recognition task. No numbers reachable. | Printed: "Spatial recall was impaired." No numbers reachable. | Direction only, until the full text is read: CA1 still forms stable place fields from EC alone; a recognition-type readout is kept; a recall-type readout fails. The task mapping (what "recognition" and "recall" mean) is unknown, so a quantitative gate cannot be set yet. | Lesion method, completeness, task definitions, all field and behaviour numbers: NOT FOUND (closed). Secondary sources disagree ("not modified" vs "mild" or "decreased" CA1 tuning; recall "impaired" vs "not impaired" for a pre-learned maze). Nakashiba 2008 (CA3 output block, abstract) reports CA1 spatial tuning needs CA3 output, which conflicts with a strict "fields intact" gate. |
| DG NR1 KO (McHugh 2007), VERIFIED-ABSTRACT, later | DG granule cell plasticity off (EC to DG and possibly other DG NMDA-dependent plasticity). | Contextual fear conditioning "normally" acquired (no numbers). | Discrimination of two similar contexts (B differs from A only by 60° sloped walls) impaired. Context-specific CA3 rate modulation reduced. No numbers. | Fear to a single context kept. Discrimination of near-identical contexts lost over repeated days. CA3 rate remapping between similar contexts reduced. No loss of distinct-context discrimination expected (Nakashiba 2012 used distinct rooms as a separate condition; McHugh distinct-context data not reached). | All numbers NOT FOUND (restricted). Cre line is POMC; whether young granule cells drive it is open (Nakashiba 2012). |
| CA2 output silenced (Hitti and Siegelbaum 2014), VERIFIED, later | Dorsal CA2 pyramidal output blocked (TeNT), chronic. CA2 cells still spike. | Water maze probe 38.6 vs 33.0% (P = 0.36), reversal 36.4 vs 36.4%. Contextual fear 26.0 vs 24.1% (P = 0.73). Novel object preference kept. Sociability kept (P = 0.91). Olfaction, locomotion and anxiety kept. | Social novelty preference lost (interaction P = 0.0016). Repeat-encounter habituation lost (interaction P < 0.0001; TeNT P = 0.15). 5-trial habituation and dishabituation lost (P < 0.0001). | With CA2 off: social recognition of a known individual must fail. Spatial, contextual, object memory and sociability must stay. Water maze learning may be slightly slower (printed trend). Boehringer 2017 reports that chronic CA2 loss makes CA3 hyperexcitable. A strict "no more" test would flag that as an expected side effect, not an error. | Ventral CA2 not silenced. Chronic only (acute data in Meira 2018, abstract). Effect partly routed through ventral CA1 (Okuyama 2016, Meira 2018), which the model may not have. |

## Provenance

- Europe PMC search: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=...&format=json&resultType=lite|core`, with title and DOI queries as listed in the sections.
- NCBI efetch:
  - `db=pmc&id=2877140&rettype=xml`: no body ("publisher ... does not allow downloading of the full text in XML").
  - `db=pmc&id=4000264&rettype=xml`: Methods only.
  - `db=pubmed&id=12077421,17556551,12718863&rettype=abstract`.
- PMC HTML pages: `https://pmc.ncbi.nlm.nih.gov/articles/PMC2877140/` and `/PMC4000264/`, read in full.
- Europe PMC fullTextXML for the secondary sources: PMC4148030, PMC8516433, PMC6132650, PMC3691555, PMC3644677, PMC5643423, PMC6212566, PMC2622745, PMC8683039.
- NCBI efetch: PMC3319279 (Nakashiba 2012).
- Moser, Kropff and Moser 2008 Annu Rev Neurosci PDF from cenl.ucsd.edu (journal club copy).
- OpenAlex and Semantic Scholar were used for OA status only.
- Warnings:
  - Brun 2002, McHugh 2007 and Nakazawa 2003: only metadata or abstracts were reachable.
  - Three access paths returned bot challenges and were not bypassed.
  - The Nakazawa 2002 supplement was not reachable.

## Addendum: Brun et al. 2002, full text (owner-supplied copy, 2026-11-02)

Source: Brun VH, Otnaess MK, Molden S, Steffenach HA, Witter MP, Moser MB, Moser EI 2002, Science 296:2243 to 2246 (DOI not printed in the extracted pages). Read in full from the owner's PDF (text extraction; the PDF's comparison signs did not survive extraction, so "P < x" or "P > x" below is read from context and marked).

**Tag: VERIFIED (full text).** This replaces the VERIFIED-ABSTRACT status above.

**Methods (VERIFIED):**
- **Place cells:** two preparations.
  - Ibotenic acid removal of dorsal CA3, bilateral: 4 rats, 42 CA1 pyramidal cells.
  - Contralateral hippocampus removed plus "continuous miniature razor-blade cuts" between CA3 and CA1: 11 rats, 124 CA1 cells. This also cut subcortical fimbria-fornix input.
- **Disconnection check:** retrograde tracer at the recording site labelled CA3 neurons in 4 unlesioned controls, and "generally failed" to in 6 cut rats. A few labelled cells sat at the septal pole in 2 or 3 rats; fields there were not sharper or more stable.
- **Comparison:** 110 cells from 5 intact rats against 166 cells from the lesioned groups (ibotenate, small cuts, large cuts; results independent of lesion type).
- **Behaviour:** used separate, larger ibotenate CA3 lesions that spared subcortical connections (Fig. 4A, fig. S1).

**CA1 place fields after CA3 input removal (VERIFIED, Results and Fig. 3):**

| Measure | Lesioned | Intact | Statistic | Reading |
|---|---|---|---|---|
| Sparseness (Hodges-Lehmann median) | 0.46 | 0.30 | Mann-Whitney Z 2.9, P < 0.005 (sign from context) | "weak but consistent reduction of the sharpness" |
| Field size (% of box) | 28.2% | 18.9% | Z 1.7 | not significant |
| Peak rate | 7.0 Hz | 10.3 Hz | Z 2.2, P < 0.05 (sign from context) | reduced |
| Average rate | 1.00 Hz | 0.91 Hz | Z 0.2, P > 0.05 | no difference |
| Field peak shift over 1 h or 24 h | not different | | P > 0.05 | stable |
| Directional cells on the linear track | not different | | P > 0.05 | kept |

Also: fields stable "even over several days" (Fig. 2Y); firing theta-modulated. The authors call the effects "small compared to the differences between the firing fields of pyramidal cells and interneurons."

**Recognition, spared (VERIFIED, Fig. 4B and C):**
- **Task:** annular water maze. The platform sits at a constant location reached after one or several laps; the corridor walls guide the rat, so there are "no navigational demands". Recognition is scored as slower swimming near the target on probe trials (time in a 45 degree zone).
- **Result:** CA3-lesioned rats showed strong recognition on all probe trials, days 2 to 5, and acquired the task as fast and as accurately as sham rats.
- **Statistics:** group effect F(2, 24) 6.4, P < 0.01. The complete-hippocampus group swam less in the zone, F(1, 24) 12.6, P < 0.005. Sham against CA3: F(1, 24) 1.2, P > 0.25, no difference.
- **Authors' note 27:** recognition here also needs an associative operation, recollecting that the place may hold a platform.

**Recall, impaired (VERIFIED, Fig. 4D and E):**
- **Task:** open Morris water maze.
- **Escape latency:** CA3 lesions prolonged it, F(1, 14) 5.8, P < 0.05, days 1 to 3.
- **Probe trials:** only "weak retention". Groups by quadrant-zones interaction F(3, 39) 3.0 (day 3) and 3.1 (day 4), P < 0.05.
- **Authors' reading:** the isolated EC to CA1 circuit "does not support recall of remote locations or trajectories toward these locations".

**Model test ("no more and no less"):**
- **CA1 fields** stay place-specific and stable, with an average rate within about 10% of intact. Sharpness is somewhat lower (sparseness 0.30 to 0.46) and peak rate about 30% lower (10.3 to 7.0 Hz); these are allowed, expected changes, not failures.
- **Field size** is not significantly changed (the printed trend is larger).
- **A recognition readout** that needs no navigation (a familiar-place or familiar-goal signal) is kept at intact level.
- **A recall readout** (retrieving a remote location or event from a cue) is clearly impaired but not abolished ("weak retention").
- **Two caveats:**
  - The place-cell and behaviour results come from different lesion preparations (cuts against ibotenate).
  - Nakashiba 2008 (abstract, above) reports that CA1 tuning needs CA3 output. Brun's numbers show the reduction is real but small, so a gate should allow a modest loss of sharpness rather than require identical fields.

## Owner-supplied full texts for the D40 suite (2026-11-02, VERIFIED by the owner; recorded from the owner's message)

1. **McHugh et al. 2007, Science 317:94 (DG-NR1 knockout, NR1 deleted in DG granule cells only):**
   - **Spared:** contextual fear conditioning normal (n 12 against 12; same total freezing and kinetics); PP to DG input-output normal in vivo.
   - **Impaired:** discrimination of two similar contexts across most of days 6 to 17, rescued by day 17 with training; CA3 context-specific rate modulation reduced.
   - **Gate (when DG plasticity exists):** DG plasticity off gives normal single-context learning, early loss of similar-context discrimination with recovery over repeats, and reduced CA3 rate remapping.
2. **Nakashiba et al. 2008, Science 319:1260 (CA3-TeTX, inducible and reversible block of CA3 output, EC to CA1 intact):**
   - **Spared:** incremental spatial learning (water maze).
   - **Impaired:** one-trial contextual learning and pattern-completion recall.
   - **CA1:** place fields larger, with lower spatial information and firing rate.
   - **Reversal:** the effects reverse when the block is lifted.
3. **Reconciled with Brun 2002 (VERIFIED, owner copy):** CA1 fields stay place-specific and stable without CA3, with a modest loss of precision (sparseness 0.46 against 0.30, peak 7.0 against 10.3 Hz, mean rate unchanged). **Gate form for the CA3-output lesion:** CA1 place-specific, with a moderate precision loss allowed; one-shot and partial-cue recall impaired; slow multi-day learning through EC to CA1 spared.
4. **Status by base:**
   - The CA3-output lesion (Brun, Nakashiba) can be gated on the current base.
   - Nakazawa 2002 (L-N, CA3 recurrent plasticity off) is void on the D47 base and becomes gateable after Q6b.
   - 8c is void under D46 (a replacement event-learning lesion, literature first).
   - McHugh 2007 and Hitti and Siegelbaum 2014 wait until DG plasticity and CA2 exist.
   - Allowed side effects do not count as failures (Nakazawa: lower CA1 bursting and interneuron rate; Hitti: CA3 hyperexcitability after chronic CA2 silencing).
   - With Nakazawa 2002, Brun 2002, Hitti and Siegelbaum 2014, McHugh 2007 and Nakashiba 2008, every lesion gate now has a full-text source. The D40 suite is drafted after Q6.
