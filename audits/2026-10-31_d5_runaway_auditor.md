# D5 standalone check: RUNAWAY review (neuro-auditor, 2026-10-31)

Read-only review. Nothing run, no code, config, brain or git state changed. Inputs: audits/2026-10-30_d5_plan.md,
tune/d5_check.py, vendor/ca3net/model.py and offline.py, results/d5_cloud2/results/d5/ (day0, pilot, arm_A/B/C json and
logs, verdict, env.txt, failed_1/), TUNING_LOG.md, DEVIATIONS.md. Papers checked on Europe PMC by PMID or exact title
(no key, no email sent to any service). Ecker et al. 2022 read in full text (PMC8865846).

## Verdict in short

- RUNAWAY is a true property of ca3net as run (online potentiation-only STDP, fixed inhibition, MF drive always on).
  I found no harness bug that causes it. Three numbers from the run match the mechanism closely enough to rule out an
  artefact (section 1.2):
  1. day 1 weight growth equals the closed-form prediction for uncorrelated background firing (0.223 vs 0.2195 to
     0.228 nS);
  2. the synapses at wmax on day 2 are, in number, exactly the internal synapses of one clique of the size the cue
     read shows (207,800 predicted vs 213,170 in A; 78,900 vs 79,356 in C);
  3. that clique fires at the refractory ceiling (30.19 Hz / 0.1802 = 167.5 Hz; 1 / 5.96 ms = 168 Hz).
- ca3net's authors never ran plasticity on the network's own spikes. They write that "long-term plasticity was
  assumed to operate only in the learning phase", that the network is stable only for PC-PC weights scaled up to
  1.5x, and that with plasticity during replay "some kind of homeostatic mechanism may be required to prevent
  uncontrolled positive feedback". D5's result is the outcome its authors foresaw, not a failure of the port.
- Day-0 background (12.95%) comes from homogeneous MF-driven firing at about 0.46 Hz in every PC, read with a
  ">= 1 spike in 300 ms" rule. Real CA3 is not like this (skewed rates, most cells silent in a given room). The day-0
  calibration was degenerate: the 10% target was below the background, so the rule picked the grid floor and the
  place signal was 1.2 points above no-cue.
- Fix: no single mechanism in the literature has been shown to stabilise a potentiation-only Hebbian rule by itself.
  If the owner wants one general process, the best choice is Vogels-type homeostatic inhibitory plasticity at
  BC to PC, as plan 5b already declared, because it is fast enough. Declare beforehand that it controls rates but not
  the slow excitatory weight drift. My prediction: rates pass, and the day-38 projection of weights at wmax may fail.
- Next step: a pre-declared 2-day smoke and then a 10-day arm A with Vogels iSTDP only (about 1.3 h on the server,
  about 0.32 EUR). Before it: add two report-only measures (cue minus background, fraction of PCs above 100 Hz) and
  log the commit and the failed first attempt.

## Table of findings by severity

| # | Severity | Finding | Kind |
|---|---|---|---|
| F1 | High (design) | Plasticity runs on the MF offline drive 100% of the time; ca3net tuned its fixed inhibition only for a frozen, learned matrix | confirmed |
| F2 | High (design) | Potentiation-only all-to-all rule potentiates every connected pair from uncorrelated background at Ap r_pre r_post (tau+ + tau-) | confirmed numerically |
| F3 | High (measure) | Day-0 calibration degenerate: background 12.95% > 10% target; chosen w_pp is the grid floor; cue - background = 1.2 points | confirmed |
| F4 | Medium (measure) | M1 (cue 5 to 30%) passes in a seizure-like state (day 2: every cue 18.02% = background, clique at 167 Hz); verdict rests on BC > 60 Hz alone | confirmed |
| F5 | Medium (design) | Lived-time decay (tau 6 days) is inert against simulated-second potentiation; A and B differ by under 4% on day 1 | confirmed |
| F6 | Medium (design) | "Sleep" adds 21 s per day of LTP-only plasticity; real sleep ripples depress synapses (Norimoto 2018) | confirmed in code; effect size inferred |
| F7 | Medium (claim) | Plan 5a cites Udakis 2020 as support for Vogels at basket synapses, but Udakis found PV-iLTD (depression) under physiological patterns | confirmed from abstract |
| F8 | Low (provenance) | env.txt "repo commit: unknown"; failed_1 (rm.reinit NotImplementedError) not logged in TUNING_LOG | confirmed |
| F9 | Low (claim) | TUNING_LOG calls ca3net "the stable CA3"; stable only frozen, in the offline state, within 0.9x to 1.5x weight scale | confirmed |

## 1. Question 1: true property or harness artefact?

### 1.1 What I checked in the harness (no bug found)
- STDP rule, model.py:145-153: pre "learn" pathway adds Ap to A_presyn and A_postsyn to w; post adds Am to A_postsyn
  and A_presyn to w; clip [0, wmax]; Ap = Am = 0.0496 nS. This is stdp.py's sym rule as ported (offline.py:150-171)
  with the 0.62 scale folded in (model.py:132-136). The conductance arrives after 2.2 ms ("pre" pathway delay,
  model.py:179); the learning pathway has no delay, as in stdp.py, which had no delay. Correct.
- plast switch, d5_check.py:199-201 and 229: set on every run call; cues run with plast 0 (337-338). Correct.
- Store/restore, d5_check.py:345-348 and 342: one store per day after sleep, restore after every cue and after the
  no-cue window. Brian2 restores state variables, EC rates, monitors and t, so the probes leave no trace. Day rates are
  computed before the probes (rec built at 426-432, probes at 436). Correct. One side note: I could not confirm Brian2
  2.9.0's default for restore_random_state (brian2 is not installed here). It does not matter: day 1 cues differ from
  each other (1393 to 1482 cells), so the random state is not frozen, and on day 2 the identical counts come from the
  clique (1.2).
- Decay, d5_check.py:255-264: closed form w0 + (w - w0) exp(-gap / 6 d), applied only at visits and sleep. Correct as
  planned, but inert (F5).
- EC rest rates: 1,284 cells at 0.5 Hz (cpm/encoder.py:25), p 0.15 (model.py:139, 173-177): about 193 EC inputs per PC,
  96 spikes/s x 0.1 nS against MF 15 Hz x 19.15 nS (model.py:75, 129, 169-171). By this charge proxy EC rest is about
  3% of the MF drive. The day-0 grid shows the background rising only from 12.95% to 14.07% between w_pp 0.1 and
  0.4 nS (day0.json). EC is not the driver.
- w_pp choice: the lowest grid value. More w_pp means more drive and faster potentiation, so a different choice could
  not have prevented runaway (inferred from the sign of the rule; no run).
- Sleep, d5_check.py:310-332: EC at rest and plasticity on for 21 s. MF is never switched anywhere in d5_check.py, so
  "sleep" differs from wake only in EC rates (F6).
- The failed first attempt (failed_1/arm_A.log): crashed at sleep on `rm.reinit()` (NotImplementedError). The
  reported run reads only that sleep's samples instead (d5_check.py:315, 323). That fix touches a report-only monitor,
  not the dynamics. I infer this from the comment and the traceback; there is no diff, because the commit is unknown
  (F8). The arms restarted from day 1 (the logs start at day 1; arm C ran 23:43 to 00:11, which equals its
  wall_s 1688).

### 1.2 Quantitative evidence that it is the model
- **Background-driven potentiation (confirmed).** For uncorrelated pre and post firing at rate r, the mean drift of
  this rule is Ap x r^2 x (tau+ + tau-).
  - Arithmetic: 0.0496 nS x 0.52^2 Hz^2 x 0.125 s x 96.24 s = 0.161 nS, so 0.062 + 0.161 = 0.223 nS.
  - Measured day-1 mean: arm B 0.2279 nS (no decay), arm A 0.2195 nS (arm_*.log day 1).
  - So day-1 growth is almost all chance coincidences of background spikes, not place learning.
- **One saturated clique (confirmed).**
  - Day-2 cue read in arm A: 1442 or 1443 cells for all 24 cues, and 1442 for no cue. Day 1: 1393 to 1482 per cue,
    1270 no cue (arm_A.json cue_frac x 8000).
  - Internal synapses of a 1442-cell clique at p 0.1: 1442 x 1441 x 0.1 = 207,800.
  - Synapses in the top weight bin on day 2: 213,170 (w_hist20 last bin).
  - Arm C: 889 x 888 x 0.1 = 78,900 predicted, 79,356 measured.
  - Arm B: 1466 x 1465 x 0.1 = 214,800 predicted, 220,397 measured.
- **Seizure-like firing (confirmed).**
  - Sleep population mean / clique fraction: A 30.19 / 0.1802 = 167.5 Hz; C 18.41 / 0.1111 = 165.7 Hz. The PC
    refractory ceiling is 1 / 5.96 ms = 168 Hz (model.py:85).
  - BC 233 to 344 Hz sustained. The rest of the PCs are suppressed: in arm C, 76.7% of PCs were silent in every
    300 ms bin.
- **Onset during wake, not sleep (inferred from day means).**
  - Model: visit_active_frac_mean = x x 0.955 + (1 - x) x 0.18.
  - Day 2 arm A (0.7156) gives x = 0.69: about the first 7 of 10 visits were normal, and runaway began during
    visits, before sleep.
  - Arm B (0.5708) gives x = 0.50: earlier onset without decay.
  - Arm C: from about its first visit on day 1.
  - The data hold no per-window time stamp, so the onset time is not confirmed.
- **Consistent with the authors' stability window.**
  - The offline matrix mean is 0.1997 nS (offline_wmx.log).
  - Arm C went from 0.1997 to 0.336 nS in day 1: 1.68x, past the 1.5x limit Ecker 2022 report as "stable and
    realistic".
  - Caveat: their multiplier scales a structured matrix; a mean ratio is a proxy.

Conclusion: the harness carried out the declared design faithfully. The runaway comes from the design itself: an
offline-only model run online.

## 2. Question 2: did ca3net's authors run online STDP?

No (confirmed, Ecker 2022 full text, PMC8865846):
- Methods: "long-term plasticity was assumed to operate only in the learning phase". During exploration "the spiking
  activity of PCs was explicitly set", and the offline phase was recorded "in the absence of structured external
  input (or plasticity)".
- The fixed weights were tuned for the learned state. The PC to BC, BC to PC, BC to BC and external input weights
  were "optimized using an evolutionary algorithm" against network objectives, with the learned matrix in place.
- Stability window: below 0.8x, low activity and no replay; "stable and realistic up to the 1.5 multiplier level".
  Learning a second environment with the "nondecreasing" rule raised the mean PC rate.
- Discussion: plasticity during replay "would be to reinforce existing patterns ... although some kind of homeostatic
  mechanism may be required to prevent uncontrolled positive feedback".
- The MF 15 Hz input is a stand-in for the offline state. "The physiological mean rate of mossy fiber input to PCs
  is probably substantially lower."

What this means for D5: the plan said so (plan lines 13-17, 257-258), and the result confirms it. ca3net is a model
of a frozen, learned network in the offline state, not a learning CA3. Online, its rule has no depression and its
inhibition was tuned for one weight matrix, so no length of run could be stable without an added mechanism. Arms A,
B and C answered the question the plan asked. Repeating them with changes to w_pp, the decay or the sleep length would
not change the answer.

## 3. Question 3: is a 13% no-cue background plausible?

- Where it comes from (confirmed): 1 - exp(-r x 0.3 s) = 0.1295 gives r = 0.46 Hz, the pilot's PC rate (0.48 Hz,
  pilot.json). Every PC gets its own 15 Hz, 19.15 nS MF train and identical cell parameters (model.py:162-171), so
  firing is homogeneous. On day 1, 95.5% of all PCs fired in an average visit window (visit_active_frac_mean 0.955).
- Real CA3, verified papers:
  - Mizuseki et al. 2012 (PMID 22367959): fewer CA3 than CA1 cells have prominent place fields.
  - Alme et al. 2014 (PMID 25489089): CA3 maps are orthogonal across 11 rooms with "minimal overlap in the active
    cell samples".
  - Buzsaki and Mizuseki 2014 (PMID 24569488): rates are log-normally skewed. A few cells carry most spikes and most
    are near silent.
  - So "almost every cell fires in every place" is not plausible for real CA3.
  - I did not verify a measured fraction of CA3 cells with at least one spike per 300 ms, so I quote none.
- Drivers in the setup, in order:
  1. the MF Poisson drive at 15 Hz, one to one, always on (the authors call it probably too high);
  2. identical replica cells, so no skew;
  3. the ">= 1 spike in 300 ms" read counts background spikes as "active" (the plan's own risk 1, line 505);
  4. EC rest input, small (section 1.1).
- Place input is not selective. Each place's 60 EC cells reach every PC at p 0.15, a mean of 9 inputs per PC
  (binomial spread only). So all 24 cues look alike: 13.8% to 14.5% on day 0.
- Effect on D5: the check measured ca3net's background state under online STDP, not place learning. RUNAWAY stands
  (it is driven by the background), but even a PASS would have said little about place codes (F3).

## 4. Question 4: how real CA3 stays stable, and the fix

| Mechanism | Speed | Acts on | CA3 evidence | Fit to this failure |
|---|---|---|---|---|
| Fixed feedback inhibition (Hasselmo, Schnell, Barkai 1995, PMID 7623149) | instant | rates | CA3 model plus slice | present already; fails once weights grow (F1) |
| Homeostatic iSTDP (Vogels 2011, PMID 22075724; Hennequin, Agnes, Vogels 2017, PMID 28598717) | seconds to minutes | rates per cell | theory; hippocampal data CA1 only and mixed: Udakis 2020 (PMID 32879322) PV-iLTD, SST-iLTP | stops rate runaway if fast enough; leaves excitatory drift |
| Heterosynaptic plasticity (Royer and Pare 2003, PMID 12673250, amygdala; Chistiakova 2014, PMID 24727248; Zenke, Agnes, Gerstner 2015, PMID 25897632) | fast | excitatory weight sums | not shown at CA3-CA3 (not found) | fits the weight saturation; D4b's sum rule is the suspected cause of its sparsening (inferred) |
| Synaptic scaling (Turrigiano 1998, PMID 9495341) | hours to days | all weights of a cell | culture, cortex | too slow: Zenke, Hennequin, Gerstner 2013 (PMID 24244138) show homeostasis must sense rates "on a timescale of seconds to minutes" |
| Sleep downscaling (Tononi and Cirelli 2014, PMID 24411729; de Vivo 2017, PMID 28154076, cortex; Norimoto 2018, PMID 29439023, ripples trigger NMDA-dependent depression, one pathway) | once per sleep | weights | hippocampal, pathway not confirmed by me as CA3-CA3 | D5's sleep does the opposite (LTP-only, F6); acts too rarely to stop within-day runaway |
| Cholinergic state gating (Hasselmo 1995; Hasselmo 2006, PMID 17011181) | brain state | recurrent transmission and plasticity | CA3 slice | reduces feedback in encoding; does not bound the rule |

Zenke 2015: "Blocking any component of plasticity prevented stable functioning". Litwin-Kumar and Doiron 2014
(PMID 25395015) also used iSTDP together with homeostatic normalisation. So the evidence says one mechanism alone is
unproven.

**The one fix I recommend: Vogels-type homeostatic iSTDP at BC to PC**, the rule plan 5b declared before the run
(plan lines 446-448).
Why:
- it is the only candidate fast enough by Zenke 2013's criterion;
- it is local and per cell, one general process for every brain;
- it also guards against the SPARSEN that D4b showed;
- it was named by the owner.

Two pre-declared cautions:
1. **It does not stop the excitatory drift.** Even with rates held at rho_0, every pair potentiates at
   Ap x rho_0^2 x 0.125 s.
   - At rho_0 0.5 Hz: 0.0496 x 0.25 x 0.125 = 1.55e-3 nS per simulated s.
   - Over 1,077 s (10 days): +1.67 nS mean per synapse.
   - At D4b's 6,542 simulated s for 48 days: +10.1 nS, near wmax 12.4 nS.
   - So the day-38 projection of weights at wmax (plan 3.4) is likely to fail as DRIFT. Declare this before the run,
     and declare now that heterosynaptic control is the next step if it happens, so it is not chosen after the fact.
2. **A per-cell target rate erases silent cells.** It pulls every PC to the same rho_0, against skewed CA3 rates.
   The bound rule M6 (plan line 221: more than 25% of PCs with all BC weights at a bound) must apply.

Values (not verified by me; take them from the full text before writing the deviation):
- Vogels 2011's eta, tau and alpha = 2 rho_0 tau;
- rho_0 from Mizuseki 2012's CA3 rates (I verified only the abstract, which gives no number).

**Smallest pre-declared test**:
- **Change:** one deviation (Vogels iSTDP on C_PC_I only). Everything else frozen, with the same w_pp, MF, schedule,
  seed and limits.
- **Gate 1, 2-day smoke on arm A:**
  - Size: 96.24 + 90.48 = 186.7 simulated s x 2.93 wall s per simulated s (pilot.json) = 547 s, about 9 min plus the
    build.
  - Declared pass: BC <= 60 Hz and PC <= 20 Hz on day 2.
  - Declared fail: the day-2 clique (all cues equal to the no-cue read) appears again.
- **Gate 2, the 10-day arm A:** projected 1.14 h (pilot.json).
- **Cost:** about 1.3 h x 0.2452 EUR/h = 0.32 EUR. Running a second seed in parallel adds no hours.
- **Report-only additions, declared before the run (no new thresholds):**
  - cue minus no-cue fraction per day;
  - fraction of PCs above 100 Hz per day;
  - BC to PC weight histogram;
  - the M6 bound count.
- **Control:** today's arm A is the eta = 0 control, so no new control run is needed.

## 5. Question 5: claims not supported

1. "The stable CA3 from KaliLab/ca3net" (TUNING_LOG lines 118 and 162): stable only frozen, in the offline state,
   within 0.9x to 1.5x of the learned weights (Ecker 2022). Not supported for online learning (F9).
2. Day 0 "gates passed" (TUNING_LOG line 195): formally true, but the 10% target could not be reached, since the
   background is 12.95%. Any claim that place input drove CA3 in D5 is not supported (F3).
3. Plan 5a (lines 422-423) cites Udakis 2020 as support for Vogels-type inhibition at basket synapses. Udakis found
   PV-iLTD and SST-iLTP in CA1. For PV synapses the direction does not support "over-driven cells gain inhibition".
   The grade should drop from moderate to weak at PV synapses (F7).
4. Plan 3.2 step 4 calls the sleep period "ca3net's offline state". In the harness, wake is the same offline state,
   with MF on throughout; only the EC rates differ (F6).
5. "Arm B same shape": supported (BC 283 Hz on day 2, clique 1466 cells). "Arm C BC 344 Hz day 1": 343.5 Hz,
   supported. The day 1 and 2 figures for arm A in the task text match arm_A.log exactly.
6. The RUNAWAY verdict for arm A rests on one limit, BC > 60 Hz (verdict.json). Cue (18%), PC (15 Hz), 1 s window
   (30 Hz) and weights at wmax (3.3%) were all inside their limits on day 2. The state is clearly pathological
   (section 1.2), so the verdict is right. But M1 alone would have missed it (F4).
7. The results cannot be tied to a commit (env.txt line 1 "unknown"), and failed_1 is not in TUNING_LOG (F8).

## What went right
- The rules were declared before the run, with an early stop, and the B prediction (runaway) was written beforehand
  and came true.
- The port matches the published rule and parameters. Arm C regenerated the offline matrix with the authors'
  procedure (0.1997 nS mean).
- Probes were weight-safe, and rates exclude the probes.
- The BC limit caught a state the cue rule could not.
- Cost stayed inside the plan: pilot 1.14 h projected per arm; the arms ended at 28 to 38 min.

## Recommended next step
1. Owner: accept RUNAWAY as a property of ca3net online; no rerun of A, B or C.
2. Log failed_1 and the commit in TUNING_LOG; add the two report-only measures.
3. Write one deviation (Vogels iSTDP at BC to PC, values from the full text of Vogels 2011 and Mizuseki 2012), with
   the weight-drift prediction and the heterosynaptic next step declared in advance.
4. Run the 2-day smoke, then the 10-day arm A, about 0.32 EUR in all.
5. Separately, for the owner: MF 15 Hz always on is ca3net's offline stand-in. At integration, DG replaces it (plan
   section 6), which will change the background more than any homeostat. Keep it frozen for the Vogels test so that
   only one thing changes.
