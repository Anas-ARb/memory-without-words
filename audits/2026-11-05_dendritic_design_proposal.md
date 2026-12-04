# Dendritic step: design proposal (2026-11-05; owner order, design only, nothing built or run)

Sources: `audits/2026-11-04_dendritic_literature.md` (F1433 to F1457), `audits/2026-11-05_branch_capture_literature.md` (F1488 to F1517), `audits/2026-11-05_salience_capture_literature.md` (F1458 to F1487). Mappings onto the model are MINE.

## 0. Items 1, 3 and 4 of the order

**1. Option (c), paper check: CLOSED.**
- The TC pre-build formula reproduces both measured ends:
  - p 0.30 gives own-core W 0.489 (TC measured 0.51 to 0.52);
  - p 1.0 gives 0.812 (CX measured 0.80 to 0.83).
- **At p 0.57, the top of the literature range, W is about 0.63 to 0.66, clearly below the about 0.8 that completion needed.** Arithmetic: potentiated share 0.75 x (1 - 0.43^1.3) = 0.50 captured; 0.06 fast (day-4); 0.44 near start. So 0.50 x 0.97 + 0.06 x 0.53 + 0.44 x 0.26 = 0.63, plus the measured +0.03 offset.
- Interpolating the upper-cue rise between TC (W 0.52, mean about 0.15) and CX (W 0.81, mean about 1.1) gives a mean of about 0.6, so most memories stay under the line.

**3. Option (b), literature done (`audits/2026-11-05_salience_capture_literature.md`):**
- Salience decides whether a weak change lasts at all. The usable ratios are all near 2 x (F1485 DERIVED from F1312, F1309, F1307).
- Proposed multiplier: x 2.0 (range 1.5 to 3.0) on capture probability, so p goes from 0.30 to 0.60. The window runs from about 1 h before to 1 to 2 h after the event, region-wide but only on tagged synapses (F1486, F1487, MINE).
- **By item 1, p 0.60 gives W of about 0.65: salience alone would not reach completion either.** It stays useful as a selector (salient memories keep more, neutral ones less) on top of another mechanism.

**4. Per-cell rerun (CELLREC, seed 115, CX ii g66; reported 2026-11-04, `audits/2026-11-04_cellrec_result.md`):**
- **PC against server:** all spike rates, PC1 rows and CX marks are identical. Only the day-5 minimum weight differs, by about 4e-16 (floating point between machines).
- **Never-potentiated pairs:** the presynaptic cell was silent within 2 s of the post cell's plateau (median 0 spikes against 64 to 65).
- **Overlap with silent cells, partly:** cells silent under the 50% cue carry 1.5 to 2 x more of these pairs (0.35 to 0.42 against 0.19 to 0.23). Spearman rho is 0.29 (bite) and 0.52 (danger), and 0.52 to 0.57 under the full cue. They are weakly place-driven cells.

## 1. Branches per cell

| Choice | Basis | Tag |
|---|---|---|
| Anatomy: 62 to 83 recurrent-receiving terminal branches per CA3 cell; 83 +- 16 tips (n 24); terminal segments median 103 to 114 um, 90 to 94% at least 50 um | NeuroMorpho counts of the Ishizuka 1995 cells; Guzman 2016 9 of 17 recurrent contacts basal, 8 apical | F1492, F1498 DERIVED; F1495 VERIFIED |
| Each terminal branch can be an independent subunit and a capture domain | Polsky 2004 (linear between branches); capture does not cross to a sister branch | F1499; F1409 VERIFIED |
| Kastellakis 2016 used 20 point branches per cell | | F1502 VERIFIED |

**Proposal:** B_rec = 20 as the main arm (Kastellakis' published reduction), with B_rec = 64 (anatomy) as the faithful arm. B 8 is rejected: it lumps several real branches into one, so it over-counts coincidence.

## 2. Branch spike threshold

| Number | Value | Tag |
|---|---|---|
| CA3 SR (recurrent) synapses for NMDA nonlinearity, reconstructed model | 10.3 +- 0.9 (8.5 with ACh), synchronous, 1 um apart | F1440 VERIFIED (model) |
| Jahnke hippocampal replay rule | summed exc conductance in 2 ms > 8.65 nS = about 9 reference (1 nS) inputs | F1443 VERIFIED, F1444 DERIVED |
| Single CA3 recurrent axon (< 10 synapses) | never gave an NMDA spike or LTP | F1434 VERIFIED |
| CA1 oblique (fallback) | about 20 inputs in about 6 ms | F1039 ABSTRACT-ONLY |

**Proposal:**
- **Rule:** a branch spike fires when the summed recurrent drive on that branch, in weight units of the start weight w_start, exceeds theta_b = 10 within a coincidence window of 5 ms. 5 ms sits between Jahnke's 2 ms and the NMDA integration window; MINE.
- **Effect:** a fixed somatic boost after 2.7 ms (Jahnke), then 5 ms branch refractory.
- **Weight counting:** potentiated synapses count by their weight. At Q6b W 1 a contact is 4 x w_start (the model's Li cap, MODEL-ASSUMPTION; biological full LTP is about 1.8 x, F0351). So theta_b 10 is about 2.5 fully potentiated contacts, or about 5.6 at the biological 1.8 x.
- **Open choice:** the size of the somatic boost (Jahnke's pulse is about 1 spike). I propose to calibrate it so one branch spike gives about 1 extra somatic spike, as in F1443.

## 3. Clustering: does branch-local capture produce it? On paper, no

- **Capture changes weights, not where synapses sit.** With random, fixed placement (as in Kastellakis), a branch can only keep what placement gave it. Kastellakis' "clusters" (3.9 potentiated per branch in local-PRP mode) are the tail of a random draw. They come from two branch thresholds (Ca for local PRPs, the branch spike) together with capture, not from capture alone (F1503, F1505 VERIFIED; MINE reading).
- **None of the models found clusters by capture alone:**
  - O'Donnell 2014 sets the wiring correlation by hand (F1507).
  - Sehgal 2025 adds a potentiation bias toward branches that already hold potentiated synapses (F1508).
  - Limbacher and Legenstein 2020 needs rewiring, about 255 activations per assembly (F1510).
  - CA3 recurrent clustering data: NOT FOUND.

**Own-core contacts on the fullest branch** (17 to 28 contacts per core cell, F1457; exact occupancy, F1516 DERIVED):

| B_rec | Fullest branch, mean contacts | P(fullest branch at least 10) |
|---|---|---|
| 8 | 4.4 to 6.4 | 0.0001 to 0.011 |
| 20 | 2.9 to 4.0 | about 0 |
| 64 | 2.1 to 2.5 | about 0 (P at least 6 < 0.001) |

**After 4 exposures with branch-local TC (MINE):**
- On the fullest branch, about 0.75 of contacts get potentiated (CX measured share). With local PRPs on that branch, capture there is near 1, so about 2.2 to 3.0 contacts sit at W 1 (B 20), or 1.6 to 1.9 (B 64).
- In theta units (4 x each): 8.8 to 12 (B 20) and 6.4 to 7.6 (B 64), if all of them fire within 5 ms.

**Coincidence:**
- **Upper-bound (burst) cue:** the A half bursts every cycle, so most of the fullest branch's contacts can coincide. **B 20 is near threshold for the full core**, and **half of it with a 50% cue** (4.4 to 6, under 10).
- **Steady cue at about 6 Hz:** P(spike in 5 ms) is about 0.03 per input, so effectively 0 coincident.

**So on paper the dendritic step with random placement can at best help the upper-bound cue at B 20. It cannot complete the 50% partial cue (the owner's real target) or the steady cue.**
- To reach theta_b with a 50% cue, a branch needs about 5 coincident potentiated own-core contacts, so about 10 own-core contacts on one branch.
- That needs a wiring correlation c_dend of 0.24 to 0.56 at theta 10, or 0.05 to 0.28 at the biological 1.8 x (F1517 DERIVED; K 17 to 28, B 8 to 64).
- Only structural plasticity (new or moved synapses near potentiated ones) or a hand-set correlation gives that, and no CA3 data exist for either.

## 4. Specificity

- **Off-place, the core is nearly silent under TC** (median 0.22 to 0.32 Hz), so own-core contacts almost never coincide on a branch. Expected branch drive from 3 contacts at 0.3 Hz in 5 ms: about 0.004 contacts.
- **Non-core place inputs stay at w_start.** About 50 of a cell's 456 set-3 inputs are active at a place (RP pre-build), so about 2.5 per branch at B 20 and about 0.8 at B 64. At 5 to 10 Hz, P(spike in 5 ms) is 0.025 to 0.05, so about 0.1 coincident on a branch, far under 10.
- **Main risk:** a branch where a cell holds potentiated contacts from two memories. Overlap is about 2% of core pairs (RP pre-build), so it is rare at B 20, rarer at B 64. A second risk is all-or-none ignition when a burst cue drives many branches at once (Jahnke's model is built for replay; runaway was not studied for our sizes).
- Prediction (MINE): off-place stays subthreshold, so G1 and G2 should hold as in TC, unless the boost is so large that a branch spike recruits CA3i-limited ignition.

## 5. Build and run plan (if the owner goes ahead despite section 3)

- **Model change:** a model change (kernel, in VERSION_FILES), not a harness switch.
  - **State:** per set-3 synapse, a branch index (int8; 3.6 M synapses = 3.6 MB). Per CA3 cell and branch, a coincidence accumulator over 5 ms (8,000 x 20 = 160 k floats at B 20; 512 k at B 64).
  - **Kernel:** add each arriving set-3 spike's weight to its branch accumulator. At threshold, schedule the somatic pulse after 2.7 ms and set the branch refractory.
  - **Placement:** random branch per synapse, from its own seeded generator, so the circuit's random state is unchanged.
  - **Base:** branch-local capture in TC form (local PRP when the branch fires a branch spike or holds at least 3 co-potentiated synapses in one window, in the Kastellakis form), on base i (specificity best, normalisation on).
- **Checks at 800 cells (PC, about 15 min, 5 processes):**
  - dendrites off is bit-identical;
  - the branch accumulator equals an offline recount from recorded spikes;
  - the threshold crossing count matches the boost count;
  - refractory holds;
  - probes are transparent;
  - B 20 and B 64 both build.
- **8,000 cells:** base i TC (s3) with dendrites, B 20 and B 64, g66 and g1, seeds 115 to 118 = **16 jobs**.
  - **Memory:** a TC job peaks at 4.2 to 4.6 GB, plus the accumulator (2 MB) and branch indices (3.6 MB): about 4.7 GB. That means at most 6 jobs at a time on a cpx62.
  - **Time:** 3 rounds (6 + 6 + 4) x about 0.9 h (kernel slower by maybe 10 to 30%, to be measured at 800 cells) + 0.3 h boot and teardown, so about 3.0 to 3.5 h.
  - **Cost:** about 3.0 to 3.5 h x 0.2452 EUR/h, about 0.74 to 0.86 EUR (cap 2 EUR).
  - With a CCX43 (64 GB, 12 at a time): 2 rounds, about 2.1 h x 0.5216, about 1.10 EUR, if Hetzner raises the limit.
- **Gates (as TC, owner):**
  - upper, steady and partial cues (CP2 and PC1 rules);
  - G1, G2 at 1.25 x IL; G3 drift;
  - clean completion = upper + G1 + G2;
  - **partial 50% is the real target.**
- **Paper predictions (to set formally at declaration):**
  - upper clean completion at least 4 of 8 at B 20: low-moderate;
  - at B 64: low;
  - partial 50% at least 4 of 8 at either B: very low (section 3);
  - G1 and G2 hold: high.

## 6. Recommendation

- **Building the dendrites now tests something the arithmetic already says will not reach the real target:** a 50% cue gives about half of an at-best near-threshold branch.
- **The missing piece is placement.** An assembly's synapses have to share branches, and in every model this comes from either hand-set wiring or rewiring.

The decision is the owner's:
- (i) **Build anyway** as a declared test of the section 3 prediction (about 0.8 EUR). It can show whether the upper cue becomes clean at B 20.
- (ii) **Literature step first** on structural plasticity in hippocampus: whether new spines form near potentiated ones (De Roo 2008, Hayashi-Takagi 2015, Fu 2012 for context), at what rate per exposure, and any CA3 data. Then a declared rewiring rule.
- (iii) **Revisit the target:** partial-cue completion may need a different stage of the model, for example a smaller and stronger core (Kim and Kim's sparse engrams, already judged incompatible with recall) or DG-driven separation. Not proposed now.
