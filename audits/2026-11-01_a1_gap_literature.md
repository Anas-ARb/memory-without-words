# The A1 gap: literature search in the standing-rule format (neuro-auditor)

Neuro-auditor, 2026-11-01. Text only. Read only, except this file and new rows 24 to 37 appended to
D:\PP\cell-place-memory\docs\PIECES.md. No code, run, config or git change. No world-1 sealed recall file opened. No
.env or secret file read. Literature: Europe PMC REST (search, core records, fullTextXML), Crossref, the bioRxiv
full-text page of Li et al. 2023, GitHub API and Zenodo API for licences. No email or personal data sent anywhere.
Python was used only to read the D21 run json files and for arithmetic, from my scratchpad.

_Stage A0. Mechanism only, synthetic data. Not a Stage A result. This audit licenses nothing (D11) and runs nothing._

Owner decision (2026-11-01), verbatim: "Option 1: literature search on the A1 gap, text only, in the standing-rule
format. Prefer spiking-network evidence; flag any rate-model result as such, with its sparsity assumption. Cover:
one-shot BTSP associations in small networks and how they were read out, ensemble size per memory, BTSP at recurrent
CA3 synapses (Li 2024), and readout threshold or sensitivity changes. End with at most two proposed fixes, each with
its in vivo basis, free values and cost. No code or runs."

Marks: SHOWN (from a paper's text read today, or from our files), INFERRED (read off a figure, or one stated step
from shown numbers), ESTIMATE (my arithmetic or reasoning), NOT VERIFIED (not checked today).

## Verdict in short

- **Nobody I found read a one-shot, plateau-driven association out of 12 cells.** Every working one-shot or
  few-shot memory model stores each item in tens to hundreds of active units (spiking: about 100 to 600 cells;
  rate or binary: 10 to about 200 active units, with noiseless or near-noiseless readout). The two spiking models
  that varied assembly size both report a floor: about 100 cells too small for pattern completion in a 1,600-cell
  network (Luboeinski and Tetzlaff 2021), and sizes under 150 doing worse with training in a 75,000-cell CA3
  (Kopsick et al. 2024). SHOWN.
- **No spiking network with one-shot BTSP storing a heteroassociation and reading it out downstream was found.**
  No spiking implementation of the symmetric CA3 BTSP rule of Li et al. 2024 was found either. Said plainly.
- **New arithmetic on the D21 files (SHOWN, read only):** the read threshold is already at its floor. The state's
  99th-percentile baseline is 0.167 Hz over 20 event cells in 300 ms, which is exactly 1 spike, so a hit means at
  least 2 event-group spikes. The miss is upstream: at nearly the same mean set-1 weight (1.83 to 1.91 x w0) the
  ensemble read rate varies from 1.2 to 8.1 Hz per cell between rounds, and within an ensemble only 0 to 10 of the
  12 plateaued cells (median 3) fire above 5 Hz. Between-round variance of the ensemble rate is about 9 times the
  within-round variance, and round hit follows ensemble rate (r 0.72) and EC5 rate (r 0.80), not the level (r 0.06).
- **The in vivo per-cell ceiling is already reached.** One plateau at cap 3 gives 7.7 to 8.3 mV per ensemble cell
  (Wmax judgement), against 6 to 7 mV for one in vivo plateau and 7.9 +/- 1.0 mV for established CA1 place cells
  (Bittner 2015). In vivo, single-cell outcomes are also spread (3 to 10 mV across cells), and in CA3 and in
  non-spatial CA1 learning most plateaus do not make a field (Balind 2026; Dorian 2026). So the biologically honest
  lever is the number of cells that carry and read the trace, not a larger change per cell.
- **Readout sensitivity changes found in the literature do not fit this gap.** A competitive (E%-max) reader, the
  cholinergic layer selectivity and engram excitability after reactivation either cannot create the missing spikes,
  rest on slice data with no read-time in vivo counterpart for our route, or apply only after a first recall.
  Changing the hit statistic (window, percentile) would move the bar and is not proposed.
- **Two fixes, ranked:** (1) scale the cells that carry and read each trace (S10c with the route registers at 120
  per group); (2) on top of it, the symmetric CA3 BTSP at recurrent synapses (Li 2024), which spreads the trace over
  about 61 place-assembly inputs per cell and couples co-plateaued ensemble cells. Fix 2 needs Fix 1: at 800 cells
  set 3 carries about 0.3 mV and 1.2 own-ensemble inputs per cell. Neither raises the cap.

## Table of findings by severity

| # | Severity | Finding | Mark |
|---|---|---|---|
| 1 | High | The read is carried by about 3 of 12 cells per ensemble; per-cell heterogeneity at 12 cells sets the round outcome | SHOWN (D21 files), cause INFERRED |
| 2 | High | No published working one-shot or few-shot memory uses so few cells per item; spiking floors are about 100 to 150 | SHOWN |
| 3 | Medium | The reader threshold is at its 2-spike floor; no reader-side change can lift weak rounds without false reads | SHOWN threshold, conclusion ESTIMATE |
| 4 | Medium | The per-cell trace is already at the in vivo ceiling (Wmax judgement), so per-cell gain fixes overshoot in vivo mV | SHOWN (carried) |
| 5 | Medium | Li 2024 places the association at CA3 recurrents; at K = 80 set 3 cannot carry it; no spiking implementation exists | SHOWN |
| 6 | Low | S10c as outlined keeps CA1r, EC5 and event cells at 12/12/20 per group; the route adds its own spread | SHOWN (outline), effect INFERRED |
| 7 | Low | A one-shot, one-pairing per-cue bar of 0.80 is strict against in vivo one-plateau efficacy | INFERRED; not a fix |

## 1. One-shot BTSP or plateau-driven associations, and how they were read out

| Paper | What they did | Conditions | Readout (what counted, threshold, cue) | Worked? | Licence | Map to us |
|---|---|---|---|---|---|---|
| Wu and Maass 2025, Nat Commun 16:342 (row 5) | Stochastic BTSP with binary weights, one-shot content-addressable memory | Non-spiking McCulloch-Pitts units, no lateral connections; m 25,000 inputs, n 39,000 memory units, f_q 0.005 | Recall from partial cues (up to about one third masked); readout details beyond row 5 NOT VERIFIED today | Yes | CC BY 4.0; Zenodo code CC BY 4.0 | Binary, noiseless units; about 39,000 x 0.005 = 195 active units per item (INFERRED). Not comparable in noise to 12 spiking cells |
| Li and Roxin 2023, PLoS Comput Biol (row 4) | Symmetric BTSP on recurrent weights, one-shot storage of maps as bump attractors | Rate model; N 256 positions, M 60 cells per position, s 0.1; M^2 capacity only if s ~ 1/M | Bump retrieval from a cue | Yes | CC BY 4.0; MIT code | Rate model with 60 cells per position; ours 12 |
| Pang and Recanatesi 2025, Sci Adv 11:eado4112 | One-factor (presynaptic-only, BTSP-like) rule stores an episode as a path; familiarity readout | Mostly approximately binary HD code, N 1,000 to 2,000, K = 10 active; a Poisson-spike variant with N 1,000, r_max 10 Hz, baseline 0.5 Hz, readout neuron 2 Hz, r_th 2.5 Hz | One readout neuron sums the K active inputs; familiar if input exceeds theta = K - 1 (binary version) | Yes, in the binary model; Poisson variant compared rules, not assembly size | CC BY-NC 4.0; code NOT VERIFIED | Readout by a summing threshold on 10 near-binary inputs; works because the code is near-orthogonal and noiseless, which ours is not |
| Li, Romani, Magee 2026, bioRxiv 10.64898/2026.09.04.749460 | Plateau-gated one-shot plasticity in a continual-recognition network; instructive pathway selects which unit plateaus | Model; unit type not stated in the abstract (NOT VERIFIED) | Recognition accuracy at repeat lags | Yes, beat Hebbian controls, advantage grows with network size (SHOWN, abstract) | Preprint, licence NOT VERIFIED | Supports "allocation separate from storage" (our departure b), and that the gain grows with size |
| Milstein et al. 2021 (row 2) | Bidirectional BTSP, single CA1 cell and network | Rate-based inputs | Ramp and place field, not a downstream reader | Yes | CC BY 4.0; code no licence | Our set-1 rule |
| Li et al. 2024, Cell (row 3; preprint text) | Symmetric BTSP at CA3 recurrents; attractor model | Model units with uniform inhibitory feedback; capacity from SNR with activity and plateau probability proportional to log(N)/N (SHOWN, preprint); unit type NOT VERIFIED (methods in supplement) | Bump persistence after input removal; capacity where decoding probability drops to 0.75, 0.50, 0.25 | Yes | CC BY 4.0 (VoR); preprint page "All rights reserved" | Sparse model, sparsity log(N)/N |
| Kopsick et al. 2024, J Comput Neurosci 52:303 | Data-driven full-scale mouse CA3 | Spiking (Izhikevich), 8 types, 84,053 neurons, about 75,000 pyramidal (INFERRED: 600 = 0.8%); symmetric STDP (Mishra 2016), not BTSP; 40 to 95 presentation sets, not one-shot | Pattern reconstruction accuracy from Pearson correlations with a 50% degraded cue | Yes for 150 to 600 cells; best 275 (0.33%); under 150 worse with more training | CC BY 4.0; data Zenodo 10.5281/zenodo.10870586 CC BY 4.0 | Closest spiking CA3; its floor is about 12 times our ensemble |
| Luboeinski and Tetzlaff 2021, Commun Biol 4:275 | Calcium-based plasticity with tagging and capture forms an assembly from one learning stimulus; recall after 10 s and 8 h | Spiking LIF, 1,600 E and 400 I, p 0.1; assembly 150 by default; not BTSP | Recall cue: 0.1 s to 50% of the assembly; pattern-completion coefficient Q against control neurons, plus mutual information | Yes for medium sizes; about 100 neurons too small for completion; over 500 self-sustained | CC BY 4.0; code jlubo/memory-consolidation-stc, Apache-2.0 (link to this paper NOT VERIFIED) | Spiking floor about 100 cells at 1,600 E |
| Guzman et al. 2016, Science 353:1117 | Rat CA3 slice connectivity plus real-size model; one-shot clipped Hebbian (as stated by Kopsick) | Abstract only; model type NOT VERIFIED | Pattern completion | Yes (abstract) | Not open access | Sparse CA3 connectivity supports completion at real size |

**What I did not find:** a spiking network in which one plateau-driven (BTSP) event stores an association that is
read out by a downstream population (CA1, deep EC, an item layer), with readout reliability reported as a function
of ensemble size. Searched Europe PMC for BTSP or plateau with spiking or integrate-and-fire, one-shot or single
trial, network or recurrent (33 and 73 hits screened by title, the relevant ones read).

## 2. Ensemble size per memory

**In vivo (fractions, then absolute):**

| Source | Measure | Value | Mark |
|---|---|---|---|
| Alme et al. 2014 (row 11) | rat CA3, P(active in a room), 0.10 Hz threshold | 0.14 mean (0.03 to 0.32) | SHOWN |
| Balind et al. 2026, Sci Adv | mouse CA3 imaging: active cells | 28.3 +/- 6.2% (n 5 mice); of these 34.6 +/- 13.7% spatially tuned, so about 10% of imaged CA3 cells tuned | SHOWN; 10% INFERRED |
| Li et al. 2023 preprint | mouse CA3 whole-cell, spatially localised firing | 46 of 185 (about 25%) | SHOWN |
| Vaidya et al. 2025, Nat Neurosci | mouse CA1, place cells per day | 767 +/- 8 PCs, 30.5% of imaged; their random-process model uses 0.30 active x 0.33 of track per +/-30 cm window | SHOWN |
| Waydo et al. 2006 | human MTL concept cells | "a small fraction of stimuli" (abstract); Kopsick cites Waydo with others for a CA3 sparseness range 0.067 to 0.8% | SHOWN (abstract); range as cited by Kopsick |
| Dorian et al. 2026, Nat Commun | mouse CA1, non-spatial odor fields | plateau-like events 0.76% of events; about 8% of those in the odor cue or 0.5 s after preceded a new odor field (about 15% in the second half of the cue) | SHOWN |
| Balind et al. 2026 | mouse CA3 | Ca plateaus "only occasionally induced new place fields" | SHOWN (abstract and text) |

- Our circuit: 12 of 800 CA3 cells per event ensemble = 1.5% (SHOWN, plan). That is inside the per-location range
  of place coding (about 10% tuned x a fraction of the track, ESTIMATE about 1 to 4%) and above the 0.067 to 0.8%
  sparse-memory range Kopsick uses.
- In absolute numbers it is far below. 1.5% of a mouse CA3 of about 75,000 pyramidal cells (INFERRED from Kopsick)
  is about 1,100 cells. Kopsick's best of 0.33% is about 250. ESTIMATE.
- In vivo a plateau does not guarantee storage (CA3: occasional; CA1 odor: 8 to 15%), while our departure (b) makes
  all 12 ensemble cells plateau and store. So the in vivo engram per event should be counted in the cells that
  actually store, which makes the absolute gap larger, not smaller (INFERRED).

**Models and their sparsity assumptions:**
- Spiking: Luboeinski 2021, assembly 150 of 1,600 E (9.4%); about 100 too small; over 500 self-sustained. Kopsick
  2024, 50 to 600 of about 75,000 (0.067 to 0.8%); 150 to 600 stable, best 275. SHOWN.
- Rate or binary (flagged): Li and Roxin 2023, M 60 per position, s 0.1, and only s ~ 1/M gives M^2 capacity. Wu
  and Maass 2025, binary units, f_q 0.005 of 39,000. Pang and Recanatesi 2025, K 10 of 1,000 to 2,000, near-binary
  noiseless code with a single summing reader. Li 2024, activity proportional to log(N)/N. SHOWN.
- The one small-K success (Pang, K = 10) relies on a near-binary, near-orthogonal, noiseless code read by one unit
  that sums all K. Our ensemble cells are noisy LIF cells with a binomial fan-in of about 9 EC(P) inputs (60 x 0.15),
  read through three further 12- to 20-cell stages. ESTIMATE: Pang's regime does not transfer.

**What the D21 files show about our 12 cells (SHOWN, recomputed today):**
- Hit recomputed exactly from event-group rate above the 99th percentile (agreement 1.000 over 150 cues).
- Threshold 0.167 Hz in every round = 1 spike / (20 cells x 0.3 s). A hit needs at least 2 spikes.
- Per round (15 rounds): ensemble read rate 1.23 to 8.09 Hz per cell; CA1r(G) 0.91 to 12.46 spikes per cell; EC5(G)
  0.09 to 6.58; hit 0.0 to 1.0. Round-level correlation with hit: level 0.06, ensemble 0.72, CA1r 0.78, EC5 0.80.
- Ensemble rate variance: between-round means 2.67, within-round 0.30 (Hz^2). Round-hit variance 10.3 against 2.4
  for a binomial at 0.58 with 10 cues, so about 76% of the round spread is round-specific (ESTIMATE).
- Per-cell read rates within one ensemble span 0 to 16 Hz; cells above 5 Hz per round: 6, 10, 1, 3, 2, 2, 3, 3, 3,
  3, 1, 4, 5, 0, 2. The twin's same cells read 0 to 5 Hz. Seed 105 round 2 (hit 0 of 10) had no cell above 5 Hz.
- Likely sources of the per-cell spread (INFERRED, not tested): the binomial number of EC(P) inputs per cell
  (9 +/- 2.8, so drive at W 1.87 differs by several mV between cells), per-cell plateau onset and ET at onset
  (0.17 to 0.73), and per-cell set-4 inhibition. A count of EC(P) inputs per ensemble cell at build, against the
  per-cell read rate, would tell the first apart in seconds (report-only).

## 3. BTSP at recurrent CA3 synapses (Li, Briguglio, Romani, Magee 2024)

Verified against the Cell abstract and the bioRxiv full text (10.1101/2023.05.30.542781; the Cell STAR methods and
figures were not readable today):

- **What they did.** Whole-cell Vm in 185 CA3 pyramidal cells of head-fixed mice on a 180 cm treadmill; natural
  plateaus in 14 of 185; induced plateaus (1 nA, 500 ms, 5.8 +/- 0.1 induction laps) in 78, bidirectional plasticity
  in 66 of 78. Optogenetic inhibition of CA3 (PV ReaChR, 2.6 +/- 0.5 s before the induction site, n 7), of DG
  (archaerhodopsin, n 7) and of EC (PV ReaChR in EC, n 13). SHOWN.
- **Symmetry and time course.** Plasticity "symmetrically extended ~10 s around the induced plateaus", unlike the
  asymmetric CA1 kernel. SHOWN.
- **Site.** Only CA3 inhibition reduced potentiation at the manipulated location, making the profile asymmetric; DG
  inhibition changed nothing; EC inhibition shifted the profile the opposite way (EC as the updating input). Their
  interpretation: BTSP at CA3 to CA3 synapses; "The role of EC-CA3 synaptic weight adjustments in this process
  remains an open question." SHOWN.
- **Magnitude.** No CA3 Delta-Vm amplitude in mV is stated in the text; it is in Fig 1J and 1K. NOT VERIFIED. The
  in vivo symmetric profile came from about 5.8 induction laps, not one plateau. SHOWN.
- **Model.** "A symmetric BTSP plasticity rule was used to potentiate synapses between neurons emitting plateaus
  close in time and de-potentiate synapses between neurons whose plateaus were farther apart"; a recurrent network
  with uniform inhibitory feedback keeps a bump at the last input location; capacity about N^2 / log(N)^2 with
  activity and plateaus at probability proportional to log(N)/N; BTSP more robust to temporal correlations than a
  same-time Hebbian rule. SHOWN. Unit type (rate or spiking) NOT VERIFIED; the capacity analysis is a sparse
  SNR calculation, not a spiking simulation.
- **Spiking implementation.** None found. Kopsick 2024 uses symmetric STDP (Mishra 2016), not BTSP, and 40 or more
  presentations. Madar et al. 2025 (row 22) compare spiking single place-cell models, not a recurrent CA3 network.
- **What it implies for our size (SHOWN from the options plan, ESTIMATE as arithmetic).** At 800 CA3 cells and K 80,
  a cue to place P drives about 7 place-assembly inputs per ensemble cell at about 8.7 Hz; at recurrent weight 1 mV
  the set-3 increment is 7 x 0.0087 x (W - 1) x 1.0 x 5 = 0.30 mV at cap 2, about 1/27 of set 1's 8.1 mV.
  Own-ensemble recurrent inputs are 1.2 per cell. At S10c (8,000, K 800) the same arithmetic gives 61 inputs and
  2.65 mV at cap 2 (5.3 at cap 3), but only if the unitary recurrent weight stays near 1 mV (route declarations 3.2).
- **Mapping.** Our set-1 rule is the CA1 fit (asymmetric) applied to EC to CA3, a departure in kind; Li puts the
  CA3 association at CA3 to CA3 with a symmetric kernel and gives EC an updating role. The open item stands.

## 4. Readout threshold or sensitivity changes

| Mechanism | Evidence | Conditions | Licence | Does it close our gap? |
|---|---|---|---|---|
| E%-max winner-take-all: cells fire if their suprathreshold excitation is within E% of the maximum; E% about delay of feedback inhibition / tau_m, estimated 5 to 15% | de Almeida, Idiart, Lisman 2009, J Neurosci 29:7497 (abstract) | Theory applied to V1 data; network type NOT VERIFIED | Not CC in Europe PMC | No. It selects among cells that already have suprathreshold excitation. Our weak rounds give the event group 0 or 1 spike; competition cannot add spikes. It would sharpen selectivity, which is not the failing item |
| LEC layer II fan cells communicate mainly by disynaptic inhibition; excitatory fan-to-fan connections very sparse | Nilssen et al. 2018, J Neurosci 38:9712 (abstract) | Rodent acute slices, multicell patch and optogenetics | CC BY-NC-SA | Anatomical basis for a competitive item layer, but same answer as above; and D16 removed EC inhibition onto event cells because it closed their window (D14 failure) |
| Cholinergic suppression stronger at CA3 to CA1 (s. rad) than EC to CA1 (s. l-m): 100 uM carbachol cuts EPSP slopes 89.1 +/- 3.0% vs 40.1 +/- 4.1% | Hasselmo and Schnell 1994, J Neurosci 14:3898 (abstract) | Rat slices, carbachol 0.01 to 500 uM | CC BY-NC-SA | No in vivo read-time measure for our CA1-to-EC5 route was found. Our circuit has no cholinergic state, so all synapses already sit at the no-carbachol strength; adding ACh would only suppress encoding. A uniform gain raises signal and baseline together |
| Engram excitability rises transiently after a memory is reactivated and improves the next retrieval | Pignatelli et al. 2019, Neuron 101:274 (abstract) | Mouse, engram-labelled cells (method of the excitability measure NOT VERIFIED from the abstract) | Not open access | No for the first day-2 read: it follows a reactivation, which the fresh read is not |
| Summing threshold reader at theta = K - 1 | Pang and Recanatesi 2025 | Near-binary model | CC BY-NC 4.0 | Our reader is already at its floor (2 spikes over 20 cells in 300 ms, threshold = 1 spike) |
| Pattern-completion amplification by CA3 recurrents | Li 2024 (site); Guzman 2016 (sparse connectivity supports completion, abstract); Kopsick 2024 (spiking, 150 to 600 cells) | As above | As above | Yes in principle, but only at a size where set 3 carries mV (fix 2) |

**Nothing found** for a downstream hippocampal or entorhinal reader that lowers its threshold or raises its gain at
retrieval to read a weaker trace, measured in vivo. Homeostatic threshold changes (row 10, Hengen 2016) act over
hours to days on firing rate set points, not on a single read.

**Not proposed:** a longer read window, a lower percentile, or any other change to the hit statistic. It would move
the bar after a failure. Any reader change needs its own D10 positive control before scoring (D11).

## 5. Considered and rejected as fixes

- **Raise the cap.** Covered by the Wmax judgement; no new in vivo evidence found that justifies it.
- **Plateau later in the window, or more plateaus per visit.** Either raises per-cell W toward W_eq 2.46 x w0, which
  is about 8.1 x 1.4 = 11 to 12 mV per cell (ESTIMATE), above the in vivo one-plateau ramp (6 to 7 mV) and above
  established CA1 fields (7.9 +/- 1.0 mV, Bittner 2015). In vivo natural plateaus occur on 1.4 +/- 0.22 laps
  (Bittner 2017), across laps, not within one passage.
- **More EC(P) inputs per CA3 cell at lower w0.** It would cut the binomial fan-in spread, but at 60 active EC cells
  per place a large p_ec_ca3 makes every CA3 cell receive many inputs from every place and erodes the CA3 place
  code and the A0b floor. No in vivo number fixes p at our EC size (rat CA3 perforant-path counts NOT VERIFIED today).
- **Reader competition or neuromodulatory read gain.** Section 4.

## 6. Proposed fixes (ranked)

### Fix 1 (rank 1): more cells carry and read each trace (S10c with route registers at 120 per group)

- **Mechanism.** CA3 x 10 (8,000 pyramidal cells, 1,000 interneurons, 120-cell ensembles, 1.5% kept), as outlined
  in route declarations section 3, plus the CA1r(G) and EC5(G) registers grown to 120 per group (the 15,024-cell
  count in 3.3). The per-cell rule, cap 3, departures (a) and (b), D21's gate and the per-cell in vivo mV range stay
  as they are. Reliability comes from averaging per-cell heterogeneity over 10 times more cells in each stage.
- **In vivo basis.** Per-cell plateau outcomes are spread in vivo (ramps about 3 to 10 mV across cells, Wmax
  judgement from Bittner 2015, 2017 and Milstein 2021) and often fail to make a field (Balind 2026 CA3; Dorian 2026
  CA1, 8 to 15%). Memories are therefore carried by populations: CA3 about 10% place-tuned (Balind 2026), CA1 30.5%
  place cells (Vaidya 2025); absolute ensembles of hundreds of cells in a mouse CA3 (ESTIMATE from Kopsick's
  constraint range). Spiking models fail below about 100 to 150 cells (Luboeinski 2021; Kopsick 2024).
- **Free values and how they are fixed before data.** The 1.5% fraction is kept (not chosen by A1). CA3 inhibition,
  set-4 start and bounds, CA1 inhibition, the route register weights and the DG out-degree are re-derived in the
  S10c re-tune on world 1 days 1 to 38 against the existing rate targets and test thresholds (route declarations
  3.2). The register size (120) follows the ensemble size. No A1 or read-hit number enters any choice.
- **Prediction (ESTIMATE, from the measured planted curve).** A probit fit to the D15/D15s points gives L50 1.71 and
  spread 0.247 x w0. If a share f of that spread averages over cells, it shrinks to 0.247 x sqrt((1 - f) + f / 10).
  At the D21 read level (1.83 to 1.91) and at the lived-equivalent 1.77 (D21's hit sits 0.08 below the curve):

  | Share f that averages | Hit at 1.77 | Hit at 1.87 |
  |---|---|---|
  | 0 (no gain) | 0.58 (D21 measured) | about 0.74 (probit curve) |
  | 0.5 | 0.63 | 0.81 |
  | 0.75 (D21 round-specific share) | 0.66 | 0.87 |
  | 1.0 | 0.78 | 0.98 |

  So mean hit about 0.66 to 0.98, and A1 (mean >= 0.80 and >= 4 of 5 seeds) plausible but not assured. This holds
  only if the S10c re-tune leaves L50 near 1.71 and the lived read level near 1.85; both are unknown until S10c
  runs. If the round spread is mostly route-specific and the registers are not grown, the gain is near 0.
- **Cost (ESTIMATE, arithmetic shown).** Builder about 20 to 40 h (chunked build, re-derivation, grid, checks,
  declarations). Money and elapsed time from route declarations 3.5: 1.6 to 8.3 EUR, 1 to 3 days before the first
  S10c learning run. PC time for one D21-style 10-job run at S10c: 240 s x 2.8 (cell ratio) to 240 s x 15.4
  (synapse ratio) = 11 to 62 min, at 2.2 to 3.7 GB per process, so not all 10 jobs may fit at once on the PC.
  Single-cell kernel check unchanged, about 4 s.
- **New deviation.** Yes: the S10c scale deviation, its cell-limit and test 9 amendments, and the register size.

### Fix 2 (rank 2, needs Fix 1): symmetric CA3 BTSP at recurrent CA3 to CA3 synapses (Li 2024)

- **Mechanism.** At S10c, apply a symmetric BTSP kernel at set 3 (CA3 to CA3): inputs active within about +/-5 s of
  a plateau are potentiated, and synapses between cells that plateau close in time are potentiated (Li's model
  rule). Two effects: the place-to-ensemble association is spread over about 61 place-assembly inputs per cell
  instead of about 9 EC(P) inputs, which lowers the per-cell fan-in spread; and co-plateaued ensemble cells (about
  12 own-ensemble inputs per cell at K 800, against 1.2 now) can lift weak members during the read (completion).
- **In vivo basis.** Li et al. 2024 (CA3 whole-cell, mouse): symmetric, about 10 s, 66 of 78 induced cells; CA3
  inhibition before the plateau reduced potentiation there (recurrents carry it); DG inhibition did not. Guzman 2016:
  sparse CA3 connectivity supports pattern completion (slice plus real-size model, abstract). Mishra 2016 (row 17):
  symmetric plasticity at CA3 to CA3 in slices.
- **Free values and how they are fixed before data.** Kernel width: about 10 s full width (Li, text). Kernel shape
  and amplitude: read from Li Fig 1J/1K (Delta-Vm against time from plateau) before any run, NOT VERIFIED today; if
  not readable, use the Wmax rule: set-3 cap chosen so that one plateau gives a total per-cell drive change (set 1
  plus set 3) inside the in vivo 6 to 8 mV, which means set 1 and set 3 share one budget rather than adding. The
  recurrent unitary weight stays near 1 mV (route declarations 3.2). Nothing is chosen from A1.
- **Prediction (ESTIMATE).** Under the shared budget the mean per-cell drive does not rise, so the planted set-1
  curve cannot predict it directly. Expected: fewer near-silent ensemble cells at read and a hit gain over Fix 1 of
  about +0.05 to +0.15, larger where Fix 1's f is low. If Li's amplitude is read as larger than CA1's, the budget
  rule caps it. At 800 cells the predicted effect is about 0 (0.3 mV, 1.2 own-ensemble inputs; SHOWN plan).
- **Cost (ESTIMATE).** Builder about 4 to 8 h after Fix 1 (kernel, symmetric single-cell check, declaration). PC: a
  single-cell check about 4 s; one D21-style run at S10c 11 to 62 min (as above). Money 0 on the PC.
- **New deviation.** Yes: the set-3 BTSP deviation (route declarations 3.5 item 7), with the CA3 kernel shape as
  its own declared item. It also closes the logged open item on CA3 BTSP symmetry for set 3; set 1 stays the stated
  CA1-fit departure.

### Before either: a free check (report-only, not a fix)

- Count EC(P) inputs per ensemble cell at build for seeds 101 to 105 and compare with the per-cell read rates above
  (seconds, no simulation). If fan-in explains most of the per-cell spread, Fix 1's share f is high; if per-cell
  ET or set 4 does, Fix 2's completion matters more.
- The D21 review's option (ii), a plant of the lived per-synapse W on w0, separates trace shape from lived context.

## 7. Limits

- The Li et al. text is the 2023 preprint; the Cell version's figures, methods and any amplitude were not read.
- Several entries are abstract-only (Guzman 2016, de Almeida 2009, Nilssen 2018, Hasselmo 1994, Pignatelli 2019,
  Waydo 2006, Li 2026 preprint) and are marked so here and in PIECES.
- The Fix 1 table assumes the planted curve's shape carries over to S10c; it may not.
- The per-cell decomposition is from 15 rounds on previously seen seeds 101 to 105 and world 1 only.

## 8. What was done right

- D21 recorded per-cell CA3 rates and per-cell CA1r and EC5 counts for every probe, which made the decomposition in
  section 2 possible without any run.
- The readout's threshold, read window and rule were declared before any learning run, so the floor finding is a
  property of a fixed bar, not of a moving one.
- The Wmax judgement already set the per-cell in vivo bound, which rules out per-cell gain fixes cleanly.
