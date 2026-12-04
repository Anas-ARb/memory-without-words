# Set 3 (CA3 to CA3 recurrent) plasticity: literature check, 2026-11-02

Scope: verify the owner's basis for the set-3 rule and collect the printed range of CA3-CA3 plasticity data.
Current set-3 rule (as given): additive pair STDP, tau_plus = tau_minus = 20 ms, a_plus 0.020, a_minus 0.021.
With an LTD branch of nearly equal size, this is the classic asymmetric (Hebbian, sign-flipping) ms window, not a symmetric one.

Owner's basis (verbatim): "Li et al. 2024 Cell final (symmetric BTSP at CA3 recurrent synapses, potentiation within about +-2 s, CA3 inhibition abolishes it; high firing without plateau gives no field), Mishra 2016 (symmetric 142 ms, burst-dependent), Brandalise 2016 (single bAP no LTP, bursts yes)."

Earlier audits cited, not redone: 2026-11-02_set2_stdp_literature.md (Li 2024 abstract and preprint), 2026-11-01_ec_ca3_stdp_literature.md (Mishra and Brandalise core numbers, Inglebert 2020, Bittner 2017, Milstein 2021), 2026-11-02_ca3_inhibitory_plasticity_literature.md (Galvan 2015 E to I LTP), 2026-11-02_package_redesign_literature.md (Zenke 2013, 2015, 2017).

Tags: VERIFIED (full text read), VERIFIED-ABSTRACT, VERIFIED-RECORD, NOT FOUND. Quotes are short and verbatim. Some of the Li preprint and Debanne quotes came through WebFetch's page reader, which returns short excerpts. I mark those "(via page reader)". Treat them as verbatim excerpts that I could not check against the raw bytes.

## Verdict on the owner's basis, item by item

| Owner statement | Status | What is printed |
|---|---|---|
| Li 2024: symmetric BTSP at CA3 recurrents | VERIFIED-ABSTRACT (final), VERIFIED (preprint) | Abstract: "a symmetric form of behavioral timescale synaptic plasticity (BTSP) at recurrent synapses" |
| Li 2024: potentiation within about +-2 s | NOT FOUND | The final full text is blocked (see Access). The preprint prints "symmetrically extended ∼10 s around the induced plateaus" (via page reader). It gives no fitted kernel width in the main text. I could not confirm a +-2 s value anywhere. |
| Li 2024: CA3 inhibition abolishes it | PARTLY, wording differs | Here "CA3 inhibition" means PV interneurons were driven with light to silence CA3 output just before the induction site. The preprint says it "significantly reduced the amount of BTSP induced potentiation" (via page reader), not abolished. This tests where the input comes from. It does not show interneurons gating the rule. |
| Li 2024: high firing without plateau gives no field | NOT FOUND | No such control is in the preprint main text. Supplementary figures were not readable. |
| Mishra 2016: symmetric, 142 ms | VERIFIED | "a maximum near Δt=0 and a half-duration of 142 ms" |
| Mishra 2016: burst-dependent | CONTRADICTED | Single postsynaptic APs only: "in none of the STDP experiments, multiple spiking occurred during the induction period" |
| Brandalise 2016: single bAP no LTP, bursts yes | VERIFIED | Single bAP: 2.2±2.4%, n=5. Three APs at 200 Hz: 44.9±9.9%, n=5. |

## Q1. Li, Briguglio, Romani, Magee 2024, Cell 187:6804-6819.e21

DOI 10.1016/j.cell.2024.09.041, PMID 39454575, erratum Cell 188:868 (PMID 39864437, VERIFIED-RECORD; the erratum's content was not read). Licence CC BY 4.0 (Crossref record). It is not in PMC.

Final version: VERIFIED-ABSTRACT only.
- "CA3 place-field activity is produced by a symmetric form of behavioral timescale synaptic plasticity (BTSP) at recurrent synapses among CA3 pyramidal neurons but not at synapses from the dentate gyrus (DG)" (abstract).
- "excitatory input from the entorhinal cortex (EC) but not the DG was required to update place cell activity" (abstract).
- The model "used BTSP and an external updating input to produce attractor dynamics under online learning conditions" (abstract).
- "superior memory storage capacity of such networks, especially when dealing with correlated input patterns" (abstract).

Preprint (bioRxiv 10.1101/2023.05.30.542781 v1, the only version): VERIFIED for the main text, via page reader. Methods and supplement were not visible.
- Recordings: "Approximately one quarter of the principal neurons (46/185) showed spatially localized action potential" firing (Results, first paragraph).
- Spontaneous plateaus: "in a small fraction of principal cells (14/185)". This is a count. No rate per lap or per minute is printed. Fig. 1G legend: "abrupt PF formation following naturally occurring plateau".
- Induction: "(1 nA for 500 ms; n=78; average 5.8±0.1 induction trials" (Results, Synaptic mechanisms of CA3 place fields).
- Outcome: "bidirectional Vm plasticity in the majority of neurons (66 of 78)".
- Window and shape: "time-course symmetrically extended ∼10 s around the induced plateaus". Also: "This symmetric form contrasts the highly asymmetric BTSP time-course observed in CA1."
- Magnitude: no mV or weight change at the induction site is printed in the main text (NOT FOUND). Where depression sits in the bidirectional change is not printed in the main text (NOT FOUND).
- CA3 silencing: "expressing ReaChR in PV+ interneurons and bilaterally directing excitation light to CA3". Light was applied "just before the position of the BTSP inducing current injections (2.6±0.5 s, 67.1±1.8 cm; n=7)". The recorded cell was hyperpolarized "(−7.5±1.2 mV)". In opsin-free controls, current injection gave "−7.8±2.0 mV; n=5". Result: "significantly reduced the amount of BTSP induced potentiation". No percentage is printed in the text. The 2026 review by Regele-Blasco and Palmer (below) describes it as a reduction "immediately before the induction location, but not after".
- Ongoing activity: "Inhibition of CA3 had only a transient impact on Vm ramps"; Vm "immediately returned to control values" after the light.
- DG: "Inhibiting DG in this way had no impact on the profile of the resulting Vm change" (hyperpolarization control −10.4±1.2 mV; n=7).
- EC: "EC inhibition caused the Vm to essentially persist at its current level during the light".
- Attribution: "it is BTSP at CA3-CA3 recurrent synapses that is responsible for the PF firing". This is inferred from pathway silencing. Single synapses were not measured.
- Model: "A symmetric BTSP plasticity rule was used to potentiate synapses between neurons emitting plateaus close in time". There is "uniform inhibitory feedback", and "the attractor dynamics kept an activity bump stable at the last visited location". The rule is said to be "outperforming rules relying solely on simultaneous pre- and postsynaptic activity" (Fig. 5D legend). Coding level: "proportional to log(N)/N" (Fig. 5C legend). Kernel constants, bounds, N, connection probability and learning rate are in Methods, which I could not read (NOT FOUND).
- Stability across days: NOT FOUND.

Secondary sources (VERIFIED, full text, PMC):
- Regele-Blasco and Palmer 2026, Curr Res Neurobiol (PMID 42761557, PMC13587816), describing Li 2024: "comparable depolarization levels before and after the onset of the plateau". Silencing CA3 "led to a strong reduction in plasticity at the inhibited location". The experiments were in familiar environments, so "refinement and novel field formation continue in CA3 even in experienced animals". The model "generated uniformly distributed place fields within a few laps", and "In vivo experiments will be needed to validate this prediction." The same review gives CA3 recurrent connection probability as "∼4%", citing others.
- Raus Balind et al. 2026, Sci Adv (PMID 42600010, PMC13475495), dendritic plus somatic Ca imaging of CA3 cells in behaving mice. Of 63 plateaus, "95% of the cases (n = 60 of 63 plateau events), somatic activity did not substantially change". Three formed new fields: "n = 3 plateaus in three cells, 5%; in-zone/out-of-zone fold increase: 5.1 ± 1.4". New fields showed "no shift", consistent with a symmetric kernel. The authors say Li 2024 "mostly studied PF induction by strong depolarizing somatic current injections". They suggest induction "may require an additional gating factor". They caution that GCaMP8s "may interfere" with plateau signalling.

## Q2. Mishra, Kim, Guzman, Jonas 2016, Nat Commun 7:11552

PMC4869174. VERIFIED (full text, PMC JATS). Earlier audit 2026-11-01 already gives 178.0±22.1% (n=9) and 159.3±11.5% (n=17).
- Preparation: acute slices, rats aged 21 to 29 days. Stimulation in stratum oriens. Bath has "2 mM CaCl2" and 1 mM MgCl2. "All recordings were made in the presence of 10 μM gabazine", so GABA-A inhibition was blocked. Recordings were at about 22 °C, with a subset at about 33 °C.
- Protocol: "300 repetitions of a single presynaptic stimulation paired with a postsynaptic AP at different time intervals at 1 Hz" (Methods).
- Not burst-dependent: "in none of the STDP experiments, multiple spiking occurred during the induction period". The owner's "burst-dependent" label for Mishra is not supported.
- Window: "nearly symmetric and surprisingly broad, with a maximum near Δt=0 and a half-duration of 142 ms" (Results). At about 33 °C: "202.2±25.3% for Δt=+10 ms; 6 cells", "half-duration 133 ms".
- No LTD branch. They ask: "If STDP induction at CA3-CA3 synapses is symmetric, and an LTD component is lacking, how is stability achieved". Suggested answers are homeostatic plasticity at CA3-CA3 or mossy fibre synapses (Discussion). They report young-animal LTD only as "unpublished observations".
- Associative only: presynaptic alone gave 102.8±2.9% (6 cells) and postsynaptic alone 95.7±4.4% (6 cells).
- HFS comparison: 196.8±18.4% (14 cells).
- NMDA and Ca dependence. D-AP5 gave 101.2±5.2% (7 cells, pre-post) and 100.5±4.2% (6 cells, post-pre). 20 mM EGTA gave 101.8±7.2% (8 cells) and 103.0±9.0% (6 cells). Nimodipine gave 91.1±6.0% (5) and 105.0±6.1% (5). Spine Ca summation curve half-duration was 69 ms.
- Model: 3,000 integrate-and-fire neurons, connection probability 0.5. Symmetric kernel y = Exp[-Abs(Δt)/τpot], with τpot set to one storage cycle. Capacity was 58.1 patterns with the symmetric rule against 4.5 with the asymmetric rule. They add that "asymmetric rules may be superior for the storage and recall of temporal AP sequences".
- Per-pairing size: (178 − 100)% / 300 pairings, about 0.26% per pairing. This repeats the 2026-11-01 arithmetic.

## Q3. Brandalise, Carta, Helmchen, Lisman, Gerber 2016, Nat Commun 7:13480

PMC5116082. VERIFIED (full text, PMC JATS).
- Preparation: "All other experiments were performed in slice cultures" (6-day-old rats, 21 to 28 days in culture). Acute slices from 3-week-old rats were used for one figure. Bath has 2 mM CaCl2 and 2 mM MgCl2, at 34 °C. Intracellular "picrotoxin (1 mM)" was used in all experiments, so the recorded cell's GABA-A inhibition was blocked.
- Single bAP: "paired a single bAP with synaptic input over 50 trials at 0.3 Hz", which gave "did not induce LTP (2.2±2.4%, n=5, P=0.7)". With one AP after 10 ms, "an NMDA spike was never observed (n=5)".
- Burst: "three APs at 200 Hz" after 10 ms evoked an NMDA spike in 61.2±9.3% of trials, giving "strong LTP (44.9±9.9%, n=5".
- Burst without NMDA spikes: a dendritic hyperpolarizing pulse blocked the NMDA spikes, and LTP fell to 3.76±3.84% (n=5). In the same cells without the pulse, NMDA spikes recovered (59.5±7.2%) and LTP was 43.9±2.9%.
- Subthreshold ITDP (rCA3 then mossy fibre, 10 ms, 60 pairings at 0.1 Hz, no APs) gave 41.9±2.3% (n=13 of 16). The NMDA spike count mattered: below 10% of trials gave 1.1±0.1% (n=3). Correlation with LTP: r=0.79, n=16. "a critical number (∼10) of NMDA spikes is required".
- Bidirectional tests: TBOA raised the NMDA spike rate to 46.4% and LTP to 65.1±4.3% (n=8). Hyperpolarization to −74 mV gave −1.2±0.5% (n=7). The same cells at −60 mV gave 58.1±2.9%.
- Timing window: only +10 ms was tested. No full window or LTD branch is reported (NOT FOUND).
- Caveat in the paper: "single spikes may be able to more powerfully affect NMDA spikes or other dendritic processes in vivo".

## Q4. Other CA3 recurrent plasticity data

- Debanne, Gähwiler, Thompson 1998, J Physiol 507:237 (PMC2230782). VERIFIED-ABSTRACT, plus full text read via the PMC page reader (the JATS had no body). Preparation: paired CA3-CA3 recordings in slice cultures, 2.8 mM Ca, cultures 2 to 4 weeks old. LTP for a single post AP near the EPSP peak: "155 ± 26 % of the control amplitude" (n=6), with "fifty to eighty repetitions" at 0.3 Hz. LTD with post before pre at 70 ms: "68 ± 7 % of the control amplitude" (n=5). At 200 ms: 89±3% (n=3, not significant). Synchronous pairing: "71 ± 3 %" (n=3). Abstract: "The sign of the change in synaptic strength is a function of the relative timing". Also: "LTD was induced if single pre- and postsynaptic action potentials occurred synchronously." LTP needed NMDA receptors. This is the asymmetric ms window, with an LTD side reaching at least 70 ms. Mishra suggests the difference from their result is developmental: "cultured cells are likely to be less developed".
- Bi and Poo 1998, J Neurosci 18:10464 (PMC6793365). VERIFIED-ABSTRACT. Dissociated hippocampal cultures, not identified CA3-CA3 synapses. LTP within "20 msec after", LTD within "20 msec before". "Significant LTP occurred only at synapses with relatively low initial strength".
- Montgomery, Pavlidis, Madison 2001, Neuron 29:691. VERIFIED-ABSTRACT. CA3 pairs in organotypic slices: "two CA3 neurons can be connected entirely by silent synapses"; LTP expression "postsynaptic". No timing window.
- Miles and Wong 1987, Nature 329:724. VERIFIED-ABSTRACT. Tetanus revealed latent polysynaptic CA3 pathways. "The efficacy of recurrent inhibitory circuits was also reduced", which "leads to the emergence of synchronous firing in groups of CA3 cells".
- Bains, Longacher, Staley 1999, Nat Neurosci 2:720. VERIFIED-ABSTRACT. Synchronous CA3 activity "induced persistent strengthening of active positive-feedback synapses", "increasing probability of future synchronous network activation". LTD under partial NMDA block reversed it.
- Behrens et al. 2005, Nat Neurosci 8:1560. VERIFIED-ABSTRACT. LTP-inducing stimuli generate sharp wave-ripples that "originate in CA3". Induction is NMDA-dependent and blocked by low-frequency stimulation.
- In vivo synapse-level CA3-CA3 timing data: NOT FOUND. The only in vivo evidence is Li 2024 (pathway silencing plus Vm), backed by Raus Balind 2026 (imaging, 3 of 63 plateaus formed fields).
- Pavlides (in vivo CA3 recurrent LTP): not searched by name. NOT FOUND in my searches.

Printed range at CA3-CA3:
- Asymmetric ms STDP: culture only (Debanne 1998; Bi and Poo 1998 not CA3-identified).
- Symmetric, about 140 ms half-duration, potentiation-only STDP from single APs: acute slices, P21 to P29, 2 mM Ca, gabazine (Mishra 2016).
- Burst or NMDA spike requirement: mostly slice cultures, picrotoxin in the cell (Brandalise 2016).
- Symmetric seconds-scale BTSP: in vivo, adult mice, plateau-gated; main-text window about 10 s (Li 2023/2024). In vivo plateaus formed fields in about 5% of cases (Raus Balind 2026).

## Q5. Stability or runaway of CA3 recurrent excitation with plasticity

- Miles and Wong 1987, J Physiol 388:611 (PMID 3656200). VERIFIED-ABSTRACT. With picrotoxin, CA3 "discharge of hippocampal pyramidal cells to become synchronized". Synchronous events "occurred rhythmically at intervals of 0.5-3 s and grew in amplitude with time". Polysynaptic events were evoked by "bursts of three or more action potentials".
- Staley, Longacher, Bains, Yee 1998, Nat Neurosci 1:201. VERIFIED-ABSTRACT. Burst duration "is limited by depletion of the releasable glutamate pool at these recurrent synapses". Inhibition "further limit burst duration but are not necessary for burst termination".
- Staley et al. 2001, J Neurophysiol 86:2736. VERIFIED-ABSTRACT. Burst timing is explained by "recovery of a pool of synapses from burst-induced depression".
- Bains 1999 (above): potentiation of recurrents raises the probability of synchronous network events (positive feedback). LTD reverses it.
- Miles and Wong 1987 Nature (above): tetanus both strengthens excitatory paths and weakens recurrent inhibition, and synchrony follows.
- Mishra 2016 Discussion: with a symmetric rule and no LTD, stability is an open question; homeostatic plasticity is proposed.
- Li 2023 preprint model: stability comes with "uniform inhibitory feedback" (attractor bump).
- Theory (cited from 2026-11-02_package_redesign_literature.md, not redone): Zenke 2013, 2015 and 2017 argue that fast compensatory processes (seconds to minutes) are needed next to Hebbian plasticity in recurrent networks.
- Model comparison, not a recommendation. The model's day-3 transient (CA3 0.44 to about 1.6 Hz in one seed of four) with recurrent w/w_start spreading to 0.02 / 1.02 / 2.0 (5th / 50th / 95th) looks like the in vitro picture: potentiated recurrents, more synchronous events, and limits set by depression, depletion and inhibition. No paper gives a printed in vivo rate threshold or w/w_start spread for CA3 runaway (NOT FOUND).

## Synthesis

(a) Rules the printed data support at CA3-CA3, by condition:
- Symmetric seconds-scale BTSP is the only in vivo evidence. Conditions: a postsynaptic plateau (induced with 1 nA, 500 ms, about 5.8 trials); presynaptic CA3 activity near the plateau; EC input for updating. DG is not needed.
  - The window in the reachable text is about 10 s, not +-2 s. The final paper's kernel was not readable.
  - Silencing CA3 via PV interneurons reduces the potentiation. That is evidence the rule sits on recurrents, not evidence that inhibition gates it.
  - Natural plateaus form fields only about 5% of the time (Raus Balind 2026).
- Symmetric, about 140 ms, potentiation-only STDP from single pre and post spikes in acute slices (Mishra 2016). Conditions: NMDA receptors, L-type channels, 2 mM Ca, GABA-A blocked, P21 to P29, 300 pairings. This rule is not burst-dependent.
- Burst or NMDA-spike-gated LTP (Brandalise 2016). A single bAP gives nothing; 3 APs at 200 Hz or about 10 NMDA spikes give about 40 to 65%. Inhibition was blocked, mostly in cultures, and only +10 ms was tested.
- Asymmetric ms STDP with an LTD side (Debanne 1998). Seen only in slice cultures at 2.8 mM Ca, where synchronous pairs give LTD.

(b) Set 3 today: an additive, near-balanced, 20 ms pair STDP that acts on every pre/post pair with no burst or plateau condition.
- Its shape matches only the culture data (Debanne 1998).
- It conflicts with the adult acute-slice data in three ways:
  - Mishra's window is symmetric, about 7 times wider in half-duration (142 / 20), and has no LTD.
  - Brandalise finds that single bAPs do not potentiate.
  - In vivo, Li reports a plateau-gated, seconds-scale, symmetric rule.
- Set 3's per-pair LTD from post-before-pre and synchronous pairs has support only in cultures.
- Without a burst, NMDA-spike or plateau condition, the rule is not supported by any adult or in vivo dataset found.

(c) Runaway and stability:
- Slice work shows CA3 recurrents are positive feedback. Potentiating them raises the probability of synchronous events (Bains 1999). Removing inhibition gives synchrony at 0.5 to 3 s intervals (Miles and Wong 1987). Bursts end through synaptic depletion more than through inhibition (Staley 1998).
- The two rules with in vivo or adult support (Mishra, Li) are potentiation-dominated. Mishra names stability as unsolved. Li's model relies on uniform feedback inhibition.
- So the data imply that CA3-CA3 plasticity needs an outside limit: inhibition, short-term depression, homeostasis, or a sparse gate such as plateaus. A transient day-3 rise with a broad weight spread is the kind of event the slice literature describes. No printed in vivo threshold exists to judge its size.

(d) Gaps:
- The final Cell full text was blocked, so these are unconfirmed: the +-2 s window, kernel constants, weight bounds, connection probability, and the erratum's content.
- No printed experiment shows "high firing without plateau gives no field" in CA3 (NOT FOUND in the preprint main text). The nearest is Brandalise in vitro.
- No in vivo CA3-CA3 spike-timing data. No CA3-CA3 timing window at physiological Ca (1.2 to 1.5 mM). No test with inhibition intact (Mishra and Brandalise both blocked GABA-A).
- Adult LTD rules at CA3-CA3 and depotentiation rules for BTSP in CA3 were not found.
- Pavlides was not checked by name. Debanne 1998 numbers came via the page reader, not raw JATS.

## Access log (2026-11-02)

- PubMed efetch abstracts: 39454575, 9490845, 10195144, 10412061, 11731533, 3670374, 3656200, 16222227, 9852584, 11301028, 39864437.
- PMC idconv: 39454575 is not in PMC. PMC4869174, PMC5116082 and PMC2230782 resolved.
- PMC efetch JATS full text: PMC4869174, PMC5116082, PMC13587816, PMC13475495, PMC11407500, PMC11519319. PMC2230782 and PMC12614050 had no body (metadata only).
- Li 2024 final, blocked and not bypassed:
  - cell.com fulltext and showPdf: HTTP 403, for curl and WebFetch.
  - sciencedirect: HTTP 403.
  - Elsevier API: 401 without a key, and metadata only on the default view.
  - TMC digital commons PDF: Cloudflare challenge.
  - A second curl of the bioRxiv HTML was refused by the session permission system as a bot-check workaround. The preprint was then read through WebFetch only.
- OpenAlex and Semantic Scholar: OA status hybrid, CC BY, no repository full text.
- Europe PMC search: CA3 plus BTSP, 2023 to 2026, 89 hits; the first 25 titles were screened.
- No email or personal data was sent to any service. No .env file was read.
