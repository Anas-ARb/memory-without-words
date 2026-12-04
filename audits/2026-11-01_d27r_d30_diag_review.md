# D27r, D30 and the D29 diagnostics: review before any O1 declaration (neuro-auditor, 2026-11-01)

Text only. Read only, except this file and new rows 73 to 87 (plus notes on rows 3 and 39) in
D:\PP\cell-place-memory\docs\PIECES.md. No code, run, config or git change. No world-1 sealed recall file opened. No
.env or secret file read. Python (the project venv) was used only to read the json run files and for arithmetic,
with scripts kept in my scratchpad. Literature: Europe PMC REST (search, abstracts), PMC article pages for Mizuseki
2012 and Domnisoru 2013, Crossref licence metadata. No email or personal data sent anywhere.

_Stage A0. Mechanism only, synthetic data. Not a Stage A result. This review licenses nothing (D11) and runs nothing._

Owner instructions (2026-11-01), as given: (a) review D27r with the D30 turn-on, the near-threshold readout
literature (is the switch point biology or our D16 choice), and fix 2; at most two options; (b) say whether
coincidences carry the offset and whether excitation alone keeps day 4 below day 2, then confirm or revise O1; (c)
give the drive gap as a lower bound and say plainly whether self-adjusting brakes alone could close it; (d) say
whether A08's inhibition caps per-cell firing near 7 Hz, and whether the readout can be reached at this brake level,
answered on biology.

Marks: SHOWN (recomputed today from the run files, or read in a paper today), ESTIMATE (my arithmetic or judgement
on shown numbers), NOT VERIFIED (not checked today).

---

## Verdict

1. **D27r's numbers are confirmed (SHOWN).** BTSP 47 of 150 against twin 0 of 150, p 7.1e-15. Without seed 105: 36
   of 120 against 0 of 120, p 1.5e-11. A1: per seed 0.30, 0.23, 0.40, 0.27, 0.37, mean 0.31, 0 of 5 seeds pass.
   Every run gate passes. Read level 1.795 to 1.891 x w0.
2. **Why 0.31 against D21's 0.58 at the same read level.** There are two causes, and both are SHOWN.
   - The ensemble fires less for the same set-1 weight: a per-round mean of 6.2 Hz per cell against D21's 10.5.
   - The last relay stage lost its fluctuations. At the same mean depolarisation of the event cells (3 to 4 mV),
     D21 fired 5.8 event spikes per cue and D27r 2.4.
   - Split by matching the event-cell depolarisation bins (ESTIMATE): the lower drive costs about 0.18 of hit and the
     lost fluctuations about 0.09.
3. **New finding: the event cells are now a kick-gated reader with a ceiling (SHOWN parameters, ESTIMATE
   consequence).**
   - At 120-cell registers, each EC5 spike adds only 0.125 mV to an event cell. Event cells then fire almost only
     when one of their 0.5 Hz background kicks (12.6 mV peak) meets at least about 2.4 mV of route depolarisation.
     D16 itself wrote this down.
   - A group of 20 cells gets about 3 kicks per 300 ms read. So, until the route alone brings the event cells near
     threshold (about 12 to 14 mV of mean depolarisation, against a median of 1.9 mV now), the per-cue hit cannot
     exceed P(Poisson(3) >= 2) = 0.80 in groups whose threshold is 1 spike, or 0.58 where it is 2 spikes.
   - A1 (mean at least 0.80 on at least 4 of 5 seeds) is therefore out of reach of this reader at any CA3 drive
     short of driving the event cells by the route alone.
4. **Owner (c): the gap is a lower bound, and brakes alone cannot close it.**
   - The per-cell gap is at least 6.69 - 6.30 = 0.39 Hz (loop cut) to 6.94 - 6.30 = 0.64 Hz (intact), SHOWN. Its
     upper end is not measured.
   - Self-adjusting brakes alone cannot close it. Homeostatic brakes pull a cell toward its set point, and the
     cells that carry the trace sit above theirs (rate/r0 1.29 on day 3, SHOWN). Brakes would lower the read drive,
     not raise it.
   - More drive alone is not shown to be enough either, because of the ceiling in item 3.
   - A more sensitive readout is required, re-derived from biology and not from the read.
5. **Owner (d): A08's inhibition does not cap firing near 7 Hz (SHOWN).**
   - In D30 the realised rate rises a little faster than the nominal drive (gain per kick 0.32 at 3 Hz, 0.41 at
     15 Hz). There is no flattening.
   - In the D27r reads, 22% of ensemble cells fire above 10 Hz. The 90th percentile is 14.3 Hz and the maximum
     35.3 Hz.
   - The 0.43 ratio comes from the drive model: one 80 mV kick gives a 12.6 mV PSP, below the 15 mV gap from rest to
     threshold. Inhibition sets the cell's operating point within that.
   - At this brake level the lived read rate, 6.2 to 6.5 Hz per cell, equals the in vivo CA3 in-field rate (5.1 Hz
     open field, 7.1 Hz linear track; Mizuseki 2012). The CA3 side is biologically typical. The reader is what is too
     insensitive.
6. **The switch point is set by our D14, D16 and D23 choices, not by biology.**
   - CA3 to CA1r is anchored to biology. At S10c the model synapse, 0.145 mV PSP, is close to Sayer 1990's 131 uV.
   - The relay rule "a fully synchronous register volley just reaches threshold", scaled 1/N, is a declared choice
     (no unitary data exist). So are the kick-only background of the event cells and the 0.5 mV noise.
   - The literature reads weak inputs through synchrony (Csicsvari 2000, Losonczy and Magee 2006) or through an
     in-vivo-like fluctuating background (Ho and Destexhe 2000, Shu 2003, Chance 2002). Our reader has neither at
     120 cells.
7. **Fix 2 (set-3 symmetric BTSP) adds little drive at S10c (ESTIMATE).**
   - The measured place assembly at a P cue gives each ensemble cell only about 10 to 24 inputs at 5 Hz or more. My
     earlier "61 inputs" was too high.
   - The added mean depolarisation is about 0.2 to 1.4 mV, plus about 0.5 mV from ensemble-to-ensemble coupling,
     against about 6.9 mV from set 1. Under the shared per-cell budget (Wmax judgement) it adds about 0.
   - It could cover the lower-bound gap, but not the reader's ceiling.
8. **Owner (b), D29 (SHOWN):**
   - Yes, coincidences carry the set-4 offset: +0.84 to +1.50 mV per synapse per day in non-ensemble cells, almost
     all of it in the post-before-interneuron term Y.
   - Yes, excitation alone keeps day 4 below day 2: the set-4-off twin is 1.43 to 1.97 points below day 2 on all 4
     seeds.
   - **O1 is confirmed as the right correction for the offset, but revised: alone it is unlikely to pass gate (c)
     (P about 0.35, down from 0.5).** An excitatory-side, days-scale per-cell synaptic scaling is needed beside it.
     That belongs in the owner's queued stability package.
9. **Two options, ranked.**
   - R1: re-derive the readout's last stages from in vivo data (an in-vivo-like synaptic background for EC5 and the
     event cells in place of kick-only firing), with its own positive control before any score.
   - R2: fix 2 under the shared budget, only after R1.

| # | Severity | Finding | Section |
|---|---|---|---|
| 1 | High | At 120-cell registers the event cells read by background kicks; per-cue hit ceiling about 0.80 (0.58 at 2-spike thresholds) until the route alone nears threshold; A1 unreachable at any realistic CA3 drive | 1.3, 3, 4 |
| 2 | High | The switch point is set by our relay rule, its 1/N scaling and the kick-only event-cell background, not by measured biology | 4 |
| 3 | High | Excitation alone drives the S10c sparsening (set-4-off twin lower on all 4 seeds); O1 alone is not enough | 6 |
| 4 | Medium | Lived read rate per cell (6.2 to 6.5 Hz) is in vivo typical; raising it to cross a 0.80 switch would push the mean ensemble cell toward in vivo peak rates | 2, 3 |
| 5 | Medium | The A1-gap audit's Fix 1 prediction (0.66 to 0.98) and its Fix 2 input count (61) were wrong; this review corrects both | 1.4, 5 |
| 6 | Low | TUNING_LOG's D29 (ii) line misquotes two correlation excesses (mid r0 0.83 for 1.08; ensemble 0.28 for 0.82) | 6.1 |
| 7 | Low | D30's turn-on and D27r's lived read use different states and drive shapes; the axis is shared only roughly | 2 |

---

## 1. D27r review

### 1.1 Recomputed (SHOWN; from w1_s10{1..5}_{B,T}.json, hit = event-group rate above the state's own 99th percentile)

| Measure | Recomputed | Record |
|---|---|---|
| Primary, all seeds | c 47, b 0, p 7.1e-15, 150 pairs | equal |
| Primary, without 105 | c 36, b 0, p 1.46e-11, 120 pairs | equal |
| Seed 105 alone | 11 of 30 against 0 of 30 | equal |
| A1 per seed | 0.30, 0.23, 0.40, 0.27, 0.37; mean 0.313; 0 of 5 at 0.80 | equal; fails |
| Round hits | 0.10 to 0.50 (D21: 0.00 to 1.00) | |
| Read level | 1.795 to 1.891 x w0 | "1.80 to 1.89" |
| Gates | ECi and CA3i day rates, loop gain 0.954 to 1.096, L4 0 cells, set 4 at 3.0, caps, fields: all pass | equal |
| ECi at read, detected cues | max 18.2 Hz, 0 above 60 | equal |

### 1.2 Where the read is lost (SHOWN; per round means over 10 P cues; D21 recomputed the same way)

| | D27r (120 cells) | D21 (12 cells) |
|---|---|---|
| Ensemble rate per cell, B | round means 4.97 to 7.21 Hz, mean 6.2 | 4.11 to 26.97 Hz, mean about 10.5 |
| Ensemble rate per cell, T | 0.19 to 0.62 Hz | 0.19 to 3.39 Hz |
| CA1r(G) spikes per cell per read, B | 1.74 to 2.78 (about 6 to 9 Hz) | 0.91 to 12.46 |
| EC5(G) spikes per read, whole register | 73 to 196 (0.6 to 1.6 per cell) | 1.1 to 78.9 (0.1 to 6.6 per cell) |
| Event-group spikes per read, B | 0.4 to 2.0 (max on any cue 5) | 0.3 to 69.6 (max 86) |
| Cue-level correlation of hit with ensemble rate | 0.14 | 0.49 |
| Hit by ensemble-rate quartile | 0.26, 0.28, 0.36, 0.37 | 0.24, 0.45, 0.68, 0.97 |

Mean depolarisation of an event cell from EC5(G) is ESTIMATE as EC5 spikes per s x w_relay x 5 ms (the kernel's
steady state for current synapses), from SHOWN counts:

| Event-cell depolarisation | D27r: n, hit, event spikes per cue | D21: n, hit, event spikes per cue |
|---|---|---|
| 0 to 1 mV | 12, 0.17, 0.5 | 25, 0.08, 0.5 |
| 1 to 2 mV | 72, 0.24, 0.9 | 30, 0.37, 1.3 |
| 2 to 2.5 mV | 32, 0.31, 1.3 | 12, 0.33, 1.2 |
| 2.5 to 3 mV | 22, 0.50, 1.7 | 13, 0.54, 5.2 |
| 3 to 4 mV | 12, 0.58, 2.4 | 28, 0.82, 5.8 |
| 4 to 10 mV | none | 32, 0.93 to 1.00, 14 to 34 |
| over 10 mV | none | 10, 1.00, 75 |
| median, range | 1.91 mV, 0.24 to 3.57 | 2.78 mV, 0 to 12.0 |

### 1.3 Why 0.31 at the same read level as D21's 0.58

1. **Same weight, fewer spikes in CA3.** The set-1 weight onto ens(G) is the same per synapse (levels 1.80 to 1.89
   against 1.83 to 1.91). The ensemble fires 6.2 Hz per cell against about 10.5 (SHOWN).
   - The likely reason (ESTIMATE) is A08's inhibition. It has 120 CA3i inputs per cell at the same 3.0 mV unitary
     weight, against D21's 30. That is a mean push of about 120 x 3.0 x 10 to 11 Hz x 8 ms = 29 to 32 mV, against 7
     to 8 mV in D21 (D24's convention), only partly offset by the stronger recurrent set.
   - The twin rates are similar in both (0.4 against 0.9 Hz), so the inhibition mainly lowers the gain of the
     learned lift.
2. **Averaging removed the lucky rounds.** D21's rounds spread from 0 to 1.0, and its high rounds came from a few
   cells at 15 to 27 Hz. D27r's rounds sit at 0.1 to 0.5 (SHOWN). That much was in the builder's reading.
3. **The last relay stage lost its fluctuations.** This part was not in the builder's reading.
   - The relay weight is 15 / (N x 0.1575), so each EC5 spike adds 1.25 mV to an event cell at N 12 but 0.125 mV at
     N 120. The mean is held, and the fluctuations fall by about sqrt(10).
   - Shot-noise SD from EC5 at a 2 mV mean, ESTIMATE: about 0.4 mV at N 120 against about 1.7 mV at N 12 for the
     same mean.
   - At the same mean depolarisation (3 to 4 mV), D21 fired 5.8 event spikes per cue and D27r 2.4 (SHOWN).
4. **Split (ESTIMATE, from the bin table above).** D21's bin hit rates, weighted by D27r's distribution of cues over
   the bins, give (12 x 0.08 + 72 x 0.37 + 32 x 0.33 + 22 x 0.54 + 12 x 0.82) / 150 = 59.9 / 150 = 0.40.
   - So with D21's last-stage fluctuations D27r would read about 0.40. The lost fluctuations account for about
     0.40 - 0.31 = 0.09.
   - The lower drive accounts for about 0.58 - 0.40 = 0.18.

### 1.4 The kick gate and the ceiling (parameters SHOWN, consequence ESTIMATE)

- **The kick.** Event cells have no place input. In reads their only drive besides the route is ev_off_hz 0.5 Hz of
  kicks of w_ev_in 80 into a 5 ms current, on a 20 ms membrane (cpm/circuit.py set_events; B01.json).
  - Peak PSP = 80 x 5/15 x (e^-0.462 - e^-1.848) = 80 x 0.333 x 0.472 = 12.6 mV, against 15 mV from rest to
    threshold. D16 wrote this down: a kick fires a cell only on top of at least about 2.4 mV of route depolarisation.
- **Kicks per read.** 20 cells x 0.5 Hz x 0.3 s = 3.0 per group per read.
  - If every kick fired, P(at least 2 spikes) = 1 - e^-3 (1 + 3) = 0.80. That clears the usual 1-spike threshold.
  - P(at least 3) = 1 - e^-3 (1 + 3 + 4.5) = 0.58. That clears a 2-spike threshold, which occurs in D27r seed 104
    round 3 and in D30 group 8.
- **What the data show.** In D27r, 8 of 150 cues had more than 3 event spikes (SHOWN). If all kicks fired,
  P(Poisson(3) > 3) = 0.35, so most kicks fail. That fits the median depolarisation of 1.9 mV, below the 2.4 mV gate.
- **Ceiling.** Until the route alone brings an event cell near threshold, the per-cue hit is bounded at about 0.80
  in 1-spike groups.
  - With the 0.5 mV noise plus about 0.4 mV of route shot noise, the route alone fires a cell at about 12 to 14 mV of
    mean depolarisation.
  - That is about 3,000 to 3,500 EC5 spikes per s into each event cell, about 25 to 29 Hz per EC5 cell, against
    about 4 Hz now.
  - Across groups the asymptote is about (8 x 0.80 + 0.58) / 9 = 0.78 per cue in D30's state.
- **Consequence.** A1 needs per-seed means of at least 0.80. Under this reader that is reachable only if the route
  drives the event cells by itself. This is why the A1-gap audit's Fix 1 table (0.66 to 0.98) failed: it carried
  the D16-size planted curve, whose top was reached through 1.25 mV relay PSPs that S10c no longer has. I own that
  miss.

---

## 2. The drive gap as a lower bound (owner c)

- **Tested range (D30, SHOWN).** The top level, nominal 15 Hz, realised 6.69 Hz per cell loop cut (hit 0.50) and
  6.94 intact (hit 0.22), n 18 cues each. The 0.80 point is not reached.
- **Lived read on the same seed (SHOWN).** D27r B seed 101: 6.26, 6.45 and 6.18 Hz per cell, mean 6.30. Its hit is
  0.30 in every round.
- **Lower bound.** 6.69 - 6.30 = 0.39 Hz (cut) to 6.94 - 6.30 = 0.64 Hz (intact). Pairing per round gives 0.24 to
  0.76. The upper end is not measured. The "about 6 Hz" estimate stays withdrawn, as the log says.
- **Is the axis shared? Only roughly (ESTIMATE).** The two measurements differ in three ways:
  - D30 drives all 120 cells evenly with Poisson kicks in arm T's state, from random place cues.
  - The lived read is arm B's learned state at P, with a skewed per-cell spread: median 4.7, 90th percentile
    14.3 Hz.
  - They agree near 6.3 to 6.7 Hz (hit 0.30 against 0.50 or 0.22). Below that the lived curve is flatter: lived
    cues at 4.5 to 5.6 Hz still hit 0.26, while D30 at 4.6 Hz hit 0. Heterogeneous cells help a weak mean.
- **Plainly: could self-adjusting brakes alone close a gap of at least 0.4 to 0.6 Hz? No.**
  - Brakes (fast feedback inhibition, slow inhibitory homeostasis, synaptic scaling) pull each cell toward a set
    point. The cells that carry the trace sit above theirs at read (rate/r0 1.29 on day 3, D29, SHOWN), and set 4
    adds inhibition to them (+1.55 mV per synapse per day). At the day-2 read, set 4 is still at its start value.
  - So a brake can at most keep the gap from widening. It cannot add the trace's drive.
  - A slower or weaker brake overall would raise the drive only by giving up the stability that gate (c) asks for.
    That would be tuning to the read.
- **Is more drive enough? Not shown, and probably not (ESTIMATE).** Section 1.4's ceiling means extra CA3 drive
  raises the hit only toward about 0.78 per cue. A1 needs the route to drive event cells at about 12 to 14 mV, about
  7 times today's median.
- **So a more sensitive readout is required.** More drive (fix 2) is at most a secondary help.

---

## 3. Owner d: does A08's inhibition cap per-cell firing near 7 Hz?

### 3.1 Cap or scaling factor (SHOWN rows, ESTIMATE reading)

| Nominal kicks (Hz) | Realised per cell, cut (Hz) | Gain per kick, (realised - 0.47) / nominal |
|---|---|---|
| 3 | 1.42 | 0.32 |
| 5 | 2.18 | 0.34 |
| 7.5 | 2.90 | 0.32 |
| 9 | 3.54 | 0.34 |
| 11 | 4.60 | 0.38 |
| 15 | 6.69 | 0.41 |

- **No cap.**
  - A cap (saturation) would show a falling gain at the top. The gain rises, which is the convex response expected
    when kicks start to overlap (P(another kick within 10 ms) at 15 Hz = 1 - e^-0.15 = 14%).
  - Refractoriness costs 2 ms x 7 Hz = 1.4% of the time.
  - In the lived D27r reads, 22% of ensemble cells exceed 10 Hz and 12% exceed 13.5 Hz. The 99th percentile is 26.3
    Hz and the maximum 35.3 Hz (1,800 cell-rounds, SHOWN). Nothing holds the cells near 7 Hz.
- **What the 0.43 is.** It is mostly the external drive model. A kick (12.6 mV peak) is below the 15 mV gap, so it
  fires the cell only when V is already within about 2.4 mV of threshold.
  - The per-kick success, 0.32 to 0.41, measures how often an ensemble cell sits that close in arm T's read state.
  - A08's inhibition (mean push about 29 to 32 mV, ESTIMATE in 1.3) sets that operating point. It acts as an offset
    and gain, not a ceiling, in the sense of Chance 2002 (balanced background gives divisive gain without a ceiling).
  - The CA3i feedback added by the driven ensemble is small: about 120 x 0.04 = 4.8 ensemble inputs per CA3i cell x
    8 mV x 6.7 Hz x 5 ms = 1.3 mV (ESTIMATE). It cannot clamp the ensemble.
- **Limit.** D30 stored no CA3i rate per level, so the feedback estimate is not measured.

### 3.2 On biology

- **In vivo CA3 rates (Mizuseki et al. 2012, rat, more than 2,200 CA3 cells; SHOWN from the full text):**
  - open field: peak 13.5 Hz, within-field 5.12 Hz (CA1 12.4 and 4.60);
  - linear track: CA3 in-field 7.1 Hz, peak 12.4 Hz.
  - D27r's lived read, 6.2 to 6.5 Hz per cell mean with a 90th percentile of 14 Hz, sits on these numbers.
- **Interneuron convergence.**
  - A CA1 pyramidal cell receives about 1,700 inhibitory synapses, 40% perisomatic (Megias 2001, SHOWN abstract). The
    number of presynaptic interneurons is not given there.
  - The data-driven CA3 models use per-cell inhibitory in-degrees of 37.5 (ca3net) and 47.7 (Kopsick 2024), carried
    from the S10c literature check. A08's 120 is 2.5 to 3.2 times those, at a 0.65 mV IPSP inside Buhl 1995's
    450 +/- 238 uV.
  - This is a strong brake, but inside anatomical limits for synapse counts. Its effect on the read is the operating
    point, not a cap.
- **Is the readout reachable at this brake level?** Not with this reader. The lived rate is already in vivo
  typical. Under the kick gate, crossing a 0.80 per-cue switch would need the route to drive event cells to about 12
  to 14 mV (section 1.4).
  - How much CA3 rate that takes is not measured. If the chain were roughly linear, it would mean several times the
    current EC5 rate, and an ensemble mean at or above in vivo peak rates rather than in-field rates (ESTIMATE).
  - A circuit that recalls only when its trace cells fire at peak rates across the whole ensemble is not the
    biological case. So the answer on biology is that the brake level is acceptable and the reader is not.

---

## 4. Is the switch point biology or our choice? Literature on near-threshold readout

### 4.1 Components of the switch point (SHOWN from DEVIATIONS D14 item 4, D16, D24 table)

| Stage | Value at S10c | Source | Biology or choice |
|---|---|---|---|
| ens(G) to CA1r, in-register | 0.925 per synapse, 120 inputs (PSP 0.145 mV) | 0.015 x 13,059 / 1.2 / n x 0.68 (Bezaire and Soltesz 2013, Sorra and Harris 1993, Sayer 1990) | Total anchored to biology. At n 120 one model synapse is about 1.36 real connections, so the unitary PSP is close to Sayer's 131 uV. The all-to-all in-register map is a choice. |
| CA1r to EC5, EC5 to event cells | 0.794 (PSP 0.125 mV), all-to-all | 15 / (N x 0.1575): a fully synchronous register volley just reaches threshold | **Declared choice** (D14: "No unitary data exist"). Scaling it 1/N holds the mean and cuts fluctuations by sqrt(N). |
| Event-cell background | 0.5 Hz kicks of 12.6 mV, noise 0.5 mV, no other input; ECi removed by D16 | D2/D4, D16 | **Choice.** It makes the event cell a coincidence gate (kick plus route), and that gate sets the ceiling. |
| Hit rule | at least 2 spikes over 20 cells in 300 ms (the 99th percentile floor) | D14 item 5, fixed before data | Declared readout; not to be moved after a failure |
| Per-cell CA3 rate at read | 6.2 to 6.5 Hz | lived | Matches in vivo in-field rates |

The switch point is therefore set mainly by our relay rule, its 1/N scaling (D23 and D24) and D16's kick-only event
cells. It is not set by measured biology. At 12 cells the same rule happened to give large PSPs that bypassed the
gate. At 120 it does not.

### 4.2 Literature (standing-rule format)

| Paper | What they did | Conditions | Result, worked? | Licence | Mapping to us |
|---|---|---|---|---|---|
| Csicsvari, Hirase, Mamiya, Buzsaki 2000, Neuron 28:585 (row 77) | Simultaneous CA3 and CA1 ensembles in behaving rats | Sharp-wave population bursts | Synchronous discharge of more than 10% of CA3 within 100 ms was needed to influence CA1 detectably; small coherent CA3 groups drive CA1 groups (SHOWN, abstract) | Elsevier user licence (open archive) | CA1 reads CA3 through population synchrony. Our 1.5% ensemble is read asynchronously over 300 ms, which this result says is a weak drive. The synchrony state is absent in our read. |
| Losonczy and Magee 2006, Neuron 50:291 (row 78) | Two-photon uncaging on CA1 oblique branches | Rat slices | Asynchronous inputs sum linearly; about 20 inputs within about 6 ms trigger a dendritic spike and supralinear summation (SHOWN, abstract) | Elsevier user licence | A real reader is a coincidence detector at the branch level. Our point LIF readers with current synapses only sum linearly. |
| Ho and Destexhe 2000, J Neurophysiol 84:1488 (row 74) | Reconstructed pyramidal cells with simulated in vivo background | Model, cat parietal background | Voltage fluctuations raise responsiveness; inputs below the classical threshold get responses; best at in vivo fluctuation size; populations detect small inputs (SHOWN, abstract) | No licence in Crossref | Readers in a fluctuating state detect weak means. Our event cells have 0.5 mV noise and rare large kicks. |
| Shu, Hasenstaub, Badoual, Bal, McCormick 2003, J Neurosci 23:10388 (row 75) | L5 pyramidal cells with synaptic barrages | Prefrontal and visual cortical slices (species not checked today), artificial conductance injection | Barrages raise the response probability to small inputs, flatten the input-output slope, and shift firing from threshold detection to probabilistic discharge (SHOWN, abstract) | CC BY-NC-SA 4.0 | Same mechanism, measured |
| Chance, Abbott, Reyes 2002, Neuron 35:773 (row 76) | Balanced conductance barrages into slice pyramidal cells | Rat somatosensory slices | Balanced background changes gain divisively without large rate offsets (SHOWN, abstract) | Elsevier user licence | Background sets gain; supports reading section 3.1 as gain, not a cap |
| Rozov et al. 2020, J Neurosci 40:8413 (row 79) | Hippocampal output into MEC layer V | Mouse slices (intermediate/ventral) | LVa, LVb and fast-spiking interneurons all receive direct hippocampal input; LVa-LVb connections sparse; LV processing asymmetric (SHOWN, abstract) | CC BY-NC-SA 4.0 | The deep-layer relay is parallel and sparse with local inhibition, not one all-to-all register. No unitary mV given in the abstract. |
| Ohara et al. 2018, Cell Rep 24:107 (row 80) | Tracing of LVb outputs | Rat MEC and LEC | LVb projects to Va, III and II (SHOWN, abstract) | CC BY 4.0 | Anatomical basis for EC5 to superficial; no strengths |
| Domnisoru, Kinkhabwala, Tank 2013, Nature 495:199 (row 82) | Whole-cell Vm of MEC grid cells | Mice in VR | Slow depolarising ramps drive in-field firing; theta envelope about 2 to 12 mV across cells (SHOWN, text) | Springer TDM (PMC author manuscript) | Superficial EC cells in vivo sit in a mV-scale fluctuating state, unlike our event cells |

**Not found.**
- An in vivo measure of the threshold at which deep EC or superficial EC reads a CA3 assembly.
- Unitary CA1 to LV or LV to LII/III EPSP amplitudes.
- Any model that sets relay weights 1/N at a readout and reports the readout's sensitivity against N.
- A spiking one-shot (BTSP) association read by a downstream population at 100 or more cells per register (as in
  the A1-gap audit).

**What others did.** In balanced models the coupling is kept strong and sparse (van Vreeswijk and Sompolinsky 1996,
row 45: "sparsely connected by relatively strong synapses"), so the fluctuations survive. The 1/sqrt(K) form is in
their text, which I did not read today (NOT VERIFIED).

---

## 5. Fix 2: how much drive would symmetric set-3 BTSP add at S10c? (ESTIMATE on SHOWN rates)

- **Measured presynaptic pool.** At a P cue (D27r seeds 101 and 103, all rounds), non-ensemble CA3 cells firing at
  5 Hz or more number 100 to 143 in arm B and 198 to 241 in arm T, at a mean of 7.2 to 9.7 Hz (SHOWN).
  - At p 0.10 that is about 10 to 24 such inputs per ensemble cell. The A1-gap audit's "61" (scaled from 800 cells)
    was too high. Corrected here and noted on PIECES row 3.
  - The recurrent mean at read is 2.1 to 3.5 mV (800 x 1.7 x rates x 5 ms over measured rates).
- **Added mean depolarisation, two bounds.** Both assume one plateau moves potentiated recurrent inputs by 0.85 x w0,
  as set 1 did at cap 3 (W about 1.85).
  - (a) Full step on every input at 5 Hz or more: 0.58 to 1.37 mV.
  - (b) Step scaled by the eligibility trace (rate / 40 Hz, the rule's full-ET rate): 0.19 to 0.37 mV.
  - Ensemble-to-ensemble coupling (12 inputs at 6.3 Hz): about 0.5 mV, with loop feedback on top.
  - Total about 0.7 to 1.9 mV, against set 1's lift of about 9 x 40 Hz x 0.85 x 4.5 x 5 ms = 6.9 mV.
- **In rate.** The B arm turned about 6.9 mV into +5.8 Hz (0.43 to 6.2 Hz). At a local convex slope of about 0.8 to
  1.5 Hz per mV, fix 2 would give about +0.6 to +2.8 Hz per cell.
- **Against the gap.** That is above the lower bound of 0.4 to 0.6 Hz. But section 1.4 says the reader's ceiling
  binds, so the hit could rise toward about 0.4 to 0.6, not to A1. P(A1 | fix 2 alone) is under 0.1.
- **Under the Wmax shared budget.** Set 1 plus set 3 must stay inside the in vivo one-plateau ramp of 6 to 8 mV, and
  set 1 already gives 7.7 to 8.3 mV. So fix 2 adds about 0 mean drive and only changes how the drive is spread over
  cells.
  - The budget is the biologically honest rule: the in vivo ramp is the cell's whole depolarisation, recurrent part
    included.
  - Without the budget, the bounds above apply, and the trace cell's total ramp would exceed in vivo values.

---

## 6. O1 confirmed or revised (owner b)

### 6.1 Diagnostic (ii) (SHOWN from diag_ii_analysis.json and diag_ii_excess.txt, B01 seed 101, day 3)

| Group | Y | Al | X | Net | rate/r0 | (Y + X) - (rate/r0) x abs(Al) | Y / X |
|---|---|---|---|---|---|---|---|
| ensemble (1,013) | 3.46 | -2.52 | 0.62 | +1.55 | 1.29 | **+0.82** | 5.6 |
| non-ens, low r0 | 0.86 | -0.14 | 0.10 | +0.82 | 0.88 | **+0.84** | 8.5 |
| non-ens, mid r0 | 1.28 | -0.46 | 0.13 | +0.95 | 0.71 | **+1.08** | 9.8 |
| non-ens, high r0 | 2.48 | -1.49 | 0.24 | +1.23 | 0.82 | **+1.50** | 10.4 |

- **Do coincidences carry the offset? Yes.**
  - The uncorrelated expectation is correct for this rule: for independent spikes Y = X = eta T r_post r_i tau,
    and abs(Al) = 2 eta T r0 r_i tau.
  - The excess (+0.84 to +1.50 in non-ensemble cells) is larger than the whole net change, so the rate term alone
    would give about 0 to -0.27.
  - Almost all of the excess is in Y, the post trace read at interneuron spikes. Interneurons fire within about
    20 ms after the cell, or after its co-active population: the signature of feedback inhibition recruited by the
    cell's own spikes. X, the interneuron trace read at the cell's spikes, stays small.
- **TUNING_LOG correction.** The log line gives the excess as "0.84 (low), 0.83 (mid), 1.50 (high) and 0.28
  (ensemble)". The file says 0.837, 1.084, 1.496, 0.817. The owner's summary (+0.84 to +1.50) is right.

### 6.2 Twin (i) (SHOWN: B01S4OFF against B01 confirmation summaries, seeds 101 to 104)

| Seed | Cue mean days 1/2/3/4, set 4 off | Set 4 on | Day 4 on - off | Off: day 4 - day 2 | CA3 rate day 3, 4 off / on (Hz) |
|---|---|---|---|---|---|
| 101 | 9.83 / 8.01 / 6.85 / 6.04 | 6.54 / 6.94 | +0.90 | -1.97 | 0.456, 0.421 / 0.391, 0.333 |
| 102 | 9.46 / 8.27 / 6.70 / 6.38 | 7.39 / 7.68 | +1.30 | -1.89 | 0.448, 0.421 / 0.380, 0.351 |
| 103 | 9.35 / 7.83 / 6.50 / 6.40 | 7.14 / 7.60 | +1.20 | -1.43 | 0.458, 0.421 / 0.381, 0.349 |
| 104 | 9.63 / 8.25 / 6.84 / 6.36 | 7.39 / 7.66 | +1.30 | -1.89 | 0.450, 0.422 / 0.383, 0.350 |

- Days 1 and 2 are identical between arms on every seed (SHOWN).
- **Does excitation alone keep day 4 below day 2? Yes, on all 4 seeds, by 1.43 to 1.97 points.**
- A new detail: with set 4 off, the CA3 waking rate rises (0.40 to about 0.45 Hz on day 3) while the cue fraction
  falls. The excitatory side concentrates drive onto fewer cells (ensemble/other 1.74 to 1.83). It does not lower
  total activity.
- Set 4 lowers the rate but raises the cue fraction. It helps through its contrast: more inhibition on the
  high-firing ensemble than on others.

### 6.3 Answer

- **O1 is confirmed as the right correction of set 4.** Its premise, that the offset is a spike-coincidence term and
  not the rate term, is now SHOWN.
- **Revised expectation (ESTIMATE).** Removing the excess from (ii)'s day-3 terms gives:
  - ensemble about +0.74 mV per synapse per day (from +1.55);
  - non-ensemble about -0.02, -0.13, -0.27 (from +0.82 to +1.23).
  - As push (K 120 x dw x about 7 Hz x 8 ms): ensemble about +5 mV per day and others about -0.1 to -1.8, against
    +10.8 and about +6.7 now. The ensemble-to-other contrast rises from about 4.1 to about 6 mV per day.
  - If set 4's day-4 benefit scales with that contrast, O1 adds about +1.3 to +1.9 points over set-4-off, giving
    day 4 about 7.3 to 8.3% against day 2's 7.8 to 8.3%.
  - P(gate (c) on all 4 seeds) about 0.35, down from my 0.5.
- **O1 alone is not enough by a safe margin.** The day-3 rate term for low-r0 non-ensemble cells is tiny: abs(Al) x
  (1 - rate/r0) = 0.14 x 0.12 = 0.017 mV per synapse per day. Inhibitory homeostasis cannot lift cells that
  excitation has taken drive from.
- **An excitatory-side rule is needed: per-cell synaptic scaling on a days timescale.**
  - Each cell's conserved excitatory sum target (now fixed forever) would drift slowly toward the value that holds
    its slow rate at r0.
  - Biology:
    - Turrigiano 1998 (row 83): multiplicative, about 48 h, in culture.
    - Keck 2013 (row 84): in vivo, with mEPSC and spine-size increase over 48 h after deprivation.
    - Hengen 2016 (row 10): set point regained over days in wake.
  - Models: van Rossum, Bi, Turrigiano 2000 (row 85), STDP plus multiplicative scaling, stable; Tetzlaff et al. 2011
    (row 86), scaling plus generic plasticity stabilises recurrent connectivity.
  - Against: Zenke, Gerstner, Ganguli 2017 (row 87) say slow homeostasis cannot stop fast Hebbian runaway. Here the
    drift is slow (non-ensemble rates -10 to -14% per day), so a days-scale rule matches its speed. A runaway would
    still need the fast feedback inhibition.
  - Timing limit (ESTIMATE): with a time constant of 1 to 2 lived days, 63 to 86% of a step correction is done by
    day 4. Gate (c) is a two-day speed test, so it may still fail narrowly. That is a reason to read it beside a
    longer run, not to relax it.
- **This belongs in the owner's queued stability package** (fast feedback inhibition, O1, days-scale scaling,
  settling phase, sensitivity map). It is not designed here.

---

## 7. Options (at most two, ranked; nothing run; no grid)

Rules common to both:
- declared before any run;
- free values fixed from in vivo or anatomical data or from the circuit's own declared rules, never from D27r's
  lived hits, A1 or gate (c);
- a new deviation and a new version each;
- the D27r record stands as run.

### R1 (recommended): re-derive the readout's last two stages from in vivo data, with its own positive control

- **Mechanism.** Give EC5(G) and the event cells an in-vivo-like synaptic background in place of kick-only firing.
  - The background is many small excitatory and inhibitory inputs (unitary PSPs in the measured cortical range, well
    under 1 mV), producing a fluctuating Vm with a declared mean distance to threshold and a declared SD.
  - The event signal itself (ev_on 40 Hz when an event occurs) is unchanged.
  - The relay rule is kept as declared (mean held), so no relay weight is chosen at an operating point. The reader
    becomes fluctuation-driven by its own background, not by the route's own PSPs.
- **Biology.** Ho and Destexhe 2000; Shu et al. 2003; Chance et al. 2002 (background sets gain and lets weak inputs
  through); Domnisoru 2013 (EC Vm fluctuations of mV size in vivo); Rozov 2020 (local fast-spiking cells in LV).
- **Free values, fixed before data.**
  - (1) Vm mean distance to threshold and (2) Vm SD outside fields: read from in vivo whole-cell EC data (Domnisoru
    2013, Schmidt-Hieber and Hausser 2013) before declaration. NOT VERIFIED today. If no layer-specific value is
    found, use the measured range and declare it as such.
  - (3) Baseline firing of the event cells outside events, from in vivo superficial EC rates. To be read.
  - The specificity of a hit is still set by the state's own 99th-percentile baseline, so a livelier baseline raises
    the bar automatically.
- **Predictions (ESTIMATE).**
  - Baseline event-group counts rise (p99 2 to 4 spikes), and the hit curve against ensemble rate becomes shallower
    and moves left.
  - The ceiling of section 1.4 goes away. The D27r-state hit rises to about 0.45 to 0.80. P(A1) about 0.3. Control and cross
    reads stay at most 0.10.
  - The risk is that a noisier reader also reads the twin. The twin and G2 guard against that.
- **Checks before any score.**
  - A single-cell check of the new reader (seconds on the PC).
  - A D10 positive control on the new version (D26 form, declared cost 1.04 h, 0.26 EUR on neura-1).
  - A D30-style turn-on on the new readout (283 + 961 s = 21 min PC, SHOWN wall times).
  - Then a D27r-style rerun (0.52 h, 0.13 EUR, SHOWN).
- **Cost.** Builder about 6 to 10 h (ESTIMATE). Money about 0.26 + 0.13 = 0.39 EUR plus PC time.
- **Fit with the stability package.**
  - The reader's background is part of the circuit's operating point, so it settles in the package's developmental
    phase.
  - The package's sensitivity map should include the reader's two background values and the relay rule as axes,
    so the read is shown across a range and not at one point.
  - The brakes do not touch the reader.
- **Honest limit.** The motive is post hoc (D27r's miss). The defence is that every value comes from in vivo data
  and the planted control, and the lived hit is read only after that.

### R2 (second, only after R1): fix 2, symmetric set-3 BTSP under the shared per-cell budget (Li 2024)

- **Mechanism.** As in the A1-gap audit, with set 1 and set 3 sharing one per-cell budget inside the in vivo 6 to 8
  mV ramp.
- **Biology.** Li, Briguglio, Romani, Magee 2024 (rows 3, 30): symmetric, about 10 s, at CA3 recurrents.
- **Free values.** The kernel width is about 10 s (text). The amplitude comes from Li Fig 1J/1K if readable, else the
  budget rule.
- **Prediction (ESTIMATE, section 5).**
  - Mean drive change about 0 under the budget. The fraction of near-silent ensemble cells falls (20% now below
    1 Hz, SHOWN).
  - Hit gain over R1 about +0.03 to +0.10.
  - Without R1: hit at most about 0.4 to 0.6, P(A1) under 0.1.
- **Cost.** Builder about 4 to 8 h; single-cell check about 4 s; one D27r-style run 0.13 EUR.
- **Fit.** Set-3 plasticity is excitatory learning. The package's synaptic scaling would act on set 3 too, so R2
  waits for the package.

The O1 revision (section 6) is not a third option. It is the corrected input to the queued stability package.

---

## 8. What this review cannot claim

- **The kick-gate ceiling is analytic** (SHOWN parameters, Poisson arithmetic). It was not measured by a run that
  counts kicks. A run that logs kicks and their outcome per read would settle it.
- **The split of 0.18 (drive) and 0.09 (fluctuations)** uses D21's bin hit rates as a stand-in. The circuits differ
  in more than the relay (inhibition, recurrence, sizes).
- **D30 is one seed, 18 cues per level**, arm T's state, even drive, random place cues. The lived read is arm B at
  P with skewed cells. The shared axis is approximate, and the switch point's upper end is unknown.
- **The A08 inhibitory push and the CA3i feedback** in section 3 are mean-field ESTIMATES. The kernel's mean-field
  numbers do not fully explain the measured firing, and D30 stored no CA3i rate per level.
- **The O1 and fix-2 predictions** are arithmetic on one seed's day-3 terms (D29 ii) and on two seeds' read
  rates. Nothing was run.
- **Biology.** Mizuseki 2012 is rat; our circuit is a mouse-scale abstraction. The EC fluctuation and reader papers
  are cortex, slices or MEC grid cells, not the LEC event cells we model. Csicsvari 2000 is sharp-wave state, not
  the awake cue read. Most entries were read as abstracts (marked in PIECES).
- **Nothing here** bears on recall, a Stage A result or any licence. No D10 exists for V_cand. D27r stays report-only.

## PIECES rows added (73 to 87)

73 Mizuseki et al. 2012; 74 Ho and Destexhe 2000; 75 Shu et al. 2003; 76 Chance, Abbott, Reyes 2002; 77 Csicsvari et
al. 2000; 78 Losonczy and Magee 2006; 79 Rozov et al. 2020; 80 Ohara et al. 2018; 81 Megias et al. 2001; 82 Domnisoru,
Kinkhabwala, Tank 2013; 83 Turrigiano et al. 1998; 84 Keck et al. 2013; 85 van Rossum, Bi, Turrigiano 2000; 86
Tetzlaff et al. 2011; 87 Zenke, Gerstner, Ganguli 2017. Notes were added to rows 3 (fix-2 input
count) and 39 (S10c in-register PSP near Sayer's unitary).
