# D5v declaration: Vogels homeostatic iSTDP at BC to PC, frozen before any code runs

Neuro-auditor, 2026-10-31. Declaration only: no code, config, run, server or git state changed. Owner approval
(2026-10-31): one change (Vogels-type homeostatic inhibitory plasticity at basket to pyramidal synapses), everything
else frozen as in D5 arm A; a 2-day smoke on arm A, then the 10-day arm A; today's D5 arm A is the control.

Inputs read: audits/2026-10-31_d5_runaway_auditor.md, audits/2026-10-30_d5_plan.md (sections 3 and 5),
TUNING_LOG.md (last entries), TESTS_DECLARED.md section 2, DEVIATIONS.md D5 to D5b, tune/d5_check.py,
vendor/ca3net/model.py, results/d5_cloud2/results/d5/ (pilot.json, arm_A.json). Sources fetched as data, never run
(session scratchpad, no key, no email or personal data sent to any service):
- Vogels et al. 2011, Science 334:1569, doi 10.1126/science.1211095, PMID 22075724. Europe PMC: no PMC copy
  ("Subscription required"). OpenAlex lists green copies at EPFL infoscience (record 170456; its DSpace item holds
  only license.txt, no PDF) and publications.eng.cam.ac.uk/574918 (no response). The Science SOM PDF link returned an
  HTML block page. **So I could not read the main text or the SOM text.**
- The authors' code, ModelDB 143751 ("Inhibitory plasticity balances excitation and inhibition (Vogels et al.
  2011)"), GitHub mirror ModelDBRepository/143751, commit 130af68a (2019-05-31). Its readme says the Matlab file
  inhib_plasticity.m "was included in the supplementary online material at the Science journal website"; the file
  carries the SOM page markers "page 35" to "page 43". It also holds isp_brian.py, the network simulation by
  F. Zenke (co-author), Brian 1.3.
- Auryn (F. Zenke), examples/plasticity/sim_isp_orig.cpp and src/auryn/SymmetricSTDPConnection.cpp, commit 674ef804:
  "inhibitory synaptic plasticity as modeled in our paper: Vogels ... (2011)".
- Brian2 example examples/frompapers/Vogels_et_al_2011.py, commit 71c84ea8 (the Brian2 port of isp_brian.py).
- Mizuseki, Royer, Diba, Buzsaki 2012, Hippocampus 22:1659-1680, PMID 22367959, PMC3718552, full text read (BioC).
- Zenke, Hennequin, Gerstner 2013, PLoS Comput Biol, PMID 24244138, PMC3828150 (abstract quote checked).

## Verdict in short

- The rule is verified from the authors' own code (SOM Matlab, ModelDB Brian, Auryn), not from the paper's text,
  which I could not open. All three agree on the form, the 20 ms trace and alpha = 2 rho0 tau.
- Declared values: tau 20 ms; eta 1e-2 nS per unit trace (authors' Brian network code, same nS units as ca3net);
  rho0 0.50 Hz (Mizuseki 2012, CA3 RUN mean); alpha 0.020; bounds [0, 100 nS]; start 0.65 nS (ca3net's w_PC_I, so
  day 0 equals the control); BC to PC only; no lived-time decay on these weights.
- Time scale: one synapse changes by 10% in 19 s at a 1 Hz rate error, in 0.05 s in the day-2 runaway state. So it
  meets Zenke 2013's "seconds to minutes". But it acts on rate error, not on weight growth, and the recurrent weights
  of a clique saturate in about 0.07 s at ignition, faster than any rate homeostat. The smoke decides.
- Correction to my earlier review: if rates are held at 0.5 Hz, arm A's lived-time decay bounds the mean PC to PC
  weight near 1.0 nS (section 3.4). So the predicted weight-drift failure now runs through clique saturation, not
  through the mean drift.
- Cost: about 1.1 to 1.4 h of server time in all, 0.26 to 0.34 EUR (section 6).

## 1. The rule (Vogels et al. 2011), with the source of every value

### 1.1 Equations
Each inhibitory synapse i to j has a presynaptic trace x_i and a postsynaptic trace x_j:
- dx/dt = -x / tau_STDP; each spike of the trace's own cell adds 1.
- At each presynaptic (inhibitory) spike: w_ij <- w_ij + eta (x_j - alpha).
- At each postsynaptic (excitatory) spike: w_ij <- w_ij + eta x_i.
- alpha = 2 rho0 tau_STDP.

Mean drift for uncorrelated firing (my arithmetic from the rule):
- pre term: r_pre (eta r_post tau - eta alpha); post term: r_post eta r_pre tau;
- sum: dw/dt = 2 eta tau r_pre (r_post - rho0). The fixed point is r_post = rho0 for every postsynaptic cell.
- Correlated pre and post firing adds a positive term, which makes the rule potentiate faster when BC and PC co-fire.

| Item | Value in the source | Where |
|---|---|---|
| Rule form, pre spike | `w+=(A_post-alpha)*eta` | ModelDB isp_brian.py line 89; Brian2 example lines 80 to 82 |
| Rule form, post spike | `w+=A_pre*eta` | ModelDB isp_brian.py lines 89 to 90; Brian2 example lines 83 to 84 |
| Same form, single cell (SOM) | `pre(i)= pre(i) + eta`; `Synapse(i)=Synapse(i) + post - alpha`; `post = post + eta`; `Synapse(i) = Synapse(i)+pre (i)` | inhib_plasticity.m lines 239, 241, 297, 300 (SOM pages 39 to 41) |
| Same form, Auryn | dw_pre = `learning_rate*(tr_post->get(post)-kappa_fudge)`; dw_post = `learning_rate*tr_pre->get(pre)` | SymmetricSTDPConnection.cpp lines 77 to 93 |
| tau_STDP | 20 ms | inhib_plasticity.m line 21 `tauPlasticity=20` (SOM page 35); isp_brian.py line 28; sim_isp_orig.cpp line 58 `tau_stdp = 20e-3` |
| alpha = 2 rho0 tau | `alpha = 3*Hz*tau_stdp*2  # Target rate parameter` (rho0 3 Hz there) | isp_brian.py line 81; Brian2 example line 76; Auryn `kappa_fudge = 2*target*tau_stdp`, SymmetricSTDPConnection.cpp line 35, kappa 3 Hz at sim_isp_orig.cpp line 57 |
| eta, recurrent network, Brian | 1e-2, weight unit 1 nS (`w = 1.*nS`, `g_gaba*(v-er)*w`) | isp_brian.py lines 22, 27, 44 |
| eta, recurrent network, Auryn | 1e-4, passed as gamma x eta = 1e-3 (gamma 10) | sim_isp_orig.cpp lines 49, 56, 225 |
| eta, single cell (SOM) | 0.001 in units of gBarIn (0.035 of gleak 10 nS) | inhib_plasticity.m lines 17, 35 |
| Bounds, Brian | clip [0, gmax], gmax = 100 (nS) | isp_brian.py lines 82, 90 (`wmax=gmax`); Brian2 example lines 77, 81, 84 |
| Bounds, Auryn | lower: min weight at pre updates; upper: wmax = 10 x gamma x w = 10 x the initial I to E weight, at post updates | sim_isp_orig.cpp lines 49 to 51, 224; SymmetricSTDPConnection.cpp lines 110 to 112, 131 to 133 |
| Bounds, SOM single cell | lower bound 0 only ("Ensure non-negative synaptic weights") | inhib_plasticity.m lines 244 to 248 |
| Initial weight | 1e-10 (Brian); gamma x w = 3 (Auryn); 0.1 (SOM single cell) | isp_brian.py line 62; sim_isp_orig.cpp line 224; inhib_plasticity.m line 133 |
| Which synapses | inhibitory to excitatory only (`con_ie`, Pi to Pe); E to E, E to I, I to I fixed | isp_brian.py lines 61 to 63, 89; sim_isp_orig.cpp lines 217 to 226; SOM: inhibitory inputs 801 to 1000 only (lines 190, 299) |

### 1.2 What I could not verify
- **The paper's own text and its SOM tables.** I did not read them. Every value above is from the authors' code. The
  ModelDB readme ties the Matlab file to the SOM; the Brian and Auryn files are by co-author Zenke and name the paper.
- **The paper's value of eta for the network.** The two network codes differ: 1e-2 (Brian, nS units) and 1e-4 x 10
  (Auryn, units of its own weight scale, which I did not map to nS). Which one the paper's figures used is unverified.
  The Brian file runs 10 s in all, 9 s of them with plasticity (isp_brian.py lines 30, 75, 96), so its eta may be
  chosen for a short demonstration. I do not claim it is the paper's value.
- **The paper's rho0 per figure.** The SOM single-cell code implies rho0 = 0.25 / (2 x 0.020 s) = 6.25 Hz (alpha 0.25
  eta, line 19; my arithmetic). The network codes use 3 Hz. Neither is used here (section 2).
- **The upper bound.** It differs between the codes (100 nS absolute against 10 x the initial weight); unverified in
  the paper.

### 1.3 Declared values for D5v (frozen)
| Constant | Value | Reason |
|---|---|---|
| TAU_ISTDP | 20 ms | all three authors' codes agree |
| ETA_ISTDP | 1e-2 nS per unit trace | the authors' Brian network code; its weights are in nS, as ca3net's (z = 1 nS, model.py line 77), so no unit conversion is needed; it is the only code value that meets Zenke 2013 (section 3) |
| RHO0_PC | 0.50 Hz | Mizuseki 2012, CA3 RUN mean (section 2) |
| ALPHA_ISTDP | 2 x 0.50 Hz x 0.020 s = 0.020 | the rule's definition |
| W_I_INIT | 0.65 nS, all synapses | ca3net's fixed w_PC_I (model.py line 126): day 0 and the start are identical to the control |
| WMAX_I | 100 nS | the Brian code's gmax, from the same file as eta, so the two values belong together; Auryn's 10 x rule (6.5 nS here) is not used |
| Synapses | BC to PC only (C_PC_I, 300,000 synapses: 150 x 8,000 x 0.25) | as in all authors' codes; PC to PC, PC to BC, BC to BC, MF and EC unchanged |
| Lived-time decay | none on BC to PC | TESTS_DECLARED section 2 asks the gap decay to follow "the same law the simulated windows use"; the Vogels law has no passive decay term |
| Probes | learning off (shared switch, as for PC to PC) | TESTS_DECLARED "probes do not learn"; D5 rule |

## 2. The CA3 target rate rho0

- **Value: 0.50 Hz.** Mizuseki et al. 2012, Results, section "Firing Patterns of CA1 and CA3 Pyramidal Cells", first
  paragraph, Fig. 1A: "The highest mean firing rates were observed during RUN (CA1 = 0.88 +- 1.23 Hz; CA3 = 0.50 +-
  0.78 Hz), followed by SWS (CA1 = 0.72 +- 0.78 Hz; CA3 =0.42 +- 0.44 Hz) and REM (CA1 = 0.67 +- 1.00 Hz; CA3 = 0.24
  +- 0.38 Hz)". 2,203 CA3 pyramidal cells from six rats (Results, first paragraph).
- Why RUN: the D5 schedule is mostly waking visits; sleep is 21 s per day of about 108. The SWS mean (0.42 Hz) is 16%
  lower; one target is used, as in Vogels.
- It sits on ca3net's own state: the pilot PC rate was 0.4845 Hz and day 1 of the control 0.5227 Hz (pilot.json,
  arm_A.json). So the rule starts near its fixed point and day 0 is unchanged.
- **What the 300 ms read gives at this target.** For a cell firing as Poisson at r, P(at least one spike in 0.3 s) =
  1 - exp(-0.3 r). At 0.50 Hz: 1 - exp(-0.15) = 13.9%. That is the expected no-cue background if every PC sits at
  rho0. M1's 30% ceiling is reached at r = -ln(0.7) / 0.3 = 1.19 Hz. So M1 is a rate test here: a mean held above
  about 1.2 Hz fails M1 by itself.

### 2.1 The skewed real distribution and the silent-cell / M6 concern
- Real CA3 is skewed: the SD (0.78 Hz) is 1.56 x the mean, and Fig. 1C's caption marks "silent" cells (< 0.01 Hz)
  during RUN. Buzsaki and Mizuseki 2014 (PMID 24569488, abstract, verified earlier) describe log-normal rates.
- The Vogels rule pulls every cell to one rho0. For a cell that cannot reach rho0 even with no inhibition, the
  depression term drives all its BC weights to 0 (at r_post = 0: dw/dt = -2 eta tau rho0 r_BC = -4e-4 x 0.5 x 8.67 =
  -1.73e-3 nS/s, so 0.65 nS reaches 0 after 375 simulated s, about 4 lived days). Such a cell counts toward M6.
- In this test the concern is small: ca3net has no skew to erase (identical cells, one 15 Hz MF train each, every PC
  at about 0.46 Hz on day 0; earlier review section 3). So D5v cannot test whether a skew survives.
- Declared handling:
  1. One rho0 = 0.50 Hz. It is the population mean of the real distribution, and the rule's population fixed point
     is the mean rate.
  2. M6 applies as a STOP: more than 25% of PCs with all their BC weights at 0 or at WMAX_I. Plan line 221 sets it
     for the last day; it is also reported on every day. The two bounds are reported separately; the zero-bound count
     is the silent-cell indicator.
  3. Not in this test, for integration with DG (sparse MF input, where many PCs get little drive): either a per-cell
     rho0 drawn once from a log-normal with mean 0.50 Hz and SD 0.78 Hz (sigma = sqrt(ln(1 + 1.56^2)) = 1.11,
     mu = ln 0.50 - 1.11^2 / 2 = -1.31), or the bound rule alone. That is a separate declared change. I have not
     verified that any paper used per-cell targets.

## 3. Learning rate and time scale against the measured D5 growth

### 3.1 How fast the rule moves one synapse (eta 1e-2 nS, tau 0.020 s)
Coefficient: dw/dt = 2 x 0.01 x 0.020 x r_BC x (r_PC - rho0) = 4e-4 x r_BC x error (nS/s).

| State | r_BC | Error | dw/dt per synapse | Time for 10% of 0.65 nS (0.065 nS) |
|---|---|---|---|---|
| near target, control day 1 | 8.67 Hz | 0.1 Hz | 3.47e-4 nS/s | 187 s |
| mild overdrive | 8.67 Hz | 1 Hz | 3.47e-3 nS/s | 18.7 s |
| PC at 5 Hz | 8.67 Hz | 4.5 Hz | 1.56e-2 nS/s | 4.2 s |
| control day 2 mean state | 232.9 Hz | 14.5 Hz | 0.093 x 14.5 = 1.35 nS/s | 0.048 s |
| a clique cell at 167 Hz | 232.9 Hz | 166.5 Hz | 0.093 x 166.5 = 15.5 nS/s | 0.004 s |
| a silent cell | 8.67 Hz | -0.5 Hz | -1.73e-3 nS/s | 37.5 s (to 0 in 375 s) |

- So it acts within seconds to minutes, as Zenke 2013 require (abstract: homeostasis "has to detect rate changes on a
  timescale of seconds to minutes to keep the activity stable"). The two other code values are 10 and 100 x slower:
  10% in 3.1 min and 31 min at a 1 Hz error, so the minutes-to-hour end. That is why the Brian value is chosen.

### 3.2 How fast excitation grew in D5 (control, arm A)
- Per synapse, day 1: (0.2195 - 0.062) nS / 96.24 s = 1.64e-3 nS/s, so +10% of w_init in 3.8 s; x 3.54 in one day.
- Recurrent conductance per PC (in-degree 800, peak-normalised PC_E kernel area norm_PC_E x 9.5 ms = 1.588 x 9.5 =
  15.09 ms, PC rate 0.52 Hz): g_E = 800 x 0.52 x 0.01509 x w = 6.28 w nS.
  - Day 0: 6.28 x 0.062 = 0.39 nS. End of day 1: 6.28 x 0.2195 = 1.38 nS.
  - Growth: 0.99 nS / 96.24 s = 0.0103 nS/s.
  - Closed form check: 800 x r x 0.01509 x Ap r^2 x 0.125 s = 0.0748 r^3 nS/s; at 0.52 Hz this is 0.0105 nS/s,
    matching the measurement.
- Inhibitory conductance per PC (in-degree 37.5, kernel area norm_PC_I x 3.3 ms = 1.398 x 3.3 = 4.61 ms, BC 8.67 Hz):
  g_I = 37.5 x 8.67 x 0.00461 x w_I = 1.50 w_I nS; 0.98 nS at 0.65 nS.
- Runaway came on day 2. From the day-2 visit mean, about the first 7 of 10 visits were normal (earlier review 1.2),
  so ignition was about 150 to 170 simulated s after the start (inferred).

### 3.3 Can the rule keep up? (inferred, crude)
- On day 1 of the control, the fixed feedback inhibition held the PC rate at 0.52 Hz while g_E rose 3.5 x (BC 7.5 to
  8.7 Hz). The Vogels rule sees an error near 0, so it will barely act on day 1: at 0.02 Hz the weight change is
  4e-4 x 8.67 x 0.02 x 96 s = 0.007 nS.
- At ignition the race is lost by any rate homeostat. A clique pair at 167 Hz potentiates at Ap r^2 x 0.125 s =
  0.0496 x 167^2 x 0.125 = 173 nS/s, so it reaches wmax 12.4 nS in about 0.07 s. The rule needs about 0.004 s per 10%
  per synapse at that error, but the rate error itself appears only after ignition. So the clique's internal weights
  will saturate if ignition happens. The rule can then quench the clique (inhibition onto clique cells rises about
  15 nS/s per synapse), but the saturated weights stay.
- Steady tracking: if iSTDP alone must absorb the growth, the balance f x 0.0748 r^3 = 1.50 x 4e-4 x (16.7 r) x error
  has no rate solution near 0.5 Hz for f = 1. Here f is the inhibitory conductance needed per unit of excitatory
  conductance, set by the driving forces; I have not measured it, and assume 0.5 to 13. In that case the rule would
  lag by more than 1 Hz and M1 would fail. That ignores the fixed feedback inhibition, which absorbed all of day 1, so
  it overstates the need. Prediction: uncertain; the smoke decides.
- Declared now, so it is not chosen after the fact: if the smoke fails as LAG (section 5.1), the only next step for
  the rule itself is one smoke with ETA_ALT = 0.3 nS, run only with the owner's yes. Arithmetic, for f = 1, error
  0.1 Hz at r 0.6 Hz: eta >= 0.0748 x 0.36 / (1.50 x 0.04 x 16.7 x 0.1) = 0.27 nS, rounded to 0.3.

### 3.4 Correction to my earlier review: decay bounds the mean drift if rates are held
- Earlier I wrote that with rates held at rho0 every pair still potentiates by +1.67 nS in 10 days, so the day-38
  projection would fail. That ignored arm A's decay over lived gaps (d5_check.py advance: w0 + (w - w0) exp(-gap /
  6 days)).
- Per lived day: growth 1.55e-3 nS/s (Ap x 0.5^2 x 0.125) x 95.2 learning s per day ((1077 - 125 probe s) / 10) =
  0.148 nS. Decay keeps exp(-1/6) = 0.846 of the excess per day.
- Equilibrium excess: 0.148 / (1 - 0.846) = 0.96 nS, so the mean is about 1.02 nS (8% of wmax). Day 10: 0.062 + 0.96
  x (1 - 0.846^10 = 0.81) = 0.84 nS. Day 38: about 1.02 nS.
- So if rates are held, the mean route to wmax is closed in arm A. The remaining route is correlated (clique)
  potentiation, which section 3.3 says is too fast for the rule. The declared weight-drift failure (section 5.3) is
  read through the wmax fraction and the cells above 100 Hz, and the mean is compared with this 1.02 nS figure.
- At equilibrium, g_E at 0.5 Hz = 800 x 0.5 x 0.01509 x 1.02 = 6.2 nS, against 0.37 nS on day 0. Inhibition must grow
  by about f x 5.8 nS, that is f x 3.9 nS per synapse: far below WMAX_I 100 nS for any f under 25.

## 4. Implementation spec (brian2, vendor/ca3net/model.py style)

Constants, added after the STDP block (model.py lines 131 to 136) and before NS is built (line 141), so they enter the
namespace the same way:

```python
# Vogels et al. 2011 homeostatic iSTDP at BC to PC (DEVIATIONS D5v; audits/2026-10-31_d5v_vogels_declaration.md)
TAU_ISTDP = 20.0 * ms        # ModelDB 143751 isp_brian.py l.28; SOM inhib_plasticity.m l.21; Auryn l.58
ETA_ISTDP = 1e-2             # nS per unit trace, isp_brian.py l.27 (weights in nS there and here)
RHO0_PC_HZ = 0.50            # Mizuseki 2012, CA3 RUN mean (Results, Fig. 1A)
ALPHA_ISTDP = 2.0 * RHO0_PC_HZ * 0.020   # = 0.020, alpha = 2 rho0 tau (isp_brian.py l.81)
WMAX_I = 100.0               # nS, isp_brian.py l.82 gmax
W_I_INIT = w_PC_I            # 0.65 nS, ca3net's fixed value: the start equals the control

ISTDP_MODEL = """
w_inh : 1
dApre_i/dt = -Apre_i/TAU_ISTDP : 1 (event-driven)
dApost_i/dt = -Apost_i/TAU_ISTDP : 1 (event-driven)
plast_i : 1 (shared)
"""
ISTDP_ON_PRE = ("Apre_i += 1.0\n"
                "w_inh = clip(w_inh + plast_i*ETA_ISTDP*(Apost_i - ALPHA_ISTDP), 0, WMAX_I)\n"
                "x_gaba_post += norm_PC_I*w_inh")
ISTDP_ON_POST = ("Apost_i += 1.0\n"
                 "w_inh = clip(w_inh + plast_i*ETA_ISTDP*Apre_i, 0, WMAX_I)")
```

In build(), one new keyword `istdp: bool = False`. Only the C_PC_I construction changes, in the same place and order:

```python
if istdp:
    C_PC_I = Synapses(BCs, PCs, ISTDP_MODEL, on_pre=ISTDP_ON_PRE, on_post=ISTDP_ON_POST,
                      delay=delay_PC_I, namespace=ns, name="C_PC_I")
    C_PC_I.connect(p=connection_prob_BC)
    C_PC_I.w_inh = W_I_INIT
    C_PC_I.plast_i = 0.0
else:
    ...  # the published line, unchanged
```

Declared semantics:
- **Order in on_pre:** trace, then weight, then conductance with the updated weight, as in the Brian2 example lines
  80 to 82. Auryn transmits first, then updates. The difference is one update of at most 2e-4 nS, negligible.
- **Timing:** the whole pre pathway runs at arrival, 1.1 ms after the BC spike, as in Auryn, where transmit and dw_pre
  share the delayed propagate_forward. The post pathway runs at the PC spike, with no delay. A 1.1 ms shift against a
  20 ms trace changes a pair update by exp(-1.1 / 20) = 0.95 at most, in a symmetric rule.
- **Clipping:** both updates are clipped to [0, WMAX_I], as in the Brian2 example.
- **Switch:** the arm runs only with `--istdp` on d5_check.py's arm mode. Check.plast(on) sets C_PC_E.plast and
  C_PC_I.plast_i together, so probes, the day-0 settle and the cue reads do not learn, and every learning window does.
  Day 0 is not rerun: it runs with plasticity off, where the two builds are the same rule. w_pp 0.1 nS is read from
  D5's day0.json.
- **Outputs:** results/d5v/ (never results/d5/). env.txt must record the git commit (F8). The control stays
  results/d5_cloud2/results/d5/arm_A.json.
- **No decay:** Check.advance leaves w_inh untouched.

Build checks before the smoke (pass or the smoke does not start):
- B1: with istdp on, the (i, j) arrays of C_PC_E, C_PC_I, C_BC_E, C_BC_I and C_PC_EC equal those of the control build
  (same seed 101, same call order).
- B2: 10 simulated s, plasticity off in both builds: total PC and BC spike counts equal to the control build's
  (expected bit-identical; any difference above 0.1% blocks the smoke and is reported).
- B3: a toy BC to PC pair with imposed spikes: pre alone gives -eta x alpha = -2.0e-4 nS; post 10 ms after pre gives
  +eta x exp(-0.5) = +6.07e-3 nS; pre 10 ms after post gives +6.07e-3 - 2.0e-4 = +5.87e-3 nS.

Report-only additions (no role in the verdict):
- **cue minus background**, per day: cue_mean - background_frac, and cue_min - background_frac, in points.
- **fraction of PCs above 100 Hz**, per day:
  1. in the no-cue read: PCs with >= 30 spikes in the 300 ms read, over 8,000;
  2. the maximum of the same over the 24 cue reads;
  3. in sleep: PCs with >= 2,000 spikes in the 20 s window.
  This needs cue() to return the counts, not only `tot > 0`.
- BC to PC weights: mean, max, a 20-bin histogram over [0, 100 nS], and the M6 counts (PCs with all BC weights at 0,
  and at WMAX_I).

## 5. Pre-declared outcomes

D5's rules are reused unchanged (plan 3.4 and 3.5, classify() in d5_check.py), with M6 now in force. Control values
(D5 arm A) for comparison:
- day 1: PC 0.523 Hz, BC 8.67 Hz, w mean 0.2195 nS, cue mean 17.88%, background 15.88%, so +2.00 points;
- day 2: PC 14.99 Hz, BC 232.9 Hz, cue 18.03% = background, so +0.00 points, with an 18% clique at 167 Hz;
- day 0: +1.20 points.

Predictions written before the run:
- P1: day 1 within 10% of the control's PC rate and w mean; BC to PC mean change under 0.05 nS.
- P2: day 2 either has no clique (rates held, cue minus background at least 1 point), or a clique ignites, its
  internal weights saturate, and iSTDP then quenches it (BC to PC weights onto those cells rise steeply; the
  above-100 Hz fraction is non-zero during the day).
- I do not predict which. M6 under 1% on both days.

### 5.1 Smoke (arm A, days 1 and 2): go or stop for the 10-day run
The 10-day run starts only if none of these holds:
- S1: any D5 RUNAWAY or SPARSEN limit broken on day 1 or 2: a cue above 30% or below 5%, PC day rate above 20 Hz, a
  1 s window above 50 Hz, BC above 60 Hz, or more than 20% of weights at wmax.
- S2: M6: more than 25% of PCs with all BC weights at a bound on day 2.
- S3: day-2 cue minus background (mean) below 0.5 points (day 0 had 1.2; the runaway control day 2 had 0.0). Below
  this there is no place signal for the 10 days to measure.
- S4: on day 2, 1% or more of PCs above 100 Hz in the no-cue read (80 cells; the control's clique was 1,442).
- S5: PC day rate above 1.5 Hz (3 x rho0) on day 2: the rule is not holding the target (at 1.5 Hz the 300 ms read
  gives 36%).
- S6: the 10-day wall time projected from the smoke's measured wall per simulated second is above 3 h (D5's
  INVALID iii).
- S7: any build check (B1 to B3) failed, or the commit is not recorded.

Labels for a stopped smoke, and the next step for each (all declared now):
- **LAG:** S1 or S5 with the BC to PC mean weight still rising and the bound counts under 1%. The rule acts but too
  slowly. Next: one smoke with ETA_ALT = 0.3 nS, owner's yes needed, nothing else changed.
- **CLIQUE:** S4 (with or without S1) and BC to PC weights onto the clique cells high. Excitatory saturation outran
  the homeostat (section 3.3). Next: heterosynaptic control, the pre-declared step (5.3); eta is not raised.
- **BOUND:** S2. Next: report to the owner; rho0 and WMAX_I are not retuned after the fact.
- **NO SIGNAL:** S3 alone, rates held. Next: report; the place signal is a property of the w_pp and MF drive (F3), not
  of this rule; the 10 days are not run.
- **INVALID:** S6 or S7. Next: fix provenance or build, rerun the same declaration, logged in TUNING_LOG.

### 5.2 The 10-day arm A
Same seeds, schedule, w_pp 0.1 nS, decay tau 6 lived days on PC to PC, and early stop as D5.
- **PASS:** every day 1 to 10: M1 (every cue 5 to 30%), M2 (PC 0.05 to 20 Hz, BC 1 to 60 Hz), M3 (no 1 s window
  above 50 Hz), M4 (no silent visit window), M5 (PC to PC weights in [0, 12.4 nS], at most 20% at wmax); M6 at most
  25% at a bound on day 10; no DRIFT projection (least squares days 4 to 10 to day 38: min and median cue inside 5 to
  30%, wmax fraction at most 20%, PC rate 0.05 to 20 Hz); D5's day 0 valid (it is).
- **RUNAWAY:** a cue above 30%, PC above 20 Hz, a 1 s window above 50 Hz, BC above 60 Hz, more than 20% of weights
  at wmax, or any of these projected to day 38. The arm may end early.
- **SPARSEN:** a cue below 5%; a projected minimum below 5% with a falling median; or a silent-cell fraction rising
  over days 4 to 10 with a falling median.
- **BOUND (M6 STOP):** more than 25% of PCs at a bound on day 10. Reported on every day.
- **DRIFT:** a projection outside its limit without a RUNAWAY or SPARSEN limit. Code verdict "NOT PASS".
- **INVALID:** S6 or S7 conditions, or day0.json or the commit missing.

Next step for each:
- PASS without the weight-drift flag: report; propose the integration gates (plan section 6) with this rule kept,
  and raise the per-cell rho0 question for DG (2.1).
- PASS with the flag (5.3): heterosynaptic control first; no integration before.
- RUNAWAY, CLIQUE type: heterosynaptic control.
- RUNAWAY, LAG type: ETA_ALT smoke (owner).
- SPARSEN or BOUND: report; the cause is the single target on cells that cannot reach it; next is the per-cell target
  or the bound rule, decided with the owner.
- DRIFT: heterosynaptic control.
- INVALID: rerun after the fix.

### 5.3 The declared excitatory weight-drift failure
- **Definition:** the D5 projection of the wmax fraction to day 38 above 20% (in the code it is DRIFT, and RUNAWAY
  by the projected-limit rule).
- **Reported alongside, with no threshold:**
  - the mean PC to PC weight against the rate-held equilibrium 1.02 nS (3.4); day 10 is predicted at 0.84 nS if rates
    are held;
  - whether the days 8 to 10 slope of the wmax fraction is below half its days 4 to 6 slope.
- A day-10 mean above 2 x 1.02 nS is reported as a warning: the drift is correlated, not background.
- Prediction: the flag fires only if cliques form (3.3, 3.4).
- **Next step if it fires:** heterosynaptic control of the excitatory weights, a separate design and declaration
  before any code:
  - Zenke, Agnes, Gerstner 2015, PMID 25897632;
  - Chistiakova 2014, PMID 24727248;
  - Royer and Pare 2003, PMID 12673250, which is not shown at CA3 to CA3 synapses.
  It runs with the Vogels rule kept, and is checked against D4b's sparsening.

## 6. Cost

Inputs:
- pilot.json: wall per simulated s 2.928 (schedule mix) and 3.0425 (continuous 1 s); components projection 1.1426 h
  for the 1077.09 simulated s of the 10 days, including 5,250 run calls at 0.158 s each.
- arm_A.json, day 1 measured: 389.46 wall s for 96.24 + 12.5 probe s = 108.74 simulated s, so 3.58 s/s.
- Note on the task's figures: sim_s_day excludes the probes. Day 1 is 96.24 s without probes (108.74 with them); day 2
  is 90.48 s without (102.98 with). The task's "96.2 + 103.0" mixes the two; I use 108.74 + 102.98 = 211.7 s.

Slowdown from the plastic BC to PC synapses (estimate; plan 3.6 per-event cost):
- pre updates: 150 BC x 8.67 Hz x 2,000 targets = 2.60 M per s; post updates: 8,000 x 0.5 Hz x 37.5 = 0.15 M per s;
  x 25 ns = 0.069 s per simulated s;
- 0.069 / 2.93 = +2.4%;
- at BC 60 Hz: 18 M per s x 25 ns = 0.45 s (+15%); at BC 233 Hz: 70 M per s, 1.75 s;
- RAM: 300,000 synapses x about 40 B = 12 MB.

| Item | Arithmetic | Wall | h | EUR at 0.2452/h |
|---|---|---|---|---|
| Smoke, pilot rate | 211.7 x 2.93 x 1.024 | 635 s | 0.176 | 0.043 |
| Smoke, measured day-1 rate | 211.7 x 3.58 x 1.024 | 776 s | 0.216 | 0.053 |
| Smoke, worst case (runaway day 2 as the control) | (389.5 + 1,580 + 103 x 1.75) x 1.0 | 2,150 s | 0.60 | 0.147 |
| 10 days, pilot rate | 1077.09 x 2.928 x 1.024 | 3,230 s | 0.897 | 0.220 |
| 10 days, measured day-1 rate | 1077.09 x 3.58 x 1.024 | 3,950 s | 1.097 | 0.269 |
| 10 days, components projection | 1.1426 h x 1.024 | 4,212 s | 1.170 | 0.287 |
| **Total expected (smoke + 10 days)** | 0.176 + 0.897 to 0.216 + 1.170 | | **1.07 to 1.39** | **0.26 to 0.34** |

The worst-case smoke uses the control's day 2: 1,969.6 - 389.5 = 1,580 wall s for 102.98 simulated s (15.3 s/s), plus
the iSTDP cost at BC 233 Hz. Not included: the Cython compile and build (about 1 min, pilot 0.57 + 0.51 s plus the
cache) and server setup and sync, which I did not find measured in the files I read. If the server bills per started
hour (unverified), keeping it up from the smoke into the 10-day run costs 2 h = 0.49 EUR. No API money.

## 7. Texts to freeze before any code (proposals)

> **DEVIATIONS.md, D5v (2026-10-31, before any D5v run; no recall score):** Vogels-type homeostatic inhibitory
> plasticity at BC to PC (Vogels, Sprekeler, Zenke, Clopath, Gerstner 2011, Science 334:1569, PMID 22075724; rule and
> values from the authors' code, ModelDB 143751: tau 20 ms, eta 1e-2 nS, alpha = 2 rho0 tau, clip [0, 100 nS]),
> rho0 0.50 Hz (Mizuseki et al. 2012, CA3 RUN mean), start 0.65 nS, no lived-time decay on these weights, learning off
> in probes. The only change against D5 arm A (seeds, w_pp 0.1 nS, schedule, decay, limits unchanged). M6 in force.
> Smoke (days 1 and 2) gates the 10-day arm A by audits/2026-10-31_d5v_vogels_declaration.md section 5.1. Report-only:
> cue minus background, PCs above 100 Hz, BC to PC weight statistics. Declared beforehand: excitatory weight-drift
> failure (section 5.3) with heterosynaptic control as the next step; LAG with ETA_ALT 0.3 nS (owner) as the only rule
> retune. The paper's text and SOM were not readable; values not verified there are marked in the declaration.

> **TUNING_LOG.md (2026-10-31, before any D5v run):** D5v declared (audit file above). Commit recorded before the
> smoke. Control: results/d5_cloud2/results/d5/arm_A.json. Predictions P1 and P2 as written. After this entry no
> constant changes.

## 8. Not verified, in one list
1. Vogels 2011 main text and SOM text (paywalled; the open repository copies were empty or unreachable). Rule form,
   tau and alpha are verified from the authors' code only.
2. The paper's eta and bounds for the network: the Brian and Auryn codes differ; the Brian values are used, and I do
   not claim they are the paper's.
3. The Auryn weight unit relative to nS.
4. The driving-force factor f in 3.3 (assumed 0.5 to 13; not measured).
5. That per-cell rho0 targets were used in any published work (2.1, item 3).
6. Server setup time and billing granularity (section 6).
