# Set 4 (CA3i to CA3, Vogels 2011 rule): literature check

Date: 2026-11-02. Scope: what published sources actually print about (1) the Vogels rule and where its fixed point sits, (2) how pre/post correlations and feedback inhibition move that fixed point, (3) Joseph and Turrigiano 2017, (4) Cannon and Miller 2017, (5) CA3 rates across days (Karlsson and Frank 2008), (6) hippocampal inhibitory synapse plasticity and inhibition growing over days.

Tags: VERIFIED (I read the full text), VERIFIED-ABSTRACT, VERIFIED-RECORD (identifiers only), NOT FOUND. Quotes are verbatim and under 15 words. Anything marked DERIVED is my own working, not a printed claim. No model changes are recommended here.

Sources and how I got them (all accessed 2026-11-02):
- PMC full text through NCBI efetch (db=pmc) for: Cannon and Miller 2017 (PMC5264207), Luz and Shamir 2012 (PMC3266879), Luz and Shamir 2014 (PMC4085044), Kleberg et al. 2014 (PMC4019846), Udakis et al. 2020 (PMC7467931), Vogels et al. 2013 review (PMC3714539), Chenkov et al. 2017 (PMC5305273). Joseph and Turrigiano 2017 (PMC5508258) and Karlsson and Frank 2008 (PMC2632980) have no XML body (publisher limit), so I read their PMC article web pages, which loaded with no bot check.
- Europe PMC fullTextXML for Festa, Cusseddu and Gjorgjieva bioRxiv preprint (PPR923544, version 5 per the XML).
- TU Berlin DepositOnce repository PDF for Sprekeler 2017 (accepted manuscript).
- PubMed abstracts for Vogels 2011, Hennequin 2017, Woodin 2003, Nitz and McNaughton 2004, Ruediger 2011, Donato 2013.
- Could not get: Vogels 2011 main text and supplement (science.org gave HTTP 403; the EPFL Infoscience record holds only a license file; publications.eng.cam.ac.uk did not respond). Hennequin 2017 full text (annualreviews.org gave HTTP 403; the Basel edoc record holds only a license file). I did not try to get around any block.

---

## 1. Vogels, Sprekeler, Zenke, Clopath, Gerstner 2011, Science 334:1569 (DOI 10.1126/science.1211095, PMID 22075724)

Status: main text and supplement NOT FOUND (blocked, see above). VERIFIED-ABSTRACT for the abstract. PubMed lists an erratum (Science 2012;336:802). I have not read what the erratum corrects.

Abstract (VERIFIED-ABSTRACT): "provides a homeostatic mechanism that leads to asynchronous irregular network states."

I could not read the rule or its derivation in the original. Two secondary sources print them, and I read both in full:

- Chenkov, Sprekeler, Kempter 2017, PLoS Comput Biol 13:e1005359 (PMC5305273), Methods, inhibitory plasticity (VERIFIED). Their restatement, in their notation: on a presynaptic spike of inhibitory neuron j, g_ij += eta (x_i minus alpha); on a postsynaptic spike of neuron i, g_ij += eta x_j; traces decay with tau_STDP = 20 ms. Quote: "the bias α = 2ρ0τSTDP is determined by the desired firing rate ρ0". They cite Vogels 2011 ([25]) for the rule. This matches set 4 as implemented.
- Festa, Cusseddu, Gjorgjieva, bioRxiv 10.1101/2024.10.12.618014 (Europe PMC PPR923544, v5), Results 2.1, Eq. 1 (VERIFIED). Mean-field drift, written in their notation: d<W>/dt = alpha_pre r_pre + alpha_post r_post + B r_pre r_post + Q, where B is the integral of the kernel L(tau) and Q is the integral of L(tau) C(tau), with C the pre/post covariance density. For the Vogels rule they print the fixed point as r_post approximately equal to minus alpha_pre / B, and say Q is dropped: "a large value of B simplifies the analysis by making covariance-based terms negligible".
- DERIVED (my own notation): for the Vogels rule, L(tau) = eta exp(-|tau|/tau_STDP), so B = 2 eta tau_STDP and alpha_pre = minus eta alpha. Then minus alpha_pre / B = alpha / (2 tau_STDP) = rho0. So the printed target rho0 is the fixed point with the covariance term set to zero. With Q included, the zero-drift rate is r_post* = rho0 minus Q / (B r_pre). A positive Q (correlations that land inside the potentiating window) puts the fixed point below rho0.

What Vogels 2011 itself says about correlations moving the steady-state rate: NOT FOUND, because I could not read the main text or supplement. Treat any claim about the supplement's assumptions as unverified until someone reads it.

## 2. Analyses of the rule (or close variants) with correlations or feedback inhibition

### 2a. Festa, Cusseddu, Gjorgjieva 2024 to 2026, bioRxiv (preprint, not peer reviewed), VERIFIED

This is the closest printed analysis to the set-4 hypothesis. They study a two-neuron E/I loop with plastic I to E and fixed E to I, in two cases: unidirectional (U, E to I weight zero) and mutual (M, strong E to I, which is feedback inhibition).
- Results 2.1, rate-dominated rule (the Vogels-type rule): "the rate-dominated rule shows minimal sensitivity to the presence of the mutual connection." Same section: "Minor deviations arise from the non-zero contribution of the Q term." The text does not give the direction or size of that deviation (Fig. 1E not inspected).
- Results 2.1, how feedback creates the correlation (this applies to their symmetric kernels): "the strong excitatory-to-inhibitory connection in the M configuration generates positively-correlated post-pre events." Next: "For the symmetric iSTDP, these events occur within the positive region of the kernel, leading to synaptic potentiation." They also print an opposing term: the I to E weight "generates a negative covariance density, localized instead in the pre-post region", which they call a negative feedback on w_inh.
- Results 2.1, covariance-dominated symmetric rule: "the final inhibitory weight becomes significantly stronger in the M configuration".
- Methods 4.3, size estimate: with B = 1, both cells Poisson at 10 Hz and half their spikes synchronous (Pearson 0.5), "Q is 20 times smaller than B r pre r post". Their argument that Q is small rests on these 10 Hz rates, and their target rate in Fig. 1 is "set to 25Hz".
- Introduction: the Vogels rule "tends to over-regulate rates in a homeostatic manner, producing narrow rate distributions".
- Direction, as printed: post-driven (feedback) correlations fall in the potentiating lobe of a symmetric kernel and push inhibition up. For the Vogels-type rule, at their rates, they call the resulting change from the target "minor" and do not give its sign in the text.
- DERIVED, not printed: the ratio Q / (B r_pre r_post) scales as (extra presynaptic spikes caused per postsynaptic spike) / (r_pre x 2 tau). With 2 tau = 0.04 s: r_pre = 10 Hz gives 0.4 in the denominator, and r_pre = 8.6 Hz gives 0.344. To first order the ratio does not depend on r_post. So the printed "20 times smaller" estimate does not carry over to set 4 without measuring the CA3 to CA3i spike-triggered covariance in the model. No printed source covers the set-4 regime (pyramidal 0.3 to 0.4 Hz, interneuron 8 to 14 Hz).

### 2b. Chenkov, Sprekeler, Kempter 2017, PLoS Comput Biol (PMC5305273), VERIFIED

Recurrent network with embedded assemblies, Vogels rule on I to E synapses, rho0 = 5 Hz.
- Results, Fig. 5D: "The firing rate deviates from the target rate of 5 spikes/sec mostly for high feedforward connectivity". Their explanation: "frequent replays that shape a stronger inhibitory input during the balancing". Then: "the inhibitory plasticity prevents the neurons from reaching high firing rates".
- Results, Fig. 6E: rates match the target near and below kappa = 1, but "for increasing connectivity p and increasing group size M, the firing rate deviates from the target".
- Direction, as printed: correlated assembly activity (replays) leads to stronger inhibition than the rate target alone would set. I did not read the figure values, so whether the rate ended up below 5 Hz is implied by the text but not quantified there.

### 2c. Kleberg, Fukai, Gilson 2014, Front Comput Neurosci 8:53 (PMC4019846), VERIFIED

Feedforward only (no feedback loop). Symmetric and anti-Hebbian iSTDP with correlated E and I inputs.
- Results: "Correlated inhibitory weights increase with both symmetric (Figure 2D, black curves) and anti-Hebbian iSTDP".
- Discussion, compared with Vogels: "the output neuron is dominated by strong inhibition after learning". Their stated reason: "our choice of inputs, which induces strong LTP via iSTDP."
- Caveat: their windows are set with total LTP larger than total LTD (Table 2: "total LTP exceeds total LTD"), which is not the Vogels rule. Direction, as printed: input correlations inside the LTP window drive inhibition above the level a rate balance would give.

### 2d. Luz and Shamir 2012, PLoS Comput Biol 8:e1002334 (PMC3266879), and 2014, PLoS One (PMC4085044), VERIFIED

Feedforward, temporally asymmetric Hebbian iSTDP, not the Vogels rule. Abstract 2012: "inhibitory Hebbian plasticity generates 'negative feedback' that balances excitation and inhibition". Results 2012: the deviation from exact balance "is expected to scale ... with the magnitude of the fluctuations". Neither paper analyses the Vogels target rate or post-driven (feedback) inhibition. They say nothing on the direction of a target shift.

### 2e. Sprekeler 2017, Curr Opin Neurobiol 43:198 (TU Berlin accepted manuscript), VERIFIED

- p. 199: "Low activity indicates an overshoot of inhibition (or a lack of excitation)". This is a qualitative description of the rate rule.
- p. 200: "the interaction of even a single form of synaptic plasticity with recurrent network dynamics is not fully understood". Also: "Steps towards a theory ... have so far only been taken in feed-forward networks". This is a printed statement of the gap: as of 2017, no theory covers the recurrent (feedback) case.

### 2f. Hennequin, Agnes, Vogels 2017, Annu Rev Neurosci 40:557 (PMID 28598717)

VERIFIED-ABSTRACT only (full text blocked, HTTP 403). The abstract says it reviews inhibitory plasticity "in shaping both feedforward and feedback control". I found nothing on the direction of a target-rate shift: NOT FOUND.

### 2g. Vogels et al. 2013, Front Neural Circuits 7:119 (PMC3714539), VERIFIED

Describes the 2011 rule qualitatively: "every presynaptic spike led to synaptic depression". Also: "the rule acts as a homeostatic mechanism in feed-forward (and also recurrent) networks". It has no fixed-point analysis with correlations.

## 3. Joseph and Turrigiano 2017, J Neurosci 37:6778 (PMC5508258, DOI 10.1523/JNEUROSCI.0618-17.2017), VERIFIED

Preparation: cultured rat neocortical pyramidal neurons, in vitro, with nuclear dominant-negative (dn) or constitutively active (ca) CaMKIV expressed in single cells.
- Results, Fig. 3: "we found no significant changes in inhibitory quantal events in neurons with altered CaMKIV signaling". The Fig. 3B legend gives mIPSC amplitude as dn n = 18, 21.4 ± 0.9 pA; ctrl n = 15, 21.6 ± 1 pA; ca n = 11, 21.6 ± 2 pA; ANOVA p = 1. Printed inconsistency: the Results text gives the ca value as "11.6 ± 2 pA" with the same p = 1, so the legend value 21.6 is probably correct. mIPSC frequency: dn 0.8, ctrl 1.0, ca 0.6 Hz, p = 0.6.
- Results, Fig. 5: firing rates moved cell-autonomously. dnCaMKIV raised spontaneous firing to about 260% of sister controls, and caCaMKIV lowered it to about 30%.
- Discussion: "inhibitory synaptic scaling is not induced by changes in firing of an individual postsynaptic neuron." And: "inhibitory scaling is mediated through an independent, possibly circuit-level mechanism." Abstract: "synaptic inhibition is unaffected by changes in firing or CaMKIV signaling in individual neurons."
- Discussion, other work: consistent with reports that "global suppression of firing efficiently induced inhibitory synaptic scaling" but single-cell suppression did not (Hartman et al. 2006, hippocampal neurons; Peng et al. 2010). The authors also name conflicting results: Xue et al. 2014 (cell-autonomous suppression reduced evoked inhibition) and Peng et al. 2010 (mIPSC frequency increased by postsynaptic firing).
- Summary: in this preparation, inhibitory scaling onto a pyramidal cell does not follow that cell's own firing. It appears to need network-wide activity change. The Introduction also names a cell's preferred firing rate "set point". Limits: cultured neocortex, not hippocampal CA3, and mIPSCs (quantal amplitude), not spike-timing iSTDP.

## 4. Cannon and Miller 2017, J Math Neurosci 7:1 (PMC5264207, DOI 10.1186/s13408-017-0043-7), VERIFIED

Model (Analysis, Definitions, in their notation): two slow controllers on one neuron, (tau_a/eps) da/dt = f_a(r_a) minus f_a(r), and the same for b with target r_b, where f_a and f_b are increasing. Averaging gives F_a(a,b) = f_a(r_a) minus <f_a(r)>.
- Preliminary Examples, constant input (x additive excitability with f_x(r) = r, g synaptic scaling with f_g(r) = r^2): when the targets differ, "there are no fixed points with g > 0". When r_g > r_x, "g increases and x decreases without bound"; when r_g < r_x, g goes to zero; "In control theory, this phenomenon is called 'wind-up.'" When the targets are equal: "the nullclines overlap perfectly, forming a line of fixed points". They also say this line "is destroyed by any perturbation to the target rates". Printed typo: the Fig. 1 caption gives the same values (r_x = 2.5, r_g = 3.5) for both panels A and B.
- Preliminary Examples, varying input: "Only linear functions f have the property that <f(r)> = f(<r>)". A fixed point is possible only if at least one controller is sensitive to var(r) as well as <r>.
- Theorem 1 (Analysis, Fixed Points): define K_a = f_a''(r_a)/f_a'(r_a), K_b likewise, and k = (K_a + K_b)/(K_a minus K_b minus K_a K_b (r_b minus r_a)). Where f_a'' and f_b'' are constant, the fixed points are exactly the states where the firing-rate mean equals mu* = (r_a + r_b)/2 + ((r_b minus r_a)/2) k and the variance equals nu* (printed closed form). Quote: "The fixed points of the averaged control system in this domain are exactly the points".
- Corollary 1: for small K|r_b minus r_a|, nu* ≈ 2 (r_b minus r_a)/(K_b minus K_a). The Discussion says the relative convexities "determine which target rate must be larger for a fixed point to exist".
- Theorem 2 (Fixed Point Stability, Eq. 10): assume each controller gives negative feedback (dF_a/da < 0, dF_b/db < 0). The fixed point is stable if (dmu/da dnu/db minus dmu/db dnu/da)(f_b''/f_b' minus f_a''/f_a', evaluated at mu*) > 0. Theorem 3 (Appendix 2, Eq. 20) extends this to non-constant f'' with a margin Delta >= 0.
- Remark 6: a single controller reaches only "a one-parameter family of values" in (mu, nu) space.
- DERIVED, not printed: the averaged Vogels drift is linear in r_post, so f'' = 0 and K = 0 for that controller. If a second controller on the same cell is also linear in r (K = 0), the stability factor in Eq. 10 is zero and Theorem 2 gives no stability. That pair matches their linear-mean case: wind-up when the targets differ, a line of fixed points when they are equal. Whether set 4's partner controllers are linear in r is a model fact I did not check.

## 5. Karlsson and Frank 2008, J Neurosci 28:14271 (PMC2632980, DOI 10.1523/JNEUROSCI.4261-08.2008), VERIFIED

Design: W-track alternation task, two tracks. Group 1: n = 4 rats, recorded from first exposure to track 1 (3 days), with track 2 introduced on day 4 in 3 of them. Group 2: n = 3 rats, 6 days on track 1 before recording. Total units: CA3 n = 984, CA1 n = 708 (Results, first paragraph). Interneurons were excluded: "Only a small number of putative inhibitory neurons were recorded".
- Fig. 3b legend: "There were no significant changes in CA3 rates across days."
- Results: CA3 "did not show a consistent decline in activity as the environments became more familiar (linear regression, both groups, N.S.)". Same-day comparisons across the two tracks: t(185) = 0.1 and t(612) = 1.54, both N.S.
- Results, pooled data: "population rates were flat, averaging ∼0.3 Hz across all exposure days". For comparison, CA1 was about 0.9 Hz in novel and about 0.4 Hz in familiar environments.
- Peak rates, Fig. 8b: "The peak rate distributions of CA3 neurons changed only slightly". KS early vs middle N.S., early vs late p < 0.05.
- Abstract: "CA1, but not CA3, produces twice as many spikes in novel compared with familiar environments."
- Limits: this is a null result (N.S. regressions) with no equivalence bound printed, and population averages pool all clustered principal cells. Measured against the set-4 observation (CA3 0.44 to 0.34 Hz over days 3 to 4): the printed CA3 population mean is about 0.3 Hz and flat across days. A 23% drop is a change that Karlsson and Frank did not observe, though they print no test of whether a drop that size could be excluded.

## 6. Inhibitory synapses onto hippocampal pyramidal cells

- Udakis, Pedrosa, Chamberlain, Clopath, Mellor 2020, Nat Commun 11:4395 (PMC7467931), VERIFIED. Mouse CA1 slices, optogenetic PV or SST input, pre stimulus paired with a burst of 4 postsynaptic spikes, 100 times at 5 Hz.
  - PV synapses: -60 ms (pre before post) gave iLTD, 95 ± 7% control vs 73 ± 7% test, n = 7. 0 ms gave iLTD, 106 ± 3% vs 72 ± 6%, n = 13. +60 ms gave none, 105 ± 6% vs 95 ± 8%, n = 8. Quote: "a pan-theta cycle iSTDP relationship incorporating iLTD but no iLTP".
  - SST synapses: iLTD at -60 ms, iLTP at 0 ms (104 ± 4% vs 130 ± 13%, n = 11), none at +60 ms.
  - Theta-burst stimulation: PV-iLTD 115 ± 14% vs 61 ± 8%, n = 6; SST-iLTP 87 ± 6% vs 139 ± 8%. Neither appeared when the cell was clamped at -60 mV.
  - The authors identify the PV inputs as mostly "PV basket cells and SST OLM cells". In their model, PV cells get "strong feedforward innervation" and "some feedback input from CA1 pyramidal neurons".
  - Sign relative to the Vogels rule: at PV (perisomatic, basket) synapses onto CA1 pyramidal cells, near-coincident pre/post activity gives depression, the opposite sign to the Vogels coincidence potentiation.
- Woodin, Ganguly, Poo 2003, Neuron 39:807 (PMID 12948447), VERIFIED-ABSTRACT. Hippocampal cultures and acute slices: postsynaptic spiking "within 20 ms before and after" GABAergic activation changed synaptic strength. Mechanism: a K+/Cl- cotransport decrease, "effectively reducing the strength of inhibition". So coincident timing again weakens inhibition, here through a shift in chloride (the GABA reversal potential).
- CA3-specific iSTDP onto CA3 pyramidal cells: NOT FOUND. My Europe PMC searches (titles and abstracts: CA3 with iLTP, iLTD, inhibitory synaptic plasticity) returned no paired-timing study at CA3i to CA3 pyramidal synapses.
- Inhibition growing over days of experience:
  - Ruediger et al. 2011, Nature 473:514 (PMID 21532590), VERIFIED-ABSTRACT. Learning raises the number of mossy-fibre filopodial synapses onto CA3 fast-spiking interneurons, described as "long-lasting and reversible increases" in feedforward inhibition connectivity. It "restricted the numbers of c-Fos-expressing postsynaptic neurons". This is feedforward (DG to CA3i), not feedback, and it measures structure and c-Fos, not pyramidal rates.
  - Donato, Rompani, Caroni 2013, Nature 504:272 (PMID 24336286; PubMed lists a 2025 erratum I have not read), VERIFIED-ABSTRACT. Hippocampal PV basket-cell network states change with experience. Maze learning gives a low-PV configuration during training, then a shift to high-PV "after learning completion".
  - Nitz and McNaughton 2004, J Neurophysiol 91:863 (PMID 14523073), VERIFIED-ABSTRACT. "Many CA1 interneurons exhibited large decreases in activity in the novel" environment compared with the familiar one. This is CA1, not CA3.
  - A study that measures both stable hippocampal pyramidal rates and rising inhibitory synaptic strength in the same animals over days: NOT FOUND.

---

## Synthesis

(a) Does printed theory support "feedback-driven correlations lower the effective target of the Vogels rule below rho0"?
Partly, as a direction. Not shown for the Vogels rule at set-4 rates.
- The printed fixed point rho0 = alpha/(2 tau) leaves out the covariance term (Festa et al., Results 2.1). It is not a law that holds under correlations. The derivation is reproduced in Chenkov 2017 and Festa et al.; the Vogels 2011 original and supplement were unreadable, so what they say about correlations is NOT FOUND.
- Direction: Festa et al. print that strong E to I feedback produces post-then-pre correlations, which under a symmetric kernel cause potentiation. They also print a pre-then-post negative covariance that pushes back. Kleberg 2014 (feedforward) and Chenkov 2017 (recurrent assemblies, Vogels rule) both print stronger-than-rate-target inhibition when activity is correlated.
- Size: for the Vogels-type (rate-dominated) rule, Festa et al. call the deviation "minor" and show it with 10 Hz Poisson arithmetic. No printed source covers 0.3 to 0.4 Hz pyramidal cells with 8 to 14 Hz feedback interneurons.
- Gap: Sprekeler 2017 prints that inhibitory-plasticity theory for recurrent (feedback) circuits did not exist yet. The one direct two-neuron analysis (Festa et al.) is an unreviewed preprint.
- So the hypothesis has a printed mechanism and a printed direction for symmetric kernels. That this mechanism explains about 5,600 cells at rate/r0 about 0.6 still gaining inhibition is not shown anywhere. The DERIVED scaling (the ratio rises as r_pre x 2 tau falls, and does not depend on r_post) says the CA3 to CA3i spike-triggered covariance would need to be measured in the model to test it.

(b) Does printed biology support CA3 rates staying flat over days of experience?
Yes, for the population mean in one rat dataset. Karlsson and Frank 2008: CA3 mean about 0.3 Hz, flat across days, regression N.S. (n = 7 rats, 984 CA3 units), with peak-rate distributions changing only slightly.
- Limits: it is a null result with no equivalence bound, and interneurons were not analysed, so it says nothing about CA3i rates.
- Inhibition across days: Ruediger 2011 (feedforward CA3i connectivity grows with learning), Donato 2013 (PV network state shifts after learning) and Nitz and McNaughton 2004 (CA1 interneurons fire less in novel environments) are abstract-level only. None reports CA3i to CA3 synaptic strength over days together with pyramidal rates. That pairing is NOT FOUND.
- The only measured hippocampal PV-to-pyramidal timing rule (Udakis 2020, CA1) gives iLTD for coincident and pre-before-post timing, the opposite sign to Vogels coincidence iLTP. Woodin 2003 also reports coincidence weakening inhibition. No CA3 paired-timing data was found.

(c) What Joseph and Turrigiano 2017 and Cannon and Miller 2017 imply for an inhibitory rate controller alongside other controllers with separate set points
- Joseph and Turrigiano 2017 (VERIFIED, cultured neocortex): excitatory scaling and intrinsic excitability move together through CaMKIV with the cell's own firing. Inhibitory quantal amplitude did not change when one cell's firing moved from about 30% to about 260% of control. They print that inhibitory scaling "is not induced by changes in firing of an individual postsynaptic neuron" and suggest a "possibly circuit-level mechanism". In this preparation, inhibitory scaling onto a pyramidal cell is not a cell-autonomous controller of that cell's own rate. That differs from a per-cell r0 Vogels rule as a homeostat. The data are mIPSCs in culture, not iSTDP in CA3, and the authors cite conflicting studies (Xue 2014, Peng 2010).
- Cannon and Miller 2017 (VERIFIED, theory, single cell): two integral controllers with different targets acting on the mean alone produce wind-up (no fixed point, one variable runs away or goes to zero). Equal targets give a fragile line of fixed points. A stable isolated fixed point needs the controllers to differ in curvature (K_a not equal to K_b) and to meet the Theorem 2 sign condition (Eq. 10); the fixed point then pins both mean and variance.
- DERIVED: the averaged Vogels drift is linear in r_post (K = 0). Next to another linear-in-rate controller with a different set point on the same cell, the Cannon and Miller wind-up and line-of-fixed-points results apply directly. Whether set 4's partners are linear is a model fact I did not check here.

Gaps to keep open:
1. Vogels 2011 main text, supplement and the 2012 erratum are unread.
2. Hennequin 2017 is unread (abstract only).
3. Festa et al. is an unreviewed preprint, and the direction and size of the rate-dominated deviation (their Fig. 1E) are not in the text.
4. No CA3i to CA3 timing-rule data was found.
5. No paired measurement over days of CA3 pyramidal rates and inhibitory synaptic strength was found.
6. Karlsson and Frank is a null result without an equivalence test.
