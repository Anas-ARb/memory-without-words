# S10c declarations D23 to D28, drafted for DEVIATIONS.md (neuro-auditor, 2026-11-01)

Text only. Written before any S10c re-tune, route check, D10 or learning run, and before any code for them. Nothing was
run for this draft except arithmetic and one Monte Carlo of the pair rules (Python, seconds). No recall, A1 or hit
number enters any choice below.

Owner decision (2026-11-01), verbatim: "Go on the full S10c build, reordered: re-tune, route checks at scale, D10 on
S10c, then the D21-style one-day learning test at S10c (5 seeds x 2 arms). Run the 48-day decision run only if that
test detects the pairing above the twin. Declare the test 9 amendment (time and 3.0 GB RAM) before any run. Use
neura-1 under the cloud safety rules unless the PC estimate with other programs closed is within 20 minutes. Same
rules throughout: predictions declared first, no tuning on A1, stop where declared."

Basis read: audits/2026-10-31_route_and_reach_declarations.md section 3; DEVIATIONS D5a, D10, D11, D13, D13b, D14, D15,
D16, D18, D21, D22; TUNING_LOG to b2ac2f5; a0/d22.py, a0/d18.py, a0/positive_control.py, a0/params_d21.json,
cpm/circuit.py, cpm/circuit_route.py; results/d22/pilot_on.json; results/d16_checks/check_d.json; TESTS_DECLARED
sections 2, 3, 5, 7, 8; audits/2026-11-01_a1_gap_literature.md; audits/2026-11-01_wmax_402_vs_cap3.md;
D:\PP\neura-cloud (cloud.sh, jobkit.sh, watchdog.sh, cloud_alarm.sh, run_a0c.sh).

Marks: SHOWN = read from a file or computed from shown numbers; ESTIMATE = a forecast; INFERRED = reasoned, not
measured; NOT VERIFIED = a literature claim not checked against the paper.

## Verdict in short

- The owner's order can be declared now, using D22's measured rates for time, memory and cost. Section 10 lists the
  few items that need a measurement first. Each of them is declared as a conditional, never left open.
- Six findings change the outline (section 1):
  - **F1.** The "disjoint ensembles" pair rules of D10, D15 and D18 break at 120 cells. P(two ensembles disjoint) is
    0.161 at 120 of 8,000, against 0.833 at 12 of 800 (SHOWN). In a Monte Carlo, the D10 draw finds no valid pair on
    about 40% of seeds, and the D18 rule keeps about 1.3 of 3 rounds. Re-derived as "at most 6 shared cells".
  - **F2.** The ECi count from D14's own rule is 158, not the pilot's 270. The cell count becomes 14,912, so the
    limit is 15,000.
  - **F3.** D22 set the S10c sizes by patching module constants at run time. A frozen version must carry them in its
    hashed parameter file.
  - **F4.** The pilot divided w_ca3_ca3 by 10. S10c uses 1.7 (D24a), so the re-tuned circuit's speed is not
    measured. The test 9 limit is fixed now from D22 anyway, and every re-tune run reports its own rate.
  - **F5.** The PC watchdog's default 14 h cap would kill the 48-day run early. D28 sets MAX_H.
  - **F6.** "Unitary weights near biology" has two readings for CA3 to CA1: the unitary reading (about 0.9) and D14's
    convergence reading (9.0). The choice also sets the route's group specificity, about 10 against about 2. Both
    go on the grid; the outline does not decide it.
- **Literature step:** done (audits/2026-11-01_s10c_literature_check.md; PIECES rows 41 to 45). It changes one
  carried value: Guzman 2016 puts w_ca3_ca3 1.0 (0.1575 mV peak) below the measured CA3 unitary EPSP. **D24a**
  replaces it with **1.7** (0.27 mV, Guzman's value at about 34 C) and keeps p_ca3_ca3 0.10. Stage A gets a third
  inhibition level for the stronger recurrent drive: 36 two-day runs instead of 28.
- **PC or cloud (owner's answer):** a stage runs on the PC if it is no more than 20 min slower than neura-1. So D24,
  D25 and D27 run on the PC (about 2.8 h of PC time, money 0), and D26 and D28 on neura-1 (11.79 h, 2.89 EUR; 0.26 EUR
  without D28). The owner assigned D28 to neura-1 although the PC estimate is shorter (8.4 h against 10.75 h); each
  stage is re-checked at launch.

## 0. Literature step (owner's standing rule), applied to the re-tune

What was asked: how others set unitary weights and inhibition in CA3 spiking networks of about 8,000 pyramidal cells at
biological connectivity. The check was done against the papers in audits/2026-11-01_s10c_literature_check.md (read in
full for this revision; PIECES rows 41 to 45 added, notes on 24, 36, 38 to 40). The model's peak factors used below
(0.1575 E to pyramidal, 0.250 E to interneuron, 0.217 I to pyramidal) were checked there against cpm/circuit.py.

| Source | What they did / found | Conditions | Did it work | Licence | How it maps to S10c | Status |
|---|---|---|---|---|---|---|
| Ecker et al. 2022, eLife 11:e71850 (PIECES row 6); KaliLab/ca3net code read in audits/2026-10-30_d5_plan.md 1.2 | 8,000 PC and 150 basket cells; PC to PC p 0.1; PC to BC p 0.1 (800 inputs per BC); BC to PC p 0.25 (37.5 inputs per PC); BCs feedback only | Rodent CA3 model; AdEx, conductance synapses, 0.1 ms; recurrent weights learned offline | Replay with offline weights; under our online STDP (D5) it RAN AWAY | CC BY 4.0; code MIT | Same size and the same p_ca3_ca3 0.10. Its BC in-degree (800) lies inside our CA3 to CA3i levels; its PC in-degree from BCs (37.5) lies between our K 30 and 45. nS values are not converted. | SHOWN (code read) |
| Guzman, Schlogl, Frotscher, Jonas 2016, Science 353:1117 (PIECES row 36) | CA3 to CA3 connection probability 0.92% (146 of 15,930 pairs); unitary EPSP 0.56 +/- 0.01 mV (n 40) at about 22 C and 0.27 +/- 0.1 mV (n 5) at about 34 C; decay 80 ms and 54 ms; 1 or 2 contacts | Rat CA3b, acute slices, P15 to 31, up to 8 cells at once | Measurement | Not open access (author manuscript read) | The carried w 1.0 (0.1575 mV) is below both. The peak match is w 3.6 at 22 C and **w 1.7 at 34 C**. The slice probability is a lower bound (cut axons). Its 330,000-unit binary model uses 3,300 inputs per cell. | VERIFIED (full text) |
| Kopsick et al. 2024, J Comput Neurosci 52:303 (PIECES row 24) and Kopsick et al. 2023, Cognit Comput 15:1190 | Full-scale mouse CA3: 75,377 PC (2024); PC to PC p 0.025 (in-degree about 1,884); PC to BC p 0.020 (about 1,508); interneuron to PC p 0.027 (2024) against 0.150 (2023): perisomatic in-degree 47.7 against 463 | Izhikevich cells, Tsodyks-Markram conductances, Hippocampome parameters; 2024 values printed only in Fig. 1a and Table 2 | Yes, for assemblies of 150 to 600 cells | CC BY 4.0 | PC to PC in-degree 1,884 is above our 800, so p 0.10 at 8,000 still gives fewer recurrent inputs than biology. Level K 45 is near the 2024 perisomatic 47.7. The two versions differ 10-fold on interneuron to PC, so Kopsick pins no inhibitory number. No mV values exist. | VERIFIED (2024 figure and table only; 2023 tables) |
| Miles 1990, J Physiol 428:61, PMID 2231426 | Unitary EPSPs from single CA3 pyramidal cells onto inhibitory cells: mean amplitude 1 to 4 mV, can fire them | Guinea pig slices, paired intracellular | Measurement | Not checked | Model peak 0.25 x w, so w 4 to 16; grid w 4 and 8 (1 and 2 mV), the lower half | VERIFIED (abstract) |
| Buhl, Cobb, Halasy, Somogyi 1995, Eur J Neurosci 7:1989, PMID 8528474 | Basket to pyramidal unitary IPSP 450 +/- 238 uV (n 24) at -57.8 mV; reversal about -75 mV; 10 to 12 synapses per pair | Rat slices, CA1 and CA3 pooled, sharp electrodes | Measurement | Not checked | w_ca3i_ca3 3.0 = 0.65 mV lies inside one SD (w 1.0 to 3.2). A current-based IPSP does not shrink near rest, so 0.65 mV is on the strong side at -65 mV and about right near threshold. | VERIFIED (abstract) |
| Sayer, Friedlander, Redman 1990, J Neurosci 10:826, PMID 2319304 | CA3 to CA1 unitary EPSP mean 131 uV (30 to 665), half-width 19.5 ms | Guinea pig slice (MeSH) | Measurement | Not checked | w 0.9 is the unitary reading (0.83); 2.85 (0.45 mV) lies in the range; 9.0 (1.42 mV) is above the largest single connection (665 uV = w 4.2), valid only as D14's convergence reading (F6) | VERIFIED (abstract) |
| Tukker et al. 2013, J Neurosci 33:6809, PMID 23595740 | 34,810 +/- 2,576 synapses per CA2/3 PV basket cell | Rat, EM densities on reconstructed dendrites | Measurement | Not checked | These are synapses from all sources (CA3, EC and others), not CA3 pyramidal inputs or presynaptic cells. Context only: real interneuron in-degree is far above any model's. | VERIFIED (full text) |
| Brunel 2000, J Comput Neurosci 8:183, PMID 10809012 | Sparse LIF network with a **fixed** jump J (0.1 mV; C_E 1,000, C_I 250, tau 20 ms); balance arises when inhibition dominates (g > 4): rate nu_0 = (nu_ext - nu_thr) / (g gamma - 1), independent of J and C_E | Theory and simulation, delta synapses | Yes | Not checked | Supports S10c's approach: hold unitary weights, let inhibition dominate as the in-degree grows. His operating point (J 0.1 mV, C_E 1,000) is near ours (0.27 mV peak, K 800). | VERIFIED (full text) |
| van Vreeswijk and Sompolinsky 1996, Science 274:1724, PMID 8939866 | Balance emerges in large sparse networks with relatively strong synapses (binary neurons) | Theory | n/a | Not open access | The 1 / sqrt(K) weight scaling is not in the abstract; the full text was not reachable. Not used. | NOT VERIFIED (abstract only) |

- **Correction to the first draft.** The draft credited both balance papers with "weights scale as 1 / sqrt(K)".
  That is wrong for Brunel 2000, which keeps J fixed and gets balance from inhibition dominance. 1 / sqrt(K) stays
  NOT VERIFIED for van Vreeswijk and Sompolinsky.
- **Scaling basis, restated.** Unitary excitatory weights are held at their measured peak values. Mean excitation
  then grows with the in-degree. Balance comes from inhibition growing with it until it dominates (Brunel 2000,
  fixed J, g > 4). D24's inhibition levels are set to cover the extra recurrent mean, with one level beyond it. No
  weight is scaled by 1 / sqrt(K).
- **Has anyone hit this exact problem?** No paper was found that scales a reduced current-based LIF CA3 from 800 to
  8,000 cells while keeping unitary weights. Ecker 2022 is still the only recorded spiking CA3 model at 8,000 PCs;
  our D5 run of it ran away under online STDP. S10c keeps what D5 lacked: sum conservation, the caps, lived-time decay
  and set 4.
- **Still not checked:** the DG out-degree (Amaral 1990, 11 to 18). No number is taken from it (D24 item 3).

## 1. Findings that change the outline

**F1. Pair rules at 120-cell ensembles (SHOWN arithmetic and Monte Carlo).**
- **Chance of no overlap.** The chance that two random ensembles share no cell is 0.833 for 12 of 800 and 0.161 for
  120 of 8,000. The expected shared count is 0.18 and 1.8 cells.
- **Monte Carlo over the 9 groups** (5,000 draws per size; presentation rules ignored):
  - D18 rule, mean rounds kept of 3: 2.54 at 12 cells, 1.31 at 120;
  - D10 draw (3 disjoint pairs from unused groups) finds no valid pair: 0% of seeds at 12, about 40% at 120.
- Code that applies these rules: a0/positive_control.py choose_pairs (`not set(ens[Gp]) & set(ens[Gc])`), a0/d18.py
  choose_rounds (skip if `eg & set(ens[g])` for used g; G' must be disjoint).
- **Meaning.** At D16 size, "disjoint" meant "at chance-level overlap" (P 0.83). The same meaning at 120 cells is "at
  most 6 shared cells": P(more than 6) = 0.0021 per pair, P(more than 5) = 0.0092.
- **Re-derivation used in D26 and D27.** Wherever D10, D15 or D18 says "disjoint" or "meets", read "shares more than
  6 cells". The shared count is reported per round.

**F2. ECi count (SHOWN).**
- **D14's rule.** D14 item 3 sets ECi at "1 per 8 of the 288 excitatory cells served" (108 EC5 + 180 event cells).
  At S10c that is (1,080 + 180) / 8 = 157.5, so 158 cells.
- **The pilot.** D22's 270 equals (1,080 + 1,080) / 8 (INFERRED), which counts CA1r, and ECi does not serve CA1r.
- **Cell count.**
  - Total: EC 1,284 + DG 1,600 + DGi 80 + CA3 8,000 + CA3i 1,000 + CA1 400 + CA1i 50 + event 180 + CA1r 1,080 + EC5
    1,080 + ECi 158 = **14,912** (13,628 without EC).
  - EC counts, as in D5a's 11,744 and section 7's population list.

**F3. Sizes must be versioned (SHOWN, a0/d22.py).**
- **The pilot.** It sets `C.POP["ca3"]`, `C.POP["ca3i"]`, `C.EV_ENS`, `CR.REG` and `CR.N_ECI` at run time. These
  live in no hashed file, so D11's version hash would not see them.
- **Fix.** S10c reads its sizes from fields in its parameter file (D24 item 7).

**F4. The pilot's operating point is not S10c's (SHOWN, s10c_params in a0/d22.py).**
- **What the pilot divided by 10:** w_ca3_ca3, w_ca3_ca3i, w_ca3i_ca3, w_ca3_ca1, w_ens_ca1r, w_relay and
  w_eci_in_fb.
- **What S10c uses:** w_ca3_ca3 1.7 (D24a), not 0.1; the outline's point that 1/10 would undo the scale-up stands.
- **Speed.** It depends on spike counts and synapse counts, not on weights. The grid's inhibitory synapses (p 0.12
  and 0.045 at most) total 1.32 M against the pilot's 4.0 M (1.6 M + 2.4 M), out of 14.59 M. So the re-tuned rate is
  likely at or below D22's (INFERRED) as long as rates stay near the pilot's (CA3 0.53 Hz).
- **Test 9.** The amendment uses D22's measured rate, fixed now. Every re-tune run reports its own rate.

**F5. Watchdog cap (SHOWN, watchdog.sh).**
- `MAX_H=${MAX_H:-14}` takes the server down after 14 h up, whatever runs. jobkit's limit is 2 x expected.
- **For D28.** Expected about 10.75 h, so the jobkit limit is about 21.5 h, and the watchdog would act first. D28
  sets the watchdog's MAX_H for that job (D28 item 7).

**F6. "Near biology" for CA3 to CA1 (SHOWN arithmetic).**
- **Two readings.** At K 800:
  - w 9.0 is a 1.42 mV unitary peak (11 x Sayer's mean) and gives 18 mV of mean whole-CA3 drive at 0.5 Hz;
  - w 0.9 matches Sayer's unitary and gives 1.8 mV, D16's mean. The pilot ran it: CA1 0.19 Hz against D16's 0.50
    and 0.57.
- **The route uses the same random weight on CA1r(G).**
  - Register drive: 120 x 0.93 = 112 mV-jumps.
  - Random ensemble drive: 12 x w (10.8 at w 0.9; 34 at w 2.85; 108 at w 9.0).
  - Group specificity, register drive over random ensemble drive: about 10, 3.3 and 1.0. At w 9.0 the random wiring
    alone matches the register: the double count the outline foresaw.
- **Decision for D24.** This is a real choice with a biological basis on both sides, so D24 puts it on the grid
  (stage B). The specificity margin is reported and is not scored.

**Set 4 carries exactly (SHOWN).** If the unitary inhibitory weight is held at 3.0 mV and only p_ca3i_ca3 changes,
D13's set-4 start (3.0), ceiling (15), eta (0.0616) and floor (0) carry unchanged. D13 item 4's "at 0 or at 15 mV"
stays literally true. So "set-4 start and bounds" leave the free list by construction.

**Cap-3 gain basis (SHOWN, partly not measurable before D27).**
- **Set-1 gain.** It is 9 EC(P) inputs x 40 Hz x 4.5 mV x 5 ms = 8.1 mV per unit W. It is unchanged at S10c, because
  EC, p_ec_ca3, w_ec_ca3 and the encoder carry over. That half of cap 3's basis carries by construction.
- **Rate gain.** The mV-to-Hz gain (2.0 to 3.1 Hz/mV at D21) depends on the inhibitory balance the re-tune changes.
  It can only be measured as B minus T in D27. D27 reports it against 2.0 to 3.1 Hz/mV.

## 2. D23 (ready to paste)

## D23 (2026-11-01, before any S10c re-tune, check or learning run; no recall score): the S10c scale deviation, its cell-limit amendment and its test 9 amendment

Why: the A1-gap search (audits/2026-11-01_a1_gap_literature.md, Fix 1: spiking assemblies need about 100 to 150
cells) and the fan-in check (TUNING_LOG 9f5507a: EC(P) fan-in explains R^2 0.78 of per-cell D21 read rates at 12 cells
per ensemble). D22 measured the cost (TUNING_LOG 18a58ee). Owner decision 2026-11-01, verbatim: "Go on the full S10c
build, reordered: re-tune, route checks at scale, D10 on S10c, then the D21-style one-day learning test at S10c (5
seeds x 2 arms). Run the 48-day decision run only if that test detects the pairing above the twin. Declare the test 9
amendment (time and 3.0 GB RAM) before any run. Use neura-1 under the cloud safety rules unless the PC estimate with
other programs closed is within 20 minutes. Same rules throughout: predictions declared first, no tuning on A1, stop
where declared."

1. **Sizes (S10c; SHOWN against D21):**

   | Population | D21 | S10c | Rule |
   |---|---|---|---|
   | CA3 pyramidal | 800 | 8,000 | x 10 |
   | CA3i | 100 | 1,000 | 1:8 as D4b |
   | Event ensemble per group (EV_ENS) | 12 | 120 | 1.5% of CA3 kept |
   | CA1r(G) register, EC5(G) register | 12 per group (108 each) | 120 per group (1,080 each) | follows the ensemble (Fix 1) |
   | ECi | 36 | 158 | D14 item 3: 1 per 8 of the EC5 and event cells served ((1,080 + 180) / 8) |
   | EC, DG, DGi, CA1, CA1i, event cells | 1,284, 1,600, 80, 400, 50, 180 | unchanged | |
   | Total | 4,925 | 14,912 | |

2. **What changes:** the sizes above. The weights and connection probabilities named free in D24 are set by D24's
   re-tune, and the route values by D24's declared rules. The pair rules of D10, D15 and D18 are read at scale as
   "shares more than 6 cells" for "meets" or "not disjoint" (F1; applied in D26 and D27). The 1% G2 and loop items
   become 80 CA3 cells.
3. **What carries over unchanged:**
   - the encoder and EC;
   - DG, DGi, CA1 and CA1i sizes and their EC inputs;
   - every cell constant (tau, refractory, rests, noise);
   - p_ca3_ca3 0.10 (w_ca3_ca3 is set by D24a), w_ec_ca3 4.5, p_ec_ca3 0.15, w_dg_ca3 25, p_dg_ca3 0.0125, p_ev_ca3 0.75;
   - pair STDP (a_plus, a_minus, taus, w_max_factor), sum conservation, lived-time decay, D3 sequences, the event
     drive, sleep;
   - the set-4 rule's form, r0 window, sleep gain 0, start 3.0, bounds [0, 15], eta 0.0616;
   - the BTSP rule of D18 and the D21 gate;
   - every readout definition and every threshold of TESTS_DECLARED section 5. Thresholds are fractions: 5% of CA3
     is 400 cells, 1% is 80.
4. **Cell-limit amendment** (TESTS_DECLARED section 7, as D5a):
   - For circuit versions built under D23 only, the limit is at most 15,000 cells: 14,912 rounded up to the next
     500. EC is counted, as in D5a.
   - This is a cost choice, not a biological one, as D5a.
   - Section 7's population list keeps D14's added groups.
   - All other versions keep their limits (6,000, or 12,000 for D5).
5. **Test 9 amendment, option (ii), for S10c versions only** (declared now, from D22's measured numbers; not
   recomputed after any later run):

   | Item | PC (rate measured) | neura-1 (rate inferred x 1.26) |
   |---|---|---|
   | Measured wall s per simulated s, plasticity on (D22, SHOWN) | 4.011 | 5.054 |
   | Time limit, one 48-day run, one condition, one seed, one process | ceil(1.2 x 4.011 x 7,571 / 3,600) = ceil(10.12) = **11 h** | ceil(1.2 x 5.054 x 7,571 / 3,600) = ceil(12.75) = **13 h** |
   | Peak RAM limit | **3.0 GB** (owner); 1.25 x 2.168 GB = 2.71, rounded up to 0.5 GB = 3.0 | same |
   | Hard ceilings | 20 h and 4 GB | same |

   - **Which limit applies:** the limit of the machine the run is on. Both are reported, as test 9 asks.
   - **Above a limit:** a run above its limit fails test 9 as amended.
   - **Above a ceiling:** a run above a ceiling is stopped, reported as failing test 9, and the owner decides whether
     to continue.
   - 7,571 simulated s = D13's measured 7,142 x 1.06 for the route (ESTIMATE factor).
   - Controls and lesions are separate runs, each with the same limit, as test 9 says.
   - Every other test 9 item is unchanged.
6. **Order:** D24 (re-tune), D25 (route checks at scale), D26 (D10 on S10c), D27 (one-day learning test), and D28 (the
   48-day decision run) only if D27 detects the pairing above the twin. Each stage starts only after the previous
   stage's record is committed and reviewed by the neuro-auditor.
7. **Not changed:** TESTS_DECLARED thresholds, D11 (an S10c version needs its own D10 record before any recall score),
   the frozen files of D6a and every earlier version.
8. **Where and how:** every stage under the PC-or-cloud rule of item 9 and the cloud safety block (section 8 of the
   draft, pasted as D23 item 10).
9. **PC-or-cloud rule** (owner's answer, 2026-11-01, TUNING_LOG):
   - A stage runs on the PC, other programs closed, if its PC estimate is no more than 20 min longer than its neura-1
     estimate. Otherwise it runs on neura-1. Each stage's one-line estimate is re-checked at launch.
   - The PC estimate uses min(free cores - 4, floor((22.3 - 6) / 2.2)) = min(20, 7) = 7 jobs. That is the 70% RAM cap
     on 31.8 GB with about 6 GB baseline, 2.2 GB per job.
   - neura-1 (cpx62, 16 vCPU, 32 GB): 10 jobs by RAM, rate x 1.26, 0.2452 EUR/h plus about 7 min setup.
   - Result: D24 (PC 114 min against 133), D25 (28 against 42) and D27 (21 against 24) on the PC; D26 (88 against
     63) on neura-1. D28 on neura-1 as the owner assigned, although the PC estimate is shorter (8.4 h against
     10.75 h); the launch re-check states both numbers.
10. **Cloud safety block** (CS1 to CS8, section 8 of the draft): applies to every cloud stage (D26, D28, and any
    stage the launch re-check moves to neura-1). PC stages follow the PC rules at the end of that block.

Owner decision: (to be pasted).

## 3. D24a, D24a-rev and D24 (ready to paste)

## D24a (2026-11-01, before any S10c run, after the literature check; no recall score; no A1 used): w_ca3_ca3 1.7 at S10c, replacing the carried 1.0; p_ca3_ca3 0.10 kept

Why: audits/2026-11-01_s10c_literature_check.md section 2. D23 item 3 carried w_ca3_ca3 1.0 as "near biology". Its
unitary peak is 0.1575 mV. Guzman et al. 2016 (rat CA3b, slices) measured 0.56 +/- 0.01 mV at about 22 C and
0.27 +/- 0.1 mV (n 5) at about 34 C, so 1.0 is below both. D24 item 8 makes a change of a carried value its own
deviation; this is that deviation, written before any run.

1. **Weight:** w_ca3_ca3 = 1.7 (0.27 mV peak), the 34 C value. Physiological temperature is nearer 34 C than 22 C.
   - The 22 C value (w 3.6) is not used: it is a room-temperature slice number.
   - The rule is a peak match, as for every other unitary weight in D24 (Miles, Buhl, Sayer). A charge match would be
     higher: 0.27 mV x 54.4 ms decay is about 14.7 mV ms, against the model's 5 ms x w, so w about 2.9 (ESTIMATE).
     Not adopted: it adds loop risk (D5) and is a separate choice. Recorded as a known departure: the model's EPSP
     charge stays below biology.
   - n is 5 at 34 C (SD 0.1 mV, so w 1.1 to 2.3 within one SD). 1.7 is the mean, not chosen from any run.
2. **Set 3 follows its rule:** cap = w_max_factor x w0 = 3.4 mV. Sum conservation, pair STDP and lived-time decay
   act as frozen. D10's set-3 plant (D26) goes to 3.4 mV.
3. **Connection probability: p_ca3_ca3 stays 0.10** (in-degree 800 at 8,000 cells).
   - Guzman's 0.92% comes from slices, where cut axons lower it. It is a lower bound, not the in vivo value.
   - The quantity that sets recurrent drive is the in-degree. Kopsick 2024's full-scale mouse CA3 has about 1,884
     recurrent inputs per pyramidal cell (p 0.025 x 75,377); Guzman's real-size model uses 3,300.
   - p 0.025 at 8,000 cells would give 200 inputs, a quarter of today's, far below either estimate. It would undo
     the reason for scaling up.
   - p 0.10 at 8,000 still gives fewer inputs (800) than biology. It matches ca3net at the same size. Raising p to
     about 0.235 to reach 1,884 would add about 10 M synapses (more than double the run time). Not adopted; recorded
     as a known departure (in-degree below biology).
   - Net: total recurrent drive per unit rate is 800 x 0.27 = 216 mV-inputs, against about 1,884 x 0.27 = 509 in
     Kopsick's in-degree, before the longer real EPSP decay. So 1.7 does not overshoot biology.
4. **Inhibition consequence:** the mean recurrent drive at 0.5 Hz becomes 800 x 0.5 x 1.7 x 5 ms = 3.4 mV, against
   0.2 at D16 size. The balance level is 7.2 + 3.2 = 10.4 mV. D24 therefore adds a third CA3i to CA3 level (K 60,
   14.4 mV) beyond it, so inhibition can dominate (Brunel 2000). [Superseded by D24a-rev item 5: levels K_out 60,
   120, 240.]
5. **Unchanged:** everything else in D23 and D24. Not chosen by A1, a hit or any recall number.


## D24a-rev (2026-11-01, after D24a was pasted (commit 5d75822) and before any S10c run; no recall score; A1 plays no part): CA3 to CA3 weight and connection probability decided together; supersedes D24a items 1, 3 and 4

Owner instruction (2026-11-01), verbatim: "For D24: decide CA3->CA3 weight and connection probability together, not
one at a time. Prefer the 34 C value (0.27 mV) for the weight. State the total recurrent drive per cell (in-degree x
unitary EPSP) for each option against the current one, the runaway risk, and the effect on fix 2's completion
budget. Choose on biology; A1 plays no part."

**Conversion used (SHOWN):**
- In the kernel (cpm/circuit.py, docstring of D4b and the Wmax audit's check), a presynaptic spike adds w to Ie, Ie
  decays with tau_e 5 ms, and V relaxes to v_rest + Ie - Ii with tau_pyr 20 ms.
- Unitary peak = 0.1575 x w; mean depolarisation = K x rate x w x tau_e; slope = K x w x tau_e mV per Hz of CA3 rate.
- Rates: CA3 0.5 Hz (D22 pilot 0.53; D16 0.48 and 0.52).

1. **Joint options** (w at the 34 C value 1.7 = 0.268 mV unless stated; 8,000 CA3 cells; reference = the D16-size
   circuit):

   | Option | w | p | In-degree K | Unitary EPSP (mV) | Total K x EPSP (mV) | Mean recurrent depolarisation at 0.5 Hz (mV) | Slope (mV per Hz) | x reference | Recurrent synapses |
   |---|---|---|---|---|---|---|---|---|---|
   | R, D16 size, 800 cells (reference) | 1.0 | 0.10 | 80 | 0.158 | 12.6 | 0.20 | 0.40 | 1.0 | 0.06 M |
   | A, Guzman's slice probability | 1.7 | 0.0092 | 74 | 0.268 | 19.7 | 0.31 | 0.63 | 1.6 | 0.59 M |
   | B, Kopsick's probability | 1.7 | 0.025 | 200 | 0.268 | 53.5 | 0.85 | 1.70 | 4.3 | 1.60 M |
   | E, D23 as first drafted | 1.0 | 0.10 | 800 | 0.158 | 126 | 2.00 | 4.00 | 10.0 | 6.40 M |
   | C, D24a as pasted | 1.7 | 0.10 | 800 | 0.268 | 214 | 3.40 | 6.80 | 17.0 | 6.40 M |
   | D, Kopsick's in-degree | 1.7 | 0.2355 | 1,884 | 0.268 | 504 | 8.01 | 16.0 | 40.1 | 15.07 M |

   - **Biological per-cell reference:** about 1,884 x 0.268 = 505 mV-inputs (Kopsick 2024's in-degree at Guzman's
     34 C peak). Share of it: A 4%, B 11%, E 25%, C 42%, D 100%. This is before the real EPSP's longer decay (54 ms
     against the model's 20 ms membrane), which makes every option's charge lower than biology's.
   - **What the probabilities mean:**
     - Guzman's 0.92% is a slice value and a lower bound (cut axons), not an in vivo probability.
     - Kopsick's 2.5% is the in vivo-derived probability of a 75,377-cell network. At 8,000 cells it gives 200
       inputs: matching p in a network one tenth the size cuts each cell's inputs to one tenth.
     - The quantity a neuron integrates is its in-degree times the unitary EPSP. Matching it is the biological
       target in a reduced network. p is then a consequence of network size.

2. **Runaway risk per option** (ESTIMATE; the stage-A inhibitory feedback is measured against D16's, which was
   stable):
   - **Inhibitory feedback slope.** It is the push per Hz of CA3 onto CA3i (K_in x w_in x 5 ms) times the inhibition
     per Hz of CA3i onto CA3 (K_out x 3.0 x 8 ms).
     - D16: 12.8 mV/Hz x 0.72 mV/Hz.
     - Stage A's push levels are 12.8 and 19.2 mV/Hz (x 1.0 and x 1.5).
     - So the inhibitory slope is (push ratio) x (K_out / 30) times D16's.
     - D24 as revised before this entry (K_out 30, 45, 60): 1.0 to 3.0 x D16.
   - **Which options that grid balances:**
     - Excitatory slope against D16: A 1.6 x, B 4.3 x, E 10 x, C 17 x, D 40 x.
     - With K_out at most 60, the grid keeps the excitation to inhibition slope ratio near D16's only for A and B.
       B only at its strongest levels: 4.3 / 3.0 = 1.4 x D16's ratio.
     - C and E need a new inhibition range, and D is beyond any K_out with unitary IPSPs inside Buhl 1995's range.
   - **Exact parity is not required.** D16's excitatory loop was weak (0.40 mV/Hz), so its stability had a large
     margin. That is why the revised levels below reach 12 x rather than 17 x.
   - **D5 precedent.** ca3net ran away at the same in-degree as C (K 800, p 0.1) under online STDP. S10c has per-cell
     sum conservation on set 3:
     - each cell's incoming set-3 sum is held to its start, so the mean slope (6.8 mV/Hz for C) cannot grow by
       learning;
     - only redistribution can raise it inside an assembly, by at most the cap (2 x), to about 13.6 mV/Hz on learned
       subsets.
     - D5 had no such conservation (INFERRED from the D5 plan; ca3net's rule is unbounded in sum).
   - **D14 loop checks.** L2 intact/cut measured 0.71 to 1.38 at D16 size. D25 reruns L1 to L4 at scale with the
     80-cell gate. So a loop that runs away at C is stopped and reported there, not tuned.

3. **Fix 2's completion budget** (symmetric CA3 BTSP at set 3; Li et al. 2024; A1-gap Fix 2):
   - At the set-3 cap (2 x w0), each own-ensemble synapse can add w0 above its start. Own-ensemble inputs per
     ensemble cell = ensemble size x p: 12 x 0.10 = 1.2 for the reference, 120 x p at S10c.
   - Extra drive per ensemble cell, with the ensemble at 10 Hz (ESTIMATE rate) and for a synchronous volley:

     | Option | Own-ensemble inputs | Extra mean at 10 Hz (mV) | Extra synchronous peak (mV) | x reference |
     |---|---|---|---|---|
     | R | 1.2 | 0.06 | 0.19 | 1.0 |
     | A | 1.1 | 0.09 | 0.30 | 1.6 |
     | B | 3.0 | 0.26 | 0.80 | 4.2 |
     | E | 12 | 0.60 | 1.89 | 10 |
     | C | 12 | 1.02 | 3.21 | 17 |
     | D | 28 | 2.40 | 7.57 | 40 |

   - **What each option means for Fix 2:**
     - **A and B:** inert, as at D16 size (the A1-gap search's "about 0" at 1.2 inputs).
     - **C:** about 3 mV can lift a weak ensemble cell toward threshold. It stays inside the Fix 2 shared budget, the
       in vivo 6 to 8 mV ramp for set 1 plus set 3 together.
     - **D:** alone would fill that budget.

4. **Choice: option C, w 1.7 and p 0.10 (in-degree 800). The values are D24a's; the inhibition range is new.**
   - **Biology basis:**
     - the weight is Guzman 2016's 34 C mean, physiological temperature;
     - the in-degree is the closest to the in vivo-derived 1,884 that fits D23's declared limits: 42% of the
       per-cell recurrent drive, against 11% for B and 4% for A;
     - the slice probability is corrected upward for cut axons by not using it as an in vivo value;
     - p 0.10 is ca3net's at the same size.
   - **Why not D:**
     - it adds about 8.7 M synapses (about 23 M in all against about 12 M);
     - by D22's scaling (rate rises with synapse count, INFERRED) the 48-day run would take about 17 to 20 h on
       neura-1, above D23's 13 h test 9 limit, and RSS would approach 3.0 GB;
     - its inhibition would need K_out far above any level with unitary IPSPs in Buhl's range.
     - D is rejected on the owner's declared cost limits, not on biology. It is recorded as the biological target.
   - **What is traded off:**
     - a recurrent slope 17 x D16's and a mean recurrent depolarisation of 3.4 mV (C), the D5-sized in-degree, hence
       the highest runaway risk of the affordable options;
     - in return, Fix 2 gets a completion budget that can matter (3.2 mV), and the per-cell drive is the nearest to
       biology the limits allow.
     - B would be the safe choice. It leaves recurrent drive at 11% of biology and Fix 2 inert.
   - **Not used:** A1, readability, any hit or recall number.

5. **Change to stage A's grid** (supersedes D24a item 4 and D24 item 3's p_ca3i_ca3 row):
   - **p_ca3i_ca3 levels:** 0.060, 0.120, 0.240 (K_out 60, 120, 240) at w 3.0 (0.65 mV IPSP, Buhl 1995).
     - Mean inhibition at 10 Hz of CA3i: 14.4, 28.8, 57.6 mV.
     - Inhibitory slope 2 to 12 x D16's (x 1.0 push) and 3 to 12 x (x 1.5 push).
   - **Bounds on the high end:**
     - K_out 240 lies between Kopsick 2024's perisomatic 47.7 and Kopsick 2023's 463. The model's two versions
       disagree 10-fold, so neither bound is firm.
     - Inhibitory synapses at most 0.24 x 8 M + 0.12 x 8 M = 2.88 M, against the pilot's 4.0 M, so D22's rate and
       RAM still bound the cost (SHOWN arithmetic).
   - **The four CA3 to CA3i push levels** (w 4 and 8 at K_in 320 to 960) are unchanged.
   - **Count:** 4 x 3 = 12 combinations x 2 seeds = **24 runs**, as before. Stage B (12 runs) and the confirmation
     are unchanged. Total 36 two-day runs.
   - **Second grid:**
     - over-active (all twelve): p_ca3i_ca3 0.360 with the four push levels, 8 runs (inhibitory synapses up to 3.84 M,
       still under the pilot's 4.0 M);
     - under-active (all twelve): p_ca3i_ca3 0.030 with the four push levels, 8 runs;
     - mixed failures: stop.
   - **Set-4 consequence (carried rule, reported):** eta is per synapse (0.0616 mV, D13). At K_out 240 the per-cell
     inhibitory change per day can be up to 8 x D16's. Nothing is changed for it. D24's confirmation gate (b) (set 4
     at a bound at or under 25% on day 4) and D28 item 3 test it. If it fails, the named next step is a per-cell eta
     scaled by 30 / K_out, as its own deviation.
   - **CA3i floor risk** (ESTIMATE): to cancel 10.4 mV of extra plus baseline excitation, CA3i must fire about
     10.4 / (K_out x 3 x 8 ms): 7.2, 3.6 and 1.8 Hz at K_out 60, 120 and 240. At 240 the test 7 interneuron floor
     (1 Hz) is close.

6. **Predictions** (ESTIMATE; supersede D24 item 9's stage A lines):
   - K_out 60 combinations fail on the over-active side, P about 0.6.
   - K_out 240 combinations fail on the under-active side (CA3 under 0.40 Hz) or on CA3i under 1 Hz, P about 0.5.
   - The winner has K_out 120, P about 0.5 (240: 0.25; 60: 0.25).
   - CA3i 2 to 10 Hz in passing runs.
   - P(at least one combination passes on both seeds) about 0.6.
   - P(a second grid is needed) about 0.35.
   - D25's loop checks pass with the chosen circuit, P about 0.55 (down from 0.6).

7. **Cost** (rates SHOWN from D22; unchanged by this entry because the run count and the synapse ceiling are
   unchanged):
   - PC, 7 jobs: 36 x 212 + 4 x 440 = 9,392 simulated s; 6,867 s = **114 min**, money 0.
   - neura-1, 10 jobs: 7,581 s plus 7 min = 2.22 h, 0.55 EUR.
   - **Choice (owner's rule):** PC.
   - A second grid adds 28 min on the PC, the fallback confirmation 29 min.

## D24 (2026-11-01, before any S10c run; tuning on world 1, days 1 to 4 only; no recall score; no A1, hit or D10/D15 number used): the S10c re-tune

1. **Scope.**
   - Tuning world and days: TESTS_DECLARED section 3. World 1, lived days 1 to 4 (inside days 1 to 38).
   - Circuit seeds 101 and 102 for the grid; 101 to 104 for the confirmation.
   - Circuit: the S10c version of D21 (BTSP on set 1 at cap 3, one plateau per cell per visit window, the D21
     onset gate, set 4 from day 3), condition main.
   - No probe of recall is read and no truth label is joined to any probe.
   - Outputs go to results/s10c_retune/, marked "tuning, world 1, not a result".
2. **Literature condition:** met (audits/2026-11-01_s10c_literature_check.md). Its one out-of-range finding,
   w_ca3_ca3, is handled by D24a. Every grid level below is inside its verified range (literature check, section 7).
3. **Free values, fixed values and rule-derived values** (unitary excitatory weights held; inhibition re-balanced):

   | Value | D21 (D16 size) | S10c | Basis |
   |---|---|---|---|
   | CA3i count | 100 | **1,000, fixed** | D4b 1:8. The 1:10 option existed only to fit 13,000 cells, which D23 makes unnecessary. |
   | p_ca3_ca3i, w_ca3_ca3i | 0.20, 16 (K 160; unitary 4 mV) | **grid, 4 levels:** (0.08, 4), (0.12, 4), (0.04, 8), (0.06, 8): K 640, 960, 320, 480; unitary 1, 1, 2, 2 mV; mean push at CA3 0.5 Hz 6.4, 9.6, 6.4, 9.6 mV | Miles 1990 1 to 4 mV; ca3net in-degree 800; D4b's 6.4 mV push against the 15 mV gap, and x 1.5 |
   | p_ca3i_ca3 (w 3.0 held, = set-4 start; 0.65 mV IPSP, inside Buhl 1995's 450 +/- 238 uV) | 0.30 (K 30) | **grid, 3 levels (D24a-rev):** p 0.060 (K 60; 14.4 mV mean at 10 Hz), p 0.120 (K 120; 28.8 mV), p 0.240 (K 240; 57.6 mV) | D24a-rev items 2 and 5: inhibitory feedback slope 2 to 12 x D16's against a recurrent slope 17 x; K 240 lies between Kopsick 2024's perisomatic 47.7 and Kopsick 2023's 463; inhibition-dominated balance (Brunel 2000). |
   | Set-4 start, bounds, eta | 3.0; [0, 15]; 0.0616 | **carried** | w_ca3i_ca3 is unchanged, so D13's values apply exactly |
   | w_ca3_ca1 (also CA3 to CA1r, random) | 9.0 (K 80) | **grid stage B, 3 levels:** 0.9, 2.85, 9.0 | 0.9 is Sayer 1990's unitary reading (0.83); 9.0 is D14's convergence reading; 2.85 is the geometric middle |
   | w_ca1i_ca1 (also CA1i to CA1r), p 0.30 kept, CA1i 50 kept | 1.2 | **grid stage B, 2 levels:** 1.2, 3.6 | x 1 and x 3 of D16's mean CA1 inhibition |
   | p_ca1r_ca1i | 0.20 (21.6 inputs from CA1r) | **0.02, rule** | holds D14's CA1r input per CA1i cell, so CA1i is not taken over by the 10 x register |
   | w_ens_ca1r (in-register map kept) | 9.3 (n 12) | **0.93, rule** | D14 item 4 formula at n 120: 0.015 x 13,059 / 1.2 / 120 x 0.68 = 0.925 |
   | w_relay (CA1r to EC5, EC5 to event cells) | 7.94 | **0.794, rule** | D14 item 4: 15 / (120 x 0.1575) |
   | ECi count | 36 | **158, rule** | D14 item 3 (F2) |
   | p_eci_in_fb, w_eci_in_fb | 0.20, 16 (in-degree 57.6) | **0.0457, 16, rule** | D14 reuse with its in-degree held (0.2 x 57.6 / 252) |
   | p_eci_out, w_eci_out | 0.30, 3.0 (K 10.8) | **0.068, 3.0, rule** | in-degree held (10.8 / 158), unitary kept, as CA3i to CA3 level 1 |
   | p_ec_eci, w_ec_eci; EC to EC5 | 0.20, 2.5; 0.08, 4.5 | **carried** | per-cell input unchanged |
   | DG to CA3 | p 0.0125 (20 in, 10 out) | **p kept: 20 in, 100 out, fixed** | keeps each CA3 cell's DG input and the 1.25% of CA3 each granule cell reaches |
   | EV_ENS, p_ev_ca3, set-2 count | 12, 0.75 | **120, 0.75; about 16,200 set-2 synapses** | D23 |
   | w_ca3_ca3, p_ca3_ca3 | 1.0, 0.10 | **1.7 (D24a), 0.10 kept; set-3 cap 3.4** | Guzman 2016 at 34 C; in-degree 800 below Kopsick's 1,884 (D24a item 3) |

   - **The DG choice.** Keeping the out-degree at 10 would give each CA3 cell 2 granule inputs at about w 250. Each
     input would fire the cell alone, which is a different separation mechanism for tests 3 and 8a. The rat
     out-degree of about 11 to 18 (Amaral 1990, as cited in the plan) is NOT VERIFIED and is recorded as a known
     departure (out-degree 100).
4. **Grid** (two-day runs, lived days 1 and 2 with guard cues and day probes, 212 simulated s each, SHOWN from D16
   check d):
   - **Stage A**, the CA3 loop: 4 x 3 = 12 combinations x seeds 101 and 102 = **24 runs**. Stage B's values are held
     at the provisional w_ca3_ca1 2.85 and w_ca1i_ca1 1.2.
   - **Stage B**, the CA1 drive and inhibition: 3 x 2 = 6 combinations on stage A's winner x seeds 101 and 102 =
     **12 runs**.
   - Total: **36 two-day runs**, inside the outline's 24 to 48.
   - **Confirmation:** the stage-B winner, lived days 1 to 4, seeds 101 to 104 (4 runs). If it fails, the
     second-ranked stage-B candidate once (4 runs).
5. **Targets and their sources:**
   - **Hard filters** (all must hold on both seeds and both days; a run failing any one is out):
     - **H1. Test 7 day rates for every layer:** CA3, CA1, CA1r, EC5 and event cells 0.05 to 20 Hz; DG 0.02 to 2;
       CA3i, CA1i, DGi and ECi 1 to 60.
     - **H2. Test 7 window and silence items:** no 1 s window above 50 Hz in any excitatory layer; no layer silent
       through a visit window with its input on.
     - **H3. G1 guard cues (D6f):** no cue above 30%, per-cue mean at or above 5.0%, and at most 5 of 24 cues under
       5% on a day. 5 is the most D13b saw on a day-2: seed 103, cues 0, 1, 15, 16, 19. The background rule applies.
     - **H4. G2 seizure items:** at most 80 CA3 cells (1%) above 100 Hz in any 300 ms guard read; CA3i at or under
       60 Hz.
     - **H5. Weights:** in [0, cap], at most 20% at cap per set.
     - **H6.** No harness fault and no traceback.
   - **Score for stage A** (lower is better; mean over two seeds and two days):
     S_A = |CA3 - 0.50 Hz| / 0.10 + |CA3i - 9.5 Hz| / 2.5 + |cue mean - 7.5%| / 1.0.
     - Sources: D13 item 7's bands, CA3 0.40 to 0.60 Hz and CA3i 7 to 12 Hz; D16 measured day 1 and 2 (CA3 0.48 and
       0.52, CA3i 9.0 and 10.9); D13's cue means (day 2 6.68 to 7.07%, 48-day day 38 mean 7.49%).
   - **Score for stage B:** S_B = S_A + |CA1 - 0.55 Hz| / 0.15 + |CA1i - 12.9 Hz| / 2.5.
     - Source: D16 check d (CA1 0.50 and 0.57, CA1i 12.4 and 13.4; SHOWN).
     - Reported, not scored: the route specificity margin, 112 / (12 x w_ca3_ca1).
   - **Reported only:** ensemble/other ratio, per-cell r0 distribution, cells silent in every bin, the wall rate per
     simulated s of every run.
   - **Not targetable here (the cap-3 gain basis):**
     - the set-1 gain (8.1 mV per unit W) is unchanged by construction;
     - the rate gain is measured in D27 only.
6. **Selection rule** (declared before any run; mechanical; scripted in a0/s10c.py and dry-run on the PC):
   - **Stage A.** Among the combinations passing H1 to H6 on both seeds, the lowest S_A wins. A tie within 0.10 goes
     to the one with fewer synapses.
   - **Stage B.** The same with S_B. Stage A's hard filters must still hold in stage B's runs.
   - **Confirmation** (D13b's smoke gate, on all four seeds; the per-cue values are reported in full):
     - (a) test 7 rates on days 3 and 4;
     - (b) day-4 CA3i at or under 60 Hz, and set-4 weights at 0 or at 15 mV at or under 25%;
     - (c) day-4 per-cue mean at or above day 2's.
   - **Never used:** A1, any hit, any D10, D15 or D21 recall number, and any truth label.
7. **Frozen parameter file and hash procedure:**
   1. **New files only:**
      - cpm/circuit_s10c.py: S10cCircuit subclassing D21Circuit. Sizes are read from the parameter fields n_ca3,
        n_ca3i, ev_ens, reg and n_eci. The chunked _connect of D22 item 1 is part of the class. Nothing else changes.
      - a0/s10c.py: grid, selection, confirmation; the runner on D21's.
      - a0/params_s10c_base.json: params_d21 plus the size fields plus the carried and rule-derived values of
        item 3.
      - D21's files are not edited.
   2. **Build check before any grid run** (PC, free, about 2 min; gated):
      - S10cCircuit with the size fields at D16 sizes (800, 100, 12, 12, 36) and params_d21's values must equal
        D21Circuit: seed 101, lived day 1, arm B, same state hash, V hash and spike count. Both run in the same
        check.
      - A fail stops D24 until the code is fixed behaviour-identically.
   3. **Candidate files:** each combination is a0/s10c_grid/<id>.json (base plus its values), with its sha256 logged
      at launch.
   4. **Freeze:**
      - a0/params_s10c.json is the winning candidate, byte-identical (sha256 equal to the logged one);
      - it is committed with the full selection table in TUNING_LOG;
      - version V_S10c = D11's method over D21's version files plus cpm/circuit_s10c.py, a0/s10c.py and
        params_s10c.json, recorded before D25.
      - Every later run file carries params_sha256, V, the sizes and n_cells, and every runner refuses a mismatch.
8. **Stop rule and second grid:**
   - **Stage A.** If no combination passes on both seeds:
     - All twelve fail on the over-active side (CA3 above 0.60 Hz, or H2 or H4 failing): one second grid of 4
       combinations x 2 seeds = 8 runs, p_ca3i_ca3 0.360 with the four push levels (D24a-rev item 5).
     - All twelve fail on the under-active side (CA3 under 0.40 Hz, H3's mean under 5%, or CA3i under 1 Hz): 8
       runs, p_ca3i_ca3 0.030 with the four push levels.
     - Mixed failures: stop and report.
   - **Stage B.**
     - All six fail by CA1 over-activity: 8 runs, w_ca1i_ca1 7.2 and 10.8 crossed with w_ca3_ca1 2.85 and 9.0.
     - All fail by under-activity, or failures are mixed: stop. 0.9 is the unitary floor; going lower is not
       biology.
   - At most one second grid per stage.
   - **Confirmation.** If both ranked candidates fail, stop.
   - **On any stop:** D25 to D28 are not run. A carried value is never changed in a grid; changing one is a new
     deviation.
9. **Predictions** (ESTIMATE, written before any run):
   - **Stage A:**
     - as D24a-rev item 6: K_out 60 over-active (P about 0.6); K_out 240 under-active or CA3i under 1 Hz (P about
       0.5); winner K_out 120 (P about 0.5); CA3i 2 to 10 Hz in passing runs; P(at least one passes on both seeds)
       about 0.6;
   - **Stage B:**
     - w 9.0 fails H1 or H2 (CA1 above 20 Hz or a 1 s window above 50 Hz) at both CA1i levels, P about 0.7;
     - w 0.9 passes test 7 with CA1 0.15 to 0.40 Hz (the pilot had 0.19) but scores poorly;
     - the winner is w 2.85 (P about 0.6), with a specificity margin of about 3.3 (SHOWN arithmetic).
   - **Confirmation:** passes on all four seeds, P about 0.6.
   - **Selected circuit's day-2 rates:** CA1r 0.5 to 2 Hz, EC5 0.1 to 0.7 Hz, ECi 5 to 25 Hz.
   - **Wall rate on neura-1:** 3.5 to 5.1 s per simulated s (fewer inhibitory synapses than the pilot).
   - P(a second grid is needed) about 0.35.
10. **Cost** (rates SHOWN, D22; schedule ESTIMATE):
    - **Simulated s:** 36 x 212 + 4 x 440 = 9,392.
    - **PC, 7 jobs:**
      - stage A: 4 waves x 212 x 4.011 = 3,401 s;
      - stage B: 2 waves = 1,701 s;
      - confirmation: 1 wave x 440 x 4.011 = 1,765 s;
      - total 6,867 s = **114 min**.
      - A second grid adds 2 waves (1,701 s, 28 min) and the fallback confirmation 1,765 s (29 min).
    - **neura-1, 10 jobs (for the launch re-check):**
      - stage A: 3 waves x 212 x 5.054 = 3,214 s; stage B 2,143 s; confirmation 2,224 s;
      - total 7,581 s = 126 min, plus 7 min = 2.22 h, 0.55 EUR.
    - **Choice (owner's rule):** the PC is 19 min faster than neura-1, so **PC**, other programs closed, money 0.
    - **PC rules:** the D13 busy() check (AION2 and Unreal closed), Below Normal, 7 jobs, the 70% RAM cap, a 1% dry
      run of one job and the selection script first, any traceback stops the stage. The selection runs on the PC.
      The frozen file is committed only after the neuro-auditor reviews the selection table.
    - If the launch re-check moves it to neura-1: CS1 to CS8, job_begin s10c_retune 140 (limit 280 min; worst case
      with second grid and fallback about 190 min), cloud_alarm on results/s10c_retune/*.log with DONE, job_fetch to
      D:\PP\cell-place-memory\results\s10c_retune_cloud.

## 4. D25 (ready to paste)

## D25 (2026-11-01, before any code or run of it; build checks, not results; no recall score): D14's route checks at S10c scale on V_S10c, with D16's amended lived form

1. **Version and place.**
   - V_S10c (D24 freeze); world 1, circuit seed 101.
   - Outputs go to results/s10c_route_checks/, marked "build check, not a result".
   - The checks run in parallel where independent and are evaluated in D14's order. The first stopping failure ends
     the evaluation; later checks are recorded "not evaluated".
2. **Checks, with thresholds carried or re-derived:**

   | Check | Form at S10c | Threshold | Carried or re-derived |
   |---|---|---|---|
   | (a) switch off is inert | S10cCircuit with route false against D13Circuit at the same S10c parameters, lived days 1 and 2: state hashes, synapse arrays and cell counts equal | exact | Re-derived form: no stored S10c D13 reference exists, so both run here; days 1 and 2 instead of 1 to 4, because no earlier hash needs to be met. The route-off run is also the twin of item 2's amended lived form. |
   | (b) plasticity off outside the new groups | b1 to b4 of D14 against D13Circuit at S10c parameters, plasticity off, days 1 to 5, freeze L 5; removed synapses = 9 groups x 120 x 20 = 21,600 | exact | Carried form; reference made here |
   | (c) turn-on | drive levels per cell 0, 3, 5, 7.5, 9, 11, 15 Hz; 2 place cues per group; loop cut and intact | c1: hit at 0 drive at or under 0.10. c2: turn-on (realized loop-cut rate at which hit first reaches 0.80) **3.3 to 15 Hz per ensemble cell = 400 to 1,800 spikes/s at 120 cells**. c3: event cues without place input at 11 Hz, hit at or under 0.10 | c1 and c3 carried. c2 re-derived per cell from D14's 40 to 180 spikes/s over 12 cells: the per-cell EC drive and set-1 gain are unchanged, so the band's reasons (6 x the unplanted level; reachable by D15-sized plants) are per-cell reasons. |
   | Loop L1 | every 300 ms read window | at most **80** CA3 cells above 100 Hz | fraction carried (1%, G2), count re-derived |
   | Loop L2 | each drive level | intact at most 2.0 x cut | carried |
   | Loop L3 | test 7's 1 s item, CA1r and EC5 included | no 1 s window above 50 Hz | carried |
   | Loop L4 | lived event windows of (d) | gate: at most **80** CA3 cells above 100 Hz averaged over any lived event window. Reported per window: every such cell, and the count of such cells inside each event ensemble with the maximum over ensembles | re-derived at G2's 1% (owner's answer, 2026-11-01). Owner, verbatim: "At most 80 cells, and report how many fall in any one ensemble." |
   | After-discharge, probe form | 300 to 1,000 ms after each loop-intact cue | each of ens(G), group G's event cells, CA1r(G) and EC5(G) at most max(2 x its no-cue rate, 1 Hz per cell) | carried |
   | After-discharge, lived, D16's amended form | after-event windows, against the route-off twin of (a) | ensemble of a just-active group at most max(2 x twin's rate in the same window, 1 Hz per cell) | carried (gated) |
   | After-discharge, D14's original lived form | as D14 | as D14 | reported only (as D16) |
   | (d) test 7 inside the new groups | days 1 and 2, main | ceiling breach: stop. Floor miss (EC5 under 0.05 Hz, ECi under 1 Hz on a day): recorded test 7 failure of V_S10c, not a stop | carried |
   | (e) added for D27: BTSP switch off | V_S10c with BTSP off against the route version (D16 analogue) at S10c, seed 101, lived day 1 state hash | exact | new; stands in for D21's C1, which compared against a twin that does not exist at S10c |

3. **Stop rule (D14 and D16 unchanged):**
   - (a), (b) and (e) failures are harness faults. Stop, fix behaviour-identically, rerun. Nothing is read.
   - c1 to c3, L1 to L4, the probe after-discharge, the amended lived form or a ceiling breach in (d): stop. D26 to
     D28 are not run. Reported.
   - The only next step named in advance for a loop or after-discharge failure is the cholinergic encoding gate
     (Hasselmo and Schnell 1994, PIECES row 33), with its own entry. Nothing is tuned.
4. **Predictions** (ESTIMATE):
   - **Turn-on:** 8 to 15 Hz per cell, central about 10.5. D16's was 12.2 Hz per cell (145.8/s over 12). The random
     ensemble drive at w 2.85 adds about 34 to the register's 112, so the turn-on falls.
   - **Checks:** P(c2) about 0.75; P(c1) and P(c3) about 0.9 each.
   - **Loop:** L2 1.0 to 1.4, and P(L1 to L4 hold) about 0.55 (D24a-rev). Ten times the cells give more chances for one 100 Hz
     cell, and the recurrent mean is 17 x (w 1.7, D24a). Cells above 100 Hz, when present, cluster in the active
     group's ensemble: the max over ensembles is most of the window's count (ESTIMATE).
   - **After-discharge:** probe form P about 0.85; amended lived form P about 0.75.
   - **Day rates (d):** ceiling breach P about 0.15; EC5 floor miss P about 0.2; ECi day 5 to 25 Hz.
   - **Harness checks:** (a), (b), (e) pass (P about 0.95, code).
   - P(no stop) about 0.45.
5. **Cost** (rates SHOWN):
   - **Jobs, in parallel on 7 slots or more:**
     - (a), two runs: 212 x 4.011 = 850 s each;
     - (b), two runs: 540 x 1.69 = 913 s each, then (c) on (b)'s frozen state: 460 x 1.69 = 777 s;
     - (d): 850 s;
     - (e), two runs: 96.2 x 4.011 = 386 s each.
   - **Critical path:** 913 + 777 = 1,690 s on the PC = 28 min.
   - **neura-1:** 1,690 x 1.26 = 2,129 s = 35.5 min, plus 7 min = **0.71 h, 0.17 EUR**.
   - **Choice (owner's rule):** the PC is 14 min faster, so **PC**, under the PC rules (section 8), money 0.
   - If the launch re-check moves it to neura-1: CS1 to CS8, job_begin s10c_route 50 (hard limit 100 min), DONE
     results/s10c_route_checks/DONE.

## 5. D26 (ready to paste)

## D26 (2026-11-01, before any code or run of it; no learning; no recall of lived experience scored): D10 positive control on V_S10c, seeds 101 to 110, all arms

1. D10 items 1 to 7 and D11 apply unchanged, except:
   - (i) **Version and state.** V_S10c, plasticity-off condition, lived days 1 to 5, freeze L 5. Arm A reads through
     the route, as D15.
   - (ii) **Pair rule (F1).** "ens(G) and ens(G') disjoint" becomes "share at most 6 cells". Synapses onto a shared
     cell from EC(P) (and from A(P) for S3f) belong to the planted pair. The shared count and the planted synapses
     that also sit in the control's sets are reported per round. MAX_DRAWS 1,000 is unchanged.
   - (iii) **Plant counts (ESTIMATE):**
     - S1: about 120 x 60 x 0.15 = 1,080 per pair;
     - S3f and S3b: about 0.10 x |A(P)| x 120, about 7,200 each at |A(P)| about 600 (7.5% of 8,000);
     - arm C: set 1 EC(Q) to A(Q) and set 3 inside A(Q), about 0.10 x 600 x 600 = 36,000 set-3 synapses.
     - The strength is the rule's cap (set 1: 9 mV, set 3: 3.4 mV under D24a), with sum compensation and the 20% cap-fraction
       check, unchanged.
   - (iv) **G2.** The 1% item is 80 cells. The liveness rule (at least 6 readings above threshold) is unchanged.
   - (v) **Seeds and pass rule.** Seeds 101 to 110. D24 tuned on seeds 101 to 104, so D10 item 8 requires 106 to 110
     as well:
     - each arm's rule (mean over 5 seeds and at least 4 of 5) is applied to 101 to 105 and to 106 to 110 separately;
     - an arm passes only if both halves pass;
     - the pooled 300-cue values are reported;
     - McNemar for A3 and B3 is run per half (150 pairs each).
2. **What licenses what (D11 item 1), on V_S10c only:**
   - arm A licenses the event-group hit rule: tests 1, 1b, 5, 5b, 5c, 6, 6b, 8c, the base-rate comparison, the
     shuffled-label control for test 1 and the "who" report;
   - arm B licenses the CA1 decoder: test 2, its shuffled control and the Stage C comparison;
   - arm C licenses the half-cue correlation: tests 4 and 8b.
   - Test 6a stays unlicensed.
   - No D26 verdict licenses anything on any other version.
3. **Stop rule.**
   - Only integrity stops D26: plant checks, state hashes, version refusal, a traceback, a seed with no valid pair
     after 1,000 draws (counted as a fail of every arm, as D10).
   - Arm verdicts are results, reported as they fall. Nothing is tuned.
   - **D27 hold rule** (stated now): D27 is report-only and licenses nothing, as D18 and D21 ran without a D10 pass.
     So D26's A1 does not gate it. But if arm A fails A2 (false reads above 0.10) or A3 (L0 does not remove the
     planted read), D27 is held for the owner, because its BTSP-against-twin contrast would then not be
     interpretable.
4. **Predictions** (ESTIMATE):
   - **Arm A at the cap plant:** A1 hit at or above 0.9 on most seeds. The drive is above D15's 2.02 level, which read
     0.90 at 12 cells, and 120 cells average the fan-in. P(arm A passes on both halves) about 0.75; A2 and A3 about
     0.9.
   - **Arm B:** P(pass) about 0.3. The CA1 decoder has never been shown alive, and the S3b plant is its only
     event-to-place path.
   - **Arm C:** P(pass) about 0.8.
   - **Pairs:** no seed lacks a valid pair (P about 0.98 under F1's rule).
5. **Cost:**
   - **Simulated s:** 10 x 1,566 = 15,660, plasticity off (D10 item 9).
   - **PC, 7 jobs:** 2 waves x 1,566 x 1.69 = 5,293 s = 88 min.
   - **neura-1, 10 jobs:** 1 wave x 1,566 x 2.129 = 3,335 s, plus 7 min = **1.04 h, 0.26 EUR**.
   - **Choice:** neura-1.
   - **Cloud safety:** CS1 to CS8. job_begin s10c_d10 75 (limit 150 min); DONE results/positive_control/<V>/DONE.
   - The record results/positive_control/<V>/d10_record.json is committed with the commit hash it ran at, before any
     statement. The neuro-auditor reviews it before D27.

## 6. D27 (ready to paste)

## D27 (2026-11-01, before any code or run of it; report-only; licenses nothing under D11; no recall score): the D21-style one-day learning test at S10c

1. **Circuit and arms.**
   - V_S10c; arms B (BTSP on set 1 at cap 3, one plateau per cell per visit window, set-1 pair STDP off on a cell
     from its plateau onset to the end of that window: the D21 rule unchanged) and T (twin, BTSP inert, as D21's T).
   - World 1, seeds 101 to 105, the day-1 pair list a0/d18_day1_pairs.json.
   - D18 items 1 to 3 and 6, and D21 items 1, 3 to 5, unchanged, except:
     - (i) **Pair rule (F1).** A pair is skipped if ens(G) shares more than 6 cells with an earlier round's ens(G).
       G' must share at most 6 cells with ens(G). The shared count is reported.
     - (ii) **D21's C1** (T bit for bit with D18's twin) has no reference at S10c. It is replaced by D25 check (e)
       for seed 101; on every seed, T's run file must carry V_S10c and its own day-1 state hash.
     - (iii) **D21's single-cell check** runs unchanged first (PC, about 4 s). A fail stops D27.
2. **Primary outcome (unchanged):** BTSP against twin on the same seed, round and cue index, one-sided exact McNemar.
   c = BTSP hit and twin miss, b = the reverse, p = P(X >= c) for X ~ Binomial(b + c, 0.5). "Detected above the
   twin" if p < 0.05, else "not detected above the twin". A1 by rule() is reported as the readability bar.
   - **No tuning on A1.** No A1 value changes any value, rule or later step except D28's trigger, which uses the
     primary only.
3. **Gated checks (D18 item 5 at S10c):**
   - version refusal unless eci_to_event is false;
   - state hashes around every probe;
   - set 4 exactly 3.0 mV at the freeze;
   - no set-1 weight above 3 x w0;
   - ECi day rate at or under 60 Hz;
   - CA3i day rate at or under 60 Hz;
   - loop gain intact/cut at P at or under 2.0 per round;
   - C3 accounting, and set-1 LTP and LTD into ens(G) exactly 0 in every bin after the last onset bin;
   - run-file fields: params_sha256, V, eci_to_event, n_dropped_eci_to_event, sizes, n_cells.
   - A gate failure fails the run. Nothing is tuned and there are no rescue seeds.
4. **Named checks reported** (not gated beyond item 3):
   - ECi over the day, in event windows (the open D16 property, per window) and at read (over detected cues only: max,
     mean, count above 60 Hz);
   - CA3i in window and at read;
   - loop gain per round;
   - plateau counts per cell per visit (ensemble and non-ensemble);
   - W at window end before and after scaling, and the read level;
   - the rate gain, B minus T in-window rate over the W difference in mV (Wmax audit method), against 2.0 to 3.1
     Hz/mV. If it falls outside, the record states "cap 3 is not gain-matched at S10c", and cap 3 stays as the
     owner's D21 rule says.
5. **Predictions** (ESTIMATE; the hit predictions are conditional on D25's measured turn-on, which is declared now):

   | Measure | Prediction | Basis |
   |---|---|---|
   | EC(P) W at window end, before scaling | 1.96 to 2.08 | D21 item 7 (matched); the per-cell rule, the EC drive and the trigger per cell (n_set2 15) are unchanged |
   | After scaling | 1.87 to 1.99 | D21 item 7 |
   | Read level | 1.83 to 1.91 | D21 measured; lived decay unchanged |
   | Primary, detected above twin (p < 0.05) | P about 0.9 | D21 87 against 0; fewer near-silent cells at 120 |
   | Rounds kept per seed | 3 on at least 4 of 5 seeds | F1 rule |
   | B hit, mean, if D25's turn-on per cell is 9.8 to 14.6 Hz (D16's 12.2 +/- 20%) | **0.66 to 0.98** (central about 0.85) | A1-gap Fix 1 table, rows f = 0.75 to 1.0 (fan-in R^2 0.78 to 0.80) |
   | B hit, if the turn-on is above 14.6 Hz per cell | 0.40 to 0.75 | the read sits lower on the curve |
   | B hit, if the turn-on is below 9.8 Hz per cell | 0.75 to 1.00 | |
   | A1 holds (mean at least 0.80 and at least 4 of 5 seeds), central case | P about 0.5 | |
   | Twin hit | 0.00 to 0.10 | D21 0 of 150 |
   | Control, cross and L0 reads | at most 0.033 per seed | D18 item 7 |
   | ECi at read over detected cues | all at or under 60 Hz, P about 0.8 | D21 max 50.6 Hz |
   | CA3i in window | 10 to 20 Hz | D21 14.9 to 19.1 at D16 size |
   | Loop gain | 1.0 to 1.4 | D16 to D21 |
   | Similar-partner read for G | 20 to 50 of 100 | D21 31 of 100; stronger recurrent completion at w 1.7 may raise it |
   | Rate gain B minus T | inside 2.0 to 3.1 Hz/mV, P about 0.6 | the re-tune changes the inhibitory balance |

   - **Why the A1 range is kept, not raised:** Fix 1 assumed the planted curve's shape carries over to S10c. Only D25
     measures the route's turn-on, so the hit range is tied to it.
   - Every prediction is scored MATCHED or MISSED.
6. **Wording.** A lived pairing is "detected" or "not detected", never recall. Every summary carries ECi at read.
7. **Cost** (per job, PC projection SHOWN in TUNING_LOG 18a58ee: B 805 s, T 469 s):
   - **PC, 7 slots:** 5 B jobs (805 s); 4 T jobs on two slots (938 s); the fifth T after a B (805 + 469). Makespan
     1,274 s = **21.2 min**.
   - **neura-1, 10 jobs at once:** 805 x 1.26 = 1,014 s, plus 7 min = **0.40 h, 0.10 EUR**.
   - **Choice (owner's rule):** the PC is 3 min faster, so **PC**, under the PC rules (section 8), money 0.
   - If the launch re-check moves it to neura-1: CS1 to CS8, job_begin s10c_d27 30 (limit 60 min), DONE
     results/s10c_d27/DONE.

## 7. D28 (ready to paste; conditional)

## D28 (2026-11-01, before any code or run of it; decision on stability only; no recall score): the S10c 48-day decision run, run only if D27 detects the pairing above the twin

1. **Trigger:** D27's primary is "detected above the twin" (one-sided exact McNemar p < 0.05), with every D27 gate
   passing. Otherwise D28 is not run, and that is recorded.
2. **Circuit:**
   - V_S10c with arm B's rules for all 48 lived days: BTSP on set 1 at cap 3, one plateau per cell per visit window,
     the D21 gate, set 4 from day 3 as D13, pair STDP and sum conservation as frozen.
   - D18's departures (a) cap 3 x w0 and (b) the deterministic event-driven plateau trigger were declared "for this
     test only". D28 extends them to the 48-day run, labelled as departures in every record (owner's answer,
     2026-11-01, TUNING_LOG).
   - World 1, circuit seed 101 (the tuning world, as D13's decision run).
   - Plasticity on, one condition, one process. No twin is needed: the question is stability.
3. **Decision items** (D13 item 4 analogue, days 1 to 38 and the day-38 probes; days 39 to 48 reported):
   1. no frozen test 7 violation in any layer, CA1r, EC5 and ECi included (set 1 bounded by [0, 3 x w0]; at most 20%
      of plastic weights at cap per set);
   2. every day-38 place cue's CA3 fraction inside 5 to 30% (400 to 2,400 cells);
   3. at most 25% of set-4 weights at 0 or at 15 mV on day 38;
   4. G2 at the day-38 freeze, with the 1% item at 80 CA3 cells.
   - A failure of 1 to 4 fails the design and is reported. Nothing is tuned.
4. **Test 9 (D23 item 5):**
   - limits: wall at or under 13 h on neura-1 (11 h on the PC); peak RSS at or under 3.0 GB;
   - a breach is reported as a test 9 failure of S10c and does not stop the stability decision;
   - at the 20 h or 4 GB ceiling the run is stopped, reported, and the owner decides.
5. **Report only:**
   - D13 item 6's per-day histograms, ensemble/other, per-cell rate minus r0, set-4 distribution;
   - the count of CA3 cells silent in every bin (D13's low-set-point tail reached 206 of 800 by day 48);
   - set-1 W growth per day;
   - plateau counts per day;
   - ECi and CA3i per day and in event windows;
   - wall time and RSS per day.
6. **Predictions** (ESTIMATE):
   - P(items 1 to 4 all hold) about 0.4. D13 passed at 800 cells with a 7-cell floor margin. At 8,000 the per-cue
     floor averages better. But BTSP over 48 days, with plateaus in every event window, has never run past 1 lived
     day; D13's silent tail grew; and set 3 now starts at 1.7 with a 3.4 mV cap (D24a), so recurrent growth has more
     room than in D13.
   - Day-38 per-cue mean 6.5 to 9%.
   - Set 4 at a bound 4 to 12%.
   - Wall 9 to 11.5 h on neura-1; P(test 9 holds) about 0.8.
   - Peak RSS 2.0 to 2.6 GB.
7. **Cost and safety:**
   - **Cost:** 7,571 x 5.054 = 38,263 s = 10.63 h, plus 7 min = **10.75 h, 2.64 EUR**. Worst case, stopped at the
     20 h ceiling: 20.12 h, 4.93 EUR. **neura-1**, as the owner assigned. Under the rule's arithmetic the PC
     (7,571 x 4.011 = 8.4 h) is shorter and would qualify; the launch re-check states both, and the test 9 limit
     follows the machine used (13 h on neura-1, 11 h on the PC).
   - **Cloud safety:** CS1 to CS8, plus:
     - job_begin s10c_d28 600, so the hard limit is 1,200 min, the test 9 ceiling;
     - the PC watchdog is restarted with MAX_H=21 for this job (the default 14 h would end it early, F5) and set back
       to 14 afterwards;
     - the driver saves the state and a progress file after each lived day;
     - cloud_alarm watches the run log and results/s10c_d28/DONE;
     - job_fetch brings the per-day files home even on a crash.

## 8. Cloud safety block (to paste as D23 item 10; each stage names its own values)

- **CS1. Smoke on the PC first.**
  - The stage's code runs one job at about 1% (a few simulated s), marked "not a result", with AION2 and Unreal
    closed, at Below Normal.
  - The stage's selection or summary script runs on the smoke's outputs.
  - Any traceback stops the stage before any server is created.
- **CS2. LF scripts from a clean commit.**
  - The job refuses if stage-a0 has uncommitted changes, as run_a0c.sh does.
  - Code goes over by `git -c core.autocrlf=false archive HEAD`, with the commit written to COMMIT.
  - On the server, `grep -c $'\r'` on every .sh and .py the stage runs must be 0, and is logged.
- **CS3. jobkit trap with fetch.**
  - The job script sources /d/PP/neura-cloud/jobkit.sh and defines job_fetch, which tars the stage's results folder
    home to D:\PP\cell-place-memory\results\<stage>_cloud.
  - It calls `job_begin NAME EXPECTED_MIN`, so the hard limit is 2 x expected.
  - The EXIT trap brings results home and the server down on success, failure or interruption.
- **CS4. The server's own deadline:** job_up writes it, and server_watchdog.py kills at the limit and self-deletes 20
  min later.
- **CS5. PC watchdog:** watchdog.sh is running before job_up (10 idle min: down; MAX_H cap). D28 sets MAX_H=21.
- **CS6. cloud_alarm.sh** runs in the background on the stage's logs and DONE file.
  - ERROR, IDLE or GONE is handled at once: find the cause, fix, resume.
  - A traceback fails a counted run and is never swallowed.
- **CS7. One stage per server session.** Threads pinned (OMP, OPENBLAS, MKL, NUMEXPR and NUMBA at 1; PYTHONHASHSEED
  0). 10 jobs at most (RAM). Results go to a new folder per stage; the stage refuses if its folder already holds a
  DONE.
- **CS8. Costs logged.** Credit checked before launch. jobkit's end line (hours and EUR) is copied into TUNING_LOG
  with the stage's record.
- **For PC runs:** the D13 busy() check (AION2 and Unreal closed), Below Normal, the 70% RAM cap, and at most 7 jobs.

## 9. Costs in one table (rates SHOWN; schedules ESTIMATE)

| Stage | Simulated s | PC estimate | Where (rule) | neura-1 h | EUR |
|---|---|---|---|---|---|
| D24 build check | 2 x 96 | about 2 min | PC | 0 | 0 |
| D24 re-tune | 9,392 | 114 min (cloud would be 133) | PC | 0 | 0 |
| D24 second grid and fallback (if declared conditions hold) | 1,696 + 1,760 | 57 min | PC | 0 | 0 |
| D25 route checks | 2,368 | 28 min (cloud 42) | PC | 0 | 0 |
| D26 D10, 10 seeds | 15,660 | 88 min (cloud 63) | neura-1 | 1.04 | 0.26 |
| D27 one-day test | 10 jobs | 21.2 min (cloud 24) | PC | 0 | 0 |
| D28 48-day run (conditional) | 7,571 | 8.4 h (cloud 10.75 h) | neura-1 (owner) | 10.75 | 2.64 |
| Total without D28 | | about 2.8 h PC | | 1.04 | 0.26 |
| Total with D28 | | | | 11.79 | 2.89 |

- PC time without D28: 2 + 114 + 28 + 21 = 165 min, plus up to 57 min if the second grid and fallback run.
- Arithmetic: PC = simulated s x 4.011 (on) or 1.69 (off) by waves of 7; neura-1 = the same x 1.26 by waves of 10,
  plus 7 min; EUR = h x 0.2452.

## 10. What cannot be declared without a measurement first, and how each is handled

- **The re-tuned circuit's speed** (F4). Handled: test 9's limit is fixed now from D22. Every re-tune run reports its
  rate. If D24's measured rate is more than 20% above D22's, D25 to D28's cost lines are restated before launch
  (cost only; no rule moves).
- **D25's turn-on at 120 cells.** Handled: D27's hit prediction is declared now as conditional on it (three bands).
- **The CA1 active fraction on guard cues at S10c.** D16 check d stores rates, not this fraction in its summary. So
  stage B scores CA1 by its day rate (SHOWN reference) and reports the fraction only.
- **The rate gain (cap-3 basis):** measurable only in D27. Reported there against 2.0 to 3.1 Hz/mV.
- **Literature:** checked (section 0). Only van Vreeswijk and Sompolinsky's 1 / sqrt(K) and Amaral's DG out-degree
  remain NOT VERIFIED, and neither sets a number.
- **The owner's three answers** are folded in: the PC-or-cloud reading (D23 item 9), L4 with the per-ensemble report
  (D25 item 2), and departures (a) and (b) extended to the 48-day run (D28 item 2).

## 11. Confirmed, inferred, estimated

- **Confirmed by reading or arithmetic (SHOWN):**
  - D22's rates (4.011, 1.69), RSS (2,168 MB), synapse count (14,589,160) and sizes;
  - the pilot's run-time size patching and its 1/10 weight compensation of w_ca3_ca3;
  - the pair-rule code and its odds at 120 cells;
  - ECi 158 by D14's rule; the 14,912-cell count;
  - test 9 numbers 11 h, 13 h and 3.0 GB;
  - D16's day rates (CA1 0.50 and 0.57 Hz, CA1i 12.4 and 13.4 Hz, two-day simulated s 211.7);
  - watchdog MAX_H 14 and jobkit's 2 x limit;
  - the set-1 gain 8.1 mV per unit W unchanged at S10c;
  - Guzman 2016's 0.27 mV at 34 C (w 1.7) and 0.92%; Kopsick 2024's in-degree 1,884; Buhl 1995's 450 +/- 238 uV;
    Brunel 2000's fixed J (literature check).
- **Inferred:**
  - that the pilot's 270 ECi counted CA1r;
  - that the re-tuned circuit runs at or below D22's rate;
  - the route specificity ratios as a selectivity proxy.
- **Estimated:** every prediction and P value, every schedule and wall time beyond D22's measured runs, the 1.06
  route factor and the 1.26 cloud ratio (measured at D13 size, applied at S10c).

## 12. What is right already

- D22 made the cost a measurement before any S10c decision. The test 9 numbers are therefore not guesses.
- The owner's reorder puts the cheap one-day test before the 10.75 h run and makes the costly run conditional on a
  declared primary, not on A1.
- The outline had already seen the decisive point: dividing the recurrent weight by 10 would cancel the reason for
  scaling up. The literature check then showed the carried 1.0 was itself below biology, before any run could tempt a
  choice by result.

_Stage A0 follow-up. Mechanism only, synthetic data. Not a Stage A result and not progress on test 7._
