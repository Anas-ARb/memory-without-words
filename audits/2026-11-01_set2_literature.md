# Set 2 (event cells to CA3 ensemble) against the literature (2026-11-01)

Report only. No code, parameter or result file was changed; no simulation was run. No email or personal data was
sent to any service (PubMed E-utilities and PMC pages only, plus two author-hosted PDFs). The earlier report
audits/2026-11-01_ensemble_rate_report.md is not redone here; its verified Mizuseki numbers are reused.

Tags: VERIFIED = number read in the fetched abstract or full text; NOT VERIFIED = not found in text I could read;
DERIVED = my arithmetic on verified numbers plus stated assumptions; ASSUMPTION = a value I chose, flagged.

## Model values under test (from the brief)

- 20 event cells per group, 40 Hz during own events, near silent otherwise.
- 15 set-2 synapses per ensemble cell, jump 4.5 mV, tau_e 5 ms, peak about 0.73 mV per synapse.
- Per-spike voltage area = 4.5 mV x 5 ms = 22.5 mV.ms. Mean drive = 15 x 40 Hz x 22.5 mV.ms = 13.5 mV
  (90% of the 15 mV rest-to-threshold gap).
- Ensemble = 12 cells per group, about 13% of the 800 CA3 cells; mean 4 Hz waking; 22 to 45 Hz in own events;
  1.5 to 2.1 Hz outside; 72 to 75% of all CA3 spikes; other CA3 0.2 Hz; all CA3 0.7 Hz.

## Sources

| Source | What it gives (numbers as read) | Read | Status |
|---|---|---|---|
| Perez-Rosello T, Baker JL, Ferrante M, Iyengar S, Ascoli GA, Barrionuevo G (2011) J Comput Neurosci 31:159. DOI 10.1007/s10827-010-0303-y, PMID 21207127, PMC3560390 | Rat CA3 pyramids, slices 32 C, P23 +/- 5, minimal stimulation (40 to 60% failures). Somatic AMPA uEPSP: PP 0.3 +/- 0.1 mV (range 0.1 to 0.8, n = 9); A/C 0.3 +/- 0.1 mV (range 0.1 to 0.7). PP uEPSP rise (20 to 80%) 9.1 +/- 3.0 ms, decay 45.2 +/- 16.3 ms, half-width 46.1 +/- 12.7 ms. uEPSC PP -6.6 +/- 2.0 pA. 76 cells total. No PP synapse count, no MF comparison | full text (PMC) | VERIFIED |
| Baker JL et al. (2011) J Comput Neurosci. DOI 10.1007/s10827-010-0304-x, PMID 21191641 | Model fit: PP synaptic conductance about twice A/C (0.9 vs 0.5 nS), faster peak (1.0 vs 3.3 ms) | abstract | VERIFIED (model-derived) |
| Urban NN, Henze DA, Barrionuevo G (1998) J Neurophysiol 80:1558. DOI 10.1152/jn.1998.80.3.1558, PMID 9744960 | PP EPSPs in CA3 amplified by LVA Ca and Na channels; blockade reduces them by about 25% | abstract | VERIFIED |
| Berzhanskaya J, Urban NN, Barrionuevo G (1998) J Neurophysiol 79:2111. DOI 10.1152/jn.1998.79.4.2111, PMID 9535972 | Direct PP input to CA3; over 30% of PP EPSC is NMDA-mediated above -60 mV | abstract | VERIFIED |
| Treves A, Rolls ET (1992) Hippocampus 2:189-200. DOI 10.1002/hipo.450020209, PMID 1308182 | Citing Amaral et al. 1990 (rat): each CA3 pyramid "may receive up to 3750 PP synapses", about 12,000 recurrent collateral synapses, about 46 mossy fiber synapses (each CA3 cell receives from no more than 46 granule cells). MF individually strong; PP and RC individually weak | full text (author PDF, oxcns.org) | VERIFIED (secondary for Amaral 1990; the primary chapter not read) |
| Vyleta NP, Borges-Merjane C, Jonas P (2016) eLife 5:e17977. DOI 10.7554/eLife.17977, PMID 27780032, PMC5079747 | Single bouton MF to CA3 uEPSP peak 9.6 +/- 2.4 mV (mean +/- SEM, n = 6 to 8 pairs) at 0.025 to 0.05 Hz; a single uEPSP fires the cell with probability 0.12 +/- 0.08; "Activation of multiple distal perforant path synapses may substitute for the activation of single proximal mossy fiber inputs" | full text (PMC) | VERIFIED |
| Miles R, Wong RKS (1986) J Physiol. DOI 10.1113/jphysiol.1986.sp016055, PMID 3018233 | Guinea pig CA3 to CA3 unitary EPSP 1 to 2 mV at -64 to -70 mV, time to peak 7 to 12 ms; bursts of 3 to 5 spikes give 2 to 4 mV | abstract | VERIFIED |
| Guzman SJ, Schlogl A, Frotscher M, Jonas P (2016) Science. DOI 10.1126/science.aaf1836, PMID 27609885 | CA3 to CA3 connections use one or two contacts; recordings of up to eight cells. Connection probability and uEPSP size not in abstract | abstract | numbers NOT VERIFIED |
| Do VH, Martinez CO, Martinez JL, Derrick BE (2002) J Neurophysiol. DOI 10.1152/jn.00938.2000, PMID 11826036 | Direct PP to CA3 responses and LTP in vivo (LEC and MEC); no amplitudes in abstract | abstract | qualitative only |
| Yeckel MF, Berger TW (1990) PNAS 87:5832. DOI 10.1073/pnas.87.15.5832, PMID 2377621 | EC afferents give feedforward monosynaptic excitation of CA3 and CA1, not only via the trisynaptic loop | abstract | qualitative only |
| Deshmukh SS, Knierim JJ (2011) Front Behav Neurosci 5:69. DOI 10.3389/fnbeh.2011.00069, PMID 22065409, PMC3203372 | 87 LEC units; 61 in object analyses; 26/61 (43%) object-related in at least one session; 3 object-place conjunctive; 6 place-like. Interneurons (>10 Hz) excluded. No population rates in Hz in text (peak rates only in figure panels) | full text (PMC) | VERIFIED (rates absent) |
| Deshmukh SS, Johnson JL, Knierim JJ (2012) Hippocampus 22. DOI 10.1002/hipo.22046, PMID 22987681, PMC3870144 | LEC mean rate median 0.6 Hz (n = 127, session 1), PRC 0.27 Hz; LEC low-rate subset 0.22 Hz. Object-related firing: LEC 72/153 in at least one session (47%), 28/127 in session 1 (22%). No peak rates | full text (PMC) | VERIFIED |
| Keene CS, Bladon J, McKenzie S, Liu CD, O'Keefe J, Eichenbaum H (2016) J Neurosci. DOI 10.1523/JNEUROSCI.4368-15.2016, PMID 27030753, PMC4812128 | During object sampling: mean rates PRC 2.16 +/- 0.19 Hz, LEC 2.08 +/- 0.17 Hz, MEC 3.07 +/- 0.16 Hz. LEC object-identity selective 24/164 (14.6%); position 47/164 (28.7%) | full text (PMC) | VERIFIED |
| Wang C, Chen X, Lee H, Deshmukh SS, Yoganarasimha D, Savelli F, Knierim JJ (2018) Science 362:945. DOI 10.1126/science.aau4940, PMID 30467169, PMC6261310 | Egocentric bearing coding of items in LEC; 275 LEC cells (open field), 140 LEC and 88 MEC in four-object arena; MVL median LEC 0.31 vs MEC 0.11. No rates in Hz, no fraction of object-bearing cells in text | full text (PMC) | VERIFIED (no rates) |
| Tsao A, Moser MB, Moser EI (2013) Curr Biol. DOI 10.1016/j.cub.2013.01.036, PMID 23434282 | Object cells and object-trace cells in LEC (abstract: qualitative). Fractions and rates: publisher pages returned 403 | abstract only | numbers NOT VERIFIED |
| Deshmukh SS, Knierim JJ (2013) Hippocampus 23. DOI 10.1002/hipo.22101, PMID 23447419, PMC3869706 | Object-related firing with objects present: CA3 4/53 (7.5%), CA1 6/64; before objects: CA3 3/32, CA1 4/73; neither difference significant. One CA3 field peak "nearly doubled" at an object. Place cells needed peak > 1 Hz | full text (PMC) | VERIFIED |
| Komorowski RW, Manns JR, Eichenbaum H (2009) J Neurosci 29:9918. DOI 10.1523/JNEUROSCI.1378-09.2009, PMID 19657042, PMC2746931 | Learning: 198 pyramids (141 CA3, 57 CA1; no CA1/CA3 difference, pooled); 56 active during item sampling; item-position cells rose from 6.4% to 31.3% of those within the session; preferred item z 5.51 +/- 0.51 vs non-preferred 1.67 +/- 0.49. No rates in Hz | full text (PMC) | VERIFIED |
| Komorowski RW et al. (2013) J Neurosci 33:8079. DOI 10.1523/JNEUROSCI.5458-12.2013, PMID 23637197 | 229 CA3 neurons (163 dorsal) in learning. During object sampling, dorsal CA3 median peak 7.0 Hz (range 2.0 to 36.0), median average 0.60 Hz (0.11 to 12.60); overtraining dorsal 6.9 Hz peak (2.0 to 29.9), 0.50 Hz average | full text (author PDF, bu.edu), Table 1 | VERIFIED |
| Lee I, Park SB (2013) Front Neural Circuits 7:134. DOI 10.3389/fncir.2013.00134, PMID 23966912, PMC3743073 | 100 CA3, 91 CA1 units; perirhinal inactivation disrupts object-place firing in CA1 not CA3; no fractions or rates | full text (PMC) | VERIFIED (no numbers) |
| Dupret D, O'Neill J, Pleydell-Bouverie B, Csicsvari J (2010) Nat Neurosci 13:995. DOI 10.1038/nn.2599, PMID 20639874 | Reward-location learning reorganised CA1 but not CA3 place firing | abstract | VERIFIED (qualitative) |
| Moita MA, Rosis S, Zhou Y, LeDoux JE, Blair HT (2003) Neuron 37:485. DOI 10.1016/s0896-6273(03)00033-3, PMID 12575955 | Place cells acquire tone (CS) responses after fear pairing, only inside the place field; subfield not named in abstract | abstract | fractions and rates NOT VERIFIED |
| Lee I, Rao G, Knierim JJ (2004) Neuron. DOI 10.1016/j.neuron.2004.05.010, PMID 15182719 | CA3 vs CA1 time course in changed environments; no object or event rates in abstract | abstract | qualitative only, not an event-rate source |
| Mizuseki K, Royer S, Diba K, Buzsaki G (2012) Hippocampus 22:1659. PMID 22367959 | CA3 RUN mean 0.50 +/- 0.78 Hz; in-field 5.1 to 7.1 Hz; peak 12.4 to 13.5 Hz | earlier report | VERIFIED earlier |
| Mizuseki K, Buzsaki G (2013) Cell Rep 4:1010. PMID 23994479 | Lognormal-like rates; 8.4% of CA3 cells sustain >= 10 Hz in field | earlier report | VERIFIED earlier |

## 1. PP to CA3 synapses and relative strength

- Synapse counts per rat CA3 pyramid (Amaral et al. 1990 via Treves and Rolls 1992): PP up to 3750 (LEC plus MEC
  layer II), recurrent about 12,000, MF about 46. The LEC vs MEC split of the 3750 is NOT VERIFIED.
- Unitary somatic EPSPs (rat slice): PP 0.3 +/- 0.1 mV (0.1 to 0.8); A/C 0.3 +/- 0.1 mV; MF 9.6 +/- 2.4 (SEM) mV
  with 12% spike probability; guinea pig recurrent 1 to 2 mV (Miles and Wong).
- Static capacity (DERIVED, count x unitary peak, ignores timing and plasticity): PP 3750 x 0.3 = 1125 mV;
  RC 12,000 x 0.3 = 3600 mV; MF 46 x 9.6 = 442 mV. So per synapse MF is about 30x a PP synapse (9.6 / 0.3 = 32), but
  the PP pool is about 80x larger in count (3750 / 46 = 82).
- How many EC cells must fire together (DERIVED, not measured): gap 15 mV / 0.3 mV = 50 coincident PP inputs inside
  about one half-width (46 ms), linear somatic summation; with 25% LVA amplification about 40 (50 / 1.25). In vivo
  shunting and feedforward inhibition would raise this; dendritic spikes could lower it. No paper read gives a measured
  number. Vyleta 2016 states only that many distal PP synapses can substitute for one MF input.

## 2. LEC event/object cell rates

- LEC mean rate median 0.6 Hz in foraging with objects (Deshmukh 2012); 2.08 +/- 0.17 Hz during active object
  sampling (Keene 2016); MEC 3.07 Hz there.
- Fraction object-related: 22% in one session, 47% in any of several sessions (Deshmukh 2012); 43% in any session
  (Deshmukh 2011); 14.6% object-identity selective in a task (Keene 2016).
- Peak or in-field rates of LEC object cells and object-trace cells: NOT VERIFIED (Deshmukh 2011 gives them only in
  figure panels; Tsao 2013 full text not reachable).
- Comparison: model event cells at 40 Hz in event are far above any verified LEC average (0.6 to 2.1 Hz), by 19x to
  67x (40 / 2.08 = 19; 40 / 0.6 = 67). Against peak rates the factor is unknown (NOT VERIFIED).

## 3. CA3 responses to objects and events

- Fraction responsive: object-related CA3 4/53 = 7.5% with objects, not above the 3/32 = 9% seen before objects
  (Deshmukh 2013). Item-position cells (CA3 and CA1 pooled, 71% CA3): 31.3% of 56 active cells = 17.5 cells of 198
  recorded = 8.8% (DERIVED: 0.313 x 56 = 17.5; 17.5 / 198 = 0.088), starting at 6.4% x 56 / 198 = 1.8%.
- Rates during object sampling, dorsal CA3: median peak 7.0 Hz (2 to 36), median average 0.60 Hz (Komorowski 2013).
  In-field 5.1 to 7.1 Hz, peak 12.4 to 13.5 Hz (Mizuseki 2012); 8.4% of CA3 >= 10 Hz in field (Mizuseki 2013).
- Reward (Dupret 2010) reorganised CA1, not CA3. Fear CS responses (Moita 2003) exist inside place fields; fractions
  NOT VERIFIED. Lee, Rao, Knierim 2004 is not an event-rate source.

## 4. Biological equivalent of the set-2 drive (DERIVED)

Mean depolarisation = N responsive PP synapses x presynaptic rate increase x per-spike voltage area.

- N = 3750 (upper bound) x LEC share 0.3 to 0.6 (ASSUMPTION) x responsive fraction 0.10 to 0.22 (from 14.6% and
  22%, rounded) = 3750 x 0.3 x 0.10 = 113 to 3750 x 0.6 x 0.22 = 495 synapses; central 250.
- Rate increase of responsive LEC cells during an event: 1 to 5 Hz (ASSUMPTION; LEC averages 0.6 to 2.1 Hz verified,
  peaks NOT VERIFIED); central 2.5 Hz.
- Per-spike area: 0.3 mV peak x 46 ms half-width = 13.8 mV.ms in slice; in vivo high conductance taken to halve it,
  so 7 to 14 mV.ms (ASSUMPTION for the in vivo factor); central 10 mV.ms.
- Low: 113 x 1 Hz x 0.007 mV.s = 0.8 mV. Central: 250 x 2.5 x 0.010 = 6.3 mV. High: 495 x 5 x 0.014 = 34.7 mV.
- Input spike flux: biology N x rate = 113 to 2475 spikes/s, central 625; model 15 x 40 = 600 spikes/s. The flux is
  similar; the difference sits in the per-spike area (model 22.5 vs 7 to 14 mV.ms, 1.6x to 3.2x) and in the input
  being 15 larger synapses at 40 Hz rather than hundreds of weak ones at a few Hz (shot-noise variance per unit mean
  scales with PSP size, so the model's is about 0.73 / 0.3 = 2.4x larger; more if event cells fire in synchrony,
  not measured here).
- Rate equivalent: responsive CA3 cells go from about 0.5 Hz to a 7 Hz median peak (5 to 7 Hz in field).

Share of CA3 spikes from event-responsive cells (DERIVED). Lognormal fit to Mizuseki RUN mean 0.50, SD 0.78 Hz gives
sigma = sqrt(ln(1 + (0.78/0.50)^2)) = 1.11. If the responsive cells were exactly the top-rate cells (upper bound),
their share = 1 - Phi(z_f - sigma): f = 9% gives 41%, f = 13% gives 49%, f = 17.5% gives 57%; their mean rate =
0.50 x share / f = 2.27, 1.90, 1.63 Hz. If responsive cells were random with respect to rate (lower bound), share = f =
9 to 17.5%. Biology range: 9% to 57%, with 13% cells about 13% to 49%.

## 5. Verdict

| Measure | Model | Biology (source) | Factor | Tag |
|---|---|---|---|---|
| Fraction of CA3 per event system | 13% | 7.5% to 8.8% (up to 17.5% DERIVED bound) | 0.7x to 1.7x | IN |
| Peak PSP per synapse | 0.73 mV | PP 0.3 +/- 0.1 (0.1 to 0.8) | 2.4x mean, inside range top | OUT of mean, IN range |
| Per-spike area | 22.5 mV.ms | 7 to 14 mV.ms | 1.6x to 3.2x | OUT (above) |
| Synapses per cell for one event | 15 | 113 to 495 | 0.03x to 0.13x | OUT (far fewer) |
| Presynaptic event rate | 40 Hz | LEC average 0.6 to 2.1 Hz; peaks NOT VERIFIED | 19x to 67x vs averages | OUT (above) |
| Mean drive per event | 13.5 mV | 0.8 to 34.7 mV, central 6.3 | 2.1x central; 0.4x to 17x range | UNCERTAIN, likely above |
| In-event rate of responsive CA3 | 22 to 45 Hz | 7 Hz median peak (2 to 36); in field 5.1 to 7.1 | 3x to 6x median peak; 3x to 9x in field | OUT (above) |
| Ensemble mean waking rate | about 4 Hz | top-13% lognormal bound 1.9 Hz; random 0.5 Hz | 2.1x to 8x | OUT (above) |
| Share of CA3 spikes | 72 to 75% | 13% to 49% for 13% of cells | 1.5x to 5.8x | OUT (above) |

Plain answer: set 2 is above biology. The clearest measures are the outputs: in-event CA3 rates 3x to 9x the typical
responsive-cell rate, ensemble mean at least 2x the most skewed biological bound, and spike share at least 1.5x that
bound. The input side is above in per-spike size (1.6x to 3.2x) and presynaptic rate, but uses 8x to 33x fewer
synapses (113 / 15 = 7.5; 495 / 15 = 33), so the total mean drive (13.5 mV vs central 6.3 mV) is only about 2x the
central estimate and lies inside a 0.8 to 34.7 mV range that is too wide to call. The drive being near threshold
(90% of the gap) and carried by few large synchronous inputs is what likely pushes rates to 22 to 45 Hz.

Uncertain measures: LEC vs MEC share of the 3750 PP synapses; peak and in-field rates of LEC object and trace cells
(Tsao 2013, Deshmukh 2011 figures not read); in vivo per-spike PSP area; whether event-responsive CA3 cells are the
high-rate cells (sets the 13% to 49% share bound); the CA3 recurrent uEPSP and connection probability (Guzman 2016
numbers not read); Moita 2003 fractions. The "number of EC cells to fire a CA3 cell" (40 to 50) is derived, not
measured.
