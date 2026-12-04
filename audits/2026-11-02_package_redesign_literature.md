# Stability package redesign: literature check

Date: 2026-11-02. Scope: published evidence for four redesign options of the CA3 homeostatic package (rbar sensor, per-cell r*, synaptic scaling S with factor H and tau_H 2 days, inhibitory controller O1 with tau_O1 1 day, hand-back, settling phase), plus how stable a per-cell set point is in biology.

Tags: VERIFIED (full text read), VERIFIED-ABSTRACT, VERIFIED-RECORD (identifiers only), NOT FOUND. Quotes are verbatim and under 15 words. Lines marked DERIVED are my own working, not printed claims. Lines marked JUDGEMENT compare a printed number with the model; they are not code recommendations. No model code changes are recommended.

Already verified this session and only cited here (see D:\PP\cell-place-memory-a0\audits\2026-11-02_set4_vogels_literature.md): Joseph and Turrigiano 2017 (full text), Cannon and Miller 2017 (full text, theorems), Karlsson and Frank 2008, Udakis 2020.

## Sources and access (all 2026-11-02)

- NCBI efetch db=pmc (JATS full text): Lakhani 2024 (PMC11391507), Mizuseki and Buzsaki 2013 (PMC3804159), Hengen 2016 (PMC4809041), Hengen 2013 (PMC3816084), Slomowitz 2015 (PMC4311497), O'Leary 2014 (PMC4109293), Styr 2019 (PMC6559804), Torrado Pacheco 2021 (PMC7864886), Watson 2016 (PMC4873379), Zenke Hennequin Gerstner 2013 (PMC3828150), Harnack 2015 (PMC4495932), Gjorgjieva Drion Marder 2016 (PMC4860045), Zenke Agnes Gerstner 2015 (PMC4411307), Goold and Nicoll 2010 (PMC3111089), Ma 2019 (PMC6934140), Xue 2014 (PMC4117808, XML held Methods and Extended Data only).
- PMC article web pages (loaded with no bot check) for papers whose XML had no body: Liu 1998 (PMC6793093), Peng 2010 (PMC6634825), Kilman 2002 (PMC6757564), Xue 2014 main text (PMC4117808), Keck 2017 (PMC5247590).
- PubMed abstracts: Ibata 2008, Hartman 2006, Zenke Gerstner Ganguli 2017, Mankin 2012, Thiagarajan 2005.
- Search and identifiers: Europe PMC REST search, Semantic Scholar paper lookup (DOI only), bioRxiv details API.
- Blocked, not bypassed: jneurosci.org (Cloudflare check), the PMC PDF route for Liu 1998 (proof-of-work page), Europe PMC PDF render (HTTP 403), cell.com PDF for Ibata 2008 (HTTP 403), Elsevier API (metadata only), bioRxiv source XML for Zenke 2017 (HTTP 429 rate limit). Hartman 2006 is closed access. No email or personal data was sent to any service.

---

## 1. Lakhani et al. 2024 ("fast in-event rate controller")

Lakhani A, Gonzalez-Islas C, Sabra Z, Au Yong N, Wenner P. "Homeostatic Regulation of Spike Rate within Bursts in Two Distinct Preparations." eNeuro 2024, DOI 10.1523/ENEURO.0259-24.2024, PMID 39160070, PMC11391507. VERIFIED.

What it is: an experimental paper, not a model. Mouse cortical cultures on MEAs (14 to 20 DIV, 20 uM bicuculline or 5 uM gabazine) and isolated embryonic chick spinal cord (10 uM gabazine). The regulated variable they identify is spike rate within a burst (SRWB): spikes inside bursts divided by summed burst duration (Methods).

- What is controlled. Abstract: SRWB "increased after receptor block in both the spinal cord preparation and cortical cultures and then returned to baseline within hours." Overall spike rate, burst frequency and burst duration did not recover reliably (Results, homeostatic index figure; Discussion: "homeostatic recovery of these other features was either weak").
- Time scale, cultures. Results: the SRWB rise "persisted to some extent until approximately the 6th hour". The first 3 h differ from control, the 6 h and 24 h points do not. Discussion: one culture recovered "within ∼3 h", another stayed up for 9 h.
- Time scale, spinal cord. SRWB rose in the first 30 min and was back near control after that (Results, 30 min bins over 3 h). Calcium transients per episode in 30 motoneurons (3 cords) rose within 30 min, then "more slowly was reduced toward baseline values over the next 2 h".
- Single cells. 11 of 12 sorted units rose and then fell back over 24 h; 2 of 12 went "below 50% of their original levels" (Results).
- Sensor. Not identified. Discussion: "It remains unclear how the increase in SRWB is sensed". The proposed sensor is an "increased calcium transient" that could trigger calcium cascades (hypothesis only).
- Effector. Not identified. Discussion proposes a depolarized resting potential (about 10 mV, 1 to 2 h after block, from earlier work) leading toward depolarizing block, or "rapid activity-dependent changes in intrinsic cellular excitability, such as K+ channel current densities".
- Earlier result restated in the Introduction: after AMPA receptor block (CNQX) in cortical cultures, "homeostatic recovery of the spike rates did not occur within 24 h".
- Printed counts: 9 bicuculline cultures and 3 gabazine cultures (Extended Data legends); in 4 of 5 spinal cords SRWB rose and then recovered (Discussion).

Against the owner note: the paper describes homeostatic control of an in-event statistic (rate inside bursts), recovering over hours (about 3 to 9 h in culture, under 1 h to 2 h in spinal cord). It does not describe a controller acting within a single event, and it does not identify the sensor or effector. "Fast" here means hours, against days for mean-rate homeostasis in vivo.

## 2. Stable per-cell set point

### 2a. Hengen et al. 2016, Cell 165:180 (DOI 10.1016/j.cell.2016.01.046, PMC4809041). VERIFIED.

Rat V1 monocular cortex, juvenile (MD from about P26), continuous recordings for 9 days, regular-spiking units (RSUs, "~90% pyramidal").
- Return to own baseline. Introduction: FRs "return precisely to the neuron's own baseline despite continued deprivation". Results, "Neocortical Neurons Have an Individual FR Set-Point": deprived neurons "returned to within (on average) ~15% of their baseline, measured 6 days earlier". Control neurons over the same 6 days were similar ("deprived not different from control, p = 0.72"). n = 35 control neurons (5 animals) and 44 deprived (6 animals).
- Time course. Firing "dropped by ~60% by the end of MD2" and returned to baseline by MD5 to 6 (Results). So about 3 to 4 days from nadir to baseline.
- Rank order. Deprived neurons changed rank more than controls in early MD (p < 0.003); by late MD "not different from control (p = 0.99)".
- Stability with no perturbation. Under control conditions average FRs "remained remarkably stable throughout these long recordings" (9 days). Rates spanned 0.02 Hz to 20 Hz.
- State. The mean (set point) FR is "largely independent of behavioral state" (wake versus sleep near the unity line; NREM versus REM more variable).
- Gating. Upward FR homeostasis occurred only in active wake, "turned off and on in a matter of minutes"; Discussion notes about 10 minutes as the onset scale.
- How set points are built: Discussion calls this an open question ("how these set points are constructed at the cellular level"). It proposes cell-autonomous mechanisms such as synaptic scaling as the simplest explanation.

### 2b. Hengen et al. 2013, Neuron 80:335 (DOI 10.1016/j.neuron.2013.08.038, PMC3816084). VERIFIED.

- RSU ensemble rate fell to "~60% of baseline" on MD2, rebounded over MD3 to 4, and was indistinguishable from baseline by MD5 to 6. Mean rate on MD6 was "~9% higher" than baseline, "within the range of variation in the control hemisphere" (p = 0.98).
- Control hemisphere: "remarkable stability over the entire 9 days" (ANOVA p = 0.98, n = 5 animals).
- Fast-spiking interneurons (pFS) were faster: "pFS firing dropped by ~33% on MD1", ISI distributions back to baseline by MD2 (KS p = 0.62). So interneuron rate homeostasis completed in about 1 day, versus about 3 to 4 days for RSUs.
- mEPSC amplitude onto L2/3 pyramidal cells fell on MD2 and was above baseline by MD6 (excitatory scaling tracks the firing rebound).

### 2c. Torrado Pacheco et al. 2021, Neuron 109:530 (DOI 10.1016/j.neuron.2020.11.001, PMC7864886). VERIFIED.

- Downward homeostasis after eye reopening: firing "roughly doubled on ER2 (114% ± 23% change from MD4)", and by ER4 the change was "2% ± 13%", close to control neurons (10% ± 18%).
- Each neuron "returns close to its initial baseline rate"; 30 of 36 neurons rose by more than 1 SD and came back.
- Time course: upward and downward FRH "both unfold slowly over ~2 days". Downward FRH happens during sleep, upward during wake.

### 2d. Mizuseki and Buzsaki 2013, Cell Rep 4:1010 (DOI 10.1016/j.celrep.2013.07.039, PMC3804159). VERIFIED.

Log firing rate correlations of individual principal cells across states (Results, "Firing rate correlations across brain states and testing conditions"; Ps < 0.00001):
- SWS vs REM: CA1 0.78, CA3 0.82, DG 0.67, EC2 0.89, EC3 0.87, EC5 0.67.
- SWS vs RUN: CA1 0.57, CA3 0.65, DG 0.74, EC2 0.23, EC3 0.28, EC5 0.33.
- REM vs RUN: CA1 0.49, CA3 0.60, DG 0.82.
- RUN vs IMM (immobility): CA1 0.90, CA3 0.89, DG 0.88.
- Maze A vs maze B: CA1 0.65, CA3 0.59 (linear rates: CA1 0.59, CA3 0.26).
- Familiar vs novel RUN (CA1): 0.68 log, 0.32 linear (4 sessions).
- SWS before a novel maze vs RUN in it: CA1 0.46, CA3 0.59.
- Conclusion printed: the firing rate of an individual neuron is "relatively 'fixed'". Discussion: environment-induced changes are "superimposed on relatively stable discharge rates of individual neurons."
- Limit: these are within-session comparisons (hours), not across days. Slow cells vary most ("many of the slow firing neurons during SWS became silent during RUN").

### 2e. Slomowitz et al. 2015, eLife 4:e04378 (DOI 10.7554/eLife.04378, PMC4311497). VERIFIED.

Rat hippocampal cultures on MEAs, 2 days of 10 uM baclofen.
- Network level: firing fell to 1.2 ± 0.4% of baseline, then recovered to "57 ± 8% and 103 ± 14% of baseline after 1 and 2 days". Control networks drifted similarly (113 ± 9% after 2 days).
- Single-unit level, control conditions (2 days, no drug): Spearman r = 0.8 between baseline and day-2 rates (n = 490), yet "Only 23 ± 3% of units remained significantly unchanged". After baclofen only 11 ± 2% returned to baseline.
- Calcium imaging: 46% of neurons returned to baseline (Discussion).
- Interpretation printed: precision is higher at the population than the single-unit level, which "challenge cell-autonomous theory of network homeostasis" (Abstract).
- Limit: in vitro. Hengen 2016 explicitly contrasts its in vivo result with this ("in contrast to what has been reported in culture").

### 2f. Other evidence on stability over days

- Karlsson and Frank 2008 (cited, already verified): CA3 population mean about 0.3 Hz, flat across exposure days.
- Mankin et al. 2012, PNAS 109:19462 (PMC3511087, XML had no body). VERIFIED-ABSTRACT: CA3 firing patterns "are highly reproducible, irrespective of the time interval" (hours to days), unlike CA1. This is about population patterns, not a per-cell rate number.
- Watson et al. 2016, Neuron 90:839 (PMC4873379). VERIFIED (Abstract and Results read). Frontal cortex: NREM sleep "reduced the activity of high firing rate neurons" and raised slow ones; "The net result of sleep was to homogenize the firing rate distribution." So per-cell rates do move within sleep episodes (hours), toward the middle of the distribution.

## 3. Do set points drift or get re-set, and how are they established?

- Styr et al. 2019, Neuron 102:1009 (DOI 10.1016/j.neuron.2019.03.045, PMC6559804). VERIFIED. Hippocampal cultures and in vivo CA1. The DHODH inhibitor teriflunomide lowered mean rate to 43.28% ± 5.13% of baseline (5.43 to 2.46 Hz), stable over 2 days with "No sign of homeostatic compensation". A later baclofen or TBOA perturbation was compensated over about 2 days, but back to "the new, lower steady-state level". Discussion: "activity set points and homeostatic compensatory mechanisms are separately regulated", and set points are "tunable". The set point is a network (MEA) quantity here, set by mitochondrial Ca2+ buffering and spare respiratory capacity.
- O'Leary et al. 2014, Neuron 82:809 (PMC4109293). VERIFIED (model). The target is fixed by molecular rate constants, not measured from activity: "Catgt = βT/αT" (Results, Integral Control). The controller integrates error: T is proportional to the integral of ([Ca2+] minus Catgt).
- Hengen 2016 Discussion (above): how per-cell set points are built is printed as an open question.
- Development: Hengen 2013, 2016 and Torrado Pacheco 2021 all record juvenile rats (about P24 to P35) during the visual critical period, and still see per-cell return over 6 days. I found no printed study that measures a per-cell set point being set or re-set during learning or novelty in vivo. NOT FOUND.
- Novelty: Karlsson and Frank 2008 (cited) found CA1 about twice as active in novel environments, CA3 not. Mizuseki 2013 found per-cell rank preserved from familiar to novel (CA1 r = 0.68). Neither reports a set point re-set.
- Keck et al. 2017, Phil Trans R Soc B 372:20160158 (PMC5247590). VERIFIED (web page). A review: "adjusting the firing rate set point too quickly would minimize the range" of rates used for coding. It names the spatial scale of set points (cell, dendrite, network) as an open question.

JUDGEMENT on settling: printed biology gives no mechanism in which a cell sets its own r* by averaging its own recent rate. The printed mechanisms set the target through fixed molecular parameters (O'Leary) or metabolic state (Styr). In both, the set point stays still while compensation runs.

## 4. Calcium sensors

- Liu, Golowasch, Marder, Abbott 1998, J Neurosci 18:2309 (DOI 10.1523/JNEUROSCI.18-07-02309.1998, PMC6793093). VERIFIED (PMC web page; PDF blocked). Three Ca2+ sensors, fast (F), slow (S) and DC (D). Each is a product of activation and inactivation gates driven by the total Ca2+ current (Eqs. 4 to 7). Table 2 time constants:
  - F: tau_M 0.5 ms, tau_H 1.5 ms (Z_M 14.2, Z_H 9.8).
  - S: tau_M 50 ms, tau_H 60 ms (Z_M 7.2, Z_H 2.8).
  - D: tau_M 500 ms, no inactivation (Z_M 3).
  - Gains: G_F = 10, G_S = 3, G_D = 1.
  - Regulation (Eq. 3): tau dg_i/dt = [A_i (Fbar minus F) + B_i (Sbar minus S) + C_i (Dbar minus D)] g_i. The coupling signs (A, B, C) are in the table after Eq. 3: F couples to Na and Kd; S couples to CaS, CaT, H (positive) and Kd, KCa, A (negative); D couples to KCa, A (negative) and H (positive).
  - What each drives: the fast sensor "registers Ca 2+ entry over single action potentials" and is tied to the spiking conductances. The slow sensor tracks slow-wave oscillations and is tied to burst currents. The DC sensor "monitors and regulates the long-term average membrane potential".
  - Regulation time: tau = 5 s in the simulations, while the authors say it is likely "on the order of hours or days". The model is insensitive to tau as long as tau ≥ 5 s.
  - Why several sensors: average [Ca2+] alone "cannot distinguish different patterns of activity"; the sensors' nonlinearity keeps the time-scale differences from being "washed out by temporal averaging".
  - Success: target pattern reached about 90% of the time. 5% of runs wandered and 5% grew without bound: "even with three sensors the model is not completely stable."
- O'Leary et al. 2014 (above). VERIFIED. Uses a single Ca2+ sensor: "only requires a single Ca2+ sensor". It says the Liu model "used three sensors with different timescales to promote bursting behavior" and that more sensors are "not necessary". Equations (Experimental Procedures): tau_g dg_i/dt = m_i minus g_i, tau_i dm_i/dt = [Ca2+] minus Catgt. Steady-state conductance ratios follow the time constants: g_i/g_j ≈ tau_j/tau_i. Two regulators with different targets give windup: "error will accumulate without bound in the other controller". Printed remedy: "a single master regulator pathway is preferable". The paper prints no numeric time constants (they are in the Supplement, not read).
- Ibata, Sun, Turrigiano 2008, Neuron 57:819 (DOI 10.1016/j.neuron.2008.02.031). VERIFIED-ABSTRACT (full text blocked). Scaling is "rapidly induced by block of postsynaptic firing" in single neurons, not by local synaptic block. Chain: "a drop in somatic calcium influx, reduced activation of CaMKIV, and an increase in transcription." The induction time is not in the abstract: NOT FOUND (I could not read the number in the full text).
- Goold and Nicoll 2010, Neuron 68:512 (DOI 10.1016/j.neuron.2010.09.020, PMC3111089). VERIFIED. CA1 pyramidal cells in organotypic slices, single-cell ChR2 excitation (50 ms pulses at 3 Hz). No depression after 12 h. After 24 h, AMPAR ratio 0.48 ± 0.05 (n = 37) and NMDAR 0.40 ± 0.07 (n = 27) of neighbours. Blocked by nifedipine (L-type Ca2+ channels) and by STO-609 (CaMKK); CaMK4 involved. After the 24 h of light, responses recovered after 4 to 7 days (Results; paraphrased, the printed range uses a dash). This is cell-autonomous downward scaling in hippocampus driven by somatic Ca2+ entry.
- Thiagarajan, Lindskog, Tsien 2005, Neuron 47:725. VERIFIED-ABSTRACT. Hippocampal neurons: AMPAR blockade acts "through loss of Ca2+ entry through L-type Ca2+ channels".
- Joseph and Turrigiano 2017 (cited): CaMKIV controls excitatory scaling and intrinsic excitability together; inhibitory quantal amplitude does not follow single-cell CaMKIV or firing.
- Lakhani 2024 (above): calcium proposed as the SRWB sensor, not shown.
- A calcium sensor for inhibitory homeostasis onto pyramidal cells: NOT FOUND. The printed sensors for inhibitory change are postsynaptic spiking with retrograde BDNF (Peng 2010) or network activity (Hartman 2006).

## 5. Circuit-level versus cell-autonomous inhibitory homeostasis

- Hartman, Pal, Burrone, Murthy 2006, Nat Neurosci 9:642 (DOI 10.1038/nn1677). VERIFIED-ABSTRACT (closed). Hippocampal cultures: global spike block reduced GABAergic terminal density and mIPSC frequency and amplitude. Later in development, mIPSC amplitude fell with no change in density. "hyperpolarizing or abolishing spike activity in single neurons did not alter GABAergic synaptic inputs." Conclusion: GABAergic synapses "are regulated by the level of activity in surrounding neurons." Not cell-autonomous (downward direction).
- Peng et al. 2010, J Neurosci 30:16220 (PMC6634825). VERIFIED (web page). Hippocampal cultures, raised activity (20 uM bicuculline). mIPSC amplitude normalized: 1.11 ± 0.05 at 2 h (p = 0.14), 1.21 ± 0.04 at 4 h, 1.28 ± 0.06 at 12 h. Frequency: 1.35 at 2 h (n.s.), 2.52 at 4 h, 2.50 at 12 h. This came "before detectable change at excitatory synapses" (Abstract). The rise was blocked by Kir2.1 in the recorded cell. Single-cell TRPV1 activation (0.27 to 0.95 Hz firing) raised mIPSC amplitude from 15.98 ± 0.61 to 20.34 ± 1.04 pA, while untransfected neighbours stayed at 16.09 ± 0.61 pA. Mechanism: postsynaptic BDNF, retrograde. Printed asymmetry (Discussion): spiking cell-autonomously drives "upregulation of mIPSCs following activity elevation", but is "not sufficient for the downregulation of mIPSCs following activity blockade", which "requires change in the firing activity of multiple neurons". Also in vivo: kainate raised mIPSC amplitude and frequency in CA1 pyramidal cells.
- Kilman, van Rossum, Turrigiano 2002, J Neurosci 22:1328 (PMC6757564). VERIFIED (web page). Cultured visual cortical pyramidal neurons, network-wide TTX for 2 days. mIPSC amplitude fell (one data set: control -44.5 ± 4.7 pA, TTX -29.9 ± 4.9 pA). Frequency fell from 0.32 to 0.17 Hz. The fall was multiplicative: rank-order fit r = 0.99, slope 0.46, intercept 7.5. Synaptic sites with detectable GABAA receptors fell by about 50% (Abstract). Network-wide manipulation only, so it does not say whether the effect is cell-autonomous.
- Xue, Atallah, Scanziani 2014, Nature 511:596 (DOI 10.1038/nature13321, PMC4117808). VERIFIED (web page main text plus XML Methods). Mouse V1 L2/3: E/I ratios are equalized across pyramidal cells through PV (not SOM) inhibition. Matching comes from "independent adjustment of synapses originating from the same PV cell" onto different targets. Single-cell manipulations, results printed in figure legends:
  - Kir2.1 (lower excitability): L4-evoked IPSCs "27% of those in control neurons" (n = 18, P = 0.0003); E/I ratio 3-fold (P = 0.004); EPSCs unchanged (P = 0.8).
  - mNaChBac (higher excitability): PV IPSCs 2.7-fold (chronic, n = 18) and 2.2-fold (acute, n = 24) of control.
  - Acute expression lasted "approximately one week starting around" P12 to P14 (Results).
  - Unitary PV connections onto neighbouring control cells were unchanged, "indicating a cell-autonomous effect". This is cell-autonomous in vivo, both directions, on a time scale of about a week.
- Joseph and Turrigiano 2017 (cited): no change in inhibitory quantal amplitude with single-cell CaMKIV or firing changes (culture). Its Discussion lists the conflict with Xue 2014 and Peng 2010.
- Hengen 2013 and Ma 2019 (interneuron rates). Ma, Turrigiano, Wessel, Hengen 2019, Neuron 104:655 (PMC6934140). VERIFIED. "inhibitory neurons exhibit suppression and homeostatic recovery 24 h prior to excitatory neurons". Criticality recovered at 48 h, and RSU rate homeostasis lagged it "by >32 h". In their model, homeostatic mechanisms in excitatory neurons are needed for stable FRs, while those in inhibitory neurons "establish network interaction magnitude and activity covariance".
- O'Leary 2014 Discussion: in a network of self-regulating cells, it is "no longer sensible to label compensatory mechanisms" as cell-autonomous or not, from perturbation responses alone.

Summary of section 5: the evidence splits. In culture, inhibition goes down only when the network goes quiet (Hartman 2006, Joseph and Turrigiano 2017; Kilman 2002 is network-wide). Inhibition goes up cell-autonomously when the cell fires more (Peng 2010, within 4 h). In vivo V1, PV inhibition onto each pyramidal cell follows that cell's own excitability in both directions over about a week (Xue 2014). No CA3 data was found. NOT FOUND for CA3.

## 6. Controllers on different statistics or time scales

- Cannon and Miller 2017 (cited): two mean-only controllers with different targets give windup; equal targets give a fragile line of fixed points. A stable isolated fixed point needs different curvatures and the Theorem 2 sign condition; it then fixes both mean and variance.
- O'Leary 2014 (above): the same windup result for two Ca2+-integrating regulators with different targets. Printed remedy: one master regulator. With several distinct signals, separate targets are possible, but "windup can still occur" if the signals cannot all be satisfied together.
- Liu 1998 (above): several sensors on different statistics (band-passed Ca2+ current) can work together, with targets Fbar, Sbar, Dbar and one shared slow tau. 10% of runs still failed.
- Zenke, Hennequin, Gerstner 2013, PLoS Comput Biol 9:e1003330 (PMC3828150). VERIFIED. Recurrent spiking network with triplet STDP: homeostasis "has to detect rate changes on a timescale of seconds to minutes". Stability needs "the ratio between the timescales of homeostasis and plasticity" below a critical value set by the network. The numeric critical time constants are in MathML or inline images that I could not extract: NOT FOUND as numbers (text says the background rate in that example is 3 Hz).
- Zenke, Gerstner, Ganguli 2017, Curr Opin Neurobiol 43:166 (DOI 10.1016/j.conb.2017.03.015). VERIFIED-ABSTRACT (journal closed; bioRxiv 10.1101/116400 rate-limited). Slow homeostasis "is insufficient to prevent instabilities originating from Hebbian plasticity". It proposes "additional rapid compensatory processes" on short time scales.
- Zenke, Agnes, Gerstner 2015, Nat Commun 6:6922 (PMC4411307). VERIFIED. Stability from rapid non-Hebbian terms acting "on the same timescale" as STDP (seconds): transmitter-induced potentiation at low rates, and heterosynaptic depression at high rates. The heterosynaptic term uses a fourth power of postsynaptic activity, acting "as a burst detector". Homeostasis and consolidation act on much longer time scales. This pairs controllers with different curvatures: one linear in presynaptic activity, one quartic in postsynaptic activity.
- Harnack, Pelko, Chaillet, Chitour, van Rossum 2015, PLoS Comput Biol 11:e1004357 (PMC4495932). VERIFIED.
  - Single neuron with a cascade homeostat (tau1, tau2, tau3): stable without oscillation when tau3 > tau3_0 = alpha tau1 tau2 / (tau1 + tau2), where alpha is the f-I slope at the set point.
  - Network with largest eigenvalue w_m: tau3_crit = alpha / (1 minus w_m) [tau1 tau2 / (tau1 + (1 minus w_m) tau2)].
  - "The stronger the network recurrence, the slower the homeostasis has to be."
  - Homeostasis that is stable in single neurons "can destabilize activity in otherwise stable recurrent networks".
  - Extra stages in the feedback cascade "further destabilizes activity".
  - Random heterogeneity of time constants "does not robustly lead to increased stability".
- Gjorgjieva, Drion, Marder 2016, Curr Opin Neurobiol 37:44 (PMC4860045). VERIFIED. A review of multiple time scales in channels and synapses. It does not state conditions for combining homeostatic controllers: NOT FOUND for that question.
- Biology of split statistics: Ma 2019 (inhibitory homeostasis sets covariance, excitatory sets rate, about 24 to 32 h apart). Lakhani 2024 (within-burst rate is regulated in hours while overall rate is not).

DERIVED (my notation, from Harnack): the common-mode eigenmode of the network sees an effective loop gain reduced by network compensation. A measured common-mode gain of 0.15 of single-cell gain means the common-mode loop is about 6.7 times weaker (1 / 0.15) than the single-cell loop. In linear control terms the common-mode correction is then about 6.7 times slower for the same controller rate. This is my working, not a printed number.

---

## Synthesis

### Option A: a separate fast in-event controller

Supported:
- Lakhani 2024 shows that an in-event statistic (spike rate within bursts) is homeostatically restored while the overall rate is not.
- Zenke 2013, 2015 and 2017 argue in theory that a fast compensatory process (seconds to minutes) is needed next to slow homeostasis.
- Zenke 2015 gives a working form: a heterosynaptic term, quartic in postsynaptic activity, on the plasticity time scale.

Printed time scales usable as parameters:
- SRWB recovery: about 3 to 9 h in cortical culture; under 1 h, with calcium transients falling over about 2 h, in chick spinal cord (Lakhani).
- Fast-homeostasis requirement in theory: seconds to minutes (Zenke 2013; exact critical values not extracted).
- Upward FRH gating in vivo switches within about 10 min (Hengen 2016).

Gaps:
- Lakhani does not identify the sensor or effector and gives no hippocampal or in vivo data.
- No printed controller acts within a single event in pyramidal cells.
- The Zenke fast terms act on excitatory synapses, not on inhibition.

### Option B: circuit-level inhibitory homeostasis

Supported, but direction-dependent and preparation-dependent:
- Downward inhibitory scaling follows network activity, not the single cell, in culture (Hartman 2006; Joseph and Turrigiano 2017).
- Upward inhibitory change follows the single cell's own spiking within 4 h (Peng 2010: amplitude 1.21 at 4 h, 1.28 at 12 h; frequency about 2.5-fold).
- In vivo V1 PV inhibition is matched per cell, both ways, over about a week (Xue 2014: 27% with Kir2.1, 2.2 to 2.7-fold with NaChBac).
- Interneuron rate homeostasis is about 1 day ahead of pyramidal homeostasis (Hengen 2013: pFS down about 33% on MD1, back by MD2; Ma 2019: 24 h ahead).
- Harnack 2015 shows that network recurrence demands slower homeostasis, consistent with the measured weak common-mode gain.

Gaps:
- No CA3 data.
- Kilman 2002 is network-wide only.
- Hartman 2006 is abstract-only here.
- No printed sensor for the network signal.

### Option C: controllers on different statistics or curvatures

Supported:
- Theory is consistent across sources. Cannon and Miller 2017 and O'Leary 2014 both print windup for mean-only controllers with different targets.
- Cannon and Miller give the curvature and sign conditions for a stable joint fixed point that fixes mean and variance.
- Liu 1998 runs three sensors on different band-passed statistics with separate targets and one slow tau. Even then 10% of runs failed.
- O'Leary prints that a single master regulator is preferable. This cuts against simply giving O1 and S separate rate set points on the same sensor.
- Biology splits roles: inhibitory homeostasis sets covariance or criticality and excitatory homeostasis sets rate, with 24 to 32 h between them (Ma 2019).

Usable numbers:
- Liu sensor tau: 0.5/1.5 ms, 50/60 ms, 500 ms.
- Harnack stability bounds (formulas above).
- Ma: criticality recovers by 48 h; rate lags by more than 32 h.

Gaps:
- No printed analysis for a Vogels-type multiplicative inhibitory controller next to multiplicative excitatory scaling.
- Zenke 2013 critical values were not extracted.

### Option D: calcium sensors

Supported for excitatory scaling:
- Somatic Ca2+, L-type channels and CaMKK/CaMKIV, cell-autonomous (Ibata 2008, abstract; Goold and Nicoll 2010; Thiagarajan 2005, abstract; Joseph and Turrigiano 2017).
- Hippocampal CA1 numbers (Goold and Nicoll): no change at 12 h; 0.48 (AMPAR) and 0.40 (NMDAR) at 24 h of 3 Hz drive; recovery 4 to 7 days after drive stops. That is the same order as tau_H 2 days.
- Sensor filter time constants (Liu 1998): fast 0.5/1.5 ms, slow 50/60 ms, DC 500 ms; regulation tau "hours or days" in biology.
- Integral control form: O'Leary 2014, target fixed as a ratio of rate constants.

Gaps:
- No printed calcium sensor for inhibitory homeostasis (Peng 2010 uses spiking plus BDNF; Hartman uses network activity).
- Ibata's induction time was not readable.
- O'Leary numeric tau values are in the unread Supplement.

### Stable per-cell set point (how stable r* should be)

- In vivo, each pyramidal-type neuron has its own set point and returns to it.
  - Hengen 2016: deprived neurons returned to within about 15% of their own baseline, measured 6 days earlier. Control neurons had the same mean deviation over the same 6 days (p = 0.72). Rank order was restored (p = 0.99).
  - Torrado Pacheco 2021: return within 2% ± 13% after a doubling, about 2 days.
  - Hengen 2013: control hemisphere flat over 9 days (p = 0.98); post-recovery mean 9% above baseline, within control variation.
- Return time after a perturbation: about 3 to 4 days from nadir for pyramidal cells (Hengen 2013, 2016), about 2 days for downward recovery (Torrado Pacheco 2021), about 1 day for fast-spiking interneurons (Hengen 2013).
- Across states and environments within a session, per-cell log rates correlate at r about 0.5 to 0.9 in CA3 (Mizuseki 2013: SWS-REM 0.82, RUN-IMM 0.89, maze A-B 0.59, SWS-RUN 0.65).
- CA3 population rates and patterns are stable across days (Karlsson and Frank 2008; Mankin 2012, abstract).
- In culture, single units are much less stable than the network: Spearman 0.8 over 2 days, but only 23% of units unchanged (Slomowitz 2015). Set points there are network-level and tunable by metabolism (Styr 2019).
- No printed mechanism has a cell set its r* by tracking its own recent rate. Printed targets are fixed by molecular parameters (O'Leary) or metabolic state (Styr), and stay fixed while compensation runs.

JUDGEMENT (model against biology):
- The printed in vivo bound is a mean absolute deviation of about 15% over 6 days, with no consistent direction, both in controls and after recovery. A set point that moves about 15% per day and does not close is moving roughly 6 times faster than the in vivo noise level (DERIVED: 15% per day x 6 days = about 90% over 6 days, against about 15% printed over 6 days). If the motion is directional, the gap is larger.
- The closest printed match for an r* that moves with activity is the culture single-unit data (Slomowitz), not the in vivo data.
- The printed in vivo data come from neocortex (V1, juvenile rats). The CA3 support is population-level (Karlsson and Frank, Mankin) or within-session (Mizuseki). No per-cell, multi-day CA3 set-point precision number was found: NOT FOUND.

Open gaps:
1. Ibata 2008 and Hartman 2006 full texts unread.
2. Zenke 2013 critical time constants and Zenke 2017 full text not extracted.
3. O'Leary 2014 Supplement (parameter values) unread.
4. No CA3 data on inhibitory homeostasis, its sensor, or per-cell set-point precision over days.
5. Lakhani 2024 identifies the regulated in-event variable but not the sensor or effector.
