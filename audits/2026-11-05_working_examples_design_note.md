# Working examples first: comparison and ranked candidate changes (2026-11-05; owner rule, literature and files only, 0 EUR)

Sources:
- `audits/2026-11-05_sammons2024_extraction.md` (A; F1518 to F1537)
- `audits/2026-11-05_partial_cue_models.md` (C; F1538 to F1555)
- `audits/2026-11-05_hippocampal_snn_sources.md` (E; F1556 to F1569)
- our live circuit (`a0/our_ca3_settings.py` -> `results/our_ca3_settings.json`) and harness files

Agents ran on Sonnet (owner).

**Citation correction:** the DOI given (10.1007/s10827-024-00881-3, PMID 39285088) is **Kopsick, Kilgore, Adam and Ascoli 2024** (J Comput Neurosci), the gamma-in-theta completion model. "Sammons et al. 2024" is PNAS (doi 10.1073/pnas.2312281120), a sequence-replay LIF model with no cue test (used only for E/I balance numbers). The A audit keeps its file name because fact rows cite it.

## Searches run (all three audits list exact queries, databases and hit counts)

Questions asked:
- "Has a spiking CA3 or attractor network completed a partial or degraded cue, and with what settings?"
- "spiking attractor network pattern completion"
- "sparse recurrent spiking associative memory"
- "gamma-locked pattern completion CA3"
- "theta-gamma coding spiking memory retrieval"
- "cell assembly recall partial stimulation spiking"
- "attractor recall balanced network"
- "engram reactivation spiking model"
- the four owner-named sources
- the PMC8423376 survey as a map

**Search limits today:** PubMed esearch (SOLR 500) and Europe PMC (503) were down. The agents used OpenAlex, Semantic Scholar, Crossref, PMC efetch and publisher pages instead. Hit counts may be incomplete.

## 1. Working examples against ours

| | Cells (E / I) | Cells per memory | Recurrent p, in-degree | Within-memory weight vs start | Inhibition | Cue: what and how timed | Cue size that completes | Pass criterion | Repeats / test span | Homeostasis |
|---|---|---|---|---|---|---|---|---|---|---|
| **Ours (S10c, CF g66)** | 8,000 / 1,000 (one I type, no I->I) | 219 to 358 (2.7 to 4.5%) | 0.057, 456; 12 to 20 own-memory | 4 x cap (Q6b W 1); CX ii mean 0.81, TC 0.5 | recruited global CA3i (E->I 0.04 x 8; I->E 0.12 x 3) | upper: 50% of core bursting about 6 spikes in 28 ms, onsets within 10 ms, 3 cycles at 8 Hz. PC1: 50% of the place's EC input removed (asynchronous) | upper: 5 of 8 in CX ii; PC1: none | B rise of at least 1 spike per B cell in 300 ms, at least 2 x silent, above g1 | 1 to 2 plateaus per cell over 4 days; tested day 5 | sum normalisation (base i), 6-d decay or TC |
| Kopsick 2024 (F1518 to F1537, F1543 to F1546) | 75,377 PC / 8,676 I (7 types) | 275 best (0.37%); 150 to 600 stable | 0.025, about 1,884 | about 21.8 x (w*max = 6000 / size) | 7 interneuron types; no gamma-gated inhibition | each cued PC forced to fire 4 spikes in one 20 ms window; patterns 200 ms apart | 50% default; holds to a 30% cue; weak at 5% | reconstruction accuracy above 0 (10 ms bins) | 15 to 95 presentations; seconds | divisive downscaling every 5 presentations |
| Luboeinski and Tetzlaff 2021 (F1538 to F1542) | 1,600 / 400 | 150 (9.4%) | 0.1, about 160 | NOT FOUND in text | constant I weights | 50% of assembly stimulated for 0.1 s | 50% | see C audit | one learning stimulus; recall after hours (late-LTP model) | STC-based late phase |
| Bush et al. 2010 (F1547, F1548) | 100 / 0 (global inhibition) | 10% | see C audit | about 70 x (DERIVED) | global theta-modulated, off at recall | 5 of 10 cells | 50% | see C audit | stated in audit | NOT FOUND |
| de Almeida 2007 (F1549, F1550) | 30 E + synchronous GABA | 7 | | | gamma winner-take-all | 6 of 7 cells; recall in 1 to 2 gamma cycles (5 ms window) | 86% (not swept) | | | |
| Zenke 2015 (F1551, F1552) | 4,096 / 1,024 | 400 (9.8%) | | learned (plasticity network) | iSTDP | up to 75% of input occluded | at least 25% | | | multiple homeostatic terms |
| Aguiar 2006 thesis (F1556 onward) | CA3 200 / 20 | 10 (5%) | in-degree 80 of 200 | set so 6 to 7 active inputs fire a cell | feedback I holds 5% activity | EC volleys at 10 Hz (imposed) | 80% perfect; 60%: 70 to 90%; under about 40% none | recall quality | no consolidation; under 100 ms | none |
| Chua and Tan 2017 | 3,200 / 800 | 100 (3.1%) | 0.1875 | STDP plus heterosynaptic | | 0.75 / 0.5 / 0.25 cues | weak (SNR 0.72 / 0.66 / 0.55; chance 0.5) | SNR | 500 ms; 20 s gap | heterosynaptic |
| Hummos 2014 | 63 PC | 10 EC cells | | | OLM + short-term depression | 80% cue | 80% (correlation 0.98 vs 0.8 in) | correlation | seconds | none |
| Kamijo 2026 bioRxiv (F1554, partial read) | | | | | | | | | | collapse when active fraction x in-degree > 20 to 40 |

Rows Kim and Kim 2025 (on file), Jahnke 2015 (replay, not a cue test), Trujillo and Eliasmith 2014 (no partial cue) and Shrivastava 2024 (closed access) are kept out of the ranking.

## 2. What the working examples share, and where we differ

1. **The cue is cells of the memory fired synchronously** (1 to 20 ms windows, often 50% of the memory). **No working example completes from a reduced, asynchronous place or EC input, which is what our PC1 "50%" cue is.** Our upper-bound probe already matches their cue form (onsets within 10 ms, about 6 spikes in 28 ms). Our PC1 target has no published working example (searched; none found).
2. **The pass criteria are much looser than ours.**
   - Kopsick passes on reconstruction accuracy above 0.
   - Chua and Tan report SNR 0.55 to 0.72 against 0.5 chance.
   - Our CP2 rule asks for at least 1 extra spike per B cell in 300 ms, at least 2 x silent, and above g1.
   - Some of our "fails" (TC upper +0.04 to +0.30, CX i +0.35 to +0.75) may count as completion by their measures. This is not yet computed: the probes store mean counts, not 10 ms bins.
3. **Within-memory weights are far stronger:** about 22 x (Kopsick) to about 70 x (Bush), set by many presentations (15 to 95). Ours is capped at 4 x, set by 1 to 2 plateaus, and only about 0.75 of own-memory pairs reach it.
4. **Inhibition is feedback in a working window**, usually constant. Too strong suppresses recall and too weak gives runaway (C common settings). Several models have more than one I type (Kopsick 7; Hummos OLM). Ours is one recruited global type with no I to I, and recruited CA3i was the measured block (XD, IL).
5. **Absolute memory size is not the gap.** Working sizes are 150 to 400 cells (about 100 fails); ours is 219 to 358. The fraction falls between their two clusters (0.3 to 0.4% and 9 to 10%).
   - Kamijo's collapse index (active fraction x recurrent in-degree): ours is 0.027 to 0.045 x 456 = 12 to 20, just under its 20 to 40 range.
6. **No example tests days.** All test within seconds to hours. Luboeinski and Tetzlaff 2021 is the one example with consolidation (tagging and capture over hours; the closest reference for our TC rule). Multi-day stability with completion has no working reference; that side is ours to solve.

## 3. Ranked candidate changes (by expected size of effect, with predicted cost per test)

| Rank | Candidate | Why (difference) | Test | Predicted cost |
|---|---|---|---|---|
| 1 | **Measure with the literature's criteria** (no model change) | criterion gap (item 2) | add a harness record of 10 ms binned spikes per core cell in the upper and PC1 reads, and score Kopsick's reconstruction accuracy and overlap correlation beside the CP2 rule; one seed per base on the PC first | PC: 1 to 2 jobs x about 1.5 to 2 h, **0 EUR**; full 8 seeds in the next wave at no extra job cost |
| 2 | **Name the target precisely** (no run) | cue-form gap (item 1) | owner decision: is the goal "50% of the memory's cells cued synchronously" (the literature's partial cue = our upper probe at 50%; also run 30% and 70%) or "50% of the place's EC input" (no working example)? | **0 EUR** |
| 3 | **Stronger, repeated within-memory potentiation** with TC kept (base i) | weight gap (item 3): 4 x and 1 to 2 events, against 22 to 70 x and 15 to 95 presentations | raise the own-plateau cap to 8 x and 16 x (Li's W scale rescaled), keeping the TC capture rule and the G1 to G3 gates; Kopsick's cap scales as 1 / size, so a declared cap = constant / core size is the literature form | 2 caps x g66/g1 x 4 seeds = 16 jobs, at most 6 per cpx62: about 3.0 h, **about 0.75 EUR** |
| 4 | **Feedback inhibition held in a window** (fixed, not recruited past it), possibly a second I type | inhibition gap (item 4) | a probe-time sweep of CA3->CA3i drive (x 0.5, x 0.75) during recall only, on the TC base i states; harness only | 8 jobs per level, 2 levels = 16 jobs, **about 0.75 EUR**; or 4 jobs (2 seeds) as a pilot, about 0.25 EUR |
| 5 | **More presentations per memory** (replay or repeated plateaus) | repeats gap (15 or more in Kopsick) | literature first: CA3 replay counts per episode and whether replay potentiates (Q18 notes: plateaus are largely absent in SWRs) | literature only, 0 EUR, before any design |
| 6 | **Volley-structured place drive** for the PC1 target (if the owner keeps it) | Aguiar's EC volleys at 10 Hz | deliver the place's EC drive in theta or gamma volleys instead of Poisson, then run PC1 at 50% | harness change + 16 jobs, about 0.75 EUR; only after ranks 1 and 2 |
| 7 | Dendritic branches (design note 2026-11-05) | no working example uses them for completion; placement capped on paper | as proposed | about 0.8 EUR; deferred |

## 4. Steps D (kept, after A to C)

- **Synchrony in our own files:** our upper probe already meets Kopsick's window (onsets within 10 ms; their window is 20 ms), so synchrony is not the gap for the upper cue. The steady and PC1 cues have no window. That only matters if rank 2 keeps the EC-input target.
- **Structural plasticity literature:** stays queued. Lower priority now, since no working example needs it.
- **Target calibration:** is rank 1 plus rank 2.

## 5. Recommendation

Do ranks 1 and 2 first: both cost 0 EUR. They may show the model already completes by the published criteria (CX i, TC upper), and they decide the target. Then rank 3, the largest model difference, as one declared wave of about 0.75 EUR, with gates G1 to G3 kept so specificity is not traded away again.
