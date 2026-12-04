# Rate-stability (settling) closure rule: literature check

Date: 2026-11-02. Scope: how firing-rate homeostasis experiments judge that a rate is back at its set point across days, how large normal day-to-day and behaviour-driven rate variation is (cortex and hippocampus), printed practice for behaviour-normalised rates, and the time course of inhibitory homeostasis (tau_I).

Tags: VERIFIED (full text read), VERIFIED-ABSTRACT, VERIFIED-RECORD (identifiers only), NOT FOUND. Quotes are verbatim and under 15 words. Lines marked DERIVED are my own arithmetic, not printed claims. Lines marked JUDGEMENT compare printed numbers with the model. No code changes are recommended.

Already verified and only cited here: D:\PP\cell-place-memory-a0\audits\2026-11-02_package_redesign_literature.md (Hengen 2013 and 2016 basics, Torrado Pacheco 2021, Ma 2019, Mizuseki and Buzsaki 2013, Slomowitz 2015, Peng 2010, Kilman 2002, Xue 2014, Harnack 2015) and D:\PP\cell-place-memory-a0\audits\2026-11-02_set4_vogels_literature.md (Karlsson and Frank 2008 basics, Nitz and McNaughton 2004 abstract). This report re-read Hengen 2013, Hengen 2016, Torrado Pacheco 2021, Ma 2019 and Mizuseki and Buzsaki 2013 only for the method details these questions need.

## Sources and access (all 2026-11-02)

- NCBI efetch db=pmc, JATS full text, parsed with the paper-lookup jats_to_text.py script: Hengen 2013 (PMC3816084), Hengen 2016 (PMC4809041), Torrado Pacheco 2021 (PMC7864886), Ma 2019 (PMC6934140), Mizuseki and Buzsaki 2013 (PMC3804159), Mizuseki, Royer, Diba, Buzsaki 2012 (PMC3718552), Mankin et al. 2015 (PMC4392894), Kuhlman et al. 2013 (PMC3962838; the XML held Methods only, so main-text claims are from the abstract).
- PMC article web pages (no bot check shown) where the XML had no body: Karlsson and Frank 2008 (PMC2632980), Frank, Stanley, Brown 2004 (PMC6729632), Li, Gainey, Goldbeck, Feldman 2014 (PMC3910567), Mankin et al. 2012 (PMC3511087), Rannals and Kapur 2011 (PMC3396123).
- PubMed abstracts (efetch db=pubmed): McNaughton, Barnes, O'Keefe 1983 (PMID 6628596), Czurko et al. 1999 (PMID 9987037), Gois and Tort 2018 (PMID 30428354), Nitz and McNaughton 2004 (PMID 14523073), Munn and Bilkey 2012 (PMID 21830249), Kuhlman 2013 (PMID 23975100), Swanwick, Murthy, Kapur 2006 (PMID 16330218).
- Search: Europe PMC REST search (title queries).
- Not read in full: McNaughton 1983, Czurko 1999, Gois and Tort 2018, Munn and Bilkey 2012 (closed or no PMC copy; abstracts only). Supplements of Hengen 2013, Hengen 2016 and Torrado Pacheco 2021 were not read (their figure numbers are not in the text). No CAPTCHA or bot check was met or bypassed. No email or personal data was sent to any service; Unpaywall was not used.

---

## 1. How firing-rate homeostasis studies judge return to set point across days

### 1a. Hengen et al. 2013, Neuron 80:335 (PMC3816084). VERIFIED.

- Comparison window: a fixed daily block at the same circadian time. Introduction: "recorded several hours of activity during the same circadian period each day". Methods: recordings "daily between noon (ZT 04:30) and 8:00 pm (ZT 12:30)". So the daily rate is an 8 h block at matched clock time, pooled over all behaviour in that block.
- Environment: the same "environmentally enriched recording chamber" each day, with two littermates, food and water ad libitum (Methods). The setting is held constant across days.
- Return test: daily ensemble mean compared across days by one-way ANOVA with Tukey-Kramer post hoc. Baseline reference is baseline day 3 (BL3) in the figure legends ("* = significantly different from BL3").
- State scoring: offline video scoring into Active Wake ("included any locomotor activity"), Quiet Wake (grooming, quiescence) and Sleep; checked against LFP delta power (1 to 4 Hz) in 3 animals.
- State-split check: rates were "calculated separately for periods of sleep, quiet wake, and active wake". Ensemble averages gave "almost identical average baseline firing rates regardless of cell type". The MD response was "remarkably similar" in sleep and active wake.
- Control (non-deprived) variability:
  - RSU, control hemisphere over 9 days: "remarkable stability", ANOVA p = 0.98, n = 5 animals.
  - pFS, control hemisphere: "no significant change", p = 0.91.
  - The MD6 mean was "~9% higher" than baseline, and the paper calls this "within the range of variation in the control hemisphere" (p = 0.98). This is the closest printed statement of normal day-to-day population variation: a 9% offset is treated as inside it.
  - No CV, SD or day-to-day percent change for the control population is printed in the text. Values are only in Fig. 2C (bars ± SEM): NOT FOUND as numbers.
- Why matching matters, printed in the Discussion: earlier studies that found sleep/wake rate differences "did not control for possible circadian or environmental effects on firing". Also: "when these factors are controlled average V1 firing rates are conserved".

### 1b. Hengen et al. 2016, Cell 165:180 (PMC4809041). VERIFIED.

- Recording: continuous for 9 days (24 h a day), 12:12 light/dark; 3 baseline days, then 6 days of MD (Methods).
- Comparison windows for set-point return. Fig. 3 legend: "mean FR on baseline day 3" plotted against "early MD (MD2...)" and "late MD (~MD5...)". The text gives whole-day blocks; the legend does not say whether these are 24 h or a single light or dark phase: NOT FOUND for the exact hour span.
- Return metric: "% difference between initial and final FRs for each neuron", averaged. Result: "returned to within (on average) ~15% of their baseline, measured 6 days earlier". Control neurons over the same period were "similar" (deprived not different from control, p = 0.72). The control value itself is in the Fig. 3D inset only: NOT FOUND as a number.
- Rank order: deprived neurons were back to control rank stability by late MD (p = 0.99). Control distribution "did not shift significantly" (p < 0.11 as printed).
- State scoring: manual polysomnography. LFP power 0.3 to 15 Hz from three channels; EMG band-passed 10 to 200 Hz; video. States: REM, NREM, quiet wake, active wake.
- State and light/dark checks in control neurons:
  - Normalised FRs showed "no difference between states", with a non-significant trend to lower NREM rates (ANOVA = 0.08 as printed).
  - "average firing was not strongly modulated by light or dark".
  - Per-cell scatter: Active vs Quiet Wake and Wake vs Sleep clustered on the unity line; NREM vs REM showed "considerable variability".
  - CV of firing was higher in both waking states than in sleep.
  - Animals slept about 7 of 12 h in the light and about 5 of 12 h in the dark. Mean bout length 17.98 ± 0.55 and 18.21 ± 0.67 min.
- Behaviour load and control rates. A 6 h sliding window gave a significant positive correlation between percent time awake and change in firing "for deprived but not control neurons" (p < 0.05). For 4 h wake-dense or sleep-dense blocks (more than 65% of one state), control neurons showed "no net change in firing" (n = 10 wake and 37 sleep episodes). Extended waking had no effect on control-hemisphere firing. So in V1 control neurons, the amount of waking in a window did not move the rate.
- Within-epoch method: each epoch split into 100 time bins and normalised to its own first 25% (Methods). This normalises within an epoch; it is not a cross-day comparison.

### 1c. Torrado Pacheco et al. 2021, Neuron 109:530 (PMC7864886). VERIFIED.

- Recording: continuous, 12:12 light/dark (lights on 7:30 am).
- Baseline window: each cell normalised "to its mean during the 12 h before ER (i.e., dark phase on MD4)". Return comparisons use the mean over "the corresponding 12-h period" for MD4, ER2 and ER4 (Fig. 1E, 1G legends). So the unit of comparison is a 12 h light or dark phase, not a whole day.
- Matched-phase comparison for sleep deprivation: "The 12-h bins corresponding to the dark phases were used" to compute rates on each side of a light-phase SD session (Fig. 5A legend). This is an explicit matched-circadian-phase design.
- Response criterion per cell: more than "1 standard deviation from baseline", with the mean computed in 12-h bins (30 of 36 reopened neurons, 83.3%).
- State-matched analysis: "Comparisons of mean firing rates across these states are complicated by small but consistent differences". They therefore used extended sleep or wake (at least 30 min, no interruption longer than 1 min) and compared rates within one state, Z-scored to the episode mean. Circadian checks: decreases were seen "at all circadian times"; results were nearly identical in light and dark; "circadian effects are negligible".
- State scoring: supervised learning on LFP, EMG and video. FFT in 10 s bins, 0.3 to 15 Hz; delta (0.3 to 4 Hz) and theta (5 to 8 Hz) power as fractions of total.
- Control variability:
  - Control hemisphere change from MD4 to ER4 (about 4 days): "10% ± 18%" (n = 31 control neurons; Fig. 1F legend: mean ± SEM). Reopened at ER4: "2% ± 13%" (n = 36).
  - DERIVED: per-cell SD of percent change in control is about 18% x sqrt(31) = about 100%, if the ± is SEM as the legend says. This is a skewed percent-change distribution over cells whose rates span orders of magnitude, so the per-cell spread is large even though the mean change is 10%.
  - Sleep and wake had "no impact on firing rate in the control hemisphere".

### 1d. Ma, Turrigiano, Wessel, Hengen 2019, Neuron 104:655 (PMC6934140). VERIFIED.

- Baseline window: "Baseline activity was recorded for 24 h (ZT12 of P25 to ZT12 of P26)". The "baseline recording (24 h)... was used for firing rate normalization" (STAR Methods).
- Time resolution: 4 h bins for network measures.
- Control: hemisphere FRs and network dynamics "showed no significant changes across the timecourse" (about 7 days).

Summary of Q1: none of these studies compares a daily mean against the previous day with a fixed percent threshold. They compare (i) a fixed daily clock-time block in a constant setting (Hengen 2013, 8 h, ZT 4.5 to 12.5), or (ii) 24 h or 12 h light/dark phase means (Hengen 2016, Ma 2019, Torrado Pacheco 2021). They test by ANOVA against a baseline day, with the control hemisphere as the yardstick for normal variation. State is scored separately (video, LFP, EMG) and used to check that the result holds within each state. In all four V1 studies, state mix, light/dark and wake-load changed control rates little.

## 2. Hippocampal rate variation with state, speed, novelty and time

### 2a. Mizuseki, Royer, Diba, Buzsaki 2012, Hippocampus 22:1659 (PMC3718552). VERIFIED.

Mean rates of pyramidal cells by state (Results, "Firing Patterns of CA1 and CA3 Pyramidal Cells"; mean ± SD as printed):

| State | CA1 (Hz) | CA3 (Hz) |
|---|---|---|
| RUN | 0.88 ± 1.23 | 0.50 ± 0.78 |
| SWS | 0.72 ± 0.78 | 0.42 ± 0.44 |
| REM | 0.67 ± 1.00 | 0.24 ± 0.38 |

- State effect on rate: Pstate < 0.0001 (ANOVA).
- In CA3, "mean discharge rate during REM sleep was much lower than during SWS". The largest per-cell rate shift was "between SWS and REM sleep of CA3 pyramidal cells".
- States were scored by theta/delta power ratio with manual adjustment.
- DERIVED: CA3 RUN/SWS = 0.50/0.42 = 1.19; RUN/REM = 0.50/0.24 = 2.08; SWS/REM = 1.75. So in CA3 the state mix of a recording period changes the pooled rate. A shift of 10% of the time from REM to RUN would raise the pooled mean by 0.1 x (0.50 minus 0.24) = 0.026 Hz, about 6% of a 0.42 Hz mean.
- Contrast with V1: Hengen 2013 and 2016 report state-independent average rates in V1. CA3 does not share this; the printed CA3 state differences are large.

### 2b. Mizuseki and Buzsaki 2013, Cell Rep 4:1010 (PMC3804159). Cited (verified earlier).

Per-cell log-rate correlations across states and mazes, CA3: SWS vs REM 0.82, SWS vs RUN 0.65, RUN vs IMM 0.89, maze A vs B 0.59 (linear 0.26). Rank is preserved, absolute rate is not. Within-session, not across days.

### 2c. Speed

- McNaughton, Barnes, O'Keefe 1983, Exp Brain Res 52:41 (PMID 6628596). VERIFIED-ABSTRACT. Complex-spike and theta cells "increased somewhat as a function of running velocity". They "tended to asymptote well before half-maximal velocity". No number in the abstract.
- Czurko, Hirase, Csicsvari, Buzsaki 1999, Eur J Neurosci 11:344 (PMID 9987037). VERIFIED-ABSTRACT. Running wheel, CA1. Rates of pyramidal cells and interneurons "increased with increasing running velocity". Wheel-related pyramidal cells "could increase more than 10-fold between 10 and 100 cm/s". Non-wheel cells "remained constantly low". 12% of CA1 pyramidal cells were wheel-active.
- Gois and Tort 2018, Cell Rep 25:1872 (PMID 30428354). VERIFIED-ABSTRACT. CA1 speed cells are all interneurons; "speed modulates pyramidal cell activity". No magnitude in the abstract.
- CA3-specific speed magnitude: NOT FOUND.

### 2d. Novelty and environment

- Karlsson and Frank 2008, J Neurosci 28:14271 (PMC2632980). VERIFIED (cited, plus web page re-read for methods). CA1 about 0.9 Hz in novel vs about 0.4 Hz familiar; CA3 flat at about 0.3 Hz across days. Animals moved more slowly on the novel track, so speed works against the novelty effect: "higher rates seen in novel environments were associated with lower movement speeds".
- Frank, Stanley, Brown 2004, J Neurosci 24:7681 (PMC6729632). VERIFIED (web page, behaviour and methods only). Novel-arm velocity was lower than familiar-arm velocity "on each of the 3 d of exposure" (p < 0.001). So novelty and speed change together across days.
- Nitz and McNaughton 2004 (PMID 14523073). VERIFIED-ABSTRACT. "Many CA1 interneurons exhibited large decreases in activity in the novel" environment; dentate interneurons increased. No CA3 data; no numbers in the abstract.
- Mizuseki and Buzsaki 2013 (cited): CA1 familiar vs novel log-rate r = 0.68, linear r = 0.32.

### 2e. Time of day and repeated identical sessions

- Munn and Bilkey 2012, Hippocampus 22:1325 (PMID 21830249). VERIFIED-ABSTRACT. 48 CA1 cells, recorded once an hour for 24 to 48 h in one stable environment. Mean ensemble rate followed a 25 h sine (r = 0.707). This was "not explained by changes in the animal's running speed" or coverage. Entrainment was to entry into the environment and food, not to light. The amplitude of the rate oscillation is not in the abstract: NOT FOUND.
- Mankin et al. 2012, PNAS 109:19462 (PMC3511087). VERIFIED (web page). Identical 10 min random-foraging sessions in a fixed square and circle, four per block, morning and afternoon (6 h apart), on 2 days. Tracked cells (50 CA1, 71 CA3): "no differences across time in the average normalized firing rate" (F(15) = 0.90 CA1, 0.32 CA3). Per-cell rates between AM and PM "were more variable in CA1 compared with CA3". 57.9% of CA3 place fields showed a consistent rise or fall within each 10 min session (CA1 11.1%).
- Mankin et al. 2015, Neuron 85:190 (PMC4392894). VERIFIED. Same design (16 identical 10 min sessions over 2 days). No circadian fluctuation in normalised CA2 rates, but "a significant increase of firing rates within each recording block" (session 1 vs 4, P < 0.01). CA1 and CA3 similarity for the same environment "even over intervals of 30 hours" stays higher than between different contexts.

Summary of Q2: printed CA3 state differences are large (REM about half of RUN; RUN about 19% above SWS, DERIVED from Mizuseki 2012). Speed raises hippocampal rates, up to more than 10-fold in some CA1 wheel cells (Czurko 1999). Novelty doubles CA1 rates but not CA3 (Karlsson and Frank 2008). CA1 ensemble rate has a food-entrained near-daily rhythm (Munn and Bilkey 2012). When the session is identical (same box, same task, same duration), normalised CA3 rates show no change over 2 days (Mankin 2012). A printed number for the day-to-day change of CA3 population rate under natural, varying behaviour: NOT FOUND.

## 3. Printed practice for behaviour-normalised rates across days

- Speed filter: Karlsson and Frank 2008 excluded "times when animals were moving along the track at a speed <3 cm/s". Frank 2004 removed samples with velocity below 3.5 cm/s and low theta amplitude.
- Occupancy normalisation: Karlsson and Frank 2008 built an "occupancy normalized firing rate map" (2 cm bins, 4 cm SD smoothing). Mizuseki 2012 and 2013 divide spike maps by occupancy maps (5 cm bins). This is the field standard for place-related rates.
- State-specific rates: Mizuseki 2012 reports RUN, SWS and REM rates separately. Hengen 2016 normalises each cell's state rate to its REM rate (Fig. 2B). Torrado Pacheco 2021 compares within one state in extended episodes, Z-scored to the episode.
- Fixed reference block (probe): Mankin 2012 and 2015 use identical repeated 10 min sessions in fixed enclosures and compare normalised rates across sessions and days. Hengen 2013 uses the same 8 h clock-time block in the same chamber each day.
- Covariate check: Karlsson and Frank 2008 and Munn and Bilkey 2012 test whether velocity or coverage explains a rate change, rather than dividing it out.
- A rate divided by an event-load or behaviour-load index (rate per event, or regression of daily rate on load) used to judge homeostatic return across days: NOT FOUND.

## 4. Time course of inhibitory homeostasis (tau_I)

### In vivo

- Hengen 2013 (VERIFIED). pFS firing "dropped by ~33% on MD1"; ISI distribution back to baseline by MD2 (KS p = 0.62). So about 1 day down and about 1 day back, against 3 to 4 days for RSUs.
- Ma 2019 (VERIFIED). Inhibitory neurons show suppression and recovery "24 h prior to excitatory neurons".
- Kuhlman et al. 2013, Nature 501:543 (PMID 23975100). VERIFIED-ABSTRACT. Evoked excitatory rates in mouse V1 "immediately drop by half" after MD, then return "over the following twenty-four hours". This is attributed to "a rapid, although transient, reduction" of PV firing. Main text not readable (XML had Methods only).
- Li, Gainey, Goldbeck, Feldman 2014, PNAS 111:1616 (PMC3910567). VERIFIED (web page). Mouse S1 L2/3, whisker deprivation. 3 d of deprivation reduced whisker-evoked inhibition by about 70 to 80% relative to controls (Discussion; printed as a range, paraphrased here). Other effects (scaling, intrinsic excitability) were 5 to 10% in size (same sentence, paraphrased). Disinhibition was still present after 7 d. Their Introduction summarises V1: "eyelid closure rapidly weakens inhibitory circuits (within 1 d)". No earlier S1 time point than 3 d.
- Xue 2014 (cited): per-cell PV inhibition matching over about 1 week.

### In vitro

- Peng 2010 (cited, hippocampal cultures, bicuculline). mIPSC amplitude 1.11 at 2 h (n.s.), 1.21 at 4 h, 1.28 at 12 h; frequency about 2.5-fold at 4 to 12 h.
- Rannals and Kapur 2011, J Neurosci 31:17701 (PMC3396123). VERIFIED (web page). Hippocampal cultures, 7 mM K+ (high activity). Table 1, mIPSC amplitude (pA): control 42.5 ± 1.4 (n = 18); 6 h 40.2 ± 3.8 (n = 7, n.s.); 12 h 52.8 ± 2.2 (n = 11, p < 0.05); 24 h 65.4 ± 2.8 (n = 9); 48 h 66.1 ± 4.4 (n = 11). Text: amplitude rose after 12 h and "reached a peak value at 24 h". mIPSC frequency rose only at 48 h (0.6 vs 0.3 Hz). Firing rate "normalized to control levels after 48 h".
  - DERIVED: fraction of the 48 h change reached at 12 h = (52.8 minus 42.5)/(66.1 minus 42.5) = 0.44; at 24 h = 0.97. A first-order fit with no delay gives tau = 12 h / ln(1/0.56) = about 21 h. With a 6 h onset delay it gives about 10 h. Either fit under-predicts the 24 h value (0.69 for 21 h), so the rise is closer to a delayed sigmoid finishing within about 24 h.
- Kilman 2002 (cited): 2 days of TTX lowered mIPSC amplitude multiplicatively. One time point only, so no time constant.
- Swanwick, Murthy, Kapur 2006, Mol Cell Neurosci 31:481 (PMID 16330218). VERIFIED-ABSTRACT. 48 h TTX lowered mIPSC amplitude in hippocampal cultures. One time point only.
- Hippocampal CA3 in vivo inhibitory homeostasis time course: NOT FOUND.

Summary of Q4: the printed onset of inhibitory synaptic change is 4 to 12 h (Peng 2010; Rannals and Kapur 2011), with the amplitude change complete by about 24 h in culture. In vivo, interneuron rate falls and recovers within about 1 day (Hengen 2013, Ma 2019, Kuhlman 2013 abstract). Larger, longer inhibitory rewiring takes 3 d to 1 week (Li 2014, Xue 2014). All in vivo time courses are from neocortex.

---

## Synthesis

### (a) Which matched-condition comparison the literature uses

- The homeostasis papers compare a fixed time block at matched circadian time, in a constant setting, against a baseline day:
  - Hengen 2013: the same 8 h block (ZT 4.5 to 12.5) in the same chamber each day.
  - Torrado Pacheco 2021: 12 h light or dark phase means, with explicitly matched dark-phase bins around a manipulation.
  - Hengen 2016 and Ma 2019: daily (24 h) means.
- State is scored separately (video, LFP, EMG). It is used to check that the result holds within each state, not to build the daily statistic. In V1 the check passes: rates are state- and light/dark-independent in control neurons, and the amount of waking in a 6 h window did not move control rates (Hengen 2016).
- The yardstick for "returned" is the concurrent control hemisphere or control neurons over the same days, tested by ANOVA or per-cell percent change. It is not a fixed day-to-day percent threshold.
- In hippocampus, the cross-day designs that hold rates comparable use identical repeated sessions (Mankin 2012, 2015) and speed filters plus occupancy normalisation (Karlsson and Frank 2008; Frank 2004).

### (b) Printed size of normal day-to-day variation

- Population, V1 control hemisphere: no significant change over 9 days (p = 0.98 RSU, p = 0.91 pFS; Hengen 2013). A 9% offset is called "within the range of variation in the control hemisphere". A mean change of 10% ± 18% (SEM) over about 4 days in control neurons (Torrado Pacheco 2021). No printed population CV: NOT FOUND.
- Per cell, V1: about 15% mean deviation from baseline 6 days earlier, with controls similar (Hengen 2016). DERIVED per-cell SD of percent change about 100% (Torrado Pacheco 2021 control, from SEM 18%, n = 31).
- Culture: network control drift 113 ± 9% over 2 days (Slomowitz 2015, cited).
- Hippocampus: CA3 population about 0.3 Hz flat over days (Karlsson and Frank 2008; null result with no equivalence bound). Normalised CA3 rate unchanged across 16 identical sessions over 2 days (Mankin 2012).
- Behaviour-driven spread that a non-matched daily mean would pick up in CA3: RUN/SWS 1.19, RUN/REM 2.08 (DERIVED from Mizuseki 2012). Speed: more than 10-fold in some CA1 wheel cells (Czurko 1999). Novelty: about 2x in CA1, none in CA3 (Karlsson and Frank 2008). CA1 has a near-daily rate rhythm (Munn and Bilkey 2012; amplitude not read).
- JUDGEMENT: the printed in vivo control variation that experiments treat as "no change" is about 9 to 15% (population offset or per-cell mean deviation) over 4 to 6 days. A 5% day-to-day population criterion is tighter than any printed control yardstick. The model's 14% rise on event-heavy days is the same size as what Hengen 2013 calls normal control variation. In CA3, the printed state differences alone (about 19% RUN vs SWS) could produce a change of that size from behaviour mix.

### (c) Which candidate form the literature supports

- Candidate (a), an identical daily probe block (matched conditions), has direct printed precedent:
  - Hengen 2013: same clock-time block, same chamber.
  - Torrado Pacheco 2021: matched dark-phase 12 h bins.
  - Mankin 2012 and 2015: identical repeated 10 min sessions in hippocampus, with normalised CA3 rate stable over 2 days.
  - The state-split checks in Hengen 2013 and 2016 and Torrado Pacheco 2021 (rates computed within one state) are the same idea applied to behavioural state.
- Candidate (b), an event-load-normalised rate, has only partial precedent. Speed filtering and occupancy normalisation are standard (Karlsson and Frank 2008; Frank 2004; Mizuseki 2012). Covariate checks for speed and coverage are used (Karlsson and Frank 2008; Munn and Bilkey 2012). No printed study divides a daily rate by an event-load index, or regresses it on load, to judge homeostatic return: NOT FOUND.
- Point against (b): Karlsson and Frank 2008 print that novelty and speed pushed rates in opposite directions. So a single load index can hide offsetting effects.
- Gaps:
  - All multi-day set-point experiments are juvenile rat V1, where rates are largely state-independent. CA3 is not (Mizuseki 2012).
  - No multi-day, continuous CA3 recording with a printed day-to-day rate CV was found: NOT FOUND.
  - Control-hemisphere numbers in Hengen 2013 and 2016 are in figures and supplements only.
  - The Munn and Bilkey rhythm amplitude was not read.

### (d) Supported tau_I range

- Onset of inhibitory synaptic change: about 4 h (Peng 2010) to 12 h (Rannals and Kapur 2011). Nothing significant at 2 h or 6 h.
- Amplitude change largely complete by about 24 h in hippocampal culture (Rannals and Kapur 2011: 97% of the 48 h change at 24 h, DERIVED). First-order fits give about 10 to 21 h (DERIVED), with the curve closer to a delayed sigmoid.
- In vivo interneuron rate: down and back within about 1 day, about 24 h ahead of pyramidal cells (Hengen 2013; Ma 2019; Kuhlman 2013 abstract).
- Slower, larger inhibitory rewiring: 3 d (70 to 80% loss of evoked inhibition, Li 2014) to about 1 week (Xue 2014).
- JUDGEMENT: a 1-day tau_I sits inside the printed range, at the slow end of the synaptic data (about 0.4 to 1 day) and matching the in vivo interneuron rate recovery (about 1 day). It is not too fast by these sources. With tau_I near 1 day, the inhibitory loop works on the same time scale as day-to-day changes in event load. So it will partly follow and offset them, rather than averaging them out. (DERIVED, first order: a step in load held for one day is about 63% compensated by the end of that day.) Printed tau_I data are cortical or from hippocampal cultures; CA3 in vivo: NOT FOUND.
