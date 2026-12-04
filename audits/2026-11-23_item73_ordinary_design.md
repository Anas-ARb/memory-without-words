# Item 73 (c): design note, ordinary (neutral) memories. Research and design only, 0 EUR, nothing adopted

Drafted by a reading agent from the records; the coding agent checked the salience gains (a0/cf.py lines 21 to 25: g66d50 bite 6.6, danger 5.0, meal and sale 2.0, others 1) and added the note on candidate A.

Written 2026-11-23 PC clock. No run, no code change, no commit. The owner chooses. Tags: **verified (source)** or **hypothesis**. Fact ids are from facts/facts.csv.

## 0. The gap, from the records
- Ordinary memories (sleep, talk:*): gated recall 0.19 to 0.27, strict 0.55 to 0.65 (audits/2026-11-23_item70c_report.md, section 2). Strong (bite, danger): about 0.44 to 0.61 gated, 0.64 to 0.83 filled (item70b_report.md).
- The imprecision is in the circuit's own gated recall of ordinary memories, not in the filler: with the count rule 4 of 5 seeds fill no neutral memory (item70c_report.md section 2). No fill rule can fix it.

## 1. Why strong and ordinary differ in this model (records only)
1. **Salience enters as a gain on eligibility.** q' = min(1, g q) per event group (a0/cf.py:7, 55 to 66). Gains in arm g66d50: bite 6.6, danger 5.0, meal 2.0, sale 2.0, anything else 1.0 (a0/cf.py:21 to 25; sleep gets 1, DEVIATIONS.md CF section from line 5515). q = 0.144 (F0020). Plateau hazard is the same for every group (F0021, 0.145 per window; a0/d36.py). The CF change is switched on at a0/d45.py:326. The DG-instructed plateau choice (core:1.7) is at a0/d45.py:355 and a0/ca2.py:309.
   Result: a strong event recruits several times more plateau cells per window than a neutral one. The model-assumption tag is on the gain (MODEL-ASSUMPTION, DEVIATIONS.md CF).
2. **The scorer's "strong" set is just bite and danger** (a0/score68.py:27, a0/score70a.py:28). Everything else is "neutral", though meal and sale carry gain 2.0.
3. **Event frequency comes from the world, not the circuit.** Bite and danger are rare, per-visit and place-kind bound (cpm/world.py:34 to 44); talk has TALK_P 0.35 (cpm/world.py:46). Test worlds 1001 and 1170 add repeated bite and danger at fixed places (DEVIATIONS.md CP section).
4. **Repetition counts.** Lived days 1 to 5, place-cued recalls only: strong tested memories 0 to 1; ordinary memories 94 of 116 had 0 and 5 of 116 had 4 or more (audits/2026-11-23_item70a_report.md section 1). With re-exposures counted, strong get 3 to 4, neutral k is 0 for sleep and 0 to 3 for talk (item70b_report.md count table).
5. **Open question already on record:** at g 1 a neutral talk memory never forms a core even after 5 exposures (own-core inputs about 2.5; DEVIATIONS.md CF section, "Open game-design question").
6. **Cortex-fill side:** salience gain on fill was +0.047 (line +0.05, not met); neutral filled strict 0.19 to 0.79 (audits/2026-11-20_item68_report.md, Salience). Score file audits/scores/2026-11-20/score68.json.

So in the records strong and ordinary differ in (a) eligibility gain, (b) number of exposures. The lived plateau schedule is the same for both; I found no separate plasticity rate for neutral memories.

## 2. The five brain-way questions, for ordinary memories
1. **Region.** CA3 recurrent core (the same ensemble that holds strong memories), read out at CA1r(G); consolidation target a cortex-like layer (Item 68). Hypothesis that this is where ordinary memories belong; it is where the model already stores them.
2. **Separate module?** No. Same circuit, same plasticity; ordinary memories are the low-gain, low-count end of one continuum. A separate "ordinary store" would be a script. Hypothesis (design choice).
3. **If missing.** Today this is the case in effect: a neutral event leaves a small core, recall 0.19 to 0.27, and the filler adds 0.00 to 0.03 (item70c_report.md). If the pathway were removed entirely, ordinary events would leave no trace. That matches daily life poorly (people remember some neutral talk), hypothesis.
4. **Not 100%, strong and emotional better.** Already true: strong 0.44 to 0.61 vs ordinary 0.19 to 0.27. Real people do keep emotional memories better: BLA stimulation prolongs weak DG LTP from hours to 8 h, blocked by propranolol (F1467, verified, Frey 2001); behavioural tagging needs a novelty or salient event within about 1 h before to 2 h after (F1471, verified, Ballarini 2009). The size of the effect in the model (gain 6.6 vs 1) is larger than the sourced multiplier (x2, range 1.5 to 3: F1486, DERIVED by the project, an assumption when applied to CA3: hypothesis).
5. **From connections and learning, not scripts.** Recall strength should come from how many plateau-driven weight changes a memory received and from the learned CA3 weights, not from a "neutral" flag. The gain table in a0/cf.py is itself a per-group script (MODEL-ASSUMPTION); any candidate below that keeps a group list inherits this. Replacing the group gain by a neuromodulator signal (arousal) read from the event is the brain-way form: hypothesis.

## 3. Sourced biology
| Claim | Status |
|---|---|
| CA3 model scale and connectivity: 8,000 pyramidal, 150 basket, PC-PC p 0.1 (Ecker 2022 eLife, F0509) | verified (Ecker 2022, facts F0509) |
| Plateau-gated BTSP rule used in set 3 (Li 2024 Cell, F1290 to F1293) | verified (Li 2024 STAR Methods, owner PDF) |
| New CA1 fields accumulate faster in familiar (tau 3.9 trials) than novel (6.4) context (F0083, F0084) | verified (Priestley 2022) |
| Dopamine, noradrenaline and BLA reinforce weak plasticity within about 1 h of the event (F1467, F1471, F1474, F1476) | verified (primary papers, rows tagged VERIFIED or abstract-only per row; F1467 abstract-only in part) |
| LC input to CA3 is needed for one-trial novel learning (Wagatsuma 2018, F1476) | verified (Wagatsuma 2018) |
| Sharp-wave ripples start in CA3 (F0959, Behrens 2005); SWR can be generated by disinhibition from competing interneuron populations in a CA3 spiking model (Evangelista 2020 J Neurosci 40:7811, abstract read online 2026-11-23 at PMC7548694; not in the fact library) | verified for the abstract only; constants not read |
| Replay in a recurrent network is stable only with inhibitory plasticity; replay lost at or below 50% of the Fig 1 inhibitory plasticity weight (P1 Liao 2024, Fig S5 legend; item68h_constants.md) | verified (P1 legend text); P1 STDP constants unreadable |
| Sleep scales CA3 inhibition to about 0.30 of waking; triplet STDP constants; rate-gated learning (P3 Dutta bioRxiv 2025; item68i_constants.md) | verified (P3 Table 1), preprint, not peer reviewed |
| P2 (bioRxiv 2024.08.16): E-E STDP 0.2 nS, tau 62.5 ms, cap 3 nS; global inhibition accuracy about 60% | verified as text (item68h_constants.md); update equation is an image |
| P4 (arXiv 2604.20679): ACh-gated Hebbian rate reduced 5e-3 to 1e-3; BCM constants | verified for those numbers only; BCM rate not stated |
| Replay biases toward salient or recent memories | hypothesis (item68f_replay_design.md marks it TO VERIFY) |
| Strong stress can impair rather than aid consolidation (F1475; intensity-dependent, F1484) | verified (abstracts) |
| Salient events raise the odds that neutral events near them in time are kept (behavioural tagging, F1471, F1473) | verified in rodents (Ballarini 2009, Wang 2010 full text) |
| Ordinary memories in this model would improve if given gain 2 | hypothesis |

## 4. Candidate mechanisms (up to 3; adopt none)
Wave cost basis: 5 jobs on cpx62 took 1.1 to 1.3 h, so 1.1 x 0.2452 = 0.27 EUR to 1.3 x 0.2452 = 0.32 EUR per wave, plus a Stage 1 smoke on the PC at 0 EUR. Last-item spend was 20.62 EUR cumulative, cap for the open item 1.50 EUR (OWNER_QUEUE.md line 1661).

**A. Rest replay of recent activity (Item 68f design, step 1, on a copy).** Coding agent note: this route has already failed four times in this circuit (Items 69, 69b, 69c, 69d: no bursts, all-or-none, runaway); it would first need a real brake in rest (option B, reviewer odds 0.25), so its odds are low. Reactivation counts for ordinary memories come from rest bursts biased by recent activity, not from their rare exposures. Biology: SWR from CA3 (F0959), disinhibition in sleep (Evangelista 2020, P3). Test: wave of 5 seeds, rest 20 s per night on a copy, plasticity off, count bursts that re-fire at least 50% of each ordinary core; cortex fill on those counts.
Cost: about 0.32 to 0.44 EUR (68f estimate, 1.3 to 1.8 h), cap 0.50.
Pass line the OWNER must set, for example: ordinary replay count k >= 2 on >= 4 of 5 seeds AND ordinary filled recall at least X (owner's bar was 0.60 for ordinary in 70c) AND strict >= Y (owner's number) AND guard G2 <= 1.25 on 10 of 10. Risk: if replay favours strong memories (hypothesis), ordinary k may stay 0.

**B. Nearby-in-time capture of neutral events (behavioural tagging).** A neutral event within about 1 h before or 2 h after a salient one gets the capture multiplier x 2 (F1486, F1487), replacing the fixed group gain. Test, step 1 on the PC, 0 EUR: count how many ordinary memory events in worlds 1001 and 1170 fall inside that window of a bite or danger; if almost none, B cannot help and stops. Step 2: one wave of 5 seeds with the window rule on eligibility.
Cost: step 1 0 EUR (a few minutes, read only); step 2 0.27 to 0.32 EUR.
Pass line to set, for example: share of ordinary events inside a window >= Z% (owner's Z) AND gain in ordinary gated recall >= +0.05 AND strict not below 0.55 AND G2 10 of 10. Caveat: capture data are CA1 and DG, CA3 use is an assumption (F1486).

**C. Sharper ordinary recall by inhibitory plasticity in CA3.** Aims at precision (0.55 to 0.65), not recall. Add the P3 proportional inhibitory rule (a = 1, b = 0.05, sourced, item68i_constants.md) so weak cores gain matching inhibition and non-core firing drops. P1 shows inhibitory plasticity is needed for clean replay (Fig S5). Test: PC smoke on the 800-cell check (bit identity when off, no change to other sets), then one 5-seed wave.
Cost: smoke 0 EUR; wave 0.27 to 0.32 EUR; needs code (not done now). P1 constants are unreadable, so P3's set would be a CHOICE between sourced sets (stated in 68i).
Pass line to set, for example: ordinary strict >= 0.80 on >= 4 of 5 seeds without losing more than 0.03 of ordinary or strong recall AND G2 10 of 10. Risk: inhibition can lower recall further.

## 5. Not verified or unknown
- Evangelista 2020 constants and the exact SWR mechanism: abstract only; the paper is not in the fact library.
- P1 and P2 update equations and P1 tau values: unreadable (item68h, item68i).
- Replay bias toward salient memories: no source in the library.
- Whether capture multiplier x 2 transfers from CA1 and DG to CA3 recurrents: assumption (F1486).
- 94 of 116 and similar counts are from 70A's definition of "recall opportunity" and one end-of-day-5 probe; read as given.
