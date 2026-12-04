# Research queue (later items, not now)

Items the owner has queued. Each starts only when its "after" condition is met, literature first (standing rule), text only unless a later entry declares otherwise.

## Q1. Calcium-driven homeostatic sensing (queued 2026-11-01)

- **After:** the D36 settling pilot (R10 in D36's re-check order). Not before.
- **Owner (verbatim):** "Queue as a later research item (after the D36 pilot, not now): calcium-driven homeostatic sensing. Literature first: Liu, Golowasch, Marder, Abbott 1998 (multiple calcium sensors); O'Leary et al. 2014 (calcium-based channel regulation, pathological compensation); Ibata 2008 (CaMKIV path in scaling); Stellwagen and Malenka 2006 (glial TNF-alpha). Report how each models the sensor, its time constants, what made it stable or unstable, licences, and how it would replace our rate sensor in the package. Text only."
- **Deliverable:** one report in audits/, per paper: the sensor model (equations), its time constants, what made it stable or unstable, the code licence (if any code exists; reimplement from equations with credit, no GPL or unlicensed code), and a mapping to the package (D31 item 2 sensor, D34 T_s 0.25 waking day, the S and O1 integrators of D34 and D35, the P-A hand-back).
- **Rules:** paper numbers verified against the fetched text; no email or personal data to outside services; no .env files read.

## Q2. The model's inputs-to-fire count (D36a S5(c); queued 2026-11-01, AHEAD of the learning entry)

- **After:** D36a's build checks (R3 to R10 order unchanged); **before** the learning entry (owner: "comes BEFORE the learning entry, not only before a completion claim").
- **Owner (verbatim):** "Research first: unitary PSP size (ours 0.28 mV at w0 vs 0.56 mV printed), resting distance to threshold in vivo vs our 12.8 mV gap on event-only cues, ongoing synaptic background (Guzman's in vivo 3.3 estimate), and dendritic nonlinearity in CA3."
- **Target:** the model needs 9 to 79 coactive set-3 inputs to fire a CA3 cell against 3.3 to 7.3 printed (Guzman 2016); the restated floor is about 20 own-assembly inputs per member (Luboeinski 2021 derived, D36a addendum 1).
- **Deliverable:** literature report first, then a declared entry.

## Q3. A fast in-event rate controller (note from Lakhani et al. 2024, owner round 3)

- **After:** the package resumes (not for D36a). Lakhani 2024: after GABA-A block only the in-burst rate recovered reliably (hours), not the overall rate; supports a separate fast in-event controller on a different effector from the slow mean-rate loops.

## Q4. Package notes from the 12-paper pass (owner 2026-11-01; for when the package resumes, not D36a)

- Owner (verbatim): "Kuhlman 2013 recovery is at most about 10 h if first order (24 h is an upper bound), so tau_O1 1 day may be too slow, consistent with Zenke 2017. Cannon and Miller Theorem 2: O1 and scaling on log rate with one set point give a line of fixed points; a tie-break rule is required, matching (h'). Joseph and Turrigiano 2017: inhibitory homeostasis is circuit-level, not cell-autonomous. Toyoizumi 4 and 8 d are chosen open-loop parameters, close that question."
- Source: audits/2026-11-01_verification_pass.md (items 6, 8, 9, 10).

## Q5. Set-2 pair STDP (owner 2026-11-02, "soon")

- **After:** D37's build checks; soon (owner). Literature step first: the perforant-path NOT FOUND for pair STDP (audits/2026-11-01_ec_ca3_stdp_literature.md) applies to set 2 (ELI, LEC-like) too. Then its own declared entry.
- **Owner (verbatim):** "S1 keep set-2 pair STDP in D37 (attributable); queue a set-2 entry with its own literature step soon, since the PP NOT FOUND applies to it too."

- **R6a evidence (2026-11-02, owner note 3):** old set 2 under pair STDP spreads to 0.11/0.98/1.93 (5th/50th/95th of w over w_start) by day 4 on seed 101 (0.10 to 0.11/0.98 to 0.99/1.93 on 101 to 104); supports the queued set-2 entry.

## Q6. Set-3 (CA3 recurrent) plasticity form (owner 2026-11-02, later)

- **Owner (verbatim):** "S2 keep set 3 now; the later set-3 entry should consider Mishra 2016 (symmetric 142 ms, burst-dependent) together with Li 2024 (symmetric CA3 BTSP on recurrents)."

- **Evidence for the Q6 entry, seed 114 (D45, owner note 2026-11-02):** with set 4 static and no CA3 rate rule, R6a-form seed 114 ran a transient runaway: CA3 0.44, 0.57, 1.56, 0.45 Hz on days 1 to 4, with set 3 (CA3 recurrent) spreading to 0.17/1.01/1.90 by day 4 against about 0.90/1.00/1.11 on the other seeds (results/d45/r6a_q10_s114.json). D46's O2 diagnostic reports set-3 spread by day per seed beside gate (c).

- **More for Q6 (D46 O2, 2026-11-02):** with set 2 static as well, seed 113 ran the same transient runaway (CA3 0.450, 0.573, 1.587, 0.452 Hz), set 3 spreading before the rate peak (day 2 0.648/0.968/1.473, day 3 0.020/1.019/2.000, day 4 0.170/1.023/1.894); day-4 ensemble/other 1.80 to 1.91 unchanged from D45, so the redistribution is not set 2 (D46 reading 2).

## Q7. Set-4 (Vogels) set point as a third rate controller (owner 2026-11-02; R7 to R9 package planning)

- **Owner (verbatim):** "from day 2, set-4 (Vogels) weights onto CA3 rise to median 1.445 and p95 2.239 by day 4, while CA3 falls 0.44 to 0.34 Hz, CA3i 14.1 to 8.6 Hz, and the cue mean drops, failing gate (c) on 4 of 4 seeds. Biology keeps CA3 flat over weeks (Karlsson and Frank 2008). Reading: the Vogels target rho0 sits below the operating rate and acts as a third rate controller (Cannon and Miller 2017). Report rho0 against the ensemble and non-ensemble rates on days 2 to 4. This belongs to R7 to R9 (package) planning; literature step before any change."
- **Sources:** Karlsson and Frank 2008, Cannon and Miller 2017: OWNER-READ, not verified in this session.
- **Correction for the record:** set 4 is learning from day 3 (istdp_from_day 3); its weights are 1.000/1.000/1.000 at the end of day 2 and first move on day 3.
- **Report (R6a files, no new run; scratchpad r0_vs_rates.py):** rho0 (r0) is per cell, each CA3 cell's own mean waking rate on days 1 and 2 (alpha = 2 r0 tau, tau 20 ms, the same as both traces, so the kernel is Vogels 2011 as written). Seed 101 (102 to 104 within 0.03 Hz): ensemble r0 5th/50th/95th 0.10/0.82/5.38 Hz, mean 1.54; non-ensemble 0.07/0.33/1.08, mean 0.42. Rate over own r0, 5th/50th/95th, non-ensemble: day 2 0.36/0.93/1.47 (41% of cells above r0), day 3 0.28/0.58/1.55 (16%), day 4 0.21/0.63/1.75 (20%); ensemble: day 2 0.18/1.04/1.86 (53%), day 3 0.40/1.46/14.6 (68%), day 4 0.20/1.06/9.43 (53%). Set 4 per post (mean over start 3 mV) on day 4: ensemble 0.58/1.73/3.42, non-ensemble 1.12/1.45/1.95; the about 5,600 non-ensemble cells firing below their own r0 on day 4 still have median 1.44.
- **Reading (DERIVED, untested):** with a rate-only Vogels rule a cell below its r0 should lose inhibition; these gain it, so the effective set point lies below r0. The likely term is the pre-post correlation: CA3i is driven by CA3, so CA3i spikes follow CA3 spikes and the post-spike and pre-spike terms are both biased up. A report-only read of the mean post trace at pre spikes against r_post tau would test it. Matches the owner's reading that set 4 acts as a further rate controller with its own set point.

## Q8. Lesion test suite under D40 (owner 2026-11-02; after D39 and its fresh-seed confirmation)

- **Owner (verbatim):** see DEVIATIONS.md D40. Each lesion: a switch with a switch-off identity check, report-only first, PC, 0 EUR; literature step on the printed spared/impaired pattern (full text) before it becomes gating.
- **Built regions now:** place input (EC, sets 1 and 2 with ELI), DG, CA3 (recurrent set 3), CA3i, CA1, event cells and reader. Not built: CA2, DG NMDA as a separate switch.
- **L-N (Nakazawa et al. 2002, Science; CA3 NMDA receptor knockout).** Switch: set-3 (CA3 recurrent) plasticity off during learning (wstep and BTSP on set 3 at 0 on plastic days; reads unchanged). Published pattern (to be VERIFIED in full text; not yet read this session): full-cue recall spared, partial-cue recall impaired. Model readout: recall hit with the full cue against a partial cue (a declared fraction of the cue's input removed). Draft predictions, ESTIMATE, to be fixed in its own entry before any run: full-cue hit within the intact run's 95% interval, P about 0.6 (set 3 moves little at S10c: 0.91/0.997/1.10 after day 1, so the intact recurrent store is small); partial-cue hit lower than intact by the published direction, P about 0.4 (a weak set-3 store gives a small lesion effect; this may come out "less" than the data, which the rule counts as a failure).
- **L-B (Brun et al. 2002, Science; CA3 to CA1 input cut, EC to CA1 kept).** Switch: CA3 to CA1 synapses disabled (enable flags), EC input to CA1 kept. Published pattern (to be VERIFIED): CA1 keeps place-related firing from direct EC input; recall that needs CA3 fails. Model readouts: CA1 place selectivity on place cues (spared) and event recall through CA1 (impaired). Draft predictions, ESTIMATE: CA1 place selectivity within 0.8 to 1.2 of intact, P about 0.5 (depends on how strong the model's EC to CA1 path is, not yet measured for this); event recall via CA1 at or under false recall plus 0.10, P about 0.7.
- **Later, when built:** McHugh et al. 2007 (DG NMDA off: similar-context discrimination lost, contextual memory kept); Hitti and Siegelbaum 2014 (CA2 silenced: social memory lost; spatial, contextual and object memory kept). Sources: OWNER-READ, not verified.
- **Cost (ESTIMATE):** per lesion one switch-off identity check (one 800-cell lived day, about 2 min) plus report-only runs sized in its own entry.

## Q9. T1-S calibration condition (known risk, owner 2026-11-02; only if triggered)

- Trigger: any later fresh S10c seed with T1-S under the D39 rule below 5 Hz. Fix then: calibrate r_on in T1-S's own condition (day 2 after a plastic S1), as its own entry (DEVIATIONS.md D41 addendum).

## Q10. Remove the Vogels set-4 rule from the base without the package (owner 2026-11-02; after D43, before the D40 lesion suite)

- **Owner (verbatim):** "Queue (after D43, before the lesion suite): an entry removing the Vogels set-4 rule from the base without the package, like D37 for set 1. Basis: Q7a measured mechanism; Udakis 2020 (CA1 PV timing gives only iLTD, opposite sign); Joseph and Turrigiano 2017 (circuit-level). Literature step on CA3 inhibitory plasticity first; state which past multi-day results carry the slide."
- **Basis so far:** Q7a tight test (audits/2026-11-02_d42_report.md, last section): non-ensemble r_eff/r0 median 0.25 and 0.32 on days 3 and 4, 99.8 to 99.9% of gainers with r_eff below their rate; Udakis 2020 and Joseph and Turrigiano 2017 VERIFIED in audits/2026-11-02_set4_vogels_literature.md.
- **Owner addition (2026-11-02, for the Q10 draft, verbatim):** "For the Q10 entry draft (after D44): besides removing the set-4 Vogels rule from the base and listing every past multi-day result that ran with it from day 3, state what set 4 does afterwards. Recommended: static in the base; inhibitory regulation only through the D43 population controller when the package is on. Note for a later entry: the adult evidence places plasticity on the CA3-to-interneuron drive (Galvan 2015 LTP 195%; mossy fibre to s. lucidum interneuron LTD, Lei and McBain 2004), not on the inhibitory synapse; check whether the model's CA3-to-CA3i synapses are plastic today."
- **Literature done:** audits/2026-11-02_ca3_inhibitory_plasticity_literature.md (no CA3 support for a Vogels-form rule at CA3i to CA3).
- **Checked in the code (2026-11-02):** CA3 to CA3i synapses are fixed today (cpm/circuit.py _build: _connect("ca3", "ca3i", ..., plastic 0)); there is no DG (mossy fibre) to CA3i connection in the model.
- **Order:** literature step on CA3 inhibitory plasticity (timing rules and in vivo multi-day evidence for PV and other interneuron synapses onto CA3 pyramidal cells), then the entry, which lists every past multi-day result that ran with set 4's Vogels rule from day 3 (istdp_from_day 3) and so carries the slide.

## Q11. Plasticity on the CA3-to-interneuron drive (owner note 2026-11-02; a later entry, after Q10)

- **Owner (verbatim):** "Note for a later entry: the adult evidence places plasticity on the CA3-to-interneuron drive (Galvan 2015 LTP 195%; mossy fibre to s. lucidum interneuron LTD, Lei and McBain 2004), not on the inhibitory synapse; check whether the model's CA3-to-CA3i synapses are plastic today."
- **Status:** CA3 to CA3i fixed (plastic 0); no mossy fibre to interneuron path exists. Sources in audits/2026-11-02_ca3_inhibitory_plasticity_literature.md (Galvan 2015 recurrent CA3 to interneuron Hebbian NMDA LTP 195 +- 8%; Lei and McBain 2004 and Pan 2019 mossy fibre to s. lucidum interneuron LTD; Galvan 2008 mossy fibre to s. l-m interneuron LTP 160.6 +- 19%; Lamsa 2007 CA1 anti-Hebbian feedback).

## Q12. Bahar, Shirvalkar and Shapiro 2011 (J Neurosci 31:12270; owner-supplied full text, VERIFIED by the owner, 2026-11-02)

- **T1 band:** a second lab: CA3 field cells "fired at normal rates (mean infield rate: STD1 and ALT1 about 5 Hz)"; a mean over a small subset; supports, does not pin the 5 to 7 Hz band (recorded in audits/2026-11-02_t1_band_literature.md).
- **For the DG / pattern-separation stage (later entry):** altered environment: 60% of CA1 and 80% of CA3 place fields binary (active in one session only), global remapping; CA3 rates anticorrelated between STD and ALT.
- **Candidate recall-related check (later):** arm firing rate 2.7 to 3.0 Hz on correct trials against 0.9 Hz on errors (CA1 and CA3), speed about 4.5% lower on errors.

## Q13. Q6b: plateau-gated symmetric BTSP on set 3 (owner 2026-11-02, after D47)

- **Source:** Li et al. 2024, Cell 187:6804 to 6819.e1 to e5, "Mechanisms of Memory-Supporting Neuronal Dynamics in Hippocampal Area CA3" (owner copy with STAR Methods, the Baylor/TMC repository PDF; to be verified from the file when the owner supplies it).
- **Owner's reading to verify (OWNER-READ until the file is read):** Results: changes "symmetrically spanning 10 s around the induced plateau"; "increased depolarization occurring near the plateau (+-2 s) and net hyperpolarization for several more seconds"; 80 inductions in 70 neurons, 5.8 +- 0.1 trials, peak dVm above 2 mV in 60 of 70. Methods, schematic model: ET and PT exponential filters with tau 0.67 s (equal, so symmetric); plateau a 300 ms step; weights 0 to 1, init 0.1; potentiation-only rule dW = (1 - w0) q+(ET x PT), q+ sigmoid slope 0.1, midpoint 0.25. Methods, binary network model: 4 s bins; potentiation when pre activity or plateau and post plateau fall within about 2 s; depotentiation for offsets of 2 to 4 s; memory span about 1 / (6 f_pre f_post) for uncorrelated activity.
- **Use:** the printed basis for Q6b's window, size and depression; the binary network rule needs a declared mapping to continuous weights. Then lesion L-N (Nakazawa 2002) becomes gateable.
- **Status (owner 2026-11-03, D47 closed):** queued, not now. Waits for the owner's Li 2024 PDF (STAR Methods); the base is now Q6 (set 3 static).

## Q14. CRCNS hc-3 rates: lognormal set points and session-level event rates (owner 2026-11-02)

- **Record:** `audits/2026-11-02_crcns_hc3_rates.md`. CA3 pyramidal whole-session rates, n 882: median 0.231 Hz, mean 0.390 Hz, log10 SD 0.468, 93% of cells under 1 Hz (DERIVED from the owner's CRCNS hc-3 tables, doi 10.6080/K09G5JRZ; cite, do not redistribute; `data/` is git-ignored).
- **Redesign input:** per-cell set points from a lognormal with log10 SD about 0.47, for the package redesign (not used before a declared item).
- **Validation (report-only):** model CA3 mean rate is IN, between p25 and p75. Next, compare the model's per-cell spread with log10 SD 0.468.
- **Spread (2026-11-02, within-session corrected):** S1 awake rates, seed 101, against 28 hc-3 sessions: log10 SD 0.383 against 0.41 to 0.44 (11 of 28 sessions as narrow), p95/p5 16.6 against median 16.8, share under 0.1 Hz 0.078 against median 0.217 (1 of 28 as low). The slow tail is the clearer gap. Owner hypothesis: the spread is narrow from homogeneous cell parameters and inputs, not homeostasis (see the hc-3 record). Per-cell whole-session counts from the next 3b-type run (HN1).
- **Next:** read the dataset description PDF, then pick 1 or 2 CA3-rich sessions for event and in-field rates; the download needs the owner's go, with the size.

## Q15. How fast CA3 inhibition can change in real tissue (owner 2026-11-03; queued, not now)

- **Why:** the S10c population controller needs a rate limit on set-4 changes (D46 open item; margin cliff between -7.5% and -9.5% on seed 101). The limit should come from how fast inhibitory synapses onto CA3 pyramidal cells can change in vivo or in slices (inhibitory LTP/LTD time course, homeostatic inhibitory scaling over hours to days), not from the model.
- **What to find (paper-lookup, sources checked, not from memory):** time course and size per hour or day of GABAergic synapse changes onto CA3 (or CA1/cortex if CA3 is missing, marked as such); activity-dependent inhibitory scaling rates; any measured upper bound.
- **Then:** a declared floor or rate limit inside the measured edge, before any multi-day S10c pkg_v2 run.

## Q16. The margin cliff on a second seed, Q6 base (owner 2026-11-03; queued, not now; report-only)

- **What:** repeat the D46 margin sweep (`a0/d46_margin.py`: S10c, plasticity off on the measured day, set 4 cut on every CA3 cell) on a second seed and on the Q6 base, with arms bracketing the edge (for example -7.5, -8.5, -9.5%) plus the control.
- **Why:** the cliff (flat peak to -7.5%, runaway at -9.5%) is one seed on the Q5 base. Measured cost on seed 101: S1 335 s + about 146 s per arm (PC).

## Q17. CA3 interneuron heterogeneity (owner 2026-11-03; queued, not now)

- **Gap:** model CA3i log10 SD 0.082 over 4 days (p95/p5 1.86) against hc-3 0.453 (one session, 15 cells) and 0.555 within-animal (p95/p5 17.5 in that session); `audits/2026-11-03_hn1_spread.md`.
- **Literature to find (checked sources):** CA3 interneuron types (basket PV, CCK, axo-axonic, O-LM, bistratified and others), their share of CA3 interneurons, and their in vivo rate distributions by type and state.
- **Hypothesis (Claude's, untested):** uniform inhibition may make the stability margin a cliff rather than a slope (D46 sweep: flat to -7.5%, runaway at -9.5%). Heterogeneous interneurons would cross threshold at different cuts, which could grade the edge.

## Q18. Sleep in the model (owner 2026-11-03; queued, not now)

- **Gap:** model sleep is 21 s per lived day (wake 69.5 s, probe 12.5 s); CA3i is nearly silent in sleep (about 0.004 Hz); CA3 sleep counts are Poisson at one common rate (variance/mean 1.06 to 1.12).
- **Literature to find before any change (checked sources):** real CA3 pyramidal and interneuron rates in slow-wave sleep, in sharp-wave ripples and between them; share of the day spent asleep in rats and the share in SWS; whether per-cell wake and sleep rates correlate (e.g., Mizuseki and Buzsaki 2013, to verify).
- **Update (2026-11-03, replay literature, `audits/2026-11-03_replay_plateau_literature.md`):** plateaus are largely absent during SWRs (Sadowski 2016, VERIFIED); replay boosts plateau-tagged cells (Bittner 2015, VERIFIED) and can drive plateau-free LTP with SWR depolarization (Sadowski 2016). Model sleep 21 s a day gives about 6 to 11 SWRs against about 10,000 to 16,000 for a rat (about 9.1 h slow-wave sleep a day, Simasko 2009; 0.3 to 0.5 SWRs per s). Real CA3 basket cells fire in SWRs (ABSTRACT-ONLY); model CA3 interneurons are silent in sleep.

## Q19. Slow homeostatic balancing against our instant sum normalisation (owner 2026-11-04; literature only, after the dendrite review)

- **Gap:** the base set-3 sum normalisation pulls each cell's incoming plastic sum back to its start at rate 0.5 per window. In CX it holds own-core W at about 0.70 in base i and blocks completion. With it off (base ii), activity grows network-wide (CA3 +22 to +37% by day 5, CA1r doubles) and the core fires off-place, so specificity is lost (`audits/2026-11-04_cx_option_c.md`).
- **Question (owner):** can a slow form (synaptic scaling over hours to days; sleep downscaling, SHY) keep specificity without capping a memory's inner weights?
- **Literature to find (checked sources):** time constants of up- and down-scaling in hippocampus (about 2%/h up and 0.6%/h down are already on file, `audits/2026-11-03_sum_normalisation_literature.md`); whether scaling is multiplicative over all synapses or spares recently potentiated or tagged ones; sleep downscaling size per night and its selectivity (Tononi and Cirelli; de Vivo 2017 spine sizes; Diering 2017 Homer1a); CA3-specific data.
- **Start:** grep facts/ first (Royer and Pare 2003, Oh 2015, Milstein 2021 are on file).
