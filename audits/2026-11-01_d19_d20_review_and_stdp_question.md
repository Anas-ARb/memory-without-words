# D19 and D20 review, and the design question: pair STDP on set 1 during a plateau window (neuro-auditor)

Neuro-auditor, 2026-11-01. Read only, except this file. No code, run, config or git change. No world-1 sealed recall
file opened. No .env or secret file read. Literature: PubMed E-utilities records and abstracts only (esearch, esummary,
efetch), no email or personal data sent. Python was used only on the run json and for rule arithmetic, from my
scratchpad.

_Stage A0 follow-up. Mechanism only, synthetic data. Not a Stage A result. D19 and D20 are report-only; they license
nothing (D11)._

ECi at read, carried as the owner asked: **ECi during detected read cues reached 107 Hz in D18 (max 106.9, seed 101;
the other seeds max 50 to 62.5 Hz).** SHOWN from d20_record.json. Seed 101 holds 21 of the 22 detected cues above
60 Hz (its detected mean 71.8 Hz).

Marks: SHOWN (recomputed from run files, code or a PubMed abstract), ESTIMATE (my arithmetic or inference), NOT
VERIFIED (from memory of a paper's full text, not checked today).

## Verdict in short

- **D19, "kernel reproduces the rule": justified, with a precise meaning.** The harness imports
  cpm.circuit_d18._kernel_d18 unchanged and checks the D18 version before and after (SHOWN, a0/d19.py). 78 of 79 rows
  pass (SHOWN). The only fully independent references are my G3 integrations and the paper's figure reads; r1 and r2
  share the harness's own restatement of the equations and its input sampling, so they test wiring and step size, not
  the reading of the paper. Wording that is justified: "the kernel integrates eq. 1, 8, 9 as the project reads them,
  to within 0.00053 of a 10x finer reference, and matches four independent single-plateau anchors".
- **D19, the one failed row is my error, not the harness's.** An exact-ET, 0.1 ms integration of the literal F1
  reading gives a Weq peak of 3.3353 at delay 0 (SHOWN, my recomputation), equal to the kernel's 3.3354. My declared
  3.39 was wrong. The conclusion of that row holds: the literal reading does not match Figure 5C (3.34 against 2.0).
- **D19, "Figure 5C reproduced": too strong.** One amplitude is fitted (A_fit 0.311, not stated in the paper), and two
  of the eight L1 rows follow from the fit by algebra (item 2). Justified wording: "consistent with Figure 5C after one
  fitted amplitude; three independent read-off checks pass".
- **D20 gates hold.** C0, C1 (B and T, all five seeds) and C3 (accounting at most 4.6e-14) pass (SHOWN). The
  per-round numbers in TUNING_LOG match my recomputation (SHOWN).
- **D20's split is bookkeeping, not "what each rule alone would do".** BTSP here is soft-bounded: at saturated ET
  the final W moves only 0.056 per unit of starting W (SHOWN, D19: 2.139, 2.195, 2.252 from W0 1, 2, 3). So pair STDP
  inside the IS window is mostly absorbed by smaller BTSP steps. "BTSP alone near 1.9" (W_start + acc_btsp = 1.88 to
  1.93, SHOWN) understates BTSP alone: integrating the D18 rule from each cell's measured ET at onset gives round means
  of 1.96 to 2.01, single cells up to 2.08 (ESTIMATE). That is at the 2.02 margin, not clearly under it.
- **Two thirds of the pair-STDP net arrives after BTSP has finished.** BTSP is 99.8% complete by onset + 2 s (SHOWN).
  STDP net in that first 2 s is +0.15 to +0.27; after it, +0.29 to +0.53 (SHOWN, tc100). Ensemble cells then fire
  37 to 54 Hz against 12 to 34 Hz in the twin (SHOWN). A gate limited to the IS window would remove only about a third.
- **Design answer: no, not at full strength.** The in vivo evidence does not support a pair rule acting at full
  strength on top of a plateau-driven rule. The grounded first step is: set-1 pair STDP off on a cell from its plateau
  onset to the end of that visit window. It uses the existing one-plateau flag and has no free value. It is a new
  declared deviation. ESTIMATE: W at window end about 1.96 to 2.08 and read level about 1.74 to 1.86, so A1 would
  probably fail (as D18 originally predicted). I do not choose by A1.

## Part A. Review of D19 and D20

### 1. D19: does the harness drive the unchanged kernel as declared?

| Check | Finding | Mark |
|---|---|---|
| Kernel import | `from cpm.circuit_d18 import _kernel_d18`; no copy, no hook | SHOWN (a0/d19.py) |
| V0 | refuses unless D18 version is b208875f before; row "V0: D18 version unchanged after D19" passes | SHOWN |
| Pair STDP and set 4 off by arguments | a_plus = a_minus = 0.0, eta4 0.0, inh4 all false, noise 0, v_th 1e9 | SHOWN |
| Forced plateau through the real trigger | one set-2 synapse (plastic 2, w 0), thr 1.0, rate 4,000 Hz for one step, trig_on true; ring, counter and plat_done are real kernel arrays | SHOWN |
| One plateau in the scheduled step; silent-trigger control | pass in every arm; control W unchanged, 0 plateaus | SHOWN |
| Seeds 1 and 2 identical | pass | SHOWN |
| Kernel vs r1 | 0.0 in every arm | SHOWN |
| Kernel vs r2 | at most 0.00053 | SHOWN |
| G3 anchors | 2.1386; 1.9443, 1.9554, 1.9789, 2.0698; 2.8465, 2.9030, 2.9595; R changes 1.790, -0.758, 1.850, -0.482, all inside tolerance | SHOWN |
| Run file location | results/d19/d19_aacbc48d.json, not results/d19/<version>/ as item 7 says | SHOWN; minor, report it |

**Independence of the references.** r1 and r2 live in the same file, use the same `rates_for` input sampling, and
restate eq. 1 with the harness's own `q_np` and `dwdt_np`. They show the kernel does what the harness author thinks
the equations say (r1: step order and wiring; r2: step size). They cannot catch a misreading shared by the kernel and
the harness. The independent pieces are: my G3 integrations (continuous inputs, written separately), the Figure 5B
values (report-only: 6.596 against 6.60; minima -0.538 and -0.824 against about -0.53 and -0.82; zero crossing 0.325
against 0.33), and the L2 rows from the paper's prose (both pass at both velocities). Together they are enough for
"kernel reproduces the rule" in the meaning given in the verdict. D19 does not test the BTSP and pair-STDP interaction
(pair STDP was off by design); D20 shows that this interaction is what matters.

### 2. D19: is "Figure 5C reproduced" justified?

The held readout gives, for each delay, held change(W0) = S(delay) x (Weq(delay) - W0), with S = k+ dQ+ + k- dQ-
(SHOWN: it follows from eq. 2 to 5 as coded in `held` and `held_change`). So:

- "held change <= 0 for W0 >= 2.1" follows from the fit itself: A was chosen so that the Weq peak is 2.00, so every W0
  above 2.0 is negative. This row is not out of sample.
- "held change >= 0 for W0 0.5 and 0.9" follows from the lowest Weq (1.036, SHOWN), which is the "+5 s" row. This
  adds nothing beyond the tail rows.
- "largest held change at W0 1.0" (0.883) and "most negative at W0 2.3" (-0.467) are two reads of the same S curve.
- Real out-of-sample content: the tails (1.059 at -5 s, 1.036 at +5 s; these depend on A, since the literal A 1 gives
  1.366 and 1.069, SHOWN by my recomputation), the peak location (0 s), and the size of S. All are matched against
  values read by eye from a figure, with tolerances of 10 to 25%.

So the result is "consistent with Figure 5C after one fitted amplitude". The amplitude is not stated in the paper and
the held-weight readout is my reading of the figure (INFERRED in D19). As D19 item 5 said, this has no bearing on D18,
which uses rate inputs.

**The F1 miss.** My recomputation (exact ET and IS, 0.1 ms, continuous) gives Weq peak 3.3353 for A 1 and 1.9998 for
A 0.31096 (SHOWN). The kernel is right and my declared 3.39 was wrong. The row stays a miss, as declared and not
rescored.

### 3. D20: gates and the recorded numbers

- **C0**: the recording lines are tagged and read state only; the text compare strips them and the extra parameters
  (SHOWN, check_c0). **C1**: B and T equal to D18 on frozen hash, levels, day-1 rates, windows and all 497 probes
  (SHOWN). The window part of C1 compares per-group mean W, not every synapse. The frozen hash and the exact probe
  compare make that enough. **C3**: accounting at most 4.6e-14; BTSP 0 outside set 1 and on non-plateau cells (SHOWN).
- **T-rec bit-identical to D18's twin, all five seeds.** This is a stronger switch-off identity than D18's one-seed
  check: the BTSP-on code with no plateau equals the D16 path. It confirms the twin's STDP numbers are measured on
  the same footing. It does not make the B/T ratio a counterfactual: the twin's ensemble fires 12 to 34 Hz in the
  window and B's 33 to 56 Hz (SHOWN), so the ratio (2.0 to 3.6) mixes rate with rule.

Per round, EC(P) into ens(G), 15 rounds (SHOWN, recomputed):

| Quantity (x w0) | Range | Note |
|---|---|---|
| W at window start | 0.98 to 1.02 | |
| BTSP increment (acc_btsp) | +0.877 to +0.934 | under the 1.14 ceiling; review section 5 stands |
| Pair-STDP net | +0.492 to +0.732 | P 19 (7.0 s windows) 0.60 to 0.73; P 6 and P 8 (5.0 to 5.1 s) 0.49 to 0.66 |
| Gross LTP / gross LTD | +7.0 to +13.7 / -6.4 to -13.1 | net is 4 to 7% of gross |
| STDP net before median onset | 0.000 | onset falls in the first 100 ms bin in every round |
| STDP net, onset to onset + 2 s | +0.15 to +0.27 | BTSP 99.8% complete by then |
| STDP net, after onset + 2 s | +0.29 to +0.53 | about two thirds of the net |
| End pre-scale / scaling | 2.42 to 2.62 / -0.077 to -0.106 | |
| W_start + acc_btsp | 1.88 to 1.93 | accounting only |
| BTSP alone, from each cell's ET at onset, 40 Hz, cap 3 | round means 1.96 to 2.01; cells to 2.08 | ESTIMATE |

**Gross terms checked by arithmetic (ESTIMATE).** For uncorrelated trains, pair-STDP LTP per second is about
a+ x 2 w0 x r_pre x r_post x tau+ = 0.02 x 2 x 40 x 42 x 0.020 = 1.34 w0/s. Over 5 to 7 s that is 6.7 to 9.4 w0, which
matches the measured gross. The rate-only drift is (a+ - a-) x 2 x r_pre x r_post x tau = -0.001 x 2 x 40 x 42 x 0.02
= -0.067 w0/s, so -0.34 to -0.47 per window. The net of +0.5 to +0.7 therefore comes from about +0.9 to +1.2 of causal
(pre-before-post) excess on top of a near-balanced rate term. The net is a small difference between two large numbers.
Raising a- by 5% (0.021 to 0.022) would subtract about 0.38 x w0 (5% of a gross LTD of about 8; ESTIMATE). The pair-
STDP share of the D18 gain depends on a four-digit balance of two constants that were never fitted at these rates.

### 4. D20 predictions and weak points

The scoring code does what the declaration says (SHOWN): 6 MATCHED, 8 MISSED. Two rows carry no information:

1. **"Share after onset >= 0.8", MATCHED at 1.00, is trivial.** Onset medians are 32.6 to 52.3 ms, inside the first
   100 ms bin, and the code sums from the onset bin. Whatever the rule did, the row would come out near 1. Count it
   as uninformative, not a match. The informative time split is item 3's 2-s boundary.
2. **"CA3i 50 ms before onset", MISSED (0 to 19.2 Hz), is a measurement artefact.** The code sums the 10 ms bins
   `sc[max(b-5,0):b]` but always divides by 50 ms. Bins before the window start sit in the previous kernel call and
   are not recorded. With onsets at 25 to 52 ms, only 20 to 50 ms are counted, so rates read up to 60% low. In many
   rounds all 12 cells show the same value (minimum equals median), which fits a truncated shared window. The 0 Hz
   readings cannot be taken as "no inhibition before onset". Over the whole window, CA3i fires 15.6 to 21.1 Hz (SHOWN).
3. **Onset up to 448 ms is a tail.** 7 of 180 plateaus start after 100 ms (SHOWN); round medians are 32.6 to 52.3 ms.
   The single 448 ms cell (seed 102, P 6) also has the 0.56 ET.
4. **ET at onset 0.18 to 0.56: the 0.137 start value was too low for P 6 and P 8.** Round medians are 0.29 to 0.31
   for P 6 and P 8 and 0.19 to 0.22 for P 19 (SHOWN). This is why BTSP alone comes out near 2.0, not 1.94 to 1.98.
5. **Route BTSP up to +0.056 is signed by place.** P 6 rounds (route_prev 7) are +0.012 to +0.056 in every seed; P 8
   and P 19 are -0.005 to -0.017 (SHOWN). Inputs active just before the transition carry ET well above my assumed
   0.05 to 0.137. That is the backward, seconds-long reach the rule is meant to have (Bittner 2017), at about 5% of w0.
   Route W ratio 0.97 to 1.056 (SHOWN). Not a fault. It is a small spread onto the previous place's set-1 inputs, and
   it should be named in any reading of route-neighbour reads.
6. **STDP net 0.28 to 0.67 MISSED (to 0.73); B over T 1.8 to 3.0 MISSED (to 3.6); scaling MISSED by 0.003.** These are
   plain misses of my estimates. The STDP miss tracks window length.
7. **New concern, ECi during event windows.** Mean ECi over the visit window is 85 to 136 Hz in B and 77 to 93 Hz in
   the twin (SHOWN, rate100 group 3). The day-rate gate (17.6 to 24.1 Hz) hides this. The window regime, not only the
   read, has ECi far above the ceiling's intent, and it is mostly a D16 property, since the twin is also high.
8. **ECi line wording.** ECI_LINE says "mean 38.5, 22 of 150" for "detected read cues". Those figures are over all 150
   P cues. Over the 146 detected cues the mean is 39.4 Hz and 22 of 146 are above 60 Hz (SHOWN). The max, 106.9, is the
   same. Fix the label, not the number.

## Part B. Should pair STDP on set 1 act at full strength during a plateau window?

The question is judged on in vivo evidence for Hebbian pair STDP at D18's rates (EC inputs 40 Hz, ensemble CA3 about
42 Hz with BTSP and 21 Hz without), not on A1.

### 5. Evidence (citations checked on PubMed today; claims limited to what the abstract states unless marked)

- **The pair rule is the wrong functional form at these rates.** Sjostrom, Turrigiano and Nelson 2001 (Neuron
  32:1149, PMID 11754844): LTP and LTD depend jointly on rate, timing and cooperativity, and the best-fitting model is
  one in which LTP-causing relationships "win" over LTD ones. A pair rule that adds every pair linearly does not do
  this (SHOWN, abstract). Pfister and Gerstner 2006 (J Neurosci 26:9673, PMID 16988038): pair-based models "cannot
  account for the dependence on the repetition frequency" (SHOWN). Froemke and Dan 2002 (Nature 416:433, PMID
  11919633): a preceding spike within tens of ms suppresses each spike's efficacy, and for natural trains the first
  spike of a burst dominates (SHOWN). At 40 Hz the ISI is 25 ms, so all-to-all pair counting greatly overcounts
  (ESTIMATE).
- **At physiological calcium, single pairs do little.** Inglebert, Aljadeff, Brunel and Debanne 2020 (PNAS
  117:33639, PMID 33328274), CA3 to CA1: pairs "unable to induce any synaptic modification in 1.3 and 1.5 mM calcium";
  plasticity returns with postsynaptic bursts or "sufficiently high frequency" (SHOWN). This does not say Hebbian
  plasticity is absent at 40 Hz. It says the pair form and its in vitro constants do not carry over.
- **In vivo-like irregular firing makes timing a weak factor.** Graupner, Wallisch and Ostojic 2016 (J Neurosci
  36:11238, PMID 27807166): with irregular firing, timing effects are "much weaker than suggested by regular
  stimulation protocols" and can be matched by modest rate changes (SHOWN; a modelling study). Graupner and Brunel 2012
  (PNAS 109:3991, PMID 22357758): a calcium-threshold model reproduces pattern, rate and location dependence (SHOWN).
- **Direct in vivo STDP is scarce and asymmetric.** Jacob et al. 2007 (J Neurosci 27:1271, PMID 17287502), barrel
  cortex in vivo: "evidence for STDP in vivo is scarce"; post-before-pre gave depression, while pre-before-post "failed
  to produce depression, and sometimes produced potentiation" (SHOWN). Meliza and Dan 2006 (Neuron 49:183, PMID
  16423693), developing visual cortex in vivo: changes consistent with STDP (SHOWN). Feldman 2012 (Neuron 75:556, PMID
  22920249): timing is one factor among several and its weight "varies across synapses and activity regimes" (SHOWN).
- **In place cells, the plateau rule explains the data; Hebbian STDP does not.** Bittner et al. 2017 (Science
  357:1033, PMID 28883072): place fields form in one trial by potentiation "notably different from Hebbian
  plasticity"; the potentiated input "was not initially coincident with action potentials" (SHOWN). Milstein et al.
  2021 (eLife 10:e73046, PMID 34882093): the weight-dependent rule fitted to in vivo field changes (SHOWN). Madar,
  Jiang, Dong and Sheffield 2025 (Nat Neurosci 28:848, PMID 40113934): comparing rules against measured trial-by-trial
  field shifts, BTSP "rather than Hebbian spike-timing-dependent plasticity (STDP), best explains" the dynamics, and
  BTSP "occurs in CA3 but is less frequent and phenomenologically different" (SHOWN).
- **Plateau and dendritic-spike LTP does not need the somatic pairs the pair rule counts.** Golding, Staff and
  Spruston 2002 (Nature 418:326, PMID 12124625), CA1: LTP through dendritic spikes without axonal APs (SHOWN). Remy and
  Spruston 2007 (PNAS 104:17192, PMID 17940015): single-burst LTP needs dendritic spikes (SHOWN). Brandalise et al.
  2016 (Nat Commun 7:13480, PMID 27848967), CA3: NMDA spikes "necessary and sufficient" for timing-dependent
  associative LTP, which occurs without bAPs (SHOWN). Gambino et al. 2014 (Nature 515:116, PMID 25174710), in vivo L2/3:
  LTP through NMDAR plateaus "in the absence of somatic spikes" (SHOWN). Sjostrom and Hausser 2006 (Neuron 51:227,
  PMID 16846857): dendritic depolarisation switches the sign that spike pairs alone would give (SHOWN). Wang, Gerkin,
  Nauen and Bi 2005 (Nat Neurosci 8:187, PMID 15657596): LTP and LTD processes interact non-additively (SHOWN).
- **What I did not find.** No study I can verify measures pair STDP directly during an in vivo plateau and shows it
  gated or occluded. The occlusion argument is inference: a plateau's calcium is far above any potentiation threshold
  in a calcium rule, so added bAP calcium changes little (ESTIMATE, from the Graupner and Brunel model class).
- **Context, not the question.** Li, Briguglio, Romani and Magee 2024 (Cell 187:6804, PMID 39454575): in CA3, BTSP is
  symmetric and acts at recurrent CA3 to CA3 synapses, not DG synapses; EC input is needed to update place activity
  (SHOWN). D18 applies the CA1-fitted asymmetric rule to EC to CA3. That transfer is its own open question.

**The strongest in vivo argument (INFERRED, from how the rule was fitted).** Milstein's rule was fitted to field
changes in behaving animals, lap by lap. Any Hebbian change that came from in-field firing on those laps after the
plateau is already inside the fitted BTSP. Adding a full-strength pair rule on the same synapses counts that change
twice.

### 6. Options and what each predicts for D18 (using D20's measured split)

| Option | Mechanism | Free values | Predicted EC(P) W end pre-scale (D18: 2.42 to 2.62) | In vivo support |
|---|---|---|---|---|
| O1 Full strength (now) | as D18 | none new; a+ a- tau from D16 | as measured (SHOWN) | weakest: pair form invalid at these rates and calcium; double count with an in vivo-fitted rule |
| O2 Gated only while IS > threshold (about 2 s) | set-1 pair STDP off while the cell's IS > theta | theta (no in vivo value) | about 2.0 (BTSP alone) + 0.29 to 0.53 (post-BTSP STDP) = 2.29 to 2.54 (ESTIMATE) | partial; leaves the double count of the post-plateau lap |
| O3 Reduced strength f on set 1 in windows | a+ and a- x f | f (no in vivo value; any f other than 0 or 1 is a fit) | about 2.0 + f x (0.45 to 0.80) (ESTIMATE, linear in f, ignoring rate feedback) | no source fixes f |
| O4 Triplet or calcium rule on set 1 | Pfister-Gerstner or Graupner-Brunel, published fit unchanged | about 4 to 8 constants, taken whole from a published fit before data | not computable without a run; direction at 40 x 42 Hz is net LTP (Sjostrom 2001 regime), likely more gain than now (ESTIMATE, low confidence) | best mechanistic grounding, but the published fits are in vitro at high calcium; Inglebert 2020 is the only physiological-calcium fit, for CA3 to CA1 |
| O5a Off from plateau onset to window end on that cell (recommended) | set-1 pre and post STDP branches skipped when plat_done[post] is true | none: plat_done already exists (set at onset, reset at window start) | about 1.96 to 2.08 (ESTIMATE: BTSP alone, round means 1.96 to 2.01, cells to 2.08; pre-onset STDP measured 0.000) | matches the fitted rule as the whole plateau-lap change; no double count |
| O5b Off on set 1 always | BTSP the only set-1 rule | none | B as O5a; the twin's set 1 would stay at 1.0 (its +0.17 to +0.32 gone) | cleanest, but changes the D16 baseline everywhere and every earlier twin |

Downstream for O5a (ESTIMATE): scaling about -0.08 to -0.09 gives 1.87 to 1.99 after scaling. With D18's read/post
ratio of 0.93 (2.16/2.33 to 2.36/2.52, SHOWN), the read level is about 1.74 to 1.86. That is in or just above D18's
original declared band (read 1.73 to 1.84, hit 0.52 to 0.69).

Side note (not the question): the paper's own cap, Wmax 4.02, with pair STDP off gives BTSP alone of about 2.59 to
2.67 at the measured ET (ESTIMATE). D19 SHOWN gives 2.56 to 2.61 at ET0 0.137 and onsets of 30 to 100 ms. Undoing
departure (a) is a separate decision with its own declaration.

### 7. Recommendation

**O5a: on a cell that has had its plateau, set-1 pair STDP is off from plateau onset to the end of that visit
window. Both branches are off: post-spike LTP onto that cell and pre-spike LTD onto that cell. Everything else stays
D16.** Grounds:

- (i) The BTSP rule was fitted in vivo and already holds the plateau lap's total change.
- (ii) In vivo field dynamics favour BTSP over Hebbian STDP, in CA1 and in CA3 (Madar 2025).
- (iii) The pair form is outside its validity at 40 x 42 Hz and at physiological calcium (Sjostrom 2001, Froemke and
  Dan 2002, Pfister and Gerstner 2006, Inglebert 2020).
- (iv) Plateau-driven LTP does not need the somatic pairs the rule counts (Bittner 2017, Golding 2002, Brandalise 2016,
  Gambino 2014).

It has no free value, it is one general mechanism (a plateau takes over its cell's set-1 plasticity for that
episode), and it leaves the twin bit-identical, because without a plateau the gate never opens.

Why not O2: its threshold has no in vivo value, and it keeps about two thirds of the STDP (SHOWN split). Why not O3:
f would be fitted to the outcome. Why not O4 now: it is the better long-term rule, but it needs a physiological-calcium
fit for EC to CA3, which does not exist that I can verify. It would also change the twin and all of D16. Keep it as a
later study. Why not O5b first: it changes every baseline at once. O5a tests the same question on the one place the
owner asked about.

Limit, stated plainly: the evidence supports "no full-strength pair rule on top of the plateau rule". The exact
boundary, from onset to window end, is my inference from how the rule was fitted. It is not a measured gate.

**For A1, plainly:** under O5a the read level is about 1.74 to 1.86 (ESTIMATE), and D18's own level-to-hit mapping
puts the hit near 0.5 to 0.7. A1 would probably fail. That is not a reason to choose or reject O5a.

### 8. Is this a new deviation, and its first test

Yes. Any change to set-1 plasticity in the lived kernel is a new declared deviation (D21, with its own departure
letter), drafted text-only before code.

- **First test, single cell (D19 harness, extended):** the gated kernel with a+ and a- on and a post cell made to
  spike. Before onset, the set-1 STDP increments equal the ungated kernel's. After onset, they are exactly 0. BTSP rows
  are unchanged from D19 (2.1386 and the four onset anchors).
- **Then the D18 rerun through the D20 recording kernel with the gate (B and T):**
  - C1 on T against D18's twin, bit for bit (the gate must be inert without a plateau).
  - C3 accounting, with acc_ltp and acc_ltd exactly 0 after onset on plateau cells.
  - Predictions declared before the run (ESTIMATE): W end pre-scale 1.96 to 2.08; after scaling 1.87 to 1.99; read
    level 1.74 to 1.86; A1 predicted to fail; the twin unchanged; CA3i and ECi in-window lower than D18's B.
  - Fix the two D20 metrics first: CA3i before onset should divide by the bins actually counted or carry the previous
    call's bins, and the STDP time split should be reported at onset + 2 s. Also correct the ECi label.
- **Cost (SHOWN inputs):** D20 ran 10 jobs in parallel from 00:45:54 to 00:49:53, 239 s wall. Per-job wall times were
  B 229.9 to 237.9 s and T 157.3 to 164.0 s, so CPU = 1,164.4 + 805.0 = 1,969.4 s, about 33 CPU-min. Peak RSS was
  about 255 MB per job, 10 x 255 = about 2.6 GB. The D19 harness took 67 s on one process. ESTIMATE for D21: 1 x 239 s
  (10 jobs at once) + about 60 s for the 1% dry run + about 60 s for the single-cell check = about 6 min wall on the PC,
  money 0. Below Normal; AION2 and Unreal closed (busy check); no study server.

## 9. What was done right

- D19 drove the real kernel through the real trigger, ring and one-plateau flag, which the D18 2-cell check never did.
  It reported its one miss as a miss.
- D20 recorded without changing a single spike (C1 on all 10 files). Its C3 accounting closes to 1e-13.
- The TUNING_LOG flagged the trivial share metric itself.
- The builder's reading that STDP is about 40% of the window gain is right as bookkeeping.
- The ECi-at-read line is carried in d20_record.json, as asked.
