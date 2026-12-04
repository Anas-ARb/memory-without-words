# Stability package design: three self-adjusting rules, a settling phase, R1's reader background, and a sensitivity map (neuro-auditor, 2026-11-01)

Text only. Read only, except this file and PIECES.md (new rows 88 to 105; notes added to rows 7, 10, 47 and 82). No
code, run, config or git change. No world-1 sealed recall file opened. No .env or secret file read. The project venv
was used only for literature fetches (Europe PMC REST, NCBI E-utilities PMC XML for author manuscripts, Crossref
licence metadata) and arithmetic, with scripts in my scratchpad. No email or personal data sent anywhere.

_Stage A0. Mechanism only, synthetic data. Not a Stage A result. This design licenses nothing (D11), runs nothing, and
reads no recall score._

Owner requests (2026-11-01), verbatim:
- "Design the stability side as one package of self-adjusting rules, not fixed knob values: fast feedback inhibition
  (existing), per-cell inhibitory homeostasis sensing slow rate (O1), and per-cell synaptic scaling on a days
  timescale, each with its target and speed taken from measured biology. Add a developmental settling phase before
  learning counts, so each brain finds its own balance. Include a sensitivity map showing the circuit works across a
  range of settings, not one exact point. Research first; at most two package options." Added: "This should help us
  find a solution for the issue."
- "Include R1 in the stability package design: the reader's in-vivo-like background (EC5 and event cells) is part of
  the operating point, settles in the settling phase, and its two background values plus the relay rule are axes of
  the sensitivity map. Values from in vivo whole-cell EC data, read before declaration. D10 positive control on the
  new reader before any read score. R2 waits until after."

Marks: SHOWN (read in a paper today, or recomputed from project files), INFERRED (follows from shown facts by a stated
argument), ESTIMATE (my arithmetic or judgement), NOT VERIFIED (not checked today).

---

## Verdict

1. **The package fits the failure that stopped D24.** The S10c dip has two shown parts: a coincidence offset in set 4
   (D29 ii) and an excitatory shift of drive away from non-ensemble cells (D29 twin i, 4 of 4 seeds). O1 removes the
   first. A days-scale per-cell synaptic scaling is the only rule of the three that can give drive back to cells the
   excitatory side has taken it from. The fast feedback loop and the existing sum conservation stay as the fast
   layer.
2. **A plain three-rule stack has a design trap, found in the literature today (SHOWN).** Two slow integral
   homeostats acting on one firing rate either wind up (different targets: one runs to a bound) or form a line of
   fixed points (equal targets: the E/I split is set by history) (Cannon and Miller 2017, full text). So the two slow
   rules must share one set point per cell, and something must decide how the correction is split.
3. **Recommended package (P-A, "hand-back"):** one set point per cell, one slow rate sensor per cell, two effectors.
   O1 corrects fast (within about a day) and then hands its correction back to its settled value on the scaling time
   scale, while scaling takes over persistent corrections. This matches the measured order in vivo: a rapid,
   transient inhibitory compensation within 24 h (Kuhlman 2013; Hengen 2013 FS cells drop on MD1 and recover by MD2)
   followed by excitatory scaling over 2 to 3 days (Hengen 2013, Turrigiano 1998, Keck 2013). It has a unique fixed
   point (INFERRED from its equations, section 2.4).
4. **Second package (P-B, "split-by-speed"):** the same rules without the hand-back. Every correction is split
   between E and I in a fixed ratio set by the two speeds; it does not diffuse, but inhibition accumulates the whole
   history of perturbations, so set 4 drifts toward its bounds over 38 days (INFERRED). Kept as the comparison arm the
   owner's wording describes; not recommended.
5. **Scaling is built as a factor on the conserved sum, not an extra additive term.** Toyoizumi et al. 2014 (full
   text) show that additive slow homeostasis cannot stabilise fast Hebbian plasticity, while a product w = rho x H, in
   which the Hebbian part has its own stable state, can. Our sum conservation plus caps already gives the Hebbian part
   a stable state. So scaling moves each cell's conserved target sum T_i,s = T0_i,s x H_i. With H = 1 the circuit is
   bit identical to today's.
6. **The settling phase replaces r0's frozen days 1 and 2.** r0 is measured today on learning days. That is why S10c
   r0 already contains the day-1 to day-2 excitatory shift (non-ensemble r0 6 to 9% above their day-2 rate, D24 stop
   review, SHOWN). Settling runs before lived day 1 in a reserved nursery world, with every rule on and a set point
   that tracks each cell's own rate. It ends by a declared stationarity test (minimum 3, maximum 8 lived days), and
   then the set points freeze ("critical period closes"). Learning counts from lived day 1 as now.
7. **R1 joins the package.** EC5 and the event cells get an in-vivo-like synaptic background instead of the 0.5 Hz
   kicks and the 0.5 mV noise.
   - The two declared background values are (1) the membrane-potential fluctuation SD and (2) the spontaneous rate.
     Each cell finds the third quantity, its mean distance to threshold, itself during settling.
   - The relay rule is a third axis: today's 1/N, against 1/sqrt(N) scaled from the D16 size.
   - **Not found:** in vivo whole-cell data from EC layer V. I use awake MEC layer II/III (Domnisoru 2013 full text),
     anaesthetised LEC and MEC layer III (Choudhary 2024 full text) and awake LEC unit rates (Soma 2023 full text)
     instead, and mark the gap.
8. **Sensitivity map, affordable.**
   - M1 at 800 cells: 29 points x 2 seeds, centre plus one-at-a-time plus a 2^(6-2) fractional factorial. 13 to
     19 CPU-h, about 1.9 to 2.7 h on the PC at 7 jobs, money 0 (ESTIMATE from SHOWN rates).
   - M2 at S10c: 11 points x 2 seeds over settling plus days 1 to 4. 4.57 h and 1.12 EUR on neura-1, or 4.72 h on
     the PC. Under the owner's 20-minute rule that means the PC.
   - S10c centre confirmation over 10 days: 1.89 h PC or 2.49 h and 0.61 EUR cloud.
   - All S10c steps including R1's D10 come to about 2.3 EUR at most if all run on the cloud, inside the remaining
     budget.
9. **Predictions (ESTIMATE).**
   - D13 at 800 cells passes its decision items under P-A, P about 0.8.
   - S10c under P-A: gate (c) on all 4 seeds P about 0.6 (O1 alone 0.35).
   - The coincidence offset is under 0.03 mV per synapse per day.
   - Cue mean days 1 to 10: a trough of 7.5 to 8.3% on day 2 or 3, then 7.8 to 9.0%.
   - The package cannot fix the reader; R1 is what addresses A1.
10. **Order:** package and R1 built together behind switches (bit identity when off) -> single-cell checks -> 800-cell
   settling pilot -> M1 -> 800-cell 48-day decision -> R1 D10 positive control at 800 -> M2 -> S10c confirmation ->
   D10 on S10c with R1 -> D30-style turn-on -> only then a D27r-style read score -> R2.

| # | Severity | Finding | Section |
|---|---|---|---|
| 1 | High | Two integral rate homeostats on one cell must share one set point, and the E/I split must be decided by a rule; otherwise wind-up or history-set balance (Cannon and Miller 2017) | 2.1, 2.4 |
| 2 | High | r0 is measured on learning days and already carries the excitatory shift at S10c; a pre-learning settling with frozen own set points removes that | 3 |
| 3 | High | Scaling as an additive slow term is unstable against fast Hebbian change (Toyoizumi 2014); it must act on the conserved sum as a factor | 2.3 |
| 4 | Medium | Scaling lowers the absolute weights of trace cells that fire above their set point (about 13% per lived day at rate/r* 1.29, tau 2 days); this costs read drive and is biology, not a bug | 5.3 |
| 5 | Medium | Cell-autonomy of inhibitory homeostasis is contested (Xue 2014, Peng 2010 for; Hartman 2006, Joseph and Turrigiano 2017 against) | 2.2, 7 |
| 6 | Medium | No in vivo whole-cell data from EC layer V found; R1's values come from MEC II/III (awake) and LEC/MEC III (anaesthetised) | 4.2 |
| 7 | Low | At 800 cells the relay axis is degenerate (registers of 12 make 1/N and 1/sqrt(N) equal); it can be mapped only at S10c | 4.4, 5 |
| 8 | Low | Daily rate sensing is noisy for low-rate cells (relative SD 0.53 at 0.05 Hz, 0.20 at 0.36 Hz over 72.4 s of waking time) | 2.3 |

---

## 1. Research (standing-rule format)

### 1.1 Synaptic scaling: time course, target, sensor

| Paper | What they did | Conditions | Result, worked? | Licence | Mapping |
|---|---|---|---|---|---|
| Turrigiano et al. 1998 (row 83) | TTX or bicuculline in culture | Rat neocortical cultures | All mEPSCs scale multiplicatively over about 48 h, rates return (abstract, SHOWN) | Springer TDM | Multiplicative, per cell, about 2 days |
| Hengen et al. 2013 (row 88, new) | Chronic units in V1 through 6 days of MD after 3 baseline days | Rat, juvenile (P24 to P32), freely behaving | RSU firing to about 60% by MD2; rebound over MD3 to 4; baseline by MD5 to 6. pFS cells drop about 33% on MD1 and have largely recovered by MD2. mEPSCs down at MD2, then above baseline (full text, SHOWN) | Elsevier user licence | Excitatory rate homeostasis over 2 to 3 days; the inhibitory-cell loop is about 1 day faster |
| Hengen et al. 2016 (row 10, note) | Same, single neurons, sleep and wake | Rat V1 | Each neuron returned to within about 15% of its own baseline, measured 6 days earlier, as control neurons did; return in active wake only (full text, SHOWN) | Elsevier user licence | Own set point per cell; tolerance about 15%; wake gating (sleep gain 0, as D13) |
| Keck et al. 2013 (row 84) | Retinal lesion, imaging and slices | Mouse V1 in vivo | Activity recovers over 48 h with scaling (abstract) | Elsevier user licence | In vivo, about 2 days |
| Ibata, Sun, Turrigiano 2008 (row 89, new) | Block one cell's firing, or block local synapses | Rat cortical cultures | Scaling follows the cell's own firing (somatic Ca, CaMKIV), not local synaptic block; "rapid" (abstract, SHOWN; hours value not read) | Elsevier user licence | Sensor = the cell's own rate |
| Goold and Nicoll 2010 (row 90, new) | Optogenetic excitation of single CA1 cells | Rat hippocampal slices | Cell-autonomous scaling down of AMPAR and NMDAR (abstract) | Elsevier user licence | Hippocampal, cell-autonomous, downward |
| Desai et al. 2002 (row 95, new) | mEPSCs across development and after MD | Rat V1 | mEPSC amplitude falls while frequency rises steeply P12 to P23; 2 days of MD scale up (abstract) | Springer TDM | Developmental settling of synaptic strength as synapse number grows |
| Diering et al. 2017 (row 101, new) | Biochemistry across sleep | Mouse forebrain | Homer1a-driven scaling-down in sleep (abstract) | Science reuse | Conflicts with Hengen 2016's wake-only return; our sleep is 2 s per lived day, so the choice barely matters; kept at 0 |
| Toyoizumi et al. 2014 (row 91, new) | Model plus MD and TNF-alpha experiments | Rate model; mouse V1 | Additive Hebbian plus slow homeostasis fails (oscillation or instability). The product w = rho x H, with tau_H dH/dt = H (1 - y/y0) and each factor having its own stable state, reproduces ODP. T_rho 0.2 day; T_H 8 days (monocular fit), T_h 4 days (binocular). The predicted overshoot was confirmed (full text, SHOWN) | Elsevier user licence | **The form we use**: H_i multiplies the conserved sum; tau range up to 4 to 8 days |
| Zenke and Gerstner 2017 (row 47, note) | Review | Models | "The algorithmic normalization of synaptic weights every second is not the same mechanism as the biological rescaling of synaptic weights over hours" (full text, SHOWN) | CC BY | Our per-window sum conservation is a rapid compensatory process, not scaling; scaling is a separate, slow factor |

**Not found today:** a time course of synaptic scaling or firing-rate homeostasis measured in vivo in hippocampus or
CA3. One Europe PMC search for hippocampal in vivo scaling over days returned none (only reviews and an organotypic
culture model, Lu et al. 2025, eLife, not added). All time constants below are from cortex or culture.

### 1.2 Slow-rate sensing for inhibitory homeostasis

| Paper | Result | Mapping |
|---|---|---|
| Xue, Atallah, Scanziani 2014 (row 68) | PV inhibition onto each cell follows that cell's own activity over about a week (full text earlier) | For O1: per cell, rate sensed |
| Peng et al. 2010 (row 69) | Raising one neuron's firing raised its mIPSCs within 4 h, cell-autonomously (abstract) | Lower bound of O1's speed: hours |
| Kuhlman et al. 2013 (row 94, new) | After lid suture, excitatory rates halve, then recover within 24 h through a rapid **transient** fall in PV firing (abstract, SHOWN) | Inhibition compensates first and briefly, then hands back. The mechanism is PV firing, not I to E synapses, so our mapping is by role only |
| Hengen 2013 (row 88) | pFS firing dips on MD1 and is back by MD2 (SHOWN) | Inhibitory side faster than excitatory scaling |
| Hartman et al. 2006 (row 92, new) | Silencing single neurons did not change their GABAergic inputs; global activity did (abstract) | **Against** cell autonomy |
| Joseph and Turrigiano 2017 (row 71) | Inhibitory scaling not sensed through the cell-autonomous CaMKIV path (abstract) | Against the same sensor as scaling |
| Vogels et al. 2011 (row 9) | Rate form: dw proportional to (rho - rho0) when spike correlations are negligible | O1 keeps this rate term and drops the coincidence term |
| Zenke, Hennequin, Gerstner 2013 (row 46) | With triplet STDP, a rate detector slower than a critical time (seconds to minutes) fails; much relaxed for pair STDP | Our excitatory side is pair STDP plus BTSP plus per-window sum conservation (the fast normaliser), so a day-scale detector is not excluded. Our BTSP is not covered by their analysis (INFERRED) |
| Harnack et al. 2015 (row 48) | Strong recurrence needs slower homeostasis or it oscillates | Bounds the speed from above: O1 must not be made fast to compensate |

The conflict the owner named: Zenke 2013 and 2017 require fast control, while measured homeostasis is slow. The
literature resolves it by splitting the roles. Rapid compensatory processes (heterosynaptic normalisation, feedback
inhibition) catch Hebbian runaway, and slow homeostasis sets the operating point (Zenke and Gerstner 2017, SHOWN). Our
circuit already has both fast parts: CA3i feedback in milliseconds and sum conservation after every window. So the
slow rules may be as slow as biology says (INFERRED).

### 1.3 Two homeostats on one cell

Cannon and Miller 2017 (row 93, new, full text, SHOWN):
- Two slow integral controllers, an additive excitability x and a multiplicative synaptic gain g, each driving one
  rate toward its own target.
- Different targets give wind-up: "the two mechanisms are playing tug-of-war", and one runs to a bound or to zero.
- Equal targets give a line of fixed points, "so the neuron could reach a set point with any synaptic strength ...
  depending on initial conditions".
- Stable dual control of both mean and variance needs fluctuating input and conditions on target order and sensor
  curvature.

O'Leary et al. 2014 (row 99, abstract) and Prinz, Bucher, Marder 2004 (row 98, abstract) show the same degeneracy as
a feature of integral homeostats: many parameter sets give the same activity. **Consequence for us (INFERRED):** O1
(inhibition, acting like a negative x) and scaling (g) must share one set point r*_i. The package must also state
what fixes the E/I split. P-A does this with a hand-back. P-B leaves it to the speed ratio.

### 1.4 Developmental settling, burn-in

| Source | What | Mapping |
|---|---|---|
| Hengen 2013 (row 88) | Set points read from 3 baseline days before the perturbation (SHOWN) | Minimum settling length 3 lived days |
| Wills et al. 2010 (row 96, new) | Place, direction and rhythmic firing present at first exploration; stability keeps developing (abstract) | The hippocampus starts exploring already set; set points are not formed on the scored days |
| Desai 2002 (row 95) | Scaling down while synapse number rises, P12 to P23 (abstract) | During development scaling sets per-synapse strength as connectivity grows |
| Hensch 2005 (row 97, new) | Critical periods open with inhibitory maturation and close (abstract) | Settling ends with a closure: set points freeze |
| Gjorgjieva, Evers, Eglen 2016 (row 100, new) | A homeostatic rule tuned connectivity from spontaneous activity; a Hebbian rule did not (abstract) | Settling on non-task activity with homeostats on |
| Zenke et al. 2015 (row 7, note) | Burn-in of at least 50 s without stimulation; homeostasis neglected and network preconfigured; plus or minus 20% of the initial afferent weight gave no qualitative change (full text, SHOWN) | Models settle before counting; their settling is short because their homeostasis is off |
| Vogels 2011 (row 9) | iSTDP from zero inhibition restores AI activity in 60 min (prior audit, SHOWN) | The fast inhibitory side converges in hours of model time |

**Not found:** a spiking hippocampal model that runs a days-long homeostatic settling phase before scored learning
and reports how its set points were formed.

### 1.5 Robustness and sensitivity

- Prinz 2004 (row 98): over 20 million versions of a pyloric model; similar output from disparate parameters.
- O'Leary 2014 (row 99): integral control yields cell types and can produce pathological compensation.
- Gjorgjieva 2016 (row 100): the homeostatic tuning is robust where Hebbian tuning failed.
- Zenke 2015: plus or minus 20% of the initial weights without qualitative change, but no assemblies when the weights
  were too weak (SHOWN).
- Litwin-Kumar and Doiron 2014 (row 8): abstract only; their parameter ranges were not reachable (paywalled, as
  before).

**Not found:** a published parameter map for a homeostatic spiking hippocampal network giving the ranges over which
balance holds. The map in section 5 is therefore our own design, using the Prinz-style idea (a region, not a point)
and the one-at-a-time plus factorial screen common in engineering. No paper prescribes it.

---

## 2. The three rules, in our circuit's terms

Notation: cell i a CA3 pyramidal cell. T_w = 72.4 s of waking plastic time per lived day (SHOWN, r0's 144,720 ms over
2 days). One lived day = one update step for the slow rules (as D4 used). Sleep gain 0 for the slow rules (Hengen
2016). Probes and the plasticity-off control: no slow update.

### 2.1 One sensor and one set point per cell (shared by both slow rules)

- Sensor: rbar_i, an exponential running mean of cell i's waking rate with time constant one lived waking day (the
  O1 sensor of the D24 stop review), frozen in sleep and probes.
- Set point: r*_i, the cell's own, from settling (section 3). One value per cell, used by O1 and by scaling (Cannon
  and Miller: equal targets, never two).
- Error: e_i = (r*_i - rbar_i) / max(r*_i, r_floor). r_floor = 1 / T_w = 0.0138 Hz, one spike per waking day. That
  is a declared floor, so silent cells have a finite error.
- Noise (ESTIMATE): over one waking day a cell at 0.36 Hz fires about 26 spikes, a relative SD of 0.20. At 0.05 Hz it
  fires 3.6 spikes, 0.53. With the loop gain below, the stationary SD of ln H is about 0.35 x those values (0.07 and
  0.19), assuming a rate gain of about 2 per unit ln H.

### 2.2 Rule I: O1, per-cell inhibitory homeostasis on set 4 (CA3i to CA3)

At each CA3i spike onto cell i: w += eta x 2 tau x (rbar_i - r*_i), with tau 0.020 s and eta 0.0616 mV (carried,
D13). There is no post-spike term and no 20 ms post trace, so the coincidence term is gone by construction. Bounds
[0, 15] mV carried.

- Mean daily change: dw = 2 eta tau r_CA3i T_w (rbar_i - r*_i), D13's rate term (fitted slope 1.39 to 1.46 mV per Hz
  per day at S10c, SHOWN in the stop review).
- **P-A only, the hand-back:** once per lived day, w_k <- w*_k + (w_k - w*_k) exp(-1 day / tau_H). Here w*_k is the
  settled set-4 weight of synapse k at the end of settling, and tau_H is the scaling time constant of rule S. Tying
  the two time constants adds no free value.
  - Biology: Kuhlman 2013 (transient), Hengen 2013 (pFS back by MD2). The form is the same closed-form relaxation
    the circuit already uses for excitatory weights (lived-time decay).
- Target: r*_i. Speed: eta carried. Effective response within about a day at S10c: a cell 20% below r* (0.072 Hz
  error) loses 0.10 to 0.11 mV per synapse per day, about 0.8 mV less push (120 x 0.10 x 8 Hz x 8 ms) (ESTIMATE).
- Biological range for the map: eta x 0.5 to x 2. Speeds from Peng's 4 h to Xue's week bracket this; the carried
  value is not shown to sit at the centre.

### 2.3 Rule S: per-cell synaptic scaling of the conserved excitatory sums (sets 1 to 3)

- Once per lived day: H_i <- H_i x exp(e_i x 1 day / tau_H). This is Toyoizumi's tau_H dH/dt = H (1 - y/y0) in the
  error form above. Then T_i,s = T0_i,s x H_i for s = 1, 2, 3, and the existing sum conservation moves the weights
  toward the new sums window by window. Relative weights are kept, so the learned pattern survives (Turrigiano 1998:
  multiplicative; Ibata 2008: per cell).
- Lived-time decay relaxes toward w0_k x H_post(k) instead of w0_k. This keeps the product form (Toyoizumi: the
  Hebbian factor relaxes to its own state, and H multiplies it).
- The cap wcap_k = w_max_factor x w0_k x H_post(k) moves with H, so scaling cannot be cut off by a cap that the
  Hebbian side alone set (INFERRED; declared).
- Target: r*_i. Speed: tau_H, centre 2 lived days, map range 1 to 4.
  - 48 h: Turrigiano 1998, Keck 2013.
  - 2 to 3 days of rebound: Hengen 2013.
  - 4 to 8 days: the model fits of Toyoizumi 2014. Those are model fits, so 4 is the top of the map and 8 is named
    as outside it.
- Bounds on H: [0.5, 2.0]. This is a declared guard, not a biology value: fewer than 25% of cells may sit at a bound,
  as for set 4. The fraction is reported daily.
- Scope: plastic excitatory sets onto CA3 only. DG to CA3 (fixed), CA3 to CA3i and all other layers are not scaled.
  Turrigiano 1998 scaled all of a cell's mEPSCs, so leaving mossy-fibre input unscaled is a declared departure.

### 2.4 Order of time scales and why it is stable

| Layer | Time scale | Biology | Role |
|---|---|---|---|
| Feedback inhibition (CA3 to CA3i to CA3), existing | ms (tau_i 8 ms, CA3i membrane 10 ms) | Miles 1990, Buhl 1995 (rows 38, 42) | Clamps runaway within a window |
| Sum conservation, existing | every simulated window (scale_rate 0.5) | Royer and Pare 2003 (D4); a rapid compensatory process (Zenke and Gerstner 2017) | Hebbian part's own stable state |
| O1 | about a day (rate term), hand-back over tau_H | Peng 4 h; Kuhlman under 24 h; Hengen pFS about 1 day | Quick per-cell correction |
| Scaling | tau_H 2 days (1 to 4) | Turrigiano, Keck, Hengen | Carries persistent corrections |

Why it is stable (INFERRED from the cited conditions):
- Vogels 2011: inhibition must change faster than excitation's net drift. O1 is the faster slow rule. Scaling is a
  slow rule, not a Hebbian drift.
- Zenke 2013 and 2017: a fast normaliser must exist. Sum conservation and feedback inhibition are that normaliser.
- Toyoizumi 2014: slow homeostasis works if it multiplies a Hebbian factor that has its own stable state. Here the
  sums are conserved and capped.
- Cannon and Miller 2017: one set point is shared, so there is no wind-up.
- P-A's fixed point is unique. With dI = -c e - (I - I*) / tau_H and d ln H = e / tau_H, the only rest state is
  e = 0 and I = I*. Both loops are negative feedback, so the 2-by-2 linearisation has negative trace and positive
  determinant (INFERRED, mean field). A damped overshoot after a perturbation ends is expected, as in Toyoizumi
  (testable).
- P-B's rest states form a line. Every correction moves along one fixed direction (1/tau_H in ln H, -c in I), so
  noise does not diffuse along the line. A persistent one-sided drift is split in a fixed ratio forever, so set 4
  integrates the whole history (INFERRED).
- Harnack 2015: homeostasis must not be too fast under strong recurrence. Neither rule is faster than a day.

---

## 3. Settling phase: how each brain finds its own set points

1. **When:** before lived day 1 of the scored world. World-1 day numbering, ages and every test window are
   unchanged.
2. **Where:** a nursery world.
   - Generated like any world, from a reserved seed declared now. It is never one of the D6h worlds, never scored,
     never tuned on.
   - Same encoder, same daily schedule (visit windows, D3 slots, rehearsal, sleep).
   - Events at the lived rate per day, with random place-event pairings (no fixed pairing), so ensemble cells' set
     points include ordinary event drive (INFERRED: otherwise every ensemble cell starts life far above its set point
     and both slow rules erode its trace, D17's departure (c) again).
3. **What is plastic:** everything that will be plastic in life.
   - Sets 1 to 3 (BTSP and pair STDP), sum conservation, decay.
   - O1 and scaling, with gain 1 in waking.
   - The R1 background mean-finding (section 4.3).
   - Fast inhibition is always on.
   - The animal is never plasticity-free. Settling with plasticity on also lets the initial excitatory redistribution
     happen before learning counts.
4. **Set point during settling:** r*_i tracks the cell's own sensor, r*_i <- r*_i + (rbar_i - r*_i)(1 - exp(-1 day /
   tau_H)), starting from the cell's day-S1 rate. So during settling the slow rules only damp deviations from the
   cell's slowly moving own level. Each cell's level is what its wiring and the fast loops make it. It is not drawn
   from a distribution or set by a knob.
5. **Closure (stationarity test):** settling ends on the first day, from day S3 on, that two consecutive days satisfy
   both conditions below. If day S8 is reached first, settling ends there and the run is flagged "not stationary".
   That is reported as a failure mode, not tuned.
   - The median |delta ln r*_i| is below 0.06 per day. ESTIMATE from Hengen 2016's about 15% drift over 6 days in
     control neurons, taken as a random walk: 0.15 / sqrt(6) = 0.06.
   - The population CA3 waking rate changes by less than 5% per day.
6. **At closure:** r*_i freezes (O1's alpha_i = 2 r*_i tau). w*_k and H_i keep their settled values as the hand-back
   anchors and as the start of life. The reader background's per-cell mean freezes.
7. **This replaces:** the r0 window (days 1 and 2), istdp_from_day 3 (both rules now act from day 1), and the D13b
   per-cell r0 logging, which becomes r* logging.
8. **Cost per settled seed (SHOWN rates, ESTIMATE totals):**
   - 800 cells: 3 to 8 days x 52 to 72 s = 2.6 to 9.6 min PC.
   - S10c: 3 to 8 x 105.85 s simulated x 4.01 = 21 to 57 min PC, or x 5.05 = 27 to 71 min on neura-1.
   - One settled snapshot per circuit seed serves every arm that shares that circuit (B, T, controls, lesions).

---

## 4. R1 inside the package: the reader's in-vivo-like background

### 4.1 What changes

- EC5(G) cells and event cells lose the 0.5 Hz kicks of 80 mV current (12.6 mV PSPs) and the 0.5 mV white noise.
- Each gets N_bE excitatory and N_bI inhibitory Poisson background inputs, current-based like every other synapse,
  with unitary sizes J_E and J_I.
- The event signal (ev_on 40 Hz kicks during an event) is unchanged. So is the hit rule (the state's own 99th
  percentile).

### 4.2 The two background values, their sources, and why these two

| Value | Why this one | In vivo data found (SHOWN) | Declared centre and map range |
|---|---|---|---|
| (1) Vm fluctuation SD outside fields/events, sigma | It sets the reader's sensitivity to small means (Ho and Destexhe 2000; Shu 2003; rows 74, 75). The kick-gate ceiling (diag review 1.4) came from its absence | Domnisoru 2013, awake mouse MEC II/III: theta envelope about 2 to 12 mV peak to peak; in-field ramp +2.9 +/- 0.3 mV over the out-of-field baseline; out-of-field SD not in the main text. A sinusoid of 2 to 12 mV peak to peak has an SD of 0.71 to 4.24 mV (ESTIMATE) | 2 mV; map 1, 2, 4 mV |
| (2) Spontaneous rate, r_spont | It sets the baseline the hit rule must beat; it is measured robustly by units; the cell's mean distance to threshold then follows from (sigma, r_spont) and need not be guessed | Soma 2023, head-fixed rats, LEC RS (superficial and deep pooled): median 1.6 Hz (IQR 1.1 to 2.4) before training, 0.8 Hz (0.4 to 1.4) after | 1.0 Hz; map 0.5, 1.0, 2.0 Hz |

- Why not the mean Vm as a declared value: in an LIF with a fixed threshold, the mean distance to threshold
  transfers poorly between real cells and our cells.
- Anaesthetised data (Choudhary 2024, layer III: LEC Up -67.4, Down -79 mV; MEC Up -52.4, Down -74.2) show how
  different LEC and MEC sit. They are not used for a value because they are from Up-Down states.
- **Layer V in vivo whole-cell: NOT FOUND today.**
  - Searched Europe PMC for entorhinal in vivo whole-cell or intracellular with layer V or deep layers.
  - Isomura 2006 (row 105) records EC in vivo under anaesthesia, but its layer V values were not read (abstract
    only).
  - Schmidt-Hieber and Hausser 2013 (row 104) is layer II stellate; no numbers available today.
  - The search under "Gupta-Agarwal" found no EC patch data; those papers concern amygdala and astrocytes.
  - **Used instead:** the MEC II/III awake SD and the pooled LEC unit rates, for both EC5 and the event cells. This
    is marked as a known departure; Isomura 2006 and the Schmidt-Hieber supplement are named for reading before
    declaration.
- **Fixed by biology rather than map axes:** J_E 0.131 mV and J_I 0.45 mV per unitary PSP.
  - These are the PIECES-verified hippocampal unitaries (Sayer 1990 row 39; Buhl 1995 row 42).
  - No EC unitary EPSP was found (D14's note stands).
  - Given sigma and J, the input rates follow from Campbell's theorem (builder derives; single-cell check below).

### 4.3 What each cell finds itself (settling)

- During settling each EC5 and event cell scales its background excitatory drive by its own factor H_bg, with the
  same rule S and tau_H, toward r_spont. The fluctuation sigma is held by the input rates.
- At closure H_bg freezes. This is a declared choice: the reader's calibration does not drift in life. A living
  reader would keep scaling, and that is named as a later item.
- So biology fixes sigma, r_spont and the unitary sizes. Each cell finds its mean depolarisation.

### 4.4 The relay rule as an axis

- Today: w = 15 / (N x 0.1575), the mean held as registers grow, with a PSP of 0.125 mV at N 120 (SHOWN, D24).
- Alternative: w = 15 / (sqrt(N x 12) x 0.1575), the fluctuation held from the D16 size. It gives 2.51 per synapse
  and a PSP of 0.40 mV at N 120 (ESTIMATE arithmetic). That is inside the cortical unitary range and is the balanced
  network convention (van Vreeswijk and Sompolinsky 1996; their 1/sqrt(K) text NOT VERIFIED).
- At N 12 both give 7.94. **So the relay axis is degenerate at 800 cells** and is mapped only at S10c.
- The 1/sqrt form raises the route's mean drive about 3.2-fold, so the loop checks (L1 to L4) and the after-discharge
  gate are part of "works" on that axis.

---

## 5. Sensitivity map

### 5.1 Axes and ranges (all from section 2 and 4 sources)

| Axis | Low | Centre | High | Source of range |
|---|---|---|---|---|
| A1 tau_H (and P-A hand-back) | 1 d | 2 d | 4 d | Turrigiano, Keck, Hengen; Toyoizumi fits |
| A2 O1 speed, eta factor | 0.5 | 1 | 2 | Peng (hours) to Xue (week) |
| A3 initial set-4 weight (settling must absorb it) | 0.5 x 3.0 | 3.0 | 1.5 x 3.0 mV | Buhl 1995 450 +/- 238 uV, i.e. 0.47 to 1.53 x the mean |
| A4 initial excitatory scale (sets 1 to 3 start, x) | 0.8 | 1 | 1.25 | Zenke 2015 plus or minus 20% |
| A5 reader sigma | 1 mV | 2 | 4 | Domnisoru theta SD 0.7 to 4.2 |
| A6 reader r_spont | 0.5 Hz | 1.0 | 2.0 | Soma 2023 IQRs |
| A7 relay rule (S10c only) | 1/N | | 1/sqrt(N x 12) | section 4.4 |

A3 and A4 are the test of "each brain finds its own balance". Settling should bring different starting points to
similar operating points. Prinz 2004 says the weights need not converge, but the activity should.

### 5.2 "Works" (declared before any map run; nothing scored on recall)

| Code | Measure | Threshold and source |
|---|---|---|
| W1 | Test 7 day rates, every layer, every day | D24 H1 bands |
| W2 | No 1 s window above 50 Hz; seizure items | D24 H2, H4 |
| W3 | Per-cue CA3 fraction | G1: every cue 5 to 30%; at most 5 of 24 under 5% a day (D24 H3) |
| W4 | Cue mean across days | every day of 3 to 10 within plus or minus 20% of that run's own day 5 to 10 mean. Declared; Karlsson and Frank 2008 (29, 31, 30%) and Ziv 2013 (31 +/- 1%) show flatter real series, reported as the stretch band plus or minus 5% |
| W5 | Gate (c) style recovery | day 4 at or above day 2 (D13b), and day 10 at or above day 2 |
| W6 | Per-cell homeostasis | median abs(rbar_i / r*_i - 1) at most 0.15 by day 10 (Hengen 2016's about 15%) |
| W7 | Bounds | set 4 at 0 or 15 mV at most 25% (D13 item 4); H at 0.5 or 2.0 at most 25% |
| W8 | Settling | closed by its test within 8 days |
| W9 | Reader baseline (R1 points) | event-cell and EC5 rates inside 0.4 to 2.4 Hz on every day; measured sigma within 25% of declared; L1 to L4 and D16's after-discharge form; no read scored |
| Report only | ensemble/other ratio, E/I ratio per cell against its settled value (Xue 2014), set-4 drift per day, H distribution, overshoot after day 10 | |

A point "works" if W1 to W9 hold on both seeds. The map's claim is the fraction of points that work and where the
failures lie (at range edges, or inside).

### 5.3 Points, seeds, cost

**M1, 800 cells (D13 circuit plus package plus R1; P-A, with P-B at the centre only).**
- Points:
  - centre: 1;
  - one-at-a-time over A1 to A6 (2 levels each): 12;
  - a 2^(6-2) resolution-IV fractional factorial over A1 to A6 at low and high: 16;
  - total 29 points. P-B at the centre costs 1 extra point: 30.
- 2 seeds each (101, 102); lived days: settling (centre 6, maximum 8) plus days 1 to 10.
- CPU (SHOWN per-day rates 51.75 s, D13 smokes, to 72.2 s, 48-day run): 60 runs x 16 days x 51.75 to 72.2 s = 49,680
  to 69,312 s = 13.8 to 19.3 CPU-h. On the PC at 7 jobs: 2.0 to 2.8 h. With every settling at its 8-day maximum,
  about 3.1 h. Money 0.
- Then the 800-cell 48-day decision run at the centre, D13 items unchanged: (6 + 48) x 72.2 s = 3,898 s = 65 min.

**M2, S10c (A08 + B01 plus package plus R1).**
- Points: centre plus one-at-a-time on A1, A2, A5, A6 and A7 (2 levels for A1, A2, A5, A6; 1 alternative for A7) =
  10 OAT points. Total 11 points x 2 seeds = 22 runs. A3 and A4 are left to M1.
- Each run: settling (centre 6 days) plus lived days 1 to 4 = 10 days x 105.85 s = 1,058 s simulated.
- neura-1: 1,058 x 5.05 = 5,345 s = 1.485 h per job. 22 jobs = 3 waves of 10 = 4.46 h, plus 7 min = 4.57 h,
  x 0.2452 = 1.12 EUR.
- PC: 1,058 x 4.01 = 4,243 s per job. 7 jobs per wave, 4 waves = 16,970 s = 4.72 h.
- PC minus cloud = 9 min. That is inside the owner's 20-minute rule, so **PC, money 0**, re-checked at launch.

**S10c confirmation at the centre:** 4 seeds (101 to 104) x (6 + 10) days = 1,694 s simulated per job. PC one wave:
1.89 h. neura-1: 2.38 h + 7 min = 2.49 h, 0.61 EUR. PC is faster, so PC.

**R1's checks, S10c (D26 form):**
- D10 positive control, 10 seeds: declared 1.04 h, 0.26 EUR.
- Settling for 10 seeds: 635 s simulated x 5.05 = 0.89 h, one wave, plus 7 min = 1.01 h, 0.25 EUR. This is shared
  with the D27r-style test, seeds 101 to 105.
- D30-style turn-on: 21 min PC.
- D27r-style test: 0.52 h, 0.13 EUR (SHOWN earlier).
- R1 at S10c in total: about 0.64 EUR on neura-1.

**Money, worst case all on neura-1:** M2 1.12 + confirmation 0.61 + R1 0.64 = 2.37 EUR.
- Budget: 10 USD total, 1.34 EUR used today.
- I did not check today's EUR/USD rate (NOT VERIFIED). At 0.85 to 0.95 EUR per USD the remainder is about 7.2 to
  8.2 EUR, so it fits in either case.
- Each item shows its own arithmetic above so the owner can drop any one.

**Why 2 seeds:**
- Across the D24 confirmation, day-4 cue means differed by 0.06 to 0.74 points between seeds of one candidate, 7.60
  to 7.68 without B01 seed 101 (SHOWN, stop review table).
- W4 and W5 work at the 0.2 to 1.6-point scale, so 2 seeds detect a point that fails grossly, not marginally.
- Marginal points (failing on 1 of 2 seeds) are reported as such, and the centre gets 4 seeds in the confirmation.

### 5.4 Predictions for the map (ESTIMATE)

- M1: at least 24 of 29 points work (P about 0.7).
  - The likeliest failures are A1 at 4 days (W5, slow recovery) and A2 at 0.5 (W5).
  - A5 at 4 mV may fail W9 (reader rate above 2.4 Hz before its settling converges).
  - A3 and A4 extremes should converge within 6 settling days (P about 0.75).
- M2: 8 or more of 11 work (P about 0.55). A7's 1/sqrt point fails L1 to L4 or the after-discharge gate with P about
  0.5.

---

## 6. Predictions for D13 at 800 cells and for S10c (ESTIMATE; nothing run)

### 6.1 800 cells, D13 circuit plus P-A (centre)

- Day 1 differs from D13 (both rules act from day 1, and the circuit is settled). Bit identity holds only with the
  package off.
- Coincidence offset: D13's 0.06 to 0.09 mV per synapse per day goes to under 0.02.
- CA3 0.45 to 0.60 Hz; CA3i 8 to 12 Hz.
- Cue mean days 1 to 10 within 6.8 to 9.0%; day 4 at or above day 2, P about 0.85.
- D13 decision items, day 38: test 7 holds; every cue 5 to 30% (P about 0.8); set 4 and H at bounds well under 25%.
- Set-4 drift per day is smaller than D13's +0.12 to +0.14 mV (the hand-back).

### 6.2 S10c, A08 + B01 plus P-A plus R1 (centre)

- Coincidence offset under 0.03 mV per synapse per day, from 0.42 to 0.46 (fit) and +0.84 to +1.50 (diagnostic ii
  excess), because O1 has no spike-timed term.
- Non-ensemble cells about 20% below r* get about 0.8 mV less inhibitory push per day (O1).
- Scaling then raises their excitatory sums by about 10% per day at tau_H 2 (exp(0.2 / 2) - 1 = 0.105). Through the
  LIF's convex response that is +20 to +30% in rate per day, against the excitatory shift of -10 to -14% per day seen
  with set 4 off.
- Cue mean:
  - day 1 9.0 to 10.0% (a new world after settling, as now);
  - day 2 7.8 to 8.5%;
  - trough on day 2 or 3 at 7.5 to 8.3%;
  - days 4 to 10 at 7.8 to 9.0%.
- Gate (c) on all 4 seeds: P about 0.6 (O1 alone 0.35). Day 10 at or above day 2: P about 0.75.
- Rates: CA3 0.40 to 0.55 Hz, CA3i 7 to 11 Hz, test 7 holds (P about 0.85).
- Ensemble/other 1.1 to 1.5 by day 4 (now 1.60 to 1.96), because scaling also scales ensemble cells above r* down.
- **The trace cost (finding 4):**
  - Ensemble cells at rate/r* about 1.29 on day 3 (D29, SHOWN) lose about 13% of excitatory weight per lived day
    while above r* (exp(-0.29 / 2) - 1 = -0.135).
  - With r* from a settling with events, their ratio should be lower (INFERRED), so -5 to -13%.
  - For a day-2 read (one daily update after the plateau day), that is about -0.3 to -0.9 mV of set 1's 6.9 mV lift.
  - This is what Hengen 2016 warned about. It is why scaling is gated to wake and why tau_H is an axis.
- R1 reader at the centre (sigma 2 mV, 1 Hz):
  - baseline about 6 spikes per group per 300 ms read, so a 99th-percentile floor near 12 spikes;
  - per-cue hit in a D27r-like state 0.45 to 0.80 (the review's R1 estimate stands); P(A1) about 0.3;
  - control, cross and L0 reads at most 0.10.
  - The package itself does not change the reader's ceiling.

### 6.3 P-B (centre only, in M1)

- Same as P-A through day 4.
- From day 10 to 38, set 4 drifts monotonically on cells with a one-sided excitatory history. Set 4 at a bound by day
  38 is 5 to 20% (P-A: under 5%).
- The E/I ratio per cell drifts away from its settled value. Xue 2014 says real cells keep it matched, which counts
  against P-B.

---

## 7. Package options (at most two)

### P-A (recommended): shared set point, O1 with hand-back, scaling on the conserved sum, settling, R1

- Rules: sections 2.1 to 2.4 with the hand-back.
- Set points from settling: section 3.
- Reader: section 4.
- Free values: none chosen at an operating point. The time constants and ranges come from the cited biology, and
  the only declared guards are r_floor, the H bounds and the settling test thresholds.

### P-B (second): the same without the hand-back

- One line differs: O1 has no relaxation to w*.
- Kept because it is the literal three-rule stack and its failure mode (set-4 history accumulation, E/I drift) is
  measurable. Run only at the M1 centre and in the 800-cell 48-day decision run if the owner wants the comparison.

Common to both: declared before any run; a new circuit version (D11); D13, D24 and D27r records stand as run; nothing
tuned on A1, hits or gate (c).

---

## 8. How the package and R1 fit, and the order

- The package is the stability side. R1 is the readout side. They meet at one place: settling, where the reader's
  background finds its mean.
- The stability rules never touch EC5 or the event cells, and the reader background never touches CA3.
- So a failure can be located: CA3 measures (W1 to W7) against reader measures (W9).

Build and test order (each step gated on the one before):
1. Code behind switches. Build checks:
   - (a) All switches off: state hashes equal the D13 800-cell smoke (seed 101, days 1 to 4) and the B01
     confirmation run (seed 101, days 1 and 2).
   - (b) Each rule alone at a neutral value is bit identical to off: scaling with tau_H infinite and H 1 executes no
     update; the hand-back with tau infinite; settling 0 days; R1 off.
     - O1 cannot be neutral, so its check is (c).
   - (c) Single-cell checks, seconds each:
     - O1's mean daily change against 2 eta tau r_I T (rbar - r*) on Poisson input, within 5%;
     - H trajectory against the closed form;
     - R1 cell's Vm mean and SD against Campbell's theorem within 10%, and its rate after settling inside r_spont
       plus or minus 20%.
2. 800-cell settling pilot, 1 seed (about 10 min PC): settling closes; report r*, H and w* distributions.
3. M1 (2.0 to 3.1 h PC), then the 800-cell 48-day decision run at the centre (65 min).
4. R1 D10 positive control at 800 cells (D10 form on the package circuit) before any read score.
5. M2 (4.7 h PC) and the S10c confirmation (1.9 h PC).
6. D10 on S10c with R1 (0.26 + 0.25 EUR), then the D30-style turn-on on the new reader (21 min PC).
7. Only then a D27r-style one-day read score (0.13 EUR).
8. R2 (fix 2) after 7, under the shared budget.

Stop rules: any W failure at the centre stops the map and is reported. Any build check fails, stop. Nothing is tuned
between steps.

---

## 9. Deviations, carried values, checks, limits

### 9.1 New deviations (each declared before code)

- D31: the stability package (O1 form, scaling, P-A hand-back, shared r*, settling with closure, nursery world seed).
  It amends D13 items 2 and 4 and D13b's logging.
- D32: R1 reader background, plus the relay axis as a map factor (D14, D16, D23 relay rule unchanged at the centre).
- D33: the sensitivity map (axes, points, seeds, W1 to W9, stop rules).

### 9.2 Carried values that change

| Value | Now | Package |
|---|---|---|
| r0_i | waking rate days 1 and 2, frozen | r*_i from settling closure |
| istdp_from_day | 3 | 1 |
| Set-4 rule | Vogels with traces | O1 rate form (+ hand-back in P-A) |
| Sum-conservation target | T0 fixed forever | T0 x H_i |
| Decay target, caps | w0, 2 x w0 | w0 x H, 2 x w0 x H |
| Event-cell background | 0.5 Hz kicks of 80, noise 0.5 mV | sigma, r_spont background (R1) |
| EC5 background | noise 0.5 mV | the same as event cells (R1) |

Unchanged: eta, set-4 bounds, sleep gain 0, every test threshold, the hit rule, worlds, D6h.

### 9.3 What this design cannot claim

- **Biology is cortex and culture.** No CA3 or hippocampal in vivo time course for scaling or inhibitory homeostasis
  was found. Goold and Nicoll 2010 is the only hippocampal source (slices). Most new rows were read as abstracts; the
  full texts read today were Hengen 2013, Hengen 2016, Toyoizumi 2014, Cannon and Miller 2017, Domnisoru 2013,
  Choudhary 2024 and Soma 2023.
- **The hand-back is my inference.** Kuhlman's transient compensation is PV firing, not I to E synapses. No paper
  shows inhibitory synapses relaxing back as scaling takes over.
- **Inhibitory cell-autonomy is contested** (Hartman 2006; Joseph and Turrigiano 2017).
- **Settling choices are modelling choices:** the nursery world, events with random pairing, the tracking set point,
  the closure thresholds. The Hengen-based thresholds are an ESTIMATE.
- **R1's values are not layer V.** They come from MEC II/III awake SD, derived from the theta envelope (an
  oscillation, not shot noise), and pooled LEC unit rates. The unitary sizes are hippocampal stand-ins.
- **The map is a screen, not a proof.** It is one-at-a-time plus a resolution-IV fraction with 2 seeds: two-way
  interactions are aliased in pairs, and three-way ones are not resolved. Degeneracy (Prinz, O'Leary) means even a
  full map shows a working region, not unique values.
- **All predictions are ESTIMATE.** Nothing was run. The P values are judgement.
- **Nothing here bears on recall, A1, D10 or any Stage A result.**

## PIECES rows added (88 to 105) and notes

Rows added:
- 88 Hengen et al. 2013;
- 89 Ibata, Sun, Turrigiano 2008;
- 90 Goold and Nicoll 2010;
- 91 Toyoizumi et al. 2014;
- 92 Hartman et al. 2006;
- 93 Cannon and Miller 2017;
- 94 Kuhlman et al. 2013;
- 95 Desai et al. 2002;
- 96 Wills et al. 2010;
- 97 Hensch 2005;
- 98 Prinz, Bucher, Marder 2004;
- 99 O'Leary et al. 2014;
- 100 Gjorgjieva, Evers, Eglen 2016;
- 101 Diering et al. 2017;
- 102 Choudhary et al. 2024;
- 103 Soma et al. 2023;
- 104 Schmidt-Hieber and Hausser 2013;
- 105 Isomura et al. 2006.

Notes added to rows 7 (Zenke 2015 burn-in), 10 (Hengen 2016 numbers), 47 (normalisation is not scaling) and 82
(Domnisoru numbers).
