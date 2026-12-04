# T1 band literature check: CA3 in-field (in-event) rate, median across cells

Date: 2026-11-02. Scope: printed numbers only, read from full text unless tagged otherwise.
Retrieval: Europe PMC search (REST), NCBI eFetch PMC JATS XML, PMC article HTML pages, OpenAlex OA lookup. No email or personal data sent to any service. Unpaywall not used.

Tags: VERIFIED (full text read), VERIFIED-ABSTRACT, VERIFIED-RECORD (identifiers only), NOT FOUND.
Note on quotes: printed ranges that use a dash in the original are rewritten here with "to"; every other word is verbatim.

Statistic labels used below:
- (a) peak = maximum of the cell's rate map (or of its field).
- (b) in-field mean = mean rate inside the place field (or inside event windows).
- (c) average = whole-session or whole-condition rate.

---

## 1. Komorowski RW, Garcia CG, et al. 2013, J Neurosci 33:8079 (PMID 23637197, PMC3667351, doi 10.1523/JNEUROSCI.5458-12.2013)

Full text read from the PMC HTML page. The PMC XML has no body because the publisher forbids it.

Task: rats, context-guided object association (two contexts, two pots/objects per context). Tetrodes in CA3 along the dorsoventral axis. Learning session n = 229 CA3 cells (dorsal 163, middle 35, ventral 31). Overtraining n = 167 (dorsal 96, middle 40, ventral 31). The context was familiar and the object problem was new in the learning session.

Table 1 "Peak and average firing rates during object sampling". Footnote: "The median (and range) for peak and average firing rates recorded during object sampling events."

| Row | Learning dorsal | Learning middle | Learning ventral | Overtrain dorsal | Overtrain middle | Overtrain ventral |
|---|---|---|---|---|---|---|
| Peak firing rate (Hz) | 7.0 (2.0 to 36.0) | 8.2 (2.0 to 23.0) | 4.6 (2.0 to 27.0) | 6.9 (2.0 to 29.9) | 6.3 (3.0 to 29.0) | 7.0 (3.0 to 31.0) |
| Average firing rate (Hz) | 0.60 (0.11 to 12.60) | 0.80 (0.11 to 2.80) | 0.40 (0.11 to 1.70) | 0.50 (0.10 to 9.70) | 0.70 (0.14 to 5.94) | 0.40 (0.12 to 8.50) |

- Population summary: MEDIAN across cells, with range. No SD or IQR. VERIFIED.
- Dorsal CA3 learning: median PEAK 7.0 Hz, range 2.0 to 36.0. VERIFIED. This is (a) peak. It is not an in-field mean.
- Dorsal CA3 learning: median AVERAGE rate during object sampling 0.60 Hz, range 0.11 to 12.60. VERIFIED. This is an in-event rate (b-like), but averaged over ALL object sampling events (all objects, locations and contexts). It is not restricted to each cell's own preferred event.
- Inclusion: "Only cells that had an average firing rate of at least 0.1 Hz across all object sampling events were included." (Methods). This matches the 0.10 to 0.11 Hz range floor. VERIFIED.
- "Average and peak firing rates during object sampling did not differ across DV levels" (Results). VERIFIED.
- Definition of "peak" in Table 1: not stated explicitly. Methods build object-sampling rate maps "in a similar manner for the combination of all object sampling events", so peak is most likely the maximum bin of that map. This is an inference, not printed.
- In-field mean rate (b) in the place-field sense: NOT FOUND (not printed anywhere in the text or Table 1).
- Event window definition: object sampling event runs from "when the animal's nose reached the rim of the pot" until digging or nose removal (Methods). VERIFIED.

## 2. Mizuseki K, Royer S, Diba K, Buzsaki G 2012, Hippocampus 22:1659 (PMID 22367959, PMC3718552)

Full text read (PMC JATS XML, body present).

Data: dorsal (septal third) hippocampus, 13 rats; "2,203 CA3 pyramidal cells from six of the rats". Silicon probes and tetrodes. Environments: open field 180 x 180 cm, linear track 250 cm, radial maze, zigzag maze. The text does not say whether the environments were familiar or novel. No familiar/novel split is given for these values.

Place-field inclusion for the in-field values: "only neurons with place fields with >2 Hz peak and >0.7 spatial coherence are included" (Fig. 5 legend). The field boundary is 10% of the peak rate (Methods).

How the per-cell value is built: Fig. 5G is "Average within- field firing rate"; Fig. 7H is "Average in-field firing rate". The values are taken from the smoothed rate map: "Peak firing rate, number of place fields, stability, and spatial information were computed from the smoothed rate map." The companion paper (item 3, same lab and same database) states "Peak and mean firing rate in the place field ... were computed from the smoothed rate map". So the per-cell value is the mean over field pixels of the smoothed rate map. It is not spikes divided by in-field time. This is VERIFIED for the 2013 wording and implied for 2012.

Open field:
- "The peak firing rate (CA1 = 12.4 Hz, CA3 = 13.5 Hz, P > 0.05)". CA3 peak 13.5 Hz. VERIFIED. Type (a).
- "within-field firing rate ... (CA1 = 4.60 Hz, CA3 = 5.12 Hz; P > 0.05; Fig. 5G)". CA3 in-field 5.12 Hz. VERIFIED. Type (b).

Linear track:
- "CA3 (in-field = 7.1 Hz; peak = 12.4 Hz) pyramidal cells". VERIFIED. In-field 7.1 Hz is type (b); 12.4 Hz is type (a).
- CA1 on the track: "infield firing rate (7.5 Hz; Fig. 7H) nor peak firing rate (14.5 Hz)". VERIFIED.

Mean or median across cells: NOT STATED for 5.12, 7.1, 13.5 or 12.4 Hz. No "mean", "median", SD, IQR or test name sits next to these numbers. What the surrounding text shows:
- The same open-field paragraph labels its neighbouring values as medians: information is "1.31 bits per spike; median, P < 0.00001, rank sum test". Field size is printed as "The mean place field size ... (1,775 cm2, median)", which shows that the word "mean" is used loosely and the figure printed is a median.
- Phase span and skewness in the paper are likewise "median" with rank sum tests.
- Means are labelled explicitly where used: "mean ± SD, P < 0.0001, t-test" (ISI peak) and RUN mean rates "CA3 = 0.50 ± 0.78 Hz".
- Inference: the paragraph convention suggests 5.12 and 7.1 Hz are medians across cells. The paper does not print this, so the population statistic must be tagged UNLABELED (probably median).
- n of CA3 place cells behind 5.12 Hz: NOT FOUND in the text (shown only in figures). On the track, phase precession used "CA3 ( n = 85) place cells" (Fig. 14 legend), which gives the order of magnitude for track fields. VERIFIED.
- Distribution shape for Fig. 5G and 7H: shown only as figure panels. No percentiles printed: NOT FOUND.

Overall rate (c): "RUN (CA1 = 0.88 ± 1.23 Hz; CA3 = 0.50 ± 0.78 Hz)", printed as mean ± SD across all cells, all mazes. VERIFIED. SD larger than the mean means a strongly right-skewed distribution.

## 3. Mizuseki K, Buzsaki G 2013, Cell Reports 4:1010 (PMID 23994479, PMC3804159)

Full text read (PMC author manuscript XML).

Data: 7,327 neurons, EC and hippocampus, 11 rats. The place-cell analysis is on "the square maze" (open field). Familiar vs novel is compared for session rates elsewhere in the paper, not for within-field rates.

- Definition: "Peak and mean firing rate in the place field ... computed from the smoothed rate map." VERIFIED.
- Distribution of the CA3 within-field mean rate: "Only 4.6% of CA1 pyramidal cells (8.4% CA3) sustained ≥10 Hz within-field rates". VERIFIED.
- "the majority (89.6% CA1; 71.4% CA3) fired below the mean theta frequency (~8 Hz)". VERIFIED.
  So 71.4% of CA3 place cells have a within-field mean below about 8 Hz, which means the CA3 MEDIAN within-field mean rate is below about 8 Hz. This is a printed bound. It is not a printed median.
- Shape: "mean within-field firing rates of CA1 and CA3 pyramidal cells showed skewed distribution ( Figures 3A and S3 )". VERIFIED.
- Correlations, CA3: within-field vs peak R = 0.78; within-field vs session mean R = 0.50. VERIFIED.
- Printed CA3 median or other percentiles of the within-field rate: NOT FOUND in the main text. They appear in Fig. 3A and Fig. S3 only; the histograms were not read numerically.
- Field criteria for Fig. 3: "Place fields were defined by >10% peak firing rate and spatial coherence > 0.7". VERIFIED.

## 4. Dong C, Madar AD, Sheffield MEJ 2021, Nat Commun 12:2977 (PMID 34016996, PMC8137926)

Full text read (XML). Method: two-photon Ca2+ imaging (GCaMP6f) in dorsal CA1 or CA3a of head-fixed mice on a treadmill in novel environments: "we use two-photon Ca 2+ imaging to longitudinally record". The only "Hz" in the text is the frame rate ("acquired at around 11 Hz"). No firing rates in Hz: NOT FOUND (none exist; imaging study).

## 5. Li Y, Briguglio JJ, Romani S, Magee JC, CA3 mechanisms (bioRxiv 10.1101/2023.05.30.542781; Cell 2024, doi 10.1016/j.cell.2024.09.041)

- Record: Cell 2024 version exists (VERIFIED-RECORD; OpenAlex marks it hybrid OA, but it is not in PMC). The publisher full text was not read.
- Preprint full text was read through a fetch tool (summary of the page, not raw text). It reports whole-cell Vm recordings: "whole-cell intracellular membrane potential (Vm) recordings from a set of CA3 pyramidal neurons (n=185) in head-fixed mice". AP rates appear only as unitless or figure-based ("modulation of AP rate perhaps by animal running speed").
- Printed CA3 in-field rate in Hz: NOT FOUND in the preprint text (possibly in figures or the supplement, which were not read). Cell version: NOT FOUND (not read).

## 6. Karlsson MP, Frank LM 2008, J Neurosci 28:14271 (PMID 19109508, PMC2632980)

Full text read from the PMC HTML page. Rats, W-tracks, novel vs familiar over days; CA1 and CA3 tetrodes.

- CA3 overall population rate (c): "population rates were flat, averaging ∼0.3 Hz across all exposure days". This is a mean across all clustered cells, including silent ones. VERIFIED.
- CA1 for contrast: "∼0.9 Hz per neuron compared with ∼0.4 Hz observed during more familiar exposures". VERIFIED.
- CA3 peak rates (a): distributions only (Fig. 8b, "Peak rate distributions for the early, middle, and late novelty blocks"). No printed CA3 peak median or mean: NOT FOUND.
- CA3 in-field mean (b): NOT FOUND (the paper does not compute one).

## 7. Other CA3 sources checked

| Source | Access | Finding |
|---|---|---|
| Komorowski et al. 2009 J Neurosci (PMC2746931) | full text read | No firing rates in Hz printed. NOT FOUND. |
| GoodSmith et al. 2017 Neuron (PMC5300955) | full text read | CA3 sleep mean rate "CA3 (0.13 ± 0.02 Hz)" (c, mean ± SEM). Awake mean and peak in Fig. 2E-F and Table S1 only. In-field mean NOT FOUND. VERIFIED for 0.13. |
| GoodSmith et al. 2019 J Neurosci (PMC6880467) | full text read | Proximal CA3 active sessions "CA3 0.92 ± 0.06 Hz" mean firing rate (c, mean ± SEM, circular track). In-field mean NOT FOUND. VERIFIED. |
| Lee H et al. 2015 Neuron (PMC4548827) | full text read | Mean and peak rates vs transverse position shown per tetrode in figures only. NOT FOUND in text. |
| Neunuebel and Knierim 2014 Neuron (PMC3904133) | full text read | No CA3 in-field values. NOT FOUND. |
| Deshmukh and Knierim 2013 Hippocampus (PMC3869706) | full text read | Field definition (>25% of peak, peak >1 Hz). Rates only on example maps. NOT FOUND. |
| Mankin et al. 2012 PNAS (PMC3511087) | full text read | Per-pass field rates in figures only. NOT FOUND. |
| Mankin et al. 2015 Neuron (PMC4392894) | full text read | CA3 mean and peak compared by Mann-Whitney; values in Fig. 2 and Table S2 only. NOT FOUND in text. |
| Alme et al. 2014 PNAS (PMC4284589) | full text read | CA3, 11 rooms; activity threshold 0.10 Hz; rates in figures. NOT FOUND. |
| Park, Dvorak, Fenton 2011 PLoS One (PMC3137630) | full text read | Tables give isolation quality and active fractions only. NOT FOUND. |
| Senzai and Buzsaki 2017 Neuron (PMC5293146) | full text read | Mouse CA3; "active (>1 Hz)" threshold only. NOT FOUND. |
| Lee CH, Lee I 2020 J Neurosci (PMC7189760) | full text read | In-field mean rates shown on example maps only. NOT FOUND. |
| Lee I, Rao, Knierim 2004 Neuron; Lee I et al. 2004 Nature; Leutgeb S et al. 2004 Science; Leutgeb JK et al. 2007 Science; Lu et al. 2015 Neuron; Oliva et al. 2016 Hippocampus | not reachable (closed, or 403 from publisher) | VERIFIED-RECORD only. Any in-field values are NOT FOUND (not read). |

---

## Synthesis table

| Source | Region / task | Statistic type | Population summary | Value | Tag |
|---|---|---|---|---|---|
| Mizuseki 2012 | dorsal CA3, open field | in-field mean (field pixels of smoothed map) | not stated (probably median from paragraph convention) | 5.12 Hz | VERIFIED (value); summary type UNLABELED |
| Mizuseki 2012 | dorsal CA3, linear track | in-field mean | not stated (probably median) | 7.1 Hz | VERIFIED; summary UNLABELED |
| Mizuseki 2012 | dorsal CA3, open field | peak | not stated | 13.5 Hz | VERIFIED; summary UNLABELED |
| Mizuseki 2012 | dorsal CA3, linear track | peak | not stated | 12.4 Hz | VERIFIED; summary UNLABELED |
| Mizuseki 2012 | dorsal CA3, all RUN | average (session) | mean ± SD | 0.50 ± 0.78 Hz | VERIFIED |
| Mizuseki & Buzsaki 2013 | dorsal CA3, square maze | in-field mean | fraction below about 8 Hz | 71.4% (so median below about 8 Hz) | VERIFIED |
| Mizuseki & Buzsaki 2013 | dorsal CA3, square maze | in-field mean | fraction at 10 Hz or more | 8.4% | VERIFIED |
| Mizuseki & Buzsaki 2013 | CA3 | in-field mean | median / percentiles | none printed | NOT FOUND |
| Komorowski 2013 | dorsal CA3, object sampling, learning (n = 163) | peak | median (range) | 7.0 Hz (2.0 to 36.0) | VERIFIED |
| Komorowski 2013 | dorsal CA3, object sampling, overtraining (n = 96) | peak | median (range) | 6.9 Hz (2.0 to 29.9) | VERIFIED |
| Komorowski 2013 | dorsal CA3, all object sampling events, learning | average in-event rate (all events, not own event) | median (range) | 0.60 Hz (0.11 to 12.60) | VERIFIED |
| Komorowski 2013 | dorsal CA3, all object sampling events, overtraining | average in-event rate | median (range) | 0.50 Hz (0.10 to 9.70) | VERIFIED |
| Komorowski 2013 | CA3 | in-field mean | | none printed | NOT FOUND |
| Karlsson & Frank 2008 | CA3, W-track, novel to familiar | average (population) | mean across all cells | about 0.3 Hz | VERIFIED |
| Karlsson & Frank 2008 | CA3 | peak, in-field mean | | figures only | NOT FOUND |
| GoodSmith 2019 | proximal CA3, circular track, active sessions | average | mean ± SEM | 0.92 ± 0.06 Hz | VERIFIED |
| Dong 2021 | CA1/CA3 imaging, mice | none (calcium) | | no Hz rates | NOT FOUND (imaging) |
| Li 2023/2024 | CA3 whole-cell, mice | none printed in text | | | NOT FOUND |

---

## Conclusion

The printed record does not directly support 5 to 7 Hz as the MEDIAN ACROSS CELLS of the in-field mean rate. Here is what the papers do print.

1. The Komorowski 2013 "median 7.0 Hz" is a median PEAK rate (range 2.0 to 36.0 Hz), not an in-field mean. It cannot anchor an in-field-mean band. In the same table, the dorsal CA3 median rate during object sampling events is 0.60 Hz (learning) and 0.50 Hz (overtraining). Those rates average over all object encounters, not only each cell's own preferred encounter, so they are a floor for an own-event rate, not an estimate of it.

2. Mizuseki 2012 does give genuine in-field mean rates for dorsal CA3: 5.12 Hz on the open field and 7.1 Hz on the linear track. Each is the per-cell mean over field pixels of the smoothed rate map. The population summary is not labelled. The surrounding paragraph reports medians with rank sum tests, so these are probably medians, but that is an inference. The values also cover only cells that passed a field criterion (peak >2 Hz, coherence >0.7), not all ensemble cells.

3. Mizuseki and Buzsaki 2013 adds a printed distribution bound for the same quantity in CA3: 71.4% of place cells are below about 8 Hz and 8.4% are at 10 Hz or more. So the median in-field mean is below about 8 Hz, and the distribution is right-skewed.

For this exact statistic, the printed numbers best support a CA3 median in-field mean of about 5 to 7 Hz, upper-bounded below about 8 Hz. The support rests on one dataset family (Mizuseki 2012/2013, dorsal CA3, rats, place cells passing a field criterion), and the mean-versus-median label is unresolved. If 5.12 and 7.1 Hz were means instead, the medians of the skewed distribution would be lower, possibly near or below 5 Hz.

How far the band transfers to T1 depends on the window definition:
- If T1's "own event windows" are field passes of cells that meet a field criterion, 5 to 7 Hz (below 8 Hz) is the closest printed match.
- If T1 includes all ensemble cells or event windows wider than the field, the printed analogue moves down toward Komorowski's 0.5 to 0.8 Hz all-event medians. Those are a lower bound.
- The Komorowski 7.0 Hz median peak is an upper reference for the per-cell peak, not for the in-event mean.

Uncertainty: there is no independent second lab with a printed CA3 median in-field mean. The closed-access candidates (Lee I 2004, Leutgeb 2004/2007, Lu 2015, Oliva 2016) were not read.

## Verification addendum (main session, 2026-11-02)

Mizuseki 2012 full text re-read through NCBI efetch (PMC 3718552; the PMC web page served a bot check and was not used):
- Open field (Results): "within-field firing rate were not significantly different ... (CA1 = 4.60 Hz, CA3 = 5.12 Hz; P > 0.05; Fig. 5G)". VERIFIED. No mean or median label on these values.
- Linear track: "(in-field = 7.1 Hz; peak = 12.4 Hz)". VERIFIED. No label.
- Fig. 5 legend: "For parts (C to H), only neurons with place fields with >2 Hz peak and >0.7 spatial coherence are included"; "G: Average within- field firing rate". Fig. 7 legend: "H: Average in-field firing rate". No population statistic named.
- Same paragraph: field size "(1,775 cm2, median) ... rank sum test" and information "(median, P < 0.00001, rank sum test)". The paper uses medians with rank sum tests for its other field values, so a median is the likely reading of 5.12 and 7.1 Hz. That is an inference (DERIVED), not printed.
- Agent's finding confirmed: the population summary is UNLABELED.

## Addendum: Bahar, Shirvalkar and Shapiro 2011 (owner-supplied full text, VERIFIED by the owner, 2026-11-02)

Source: Bahar AS, Shirvalkar PR, Shapiro ML 2011, J Neurosci 31:12270. The owner read it in full; recorded here from the owner's message, not re-read in this session.

- **T1 band, a second independent lab:** CA3 cells with fields in the altered task "fired at normal rates (mean infield rate: STD1 and ALT1 about 5 Hz)". The summary is a **mean** over a small subset of CA3 field cells. This **supports, but does not pin,** the 5 to 7 Hz band, beside Mizuseki 2012 (per-cell in-field means 5.12 and 7.1 Hz, summary unlabelled, probably median).
- **For the DG / pattern-separation stage:** in the altered environment, 60% of CA1 and 80% of CA3 place fields were binary (active in one session only): global remapping. CA3 rates were anticorrelated between STD and ALT.
- **Candidate recall-related check (later):** arm firing rate 2.7 to 3.0 Hz on correct trials against 0.9 Hz on errors, in both CA1 and CA3, with speed about 4.5% lower on errors.
