# Extraction of the "Sammons 2024" CA3 gamma-in-theta pattern-completion model (2026-11-05)

Literature-only. No simulation of ours was run, no code of ours edited, nothing committed. Downloaded files are untrusted
data, kept under the session scratchpad (`...\scratchpad\paper\` for paper text, `...\scratchpad\sammons_code\` for repo
files), never executed. No code copied into this repo.

## 0. Attribution correction (read first)

The DOI in the task, 10.1007/s10827-024-00881-3 (PMID 39285088, PMC11470887), is **not Sammons**. It is
**Kopsick JD, Kilgore JA, Adam GC, Ascoli GA. "Formation and retrieval of cell assemblies in a biologically realistic
spiking neural network model of area CA3 in the mouse hippocampus." J Comput Neurosci 52(4):303-321 (2024 Nov;
epub 2024-09-17).** (PubMed esummary for 39285088 confirms the authors.) This is the paper with the 20 ms gamma window
inside a 200 ms theta window, so it is the intended target; the facts library already holds it as "Kopsick 2024"
(F0070, F0196, F0255 to F0269, F0317, F0490 to F0494, F0538, F0664).

"Sammons et al." is a different paper, cited by Kopsick in the Discussion as "another recent model of pattern completion
in CA3 [that] reflected the mouse network size, but again not the neuronal and synaptic diversity":
**Sammons R.P. et al. "Structure and function of the hippocampal CA3 module." PNAS 2024, doi 10.1073/pnas.2312281120,
PMID 38289953, PMC10861929** (Crossref title match; the first-author initials and the rest of the author list were not
checked). It is a conductance-based LIF network model of
sequence **replay** (10 patterns of size M, sequentially connected with enlarged weights, I-to-E STDP balancing), has no
gamma or theta term (text search of the PMC full text for "gamma", "theta", "cue" found nothing), and is summarised in
section 9 only so the two are not confused.

What was read: Kopsick full text via PMC (NCBI efetch XML, all sections, Tables 1 to 4, all figure legends; equations
recovered from the XML TeX), the authors' two GitHub repositories (selected files), the Zenodo record metadata. The
Kopsick Supplementary Material 1 (docx on PMC) was not downloaded; the GitHub copy of the supplement PDF
(`supplementary_material/plos_comp_bio_support_info_ca3_cell_assembly_manuscript.pdf`) has captions only in its text layer
(Supp Figs 1 to 3; numbering differs from the main text's "Supplementary Fig. 1 to 6"), figure images not read. Result
curves are in figures that were not read as images, so numeric accuracy values are given only where the text states them.

## 1. Searches run

| # | database | exact query / call | outcome |
|---|---|---|---|
| 1 | local | grep -i "sammons\|39285088\|gamma.*CA3\|CA3.*gamma" facts/facts.csv, papers/INDEX.md, README.md | Kopsick rows only; no Sammons row; no INDEX entry |
| 2 | PubMed E-utilities | esummary db=pubmed id=39285088 retmode=json | Kopsick et al., J Comput Neurosci 52(4):303-321; PMC11470887 |
| 3 | PMC E-utilities | efetch db=pmc id=11470887 retmode=xml; parsed with paper-lookup jats_to_text.py (full body present) plus own table/TeX parser | full text, 4 tables, 8 figure legends |
| 4 | PubMed E-utilities | esearch term="Sammons[Author] AND CA3 AND (pattern completion OR module)" | **failed**: HTTP 200 body "Search Backend failed ... Cannot connect to SOLR" |
| 5 | Crossref | works?query.bibliographic="Sammons Structure and function of the hippocampal CA3 module"&rows=3 | top hit 10.1073/pnas.2312281120 (PNAS, 2024-01-30) |
| 6 | PMC ID Converter | idconv/api/v1/articles/?ids=10.1073/pnas.2312281120&format=json (no email) | PMID 38289953, PMC10861929 |
| 7 | Europe PMC | search?query=DOI:10.1073/pnas.2312281120 | **failed**: errCode 503 (still down) |
| 8 | PMC E-utilities | efetch db=pmc id=10861929 | full text + Table 1 of Sammons PNAS |
| 9 | GitHub API | repos/jkopsick/cell_assembly_formation_retrieval (+ contents, git tree, raw LICENSE probes) | analysis repo: license null, no LICENSE file (404 for LICENSE, LICENSE.md, LICENSE.txt, COPYING) |
| 10 | GitHub API | repos/jkopsick/simulate_formation_and_retrieval (+ git tree, raw files) | CARLsim projects; license MIT |
| 11 | Zenodo API | records/10870586 | CC-BY-4.0, one 1.04 GB zip |

No email or personal identifier was sent to any service.

## 2. Parameter table (Kopsick et al. 2024)

Tag key: V = VERIFIED (section/table/figure of the paper, or code file:line), D = DERIVED, N = NOT FOUND.

### Network

| quantity | value | tag and location |
|---|---|---|
| total neurons / connections | 84,053 / 176 million (8 neuron types, 51 connection types) | V Results para 1; Fig 1a (F0260) |
| PC count | 75,377 | V Fig 1a (F0261) |
| interneuron counts | AAC 1,482; BC CCK+ 168; BC 115; bistratified 2,281; ivy 1,459; MFA-ORDEN 562; QuadD-LM 2,609 | V Fig 1a, via F0490 |
| neuron model | Izhikevich 9-parameter single compartment, one per type; values in Table 1 | V Methods "Full-scale CA3 SNN" |
| PC Izhikevich (Table 1) | k 1.54, a 0.008, b -35.78, d 235, C 102, Vr -63.12, Vt -23.96, Vmin -38.70, Vpeak 36.40 | V Table 1; code `generateCONFIGStateSTP.h:78-80` agrees (C 102, k 1.54, a 0.008, b -35.78, Vpeak 36.40, Vmin -38.70) |
| Basket Izhikevich | k 0.995, a 0.004, b 9.264, d -6, C 45, Vr -57.506, Vt -23.379, Vmin -47.556, Vpeak 18.455 | V Table 1 |
| other types' Izhikevich values | AAC, BC CCK+, bistratified, ivy, MFA-ORDEN, QuadD-LM in Table 1 | V Table 1 (not copied here; see the paper) |
| synapse model | Tsodyks-Markram 5 parameter (g, tau_d, tau_r, tau_f, U) from Hippocampome.org; one unitary somatic effect per connected pair; conductance-based in CARLsim (setSTP lines carry tdAMPA 5 ms entries) | V Methods; Table 2 (F0493); reversal potentials and exact AMPA/GABA rise constants N in the paper text |
| PC-PC synapse | g 0.55 nS, tau_d 7.55 ms, tau_r 318.51, tau_f 21.45, U 0.27 | V Table 2 (F0493) |
| synaptic delay | 1 ms for all connections | V Methods; code `cfg.h` RangeDelay(1) on every connect |
| integration | RK4, fixed step 0.2 ms; CARLsim6, GPU | V Methods "Model implementation" |
| background drive | per-neuron lognormal current, mu 4.0 pA (PC), sigma^2 1.5 PC; during pattern presentations PC 4.0 / 1.0; AAC 4.0/1.25, BC 5.5/1.0, CCK 4.0/1.0, bistratified 4.0/1.0, ivy 5.5/1.0, MFA 4.0/1.25, QuadD 4.0/1.25 | V Table 3; code `train.cpp:122-130` (pyr 4.0,1.5; recall 4.0,1.0; others as table; the commented-out BC and ivy lines show 1.75 earlier) |
| resulting rates | PC 0.42 +/- 0.63 Hz; AAC 19.17; BC 8.2; CCK 0.49; bistratified 14.08; ivy 1.40; MFA 1.04; QuadD 5.70 Hz | V Table 3 |
| theta generation | **none**: no theta oscillator or theta-gated inhibition; theta is the 200 ms spacing of input pattern presentations | V Methods "Network training and testing protocol" |
| gamma generation | **none** in the circuit: gamma is the 20 ms width of the input burst; no gamma-paced inhibition | V same |

### Connectivity and storage

| quantity | value | tag and location |
|---|---|---|
| PC-PC p | 0.025 (code 0.0250664662) | V Fig 1a (F0262); code `cfg.h:243-244` |
| PC to AAC / BC / CCK+ | 0.015 / 0.020 / 0.017 | V Fig 1a via F0491 |
| AAC, BC, CCK+ to PC | each 0.027; QuadD / bistratified / ivy / MFA to PC 0.072 / 0.014 / 0.014 / 0.006 | V Fig 1a via F0491 |
| other I-to-I and I-to-E p | in Fig 1a (51 connection types) | V; not extracted here, figure image not read |
| PC-PC in-degree | 1,884 | D F0266 (75,377 x 0.025) |
| PC-PC weight init | uniform: all PC-PC start at w* = 0.625 (CARLsim weight unit), i.e. g = 0.625 x 0.553 nS at start in code; variant: normal, mean 0.5531 nS, SD 0.1201, min 0.3372, max 0.8971 (F0494) | V Methods and Table 4 note; code `cfg.h:243` RangeWeight(0, 0.625, 21.818), mean g 0.553062 |
| how patterns are stored | **learned**, not imposed: symmetric STDP between PCs, dw = A exp(-abs(dt)/tau), tau 20 ms; all PC-PC synapses plastic | V Methods "Long-term synaptic plasticity" |
| STDP scaling | w*_max = 6000/size; w*_init = 0.625; A = (w*_max - 0.625)/400; g_max = w*_max x g. Check at size 275: 6000/275 = 21.82, A = (21.82 - 0.625)/400 = 0.0530 (Table 4: 21.82, 0.053) | V formulas in Methods; D check |
| why 400 | "each of the 100 randomized spike trains during training contain 4 spikes on average", i.e. 100 presentations x 4 spikes = 400 coincident spike pairs fill w*_init to w*_max | V Methods |
| inhibitory plasticity | none (only PC-PC is plastic) | V (STDP "between PCs") |
| homeostasis | divisive downscaling of all PC-PC weights so mean returns to w*_init, applied after every 5 presentations (theorised slow-wave sleep); subtractive and none also tested | V Methods; Results |
| patterns stored | 3 | V |
| cells per pattern | 50 to 600 tested; best 275 | V; F0257, F0264 |
| fraction | 275/75,377 = 0.365% of PCs; paper's "0.33%" is 275/84,053 = 0.327% of all neurons | D (the paper's gamma-range quote, 0.067% to 0.8%, is relative to ~75,000 PCs: 50/75,377 = 0.066%, 600/75,377 = 0.80%) |
| assemblies | disjoint by default (PCs 1 to 275, 276 to 550, 551 to 825); 5% shared cells in the overlap study | V Methods; code `train.cpp:~762-790` (k += 275) |

### Drive and cue

| quantity | value | tag and location |
|---|---|---|
| training input | current injected into each assembly PC so it fires a randomized train of 4 spikes inside a 20 ms window; same train every presentation after the first | V Methods "Network training and testing protocol" |
| how forced | code: 20 one-ms steps; at each step a fixed share of the assembly (numIrrG = len(trainPat)/20 = 4 x 275/20 = 55 cells) gets an external current of 10000 (pA, a spike-forcing pulse) for that 1 ms step | V code `train.cpp:276-277, 726`; D 4 x 275 / 20 = 55 |
| jitter | spike times are random within the 20 ms window (a random permutation per spike slot, `createBetaPatternNoOverlap.m`); no further jitter | V |
| gamma window | 20 ms ("50 Hz"), imposed by the input burst length | V |
| theta | 200 ms gaps between successive pattern presentations ("5 Hz") | V paper; code runs 210 steps of background current after each 20 ms pattern (`train.cpp:744`, `test.cpp:790`), so 230 ms per pattern may be what ran; unresolved, see section 8 |
| one presentation = one theta cycle | yes; 5 presentations = 5 theta cycles while a mouse occupies a place field | V Methods |
| what "degraded" means | fewer assembly PCs fire in the 20 ms window: degradation 25 to 97.5%; the cued cells get the same 4-spike patterns as in training; **no spurious (non-assembly) cells and no extra noise** in the cue | V Methods "Degradation of input patterns ... decreasing the percentage of assembly PCs firing together"; Discussion states cues contained "only activation of assembly members" |
| default cue | 50%: 138 of 275 PCs per assembly (Fig 3d) | V F0265 |
| cue in overlap runs | equal proportions of shared and unshared members, e.g. size 300 at 50%: 135 non-shared + 15 shared | V Methods |
| test timing | 1 s test; three degraded patterns presented at the 500 ms mark; reconstruction window is the second half of the gamma cycle (gold box in Fig 2d) | V Fig 3c legend; Results ("during the second half of the gamma cycle") |
| spiking read-out bin | 10 ms bins, spikes clipped to 0/1 | V code `computePatternReconstructionNoOverlap.m` (binWindow = 10) |

## 3. Pass criterion

Pattern reconstruction accuracy (adapted from Guzman et al. 2016): Pearson correlations of binarised PC activity vectors
(all PCs, 10 ms bin): corr_in = corr(training input, test input), corr_out = corr(training output, test output);
accuracy = 100 x (corr_out - corr_in) / (1 - corr_in). "A non-zero pattern reconstruction accuracy would mean a cell
assembly was retrieved, with 100% accuracy meaning perfect assembly retrieval." So the stated pass line is **above zero**,
not a fixed percentage (V Methods; code `computePatternReconstructionNoOverlap.m`). Reported per pattern and averaged
over the three. A second metric for overlap, pattern specificity = 100 x (#PC(Ac) - mean over non-cued #PC(An)) / #PC(Ac).
Auto-association SNR = mean assembly weight / mean non-assembly weight.

## 4. Results (completion versus cue fraction)

Absolute accuracy percentages are in Figs 4 to 8, which were not read as images; only text-stated numbers are listed.

| result | value | tag |
|---|---|---|
| default demonstration | size 275, 65 repetitions, 50% cue (138 PCs): robust activation of the whole assembly | V Fig 3 |
| learning curve at size 275, 50% cue | first non-zero reconstruction at 15 presentations; inflection (second derivative) at 40; plateau from 55; best at 65 and 95 | V Fig 4a text |
| cue fraction at 40/65/95 presentation sets | "substantial" reconstruction until a **steep drop-off at 70% degradation** (i.e. cue of 30% = about 83 of 275 cells still completes in the sense of the text); only **weak** reconstruction at 95% degradation | V Fig 4b text |
| size 275 at 97.5% degradation | 1.68% (about 7 cells cued: D 0.025 x 275 = 6.9) | V Methods "Overlap" para; D |
| sizes 100 and 150 | best at 70% and 97.5% degradation; still weak completion with 2.5% of the pattern cued | V Fig 5b text |
| size 275 best across moderate and high degradation | 250 to 300 is optimum over cue level, training and overlap | V Discussion |
| stable range | 150 to 600 improves with training; under 150 worsens with more training (pattern interference; size 75 breaks at 95 sets, size 50 at 65 sets) | V (F0255, F0258) |
| overlap | 5% default: no loss at size 275, 200 to 600 stable; up to 20% overlap changes accuracy little; above 30% at 50% overlap; pattern specificity falls markedly; sizes 50 to 150 worse with overlap | V Fig 6, 7 text |
| synaptic saturation | accuracy near optimal when only 10% of assembly synapses are at maximum; SNR plateau above 94% | V Fig 8 text |
| network activity | asynchronous between patterns; PC firing during patterns confined to assembly members; interneuron rates unchanged by pattern presentation | V Results |
| fixed-point attractor | PCA of 10 ms bins shows fixed-point dynamics | V Supp Fig 3 (text only) |

Cue sizes that complete (text-stated): 50% (138 of 275) strongly; 30% cued (70% degradation) still "substantial" at the
drop edge. Cue sizes that fail: 5% cued (95% degradation) weak; 2.5% cued (97.5%) near zero (1.68%) for 275, weak but
non-zero for sizes 100 and 150.

## 5. Learning

Rule: symmetric STDP, tau 20 ms, between PCs only. Repeats: sets of 5 presentations of the 3 patterns; weights stored
after every 5; useful learning from about 15 presentations, best at 65 to 95; one presentation per theta cycle. Window:
the 20 ms gamma burst with 4 spikes per cell (the STDP tau equals the burst width). Training simulations last 70 s,
tests 1 s (V Methods). D check: 100 presentations x 3 patterns x 230 ms = 69 s, which fits the 70 s together with the
code's 210-step gap (100 x 3 x 220 ms = 66 s with the paper's 200 ms).

## 6. Ablations

Done in the paper: assembly size (50 to 600), training amount (5 to 100 presentations), degradation (25 to 97.5%),
overlap (0 to 50%), initial weights (uniform versus normal: no change, Supp Fig 2), downscaling (divisive, subtractive, none:
comparable accuracies; without downscaling the stable size range is narrower and accuracy falls with extra training).

**Not done (NOT FOUND in text, tables, legends, supplement captions):** removal of gamma or theta structure, changing the
window width, jitter of the cue, removal or change of inhibition (no interneuron lesion), E/I ratio changes. The paper
does not show what fails without gamma or theta, nor with altered inhibition. Gamma and theta are input timing only, so
the circuit's own inhibition is never gamma-gated; the paper claims only "simple recall" within one gamma cycle.

## 7. Code availability and licence

| item | location | licence |
|---|---|---|
| CARLsim training and test projects (the model) | github.com/jkopsick/simulate_formation_and_retrieval (main, pushed 2024-11-15) | **MIT** (LICENSE file, "Copyright (c) 2024 Jeffrey Kopsick"; API license key mit) |
| analysis, figures, downscaling (MATLAB, Python) | github.com/jkopsick/cell_assembly_formation_retrieval (pushed 2024-11-27) | **No licence** (GitHub reports none; LICENSE, LICENSE.md, LICENSE.txt, COPYING all 404). Treated as all rights reserved: read for parameter values only |
| figure data | zenodo.org/records/10870586, doi 10.5281/zenodo.10870586, one zip of 1.04 GB | CC-BY-4.0 |
| simulator | CARLsim6 Hippocampome branch (UCI-CARL/CARLsim6 feat/ca3net; jkopsick/CARLsim6 feat/CS6_hc_ca3) | not checked |

Project rule applies regardless: nothing copied; reimplement from the equations in section 2 with credit to Kopsick et
al. 2024. The MIT repo would permit reuse with the notice, but the model is a CARLsim GPU C++ project, so there is little to reuse.
The Zenodo zip and the GitHub supplement images were not downloaded or read.

## 8. Open questions

1. Theta gap: paper says 200 ms between patterns; code loops 210 background steps after each 20 ms pattern (`train.cpp:744`,
   `test.cpp:790`). Which was actually run is unresolved; effect on STDP is nil (gap >> tau) but the 70 s run length hints at 230 ms.
2. Absolute accuracy numbers (Figs 4 to 8) not read; if a numeric target is needed, read the figure images or the Zenodo
   data (1 GB).
3. Reversal potentials and exact AMPA/GABA rise and decay constants for the CARLsim conductance synapses are not in the
   paper text (Table 2 gives g, tau_d, tau_r, tau_f, U only); `cfg.h` setSTP lines carry tdAMPA 5 ms and similar (not
   fully extracted).
4. The cue is clean (assembly members only, no noise cells) and the test is a single 20 ms burst, so this paper does not
   show completion from a noisy or spurious cue, nor any dependence on inhibition or gamma. It gives a working set of
   numbers, not a mechanism test.
5. Their completion rests on a large recurrent in-degree (1,884) and very large forced-spike drive (4 spikes in 20 ms per
   cued cell = 200 Hz in-window) plus learned weights scaled so that one assembly's coincident input crosses threshold:
   own-assembly inputs per member 6.9 at size 275 (F0268) and about 3.5 from a 50% cue (F0269), together with w* up to 21.8
   times the initial weight (g_max about 12 nS at size 275, Table 4: g_max 12.07). That ratio (21.8x potentiation, from
   0.553 nS to about 12 nS per synapse) is the number to compare with our model's weights.
6. Sammons PNAS author list and its code availability not checked (out of scope: it is not the target model).

## 9. Sammons et al. 2024 PNAS in brief (not the gamma-theta paper)

Sequence replay in a conductance-based LIF network (V Table 1 of PMC10861929): C 200 pF, g_leak 10 nS, V_rest -60 mV,
V_thr -50 mV, refractory 1 ms, V_E 0, V_I -80 mV, constant background 200 pA, tau_E 2 ms, tau_I 4 ms, latency 1 ms,
adaptation tau 20 ms and strength 100 pA, sequence weight g_EE 50 pS, E-to-I 50 pS (c 0.01), I-to-I 200 pS (c 0.04), I-to-E
initial 200 pS (c 0.04), STDP eta 0.01, tau 20 ms, target rate 5 spikes/s. Ten patterns of M cells, N/4 inhibitory cells,
log-normal weights, I-to-E STDP balancing; a fraction of pattern 1 is depolarized to start replay. Experimental
connectivity there: 8.8% pairwise connection probability in octuple recordings (Fig 3 legend). It has no cue-fraction
completion test, so it is a source for E/I balance parameters only.

## 10. Facts library

New rows appended to `facts/facts.csv` (ids reported in the summary), used-in this file.
