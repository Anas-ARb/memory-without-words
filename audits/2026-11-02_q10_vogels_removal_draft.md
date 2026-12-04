# Q10 draft: the set-4 Vogels rule removed from the base without the package (proposed D45; text only, for the owner)

Date 2026-11-02. Neuro-auditor draft. Nothing built, nothing run, no file other than this one written. No .env or secret read; no email or personal data sent anywhere.

**Tags.** SHOWN [key] = in a committed project file (keys below). VERIFIED = I read it in the code or file today. NOT VERIFIED = stated but not checked by me. OWNER-READ = read by the owner, not re-read. DERIVED = my arithmetic on SHOWN numbers, shown. ESTIMATE = forecast with stated inputs. MINE = my choice or reading. P = probability of a prediction.

Keys: [ca3lit] audits/2026-11-02_ca3_inhibitory_plasticity_literature.md; [s4lit] audits/2026-11-02_set4_vogels_literature.md; [d42r] audits/2026-11-02_d42_report.md; [d43r], [d44r] the D43 and D44 reports; [r6a] results/d37_r6_cloud/results/d37_r6/evaluate.json; [TL n] TUNING_LOG.md line n; [DEV Dx] DEVIATIONS.md entry Dx; [RQ] RESEARCH_QUEUE.md.

**Owner (verbatim, RQ Q10).** "Queue (after D43, before the lesion suite): an entry removing the Vogels set-4 rule from the base without the package, like D37 for set 1. Basis: Q7a measured mechanism; Udakis 2020 (CA1 PV timing gives only iLTD, opposite sign); Joseph and Turrigiano 2017 (circuit-level). Literature step on CA3 inhibitory plasticity first; state which past multi-day results carry the slide." Addition: "besides removing the set-4 Vogels rule from the base and listing every past multi-day result that ran with it from day 3, state what set 4 does afterwards. Recommended: static in the base; inhibitory regulation only through the D43 population controller when the package is on."

## 0. Summary

- **Switch (recommended, option A):** a runner key `q10_set4_static` (default false = today's base) that sets `istdp_eta` to 0 at construction. The kernel then skips every set-4 update (both Vogels branches sit behind `do4 = plastic_on and eta4 != 0`, VERIFIED cpm/circuit_d36.py lines 54, 133 to 137, 152 to 159). Everything else, including the state-hash composition, r0 and alpha, stays as today.
- **Set 4 afterwards:** in the base, every CA3i to CA3 weight stays at its start value (3.0 mV) for all lived time. In the package (D43 pkg_v2) set 4 moves only by the population factor, as today; the Vogels path is already overwritten there (VERIFIED, section 1.3), so pkg_v2 runs are predicted bit-identical with the switch on.
- **Carries the slide:** 10 run groups, 57 runs (section 3). Only one is a current-base result: **D37 R6a days 3 and 4** (gate (c) 0 of 4, cue means, rates, set distributions). That must be re-scored. The rest are old-version records (stand, not baselines) or mechanism evidence (they stand as the basis).
- **Re-checks:** an R6a-type 4-day B01 run at S10c on fresh seeds 111 to 114 (gated), plus 101 to 104 with the switch on (report-only, paired with R6a). One neura-1 wave, 36 to 57 min, 0.15 to 0.23 EUR (section 6).
- **Build checks:** about 10 to 30 min on the PC, 0 EUR.

## 1. The removal

### 1.1 Three ways to switch it off

| Option | What changes | Bit-identical days 1 and 2? | State hash | Set-4 weights at start | Package (pkg_v2) | Risk |
|---|---|---|---|---|---|---|
| **A. `istdp_eta` 0** via a new runner key (as D37 set wstep 0) | kernel `eta4 = 0`, so `do4` false: no set-4 line runs (VERIFIED circuit_d36.py 54, 348) | yes: set4_gain is 0 on days 1 and 2 anyway (a0/d13.py 114, VERIFIED), so the kernel already skips set 4 there | same composition: w[inh4], alpha, set4_gain still hashed (a0/d13.py 81, VERIFIED); r0 and alpha still computed on day 2 | unchanged (3.0 mV; build untouched) | predicted bit-identical: today the line computes w x o1d with o1d exactly 1.0 (lam_o1 0.0 when tau_O1 is inf, a0/pkg.py 320 to 321, VERIFIED), then clips; with eta 0 the line is skipped; same result if w is inside [0, 15] (C5 checks it) | removes O1 in the retired P-A package (finite tau_O1; O1 sits behind the same `do4` gate): a guard must refuse that composition (C6) |
| B. `set4_istdp` false | D13Circuit makes inh4 all false (cpm/circuit_d13.py, VERIFIED); runner skips r0 and alpha; state hash drops set 4, alpha and the gain | spiking predicted equal (set 4 is static either way; DERIVED, NOT VERIFIED), but the **state hash differs from day 1** (fewer arrays hashed), so a hash identity against today's base fails | changes | unchanged (synapses still built by cpm/circuit.py 133 with plastic 0, VERIFIED) | **breaks it**: pkg i4 = nonzero(inh4) is empty (a0/pkg.py 310, VERIFIED), so the D43 population controller acts on no synapse; D44's set-4 factor has nothing to read | also empties every set-4 report field and turns lesion L1 (set 4 reset to 3.0 mV) into a no-op |
| C. `istdp_from_day` 99 in the base only (the D29 twin (i) form, B01S4OFF [DEV D29 item 2]) | set4_gain stays 0, so `eta4` 0 | yes | hashed gain is 0 instead of 1 from day 3 (one scalar differs from today) | unchanged | unaffected (pkg sets its own istdp_from_day 1, a0/pkg.py 58, VERIFIED) | harnesses rewrite this key: D36 enter_nursery sets 2 [TL 923], pkg sets 1, D42 OFF sets 3 (a0/d42.py 47, VERIFIED); a rewrite silently re-enables Vogels |

**Recommendation (MINE): A.** It is the D37 pattern (a step size at construction, kernel source and hash unchanged), it keeps the hash composition, r0 and alpha (so the Q7a-type rate/r0 report keeps working as a diagnostic), it cannot be re-enabled by a harness that rewrites istdp_from_day, and it also closes the trap the D43 builder recorded: "the kernel applies the Vogels update to set 4 whenever O1 is off" [DEV D43 item 2], with alpha 0 when istdp_r0_days is 99 in the package (pure potentiation). New version under D11, hash recorded at build.

### 1.2 Set 4 in the base afterwards

Static at 3.0 mV per synapse (start weight, D13 item 2 [DEV D13]) for all lived time, sleep included (sleep gain was already 0). The base then has **no CA3 rate homeostasis at all**: D13 retired theta and made set 4 "the only CA3 rate rule" [DEV D13 item 1]. Fast feedback inhibition (CA3 to CA3i to CA3, fixed weights) remains. Lesion L1 (set 4 reset to 3.0 mV) becomes a no-op in the base and should be dropped from base lesion lists.

### 1.3 Set 4 in the package (D43 pkg_v2)

VERIFIED in code: pkg_v2 keeps O1 on with tau_O1 "inf", so lam_o1 = 0.0 and o1d = exp(0) = 1.0 exactly (a0/pkg.py 135 to 138, 317 to 321; o1d initialised to ones, cpm/circuit_pkg.py 182). At a CA3i spike the kernel's Vogels value is replaced by w x o1d (circuit_d36.py 134 to 136); at a CA3 spike the Vogels loop breaks at once (152 to 155). Set 4 moves only through `pop_update` in the runner, once per waking window (a0/d43.py 129). So D42 R10 (P-A, finite O1), D43 and D44 never ran the Vogels rule. Under option A, pkg_v2 is predicted bit-identical (C5 gates it).

## 2. Basis

**2.1 Q7a, measured (R6a seed 101, S10c, no package).**
- Tight clip test: possibly clipped 8,718 of 958,179 set-4 synapses on day 3 and 18,636 on day 4 [d42r].
- Non-ensemble cells (6,953 on day 3, 6,865 on day 4): r_eff/r0 5th/50th/95th 0.13/0.25/0.63 and 0.20/0.32/0.63; (a + b)/2 median 4.03 and 3.13 against 1 for independent spikes (method check 1.984 to 1.990 against 2); 99.9% and 99.8% of gainers have r_eff below their own rate [d42r].
- Ensemble cells: r_eff/r0 median 0.96 (day 3) and 0.74 (day 4) [d42r].
- Reading [d42r, DERIVED there]: CA3i spikes follow CA3 spikes (feedback), so the coincidence terms push the effective target to a quarter to a third of r0. Cells below their own set point gain inhibition. That is the slide. The pre-D37 D29 diagnostic (ii) showed the same sign: non-ensemble cells 70 to 83% net positive while below r0 [TL 805].
- Its output in R6a [r6a, VERIFIED today]: set 4 1.000/1.000/1.000 on days 1 and 2; day 4 1.031/1.445/2.239 (seed 101). CA3 0.447 to 0.342 Hz from day 2 to day 4 (DERIVED -23.5%; seeds 102 to 104: -22.6, -24.0, -20.6%). CA3i 12.85 to 8.62 Hz (DERIVED -32.9%). Cue mean 11.62 to 9.07% (101).

**2.2 Literature (Q10 step done, [ca3lit]; [s4lit]).**
- A Vogels-form rule (symmetric coincidence potentiation plus a rate target) at any hippocampal inhibitory synapse: NOT FOUND [ca3lit 2]. Adult paired-timing data at CA3 interneuron to CA3 pyramidal synapses: NOT FOUND [ca3lit 1a]. Per-cell CA3 inhibition tracking each cell's own rate: NOT FOUND [ca3lit 4].
- Hippocampal timing data mostly have the opposite sign at perisomatic synapses. Udakis 2020, CA1 PV: iLTD at 0 ms (106 +- 3% to 72 +- 6%, n 13) and at -60 ms, none at +60 ms; "iLTD but no iLTP" [s4lit 6]. Woodin 2003 and Ormond and Woodin 2009: coincidence weakens inhibition via E_GABA [ca3lit 2]. Potentiating cases are dendritic SST (Udakis 2020; Jablonska 2026) or neonatal CA3 (Gubellini 2005, P4 to P8, lost from P12) [ca3lit].
- Inhibitory homeostasis is circuit-level: in Joseph and Turrigiano 2017, single-cell firing moved to about 260% and about 30% of control while mIPSC amplitude stayed 21.4, 21.6, 21.6 pA (p = 1); "possibly circuit-level mechanism" [s4lit 3]. This matches the D43 population controller, not a per-cell r0.
- CA3 rates flat across days, about 0.3 Hz (Karlsson and Frank 2008, null result, no equivalence bound) [s4lit 5]; CA2/3 PV and SOM activity falls in novelty (Hainmueller 2024) [ca3lit 3], the reverse of a rule that grows inhibition while cells fire below r0 early on.

**2.3 What cannot be claimed.**
- That CA3 inhibitory synapses are not plastic. The search found no CA3 timing data, which is absence of evidence. Per-cell, multi-day growth of somatic inhibition exists in CA1 through NPAS4 (Bloodgood 2013; Hartzell 2018, juvenile, 4 days) [ca3lit 3, 4].
- That a static set 4 is biology. It is the removal of an unsupported rule, a declared simplification.
- That the base is stable for weeks without the package. After removal it has no CA3 rate rule (1.2).
- That the Q7a size holds beyond seed 101 at S10c. It was measured on one seed, and the ensemble top quartile is still partly excluded (0.233 and 0.450 excluded fractions) [d42r].
- That removal restores gate (c). That is a prediction (5.2).

## 3. Past results and the slide

**Rule (MINE).** The slide acts only where set 4 learned on lived day 3 or later, with no O1 overwrite. Runs with plasticity off, runs of at most 2 lived days, and package runs with O1 on did not run it.

### 3.1 Results that ran the Vogels rule from day 3 (carry the slide)

| # | Entry or run | Days lived (set-4 active) | Seeds, runs | Result produced | Depends on day 3 and later? | Status under Q10 |
|---|---|---|---|---|---|---|
| 1 | D13 smoke, version d8b96d72 [TL 390; DEV D13] | 4 (3 to 4) | 101, 102; 2 | FAIL at the day-3 cue floor; ens/other 1.07 to 1.18 | yes | record stands (D13 FAILED); old version, not a baseline; no re-score |
| 2 | D13b re-smoke, 80c1c1fa [TL 406; DEV D13b] | 4 (3 to 4) | 101 to 104 (103, 104 evidence); 4 | gate (c) PASS (day 4 7.86 and 8.08% against day 2 6.68 and 7.07%) | yes: the day-4 recovery was the Vogels claim | record stands for its version; its reading ("the rule ends the sparsening") does not carry to the Q10 base |
| 3 | D13 48-day decision, 80c1c1fa [TL 414 to 433] | 48 (3 to 48) | 101; 1 | PASS item 4 (day-38 min cue 5.875%, set 4 at a bound 6.83%); silent tail 206 of 800 by day 48 | yes | record stands; superseded as a stability reference; the silent-tail watch item [TL 430] is a Vogels per-cell r0 property, moot in the base |
| 4 | A0c, 80c1c1fa [TL 447 to 471; DEV A0c] | 5, freeze after day 5 (3 to 5) | 5 worlds x 5 seeds; 25 | T 0.260 [-0.032, 0.541]; A1 0.026; A3 -0.210; P13 missed (r0-window artefact) | yes | exploratory record stands, no re-score; the r0-window watch item [TL 468] is moot in the base |
| 5 | D17 arms N and C, 77c57dc7 [TL 575, 601; DEV D17] | 5 (3 to 5; arm C ceiling 3.0 mV) | 101 to 105 x 2 arms; 10 | arm N lost 31%, read 54/150; arm C 118/150 against 135/150, McNemar p 0.00024, FAIL; population set 4 3.0 to 2.29 mV | yes | record stands; departure (c) (the set-4 erosion) is moot in the base; not re-run |
| 6 | D24 confirmation, S10c B01 and B02, pre-D37 [TL 767; DEV D24 rev] | 4 (3 to 4) | 101 to 104 x 2; 8 | gate (c) failed 8 of 8; STOP | yes | already superseded (D37 table: "basis lost") and replaced by R6a; not re-run |
| 7 | D29 diagnostic (ii), B01 pre-D37 [TL 805; DEV D29] | 3 (3) | 101; 1 | per-synapse Y, Al, X; cells below r0 gain inhibition | yes (it measures the slide) | **stands** as mechanism evidence for Q10 |
| 8 | **D37 R6a**, B01 + D37, old set 2 [TL 943 to 947; DEV D37 5] | 4 (3 to 4) | 101 to 104; 4 | days 1 and 2: H1 to H6 pass. Days 3 and 4: gate (c) 0 of 4; cue means 9.1 to 9.4% on day 4; CA3 0.34 Hz, CA3i 8.3 to 9.1 Hz; ens/other 1.78 to 1.90; set 4 to 1.445 median | days 1 and 2 no; days 3 and 4 yes | days 1 and 2 **stand**; days 3 and 4 **must be re-scored**: the only current-base result with the slide (re-checks R-a, R-b) |
| 9 | D42 Q7a, replay of R6a 101 on neura-1 [TL 967, 971] | 4 (3 to 4) | 101; 1 | loose clip test; P27 MISSED | yes (it measures the slide) | stands; superseded by item 10 for the numbers |
| 10 | D42 Q7a re-run, PC [TL 977; d42r] | 4 (3 to 4) | 101; 1 | tight test: r_eff/r0 0.25 and 0.32 | yes (it measures the slide) | **stands** as the basis |

Count (DERIVED): 2 + 4 + 1 + 25 + 10 + 8 + 1 + 4 + 1 + 1 = **57 runs in 10 groups**. Re-score: only item 8, days 3 and 4. Old-version records (items 1 to 6): stand, not baselines (D11). Items 7, 9 and 10: the evidence for removal.

### 3.2 Multi-day or relevant results that did not run it

| Group | Entries [source] | Why not | Status |
|---|---|---|---|
| Before D13 (CA3i to CA3 fixed; theta rule instead) | D4, D4b 48-day [TL 154], A0, A0b [TL 312, 331], D10 on 697c5a79, D12 | set 4 not plastic before D13 | unaffected by Q10 (they carry theta, not Vogels) |
| Separate model | D5 (brian2 ca3net), D5v | D5v declared [DEV D5v]; no D5v run record found in TUNING_LOG or results/ (NOT VERIFIED beyond that search) | unaffected |
| Plasticity off throughout | D13 build check (b) days 1 to 5 [TL 434]; D15, D15s [TL 525, 558]; D36 R2 and D36a R2 (D10, 5 days) [TL 896]; D36 R4; D41 calibration; D30 | set 4 never moves with plasticity off | stand |
| At most 2 lived days (set 4 inactive by rule) | D14, D16 checks; D18, D20, D21 (set 4 gated 3.0 mV at the freeze); D22; D24 stage A and B grid (36 two-day runs); D27r, D27r re-run; D36 R5 and options C to G; D37 C1 to C5, R5, R6, R6 follow-up; D39; D41 confirmation | gain 0 on days 1 and 2 | stand |
| 4 days, set 4 never active | D29 twin (i) B01S4OFF, 101 to 104 [TL 833] | istdp_from_day 99 | stands. It is the only past multi-day static-set-4 run, but on the pre-D37 base: there set 4 raised the day-4 cue mean by 0.90 to 1.30 points, because set-1 pair STDP drove the sparsening. D37 removed that driver, so it does not predict the Q10 base |
| Package, Vogels overwritten (O1 on) | D31 to D35 checks; D42 R6.9, R7, R8, R9, R10 (8 settling days, set 4 down by O1) [TL 965 to 975]; D43 4.0 to 4.3 and addenda [TL 979 to 985]; D44 C1 to C8 and 6 pilots [TL 987, 989] | kernel overwrite (1.3) | stand. pkg_v2 runs (D43, D44) are predicted bit-identical under option A (C5). P-A runs (D42 R9, R10) would change under A, but P-A is retired by D43 |
| Never run | D25, D26, D28 (stopped by D24 [TL 767]); D33 48-day | none | none |

## 4. Build checks (PC, gated; a fail stops Q10 and goes to the owner)

All at 800 cells, D37 base (D36a + D37, r_on 2.804 Hz, a0/params_d42_800.json composition with every package switch off), seed 101, world 1, 4 lived days, unless stated.

- **C1 switch-off identity.** With `q10_set4_static` false, the new code equals a reference run made at the pre-switch commit: state hash, V hash, spike count and the set-4 weight hash at every day boundary, days 1 to 4. P 0.97.
- **C2 static set 4 while plastic.** Switch on: every set-4 weight equals its build value (3.0 mV) bit for bit after every run() call on days 1 to 4, sleep included. Plasticity really on: sets 2 and 3 and BTSP show nonzero change on days 3 and 4. P 0.98.
- **C3 days 1 and 2 unchanged.** Switch on against C1's switch-off run: state hash, V hash, spike counts and alpha (r0) equal at the end of day 1 and day 2. P 0.97 (DERIVED: set4_gain is 0 there, so both runs skip the same lines).
- **C4 D37 C2 still holds.** Max |wstep| over set 1 exactly 0 after every run() call, both arms. P 0.98.
- **C5 package identity.** pkg_v2 (D43 composition, kappa_pop from a0/params_redesign_800.json) with the switch on equals D43 seed 101's records (results/d43/pilot_s101.json: daily, pkg_daily, boundaries) on S1 to S4 to every digit, as D44 C2 did. P 0.9 (risk: a weight sitting exactly at a clip bound, where today's w x 1.0 then clip and the skipped line could differ; none at a bound in D43 [d43r]).
- **C6 guards.** The run refuses `q10_set4_static` together with finite tau_O1 or pkg_o1 false inside a package (both would silently change or restore set-4 learning). It also refuses any harness that sets istdp_eta nonzero after construction. Unit test, free.
- **C7 reports.** The set-4 report fields still fill (1.000/1.000/1.000 every day), r0 and per-cell rate/r0 are reported each day, and the new version hash differs from D37's. Free.
- **Cost (ESTIMATE).** Assumes about 2.4 min per 800-cell lived day per job. DERIVED from D43 addendum 3: 22 min for 2 seeds x 9 days [TL 985]. NOT VERIFIED that those two jobs ran in parallel. C1 (2 jobs), C2/C3 (1 job), C5 (1 job): 4 jobs x 4 days. At 3 to 4 jobs in parallel (800-cell jobs about 330 MB, 4 x 0.33 = 1.3 GB): 4 x 2.4 = about 10 min. Serial: 4 x 4 x 2.4 = 38 min. So **10 to 38 min PC, 0 EUR**.

## 5. Re-checks after removal

### 5.1 Design

- **R-a (gated): R6a-type 4-day B01 check at S10c.** B01 + D37 + Q10 switch, old set 2, D36 off (as R6a). Fresh seeds 111 to 114 (MINE; check the seed register first: 101 to 110 are used at S10c by D24, D27r, D39, D41). World 1, PC-built and shipped (D38 guard). Gated: H1 to H6 on days 1 and 2, and **gate (c)** (day-4 cue mean at or above day 2) on at least 3 of 4 seeds. Report: H1 to H6 on all 4 days, cue means per day, cues under 5%, rates per layer per day, ens/other, every plastic set's 5th/50th/95th per day, per-cell rate/r0 (Q7a-type).
- **R-b (report-only): paired arm on 101 to 104.** Same as R-a on R6a's seeds, on neura-1 (R6a's machine). Days 1 and 2 must equal R6a's records (identity check). The day 3 and 4 differences from R6a are the slide's effect.
- Nothing else in section 3 needs a re-run. Items 1 to 6 are old versions, and items 7, 9 and 10 are the evidence. pkg_v2 results are covered by C5.

### 5.2 Predictions (ESTIMATE; inputs from [r6a] days 1 and 2, where set 4 was already static)

Inputs: from day 1 to day 2 with set 4 inactive, CA3 was flat (0.437 to 0.447 Hz), CA3i fell 9 to 12% (14.0 to 14.3 down to 12.3 to 12.8 Hz), and the cue mean moved +0.1, -0.9, -0.7, -1.1 points (DERIVED). The day-1 to day-2 cue drift on 3 of 4 seeds shows another sparsening source (sets 2 and 3 pair STDP, set-1 scaling), so gate (c) is not assured.

| ID | Prediction (R-a unless stated) | P |
|---|---|---|
| Q1 | Set 4 1.000/1.000/1.000 on every day, every seed | 0.99 |
| Q2 | CA3 on days 3 and 4 within +-10% of day 2 on all 4 seeds (R6a: -21 to -24% by day 4) | 0.6 |
| Q3 | CA3i on day 4 9 to 14 Hz on all 4 seeds | 0.7 |
| Q4 | Gate (c) passes on at least 3 of 4 seeds | 0.4 |
| Q5 | Gate (c) passes on at least 2 of 4 seeds | 0.6 |
| Q6 | Cue mean on day 4 10.0 to 12.5% on each seed (R6a 9.1 to 9.4%) | 0.6 |
| Q7 | Ens/other on day 4 within 0.8 to 1.25 x day 2 (R6a about 1.6 x) | 0.55 |
| Q8 | Day 4 5th/50th/95th: set 1 0.90 to 0.95/1.000/1.000; set 2 0.08 to 0.15/0.97 to 1.00/1.85 to 2.05; set 3 0.86 to 0.92/0.99 to 1.00/1.10 to 1.16 | 0.7 each |
| Q9 | H1 to H6 pass on all 4 days and seeds | 0.8 |
| Q10 | Non-ensemble rate/r0 median on days 3 and 4 0.85 to 1.15 (report-only) | 0.6 |
| Q11 | R-b: days 1 and 2 equal R6a to every stored digit | 0.95 |
| Q12 | R-b: day-4 CA3 above R6a's on all 4 seeds; day-4 cue mean above R6a's on at least 3 | 0.85; 0.75 |

**Readings declared now (MINE).** If Q2 fails with CA3 more than 15% below day 2 on at least 3 seeds, the slide was not the main cause of R6a's fall (schedule load or sets 2 and 3 instead). D43's varied and constant schedules showed that event load moves rates [d43r]. Report it, no fix. If Q4 fails while Q2 holds, gate (c) measures the excitatory sparsening, not the inhibitory slide; that goes to the owner with the Q5 (set 2) and Q6 (set 3) entries as candidates. No re-tune inside Q10.

## 6. Cost and machine

- **Build checks:** PC, 10 to 38 min, 0 EUR (section 4).
- **R-a + R-b, 8 S10c 4-day jobs.**
  - PC, one S10c job at a time (RAM above 75%): 8 x 40 min = 320 min (R-a alone: 4 x 40 = 160 min).
  - neura-1 cpx62: one wave of 8 in parallel, about 27 min per job with 4 to 8 in parallel, plus about 9 min boot, setup and fetch = 36 min. That is 36 / 60 x 0.2452 = **0.15 EUR**. Upper bound from R6 + R6a's own server time: 57 min, so 57 / 60 x 0.2452 = **0.23 EUR**.
  - Rule: neura-1 finishes at least 320 - 57 = 263 min earlier (R-a alone: 160 - 57 = 103 min), well over 15 min, so **neura-1**.
  - R-b adds no wall time to the same wave and costs at most the same 0.15 to 0.23 EUR (DERIVED). RAM: 8 x 2.2 GB peak per S10c job [TL 736] = 17.6 GB; fit on cpx62 NOT VERIFIED here, but the "4 to 8 in parallel" measurement covers it.
- **Total:** PC 10 to 38 min plus neura-1 36 to 57 min, 0.15 to 0.23 EUR.

## 7. Note for the later entry (RQ Q11)

The adult evidence puts CA3 inhibitory plasticity on the excitatory drive of interneurons, not on the inhibitory synapse.
- Recurrent CA3 to SR/L-M interneuron synapses show Hebbian, NMDA-dependent LTP, 195 +- 8% at 30 min, stable for 100 min or more (Galvan 2015, rats 35 +- 5 days) [ca3lit 1b].
- Mossy fibre to stratum lucidum interneuron synapses show two forms of LTD, 49.5 +- 4.7% and 58.7 +- 2.9% of control (Lei and McBain 2004); 65 +- 7% (Pan 2019) [ca3lit 1b].
- Mossy fibre to L-M interneuron synapses show LTP of 160.6 +- 19% (Galvan 2008). In CA1 the feedback E to I synapse is anti-Hebbian (Lamsa 2007) [ca3lit].

In the model today, the CA3 to CA3i synapses are fixed: `_connect("ca3", "ca3i", ...)` with the default plastic 0 (cpm/circuit.py lines 112 and 132, VERIFIED). There is no DG to CA3i connection (VERIFIED: no such `_connect` line in cpm/circuit.py). After Q10, the only inhibitory regulation anywhere in the model is the D43 population factor on set 4, so a later Q11 entry would be the first place where E to I plasticity enters. No design here.

## 8. Open decisions for the owner

| # | Decision | Options | Recommendation (MINE) |
|---|---|---|---|
| 1 | Switch form | A istdp_eta 0 by runner key; B set4_istdp false; C istdp_from_day 99 | **A**: hash composition kept, package intact (C5), cannot be re-enabled by a harness rewriting istdp_from_day; plus a guard against finite tau_O1 |
| 2 | Re-check scope and machine | R-a only (fresh 111 to 114); R-a + R-b (adds paired 101 to 104) | **R-a + R-b in one neura-1 wave**, 36 to 57 min, 0.15 to 0.23 EUR: the paired arm assigns cause and adds no wall time |
| 3 | Gate (c) in R-a | gated at 3 of 4 (a miss stops and comes to the owner, no fix); or report-only as in R6a | **gated**, with the section 5.2 readings declared now. My P for a pass is only 0.4, so the miss path is the likely one; that is the honest state, not a reason to drop the gate |

Order after approval: paste as D45 (proposed number), build, C1 to C7 on the PC, then R-a + R-b on neura-1, then the D40 lesion suite.
