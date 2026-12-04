# Spiking recurrent networks that complete a partial cue: working examples (2026-11-05)

Literature only. No simulation, no code edit. Sammons 2024 is excluded (covered by another agent).
Facts added to facts/facts.csv as F1538 to F1555 (used-in = this file). Tags: VERIFIED (read in text), ABSTRACT-ONLY,
DERIVED (our arithmetic), NOT FOUND (not printed in what was read).

## Searches run

Europe PMC REST returned HTTP 503 and PubMed esearch returned a SOLR backend error (500) on 2026-11-05, so those two
could not be used for searching (PubMed esummary and the PMC ID converter worked). OpenAlex and Semantic Scholar returned
429 for part of the batch, so some queries got hits from only one index. Hit counts as returned (None = failed):

| query | OpenAlex | Semantic Scholar |
|---|---|---|
| spiking attractor network pattern completion | 12,579 (first pass) | 429 |
| sparse recurrent spiking associative memory | 16,766 (first pass) | 429 |
| gamma pattern completion CA3 model | 2,090 | 429 |
| theta gamma coding spiking memory retrieval | 3,547 | 429 |
| cell assembly recall partial stimulation spiking network | 1,983 | 145 |
| pattern completion spiking hippocampus model | 429 | 607 |
| attractor recall balanced network spiking | 429 | 429 |
| engram reactivation spiking model | 429 | 236 |

PubMed esearch and Europe PMC: failed for all 8 queries (server errors). Follow-up lookups: Crossref (DOI metadata,
Sammons check), PMC ID converter (DOI to PMCID/PMID), PMC and bioRxiv full text by page fetch. Candidate papers were
fetched by DOI/PMCID, not found by these queries alone. Queries that located the papers used: "cell assembly recall
partial stimulation spiking network" (Zenke 2015, Kopsick 2024), "pattern completion spiking hippocampus model"
(Kopsick, Bush 2010, Kamijo 2026), "gamma pattern completion CA3 model" (de Almeida 2007, Kim and Kim 2025).
No email was sent to any service.

Not extracted this session (not read, no numbers entered, F1555): Amit and Brunel 1997, Mongillo, Barak and Tsodyks 2008,
Rolls CA3 models, Ecker 2022 (ca3net, F0224, F0509; sharp-wave generation and replay, no partial-cue completion test known
to me). Litwin-Kumar and Doiron 2014 is on file (F1399 to F1401) but their task is assembly formation and spontaneous
activity, not cue completion, so it is not counted as a completion example.

## Comparison table

| item | Luboeinski and Tetzlaff 2021 | Kopsick et al. 2024 | Bush et al. 2010 | de Almeida et al. 2007 | Zenke et al. 2015 | Kim and Kim 2025 |
|---|---|---|---|---|---|---|
| ids | F1538-F1542 (F0069, F0319) | F1543-F1546 | F1547-F1548 | F1549-F1550 | F1551-F1552 (F0518, F1402) | F1338-F1363 |
| E / I | 1600 / 400 (V) | 84,053 total; PC about 75,600 (D); 7 interneuron types (V) | 100 / none, global inhibition (V) | 30 / one synchronized input (V) | 4096 / 1024 (V) | 2400 / 120 (V) |
| assembly | 150 (9.4% of E, D); ~100 too small, >500 self-sustained (V) | 50-600; best 275 (0.33%); 150-600 stable (V) | 10 cells per pattern, 10 patterns (10%, V) | 7 of 30 (23%, V) | 400 (9.8%, D) | about 10 (0.42%, D) |
| p(E to E) | 0.1 (V) | in Fig 1a only (NF) | full; 15 inputs variant same (V) | learned, none fixed (V) | 0.1 (V) | 0.25 (V) |
| E-E within vs background | h0 0.42 nC baseline; post-learning NF | 0.55 nS baseline; cap 40 (size 150) to 10 (600) (V, unit unconfirmed) | w0 0.01 wmax to mean ~0.7 wmax (ratio ~70, D) | Willshaw 0 to 0.71 (V) | "preset stronger", value NF; clip 0-5 | q 0 to 3 nS (V) |
| E to I / I to E | w_ei 2 h0; w_ie 4 h0 (V) | PC to basket 0.88 nS; basket to PC 1.18 nS (V) | none | GABA input -180 pA, tau 4 ms (V) | NF in text | 0.5 to 3 nS; 6 nS (V, D) |
| inhibition | constant feedback I cells | constant, 7 types, TM synapses | global theta-modulated, off at recall | one synchronous GABA pulse | iSTDP (Vogels type) | E-to-I plastic, selective |
| weights set | imposed stimulus then STDP + tagging; 3 pulses 0.1 s | imposed current + symmetric STDP; 5 presentations x 65-95 sets | STDP, 10 presentations | imposed Willshaw rule | learned from 4 shown patterns (1 h) | STDP in encoding phase |
| timing | rate pulse 0.1 s | cue in one 20 ms gamma window; 200 ms theta | 1 ms cue; 8 Hz theta, off at recall | within a 5 ms gamma window; 1 to 2 cycles | 0.2 s cue, delay activity | 120 ms phases; EC 50 Hz |
| cue that completes | 50% (75 of 150); other fractions NF | 50% main; holds to 30% cue; weak at 5%; 100/150 sizes weak at 2.5% | 50% (5 of 10); 60% (3 of 5) | 86% (6 of 7); not varied | up to 75% of input field occluded (cue 25%+) | NF (cue-bias test only) |
| pass criterion | Q = (nu_asm - nu_ctrl)/nu_asm, mean Q >= 0.03 | accuracy = (PCC out - PCC in)/(1 - PCC in) > 0 | over 90% accurate; no spurious firing in 1000 runs | no non-memory cell fires, no memory cell twice | assembly goes to delay activity "in most cases" | one engram dominates |
| ablation | strong I kills recall, weak I epileptiform; early plasticity block lowers 8 h recall | no interneuron or STDP ablation reported | longer delays weaken weights; zero background weights remove errors | inhibition delay 0-5 ms, amplitude 0 to -300 pA robust | heterosynaptic off: no memory; iSTDP off: still works | E-to-I plasticity off: global only (F1354) |

V = VERIFIED, D = DERIVED, NF = NOT FOUND in text read.

## Short note per model

**Luboeinski and Tetzlaff 2021** (doi:10.1038/s42003-021-01778-y, PMID 33658641, PMC7977149). Closest to our size
(1600 E, 400 I, p 0.1). Completion needs an assembly of at least about 150; about 100 fails. Cue is half the assembly
for 0.1 s. All inhibitory weights fixed; the assembly is imposed by a stimulus, not learned from repeats. Post-learning
weights were only in figures (NOT FOUND).

**Kopsick et al. 2024** (doi:10.1007/s10827-024-00881-3, PMID 39285088, PMC11470887). Largest model, very sparse
assemblies (0.07 to 0.8%). Completion holds down to a 30% cue for size 275; sizes 100 and 150 show weak completion even
at 2.5%. Gamma (20 ms window, 4 spikes per cell) nested in theta (200 ms). The maximum recurrent weight is inversely
scaled with assembly size (size x cap about 6000, DERIVED). Flag for the caller: this is not Sammons 2024; the text cites
Sammons only in the Discussion as a separate model. Confirm which paper the owner meant by "Sammons".

**Bush et al. 2010** (doi:10.1371/journal.pcbi.1000839, PMID 20617201, PMC2895637). 100 cells, no inhibitory cells,
inhibition is a global theta-modulated input that is switched off at recall. 10% patterns, 50% cue for 1 ms. Tiny and
simplified, so a proof of principle only.

**de Almeida et al. 2007** (doi:10.1101/lm.730207, PMID 18007022, PMC2080581). 30 cells, one synchronous GABA input,
86% cue. Shows that one gamma cycle (about 5 ms window) is enough for completion in a Willshaw network. The partial-cue
fraction was not swept. Their E%-max argument (F0333, 2009 paper, abstract only) is separate.

**Zenke et al. 2015** (doi:10.1038/ncomms7922, PMID 25897632, PMC4411307). 4096 E / 1024 I, assembly 9.8%. Learned from
shown patterns; partial inputs with up to three quarters occluded still recall in most cases. Needs heterosynaptic
plasticity; inhibitory plasticity helps but is not required. Weight values are in supplementary tables (not read).

**Kim and Kim 2025** (F1338 to F1363, already on file). 2400 E / 120 I, engram about 10 cells, sparing E-to-I selectivity;
no cue-fraction-to-completion curve in text (F1358 notes k NOT FOUND).

**Jahnke et al. 2015** (F1443, F1444, F1553). Not a cue-completion test: replay triggered by 40 to 50 synchronous
neurons (about 3% of the sequence, DERIVED). Relevant only as a trigger-size and weight-scale reference (mu_ee 0.7 nS).

**Kamijo et al. 2026 bioRxiv** (F1554, ABSTRACT-ONLY level: partial page read). A spiking CA3 completes only while
active fraction x recurrent in-degree stays below about 20 to 40; stronger inhibition does not rescue it. Counts,
weights and cue fraction NOT FOUND. Preprint, not peer reviewed.

Independent working examples beyond Sammons 2024: five with a stated cue and criterion (Luboeinski 2021, Kopsick 2024,
Bush 2010, de Almeida 2007, Zenke 2015), plus Kim and Kim 2025 without a cue curve.

## Common settings across working examples

- **Cue fraction that completes:** 50% of the assembly in four of five models (Luboeinski, Kopsick, Bush; 86% de Almeida;
  25%+ Zenke). Only Kopsick sweeps it: flat to about 30% cue, steep drop beyond 70% degradation, weak at 5%.
- **Assembly fraction:** two clusters. Dense, 9 to 10% of E (Luboeinski 9.4%, Zenke 9.8%, Bush 10%) at 1600 to 4096 E;
  very sparse, 0.3 to 0.4% (Kopsick, Kim and Kim) with 150 to 275 or about 10 cells in networks of 2400 to 75,000 E.
  Our 3 to 5% of 8000 (240 to 400 cells) lies between the clusters. In absolute count 150 to 400 cells work (Luboeinski,
  Kopsick, Zenke); about 100 fails (Luboeinski, Kopsick at low cue).
- **Within-assembly weight ratio:** not reported on a common scale. Where printable: Bush about 70 times the initial weight
  (D); Kopsick cap 10 to 40 (unit unconfirmed); Luboeinski NOT FOUND; Zenke NOT FOUND. Common point: assembly weights
  are far above baseline, and in Kopsick the cap scales as 1 / size so the total assembly drive is constant.
- **Inhibition form:** feedback inhibition from I cells or a global input, usually with constant weights (Luboeinski,
  Kopsick, Bush, de Almeida). Plastic inhibition appears in Zenke and Kim and Kim but Zenke finds it not necessary at recall.
  Strength must sit in a window: too strong suppresses recall, too weak gives epileptiform activity (Luboeinski);
  Kamijo finds extra inhibition does not rescue high-activity collapse.
- **Synchrony window:** cue delivered in one short window: 1 ms (Bush), 5 ms cluster (de Almeida), 20 ms gamma window
  (Kopsick), 0.1 s pulse (Luboeinski), 0.2 s (Zenke). Recall read out within 20 ms to 1 gamma cycle in the three models
  with a gamma-scale cue.
- **How weights were set:** imposed or learned; never random alone. Most use a stimulus-driven STDP stage (Luboeinski,
  Kopsick, Bush, Kim and Kim) or a rule (de Almeida).
- **Not found:** a CA3 spiking example with 8000 E, 1000 I and assemblies of 3 to 5% that also reports the weight ratio.
