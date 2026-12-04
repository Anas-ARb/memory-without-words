# Route declaration (D14), planted reach check (D15, report-only D10 extension), and S10c first steps

Neuro-auditor, 2026-10-31. Declaration text only, ready to commit. Read only, except this file. No run, no code edit, no
git change. Neither world-1 sealed recall file was opened. No email or personal data was sent to any service. No
literature call was made for this file: every source is one already verified in
audits/2026-10-31_readout_fix_plan_and_trace_measure.md (section 1) or audits/2026-10-31_readable_recall_options_plan.md
(section 3.1). No published model code was read or copied; the route is fixed synapses defined from the equations and
counts below.

_Stage A0 follow-up. Mechanism only, synthetic data. Not a Stage A result and not progress on test 7._

Inputs: readout plan sections 3 to 9 (route draft and its numbers); options plan sections 3.3 to 3.8 and 5 (BTSP
levels, predictions, reach-check design, S10c notes); learning plan section 3 and 4 (scale, costs); DEVIATIONS.md (D4,
D4b, D5a, D10, D11, D13, D13b, A0c); TESTS_DECLARED.md (section 7, test 9); TUNING_LOG.md (latest entries);
cpm/circuit.py; cpm/circuit_d13.py; a0/positive_control.py.

## Verdict in short

- **Next free number: D14** (D8 and D9 were never used; the latest entries are D13, D13b and A0c; no D14 exists in
  any file). The reach check is **D15**, written as a report-only extension of D10.
- **D14 builds on D13, version 80c1c1fa, and is a new version.** It adds CA1r (108), EC5 (108) and ECi (36): 4,746
  cells, inside section 7's 6,000. About 53,900 synapses are added and 2,160 removed, about +6.1%. All route synapses
  are fixed. Key weights: ens(G) to CA1r(G) **9.3 mV**; CA1r(G) to EC5(G) **7.94 mV**; EC5(G) to the event cells of G
  **7.94 mV**. ECi follows the D4b rule: rest -65 mV, 16 mV from the cells it serves.
- **Three changes from the section-9 draft, all needed for the checks to mean anything:**
  - the route's wiring and its new cells use their own random generator, so D13's wiring and initial state outside
    the new groups stay bit identical;
  - check (b) is defined as identity of structure and plastic state. Spike-level identity is impossible once the new
    cells feed back on CA1i, the event cells and (through set 2) the ensembles. This file says so instead of
    promising it;
  - test 7's 1 s window item is extended to the two new excitatory layers.
- **Build checks: (a) to (d), a loop check and an after-discharge check.** Each has a declared limit and a declared
  meaning on failure.
  - (a) and (b) are integrity checks: a failure is a harness fault, fixed by behaviour-identical code, and nothing is
    read.
  - (c), the loop check, the after-discharge check and a ceiling breach under (d) stop D14 before D15 and are
    reported as its build result.
  - A floor miss under (d) is a test 7 failure of the version. It is recorded with no exemption (owner decision b),
    and D15 still runs because D15 gates nothing.
- **D15 predictions per S1 level (open-loop ensemble spikes/s; route hit per cue; P(the D10-style A1 rule holds)):**

  | Level | Spikes/s | Route hit | P(A1 rule) |
  |---|---|---|---|
  | 1.46 | about 82 | about 0.50 | 0.00 |
  | 1.61 | about 106 | about 0.80 | 0.09 |
  | 2.02 | about 170 | about 0.94 (per seed 0.75 to 1.00) | 0.89 |
  | 2.41 | about 236 | about 1.00 | about 1.0 |

  - Control, cross and L0 reads stay at about baseline (at most 0.02).
  - Cost: 8,932.5 simulated s x 0.485 x 1.06 = 4,592 s, about 77 min on one PC process (46 min on two). Money 0.
- **S10c outline.**
  - Timing pilot: 1 lived day x 2 conditions, about 0.11 to 0.16 EUR on neura-1, or free on the PC.
  - Re-tune: about 0.15 to 1.1 EUR.
  - 48-day decision run: 3.6 to 19.8 h, 0.88 to 4.85 EUR.
  - D10 at scale: 0.24 to 1.1 EUR.
  - Total before any learning run: about 1.6 to 8.3 EUR, against 0.25 to 0.42 EUR for the whole departures path.
  - The decisive re-tune point: S10c only helps BTSP at set 3 if the recurrent weight stays near 1 mV, not divided by
    10. So S10c is a new balanced regime with every inhibitory value re-derived, not a scale-up of D13.

---

## 1. D14: exact text, ready to commit

> ## D14 (2026-10-31, before any code or run of it; no recall score): return route from CA3 through CA1 and deep entorhinal cortex to the event cells, on D13
>
> Why: the A0b diagnosis (audits/2026-10-31_a0b_silent_readout_diagnosis.md) found the event-group readout silent by
> design. The D2/D4 return path (each ensemble cell to every cell of its group, fixed, 3.33 mV) has no anatomical
> counterpart: CA3 does not project to the entorhinal cortex (Ishizuka, Weber and Amaral 1990). Recall leaves CA3
> through CA1; CA1 and the subiculum reach deep entorhinal layer Vb, which projects to the superficial layers that
> carry the event code (Naber et al. 2001; Tamamaki and Nojyo 1995; Kloosterman et al. 2003; Surmeli et al. 2015;
> Ohara et al. 2018). Design and arithmetic: audits/2026-10-31_readout_fix_plan_and_trace_measure.md, sections 2 to 9.
> The route was held by the owner on 2026-10-31 (TUNING_LOG). Owner, 2026-10-31, verbatim: "Un-hold the route. The
> auditor turns the section-9 draft into a declaration (with build checks a to d, loop and after-discharge), plus the
> planted reach check as a declared, report-only D10 extension". Earlier owner decision (D13 Why, verbatim): "For any
> new interneuron group (for example deep-EC interneurons), interneurons are feedback-driven by the D4b rule, no
> exemption; a test 7 floor failure is reported as the result."
>
> 1. Base and version.
>    - D14 builds on circuit version 80c1c1fa (D13, code 92b81d3, parameter file a0/params_d13.json, sha256
>      ce6552a0...83d5). Set 4, its rule, r0 window, sleep gain 0, the excitatory rules, the encoder and every
>      threshold are unchanged.
>    - New code only, behind a switch: a new file cpm/circuit_route.py with RouteCircuit subclassing
>      cpm/circuit_d13.D13Circuit, a new driver module and a new parameter file a0/params_d14.json (= params_d13.json
>      plus "route": true and the route values of item 3).
>    - None of D13's version files is edited.
>    - The version list is D13's plus the two new files. The new version hash is recorded at build. It differs from
>      80c1c1fa even with the switch off, so D14 is a new version under D11.
>    - Switch off ("route" absent or false): RouteCircuit is D13Circuit exactly. It adds no cell and no synapse,
>      removes nothing, and makes no extra random draw (build check a).
> 2. Removed (switch on): the D2/D4 fixed synapses from ens(G) to the event cells of G (p 1.0, w_ca3_ev 3.33 mV; 2,160
>    synapses). Their construction makes no random draw, so removing them leaves the circuit RNG stream unchanged.
> 3. Added (switch on), appended after the existing cell indices. Section 7's cell limit holds: 4,494 + 252 = 4,746 of
>    6,000. Section 7's list of populations is amended to add "CA1 output cells of the return route, deep entorhinal
>    output cells and their interneurons".
>
>    | Group | Cells | Cell parameters | Inputs (p, mV jump; kind) | Outputs (p, mV) |
>    |---|---|---|---|---|
>    | CA1r(G), one per event group | 12 x 9 = 108 | CA1 pyramidal: tau_pyr, ref_pyr, v_rest -65 | CA3 (0.10, 9.0), EC (0.08, 4.5), CA1i (0.30, 1.2; inhibitory): the ordinary CA1 inputs; ens(G) in register (1.0, **9.3**) | EC5(G) (1.0, **7.94**); CA1i (0.20, 1.5) |
>    | EC5(G), deep EC layer Vb | 12 x 9 = 108 | pyramidal LIF: tau_pyr, ref_pyr, v_rest -65 | CA1r(G) (1.0, 7.94); EC place input (0.08, 4.5), standing for layer II to Vb input (Surmeli 2015); ECi (0.30, 3.0; inhibitory) | event cells of G (1.0, **7.94**); ECi (0.20, 16) |
>    | ECi, shared EC interneurons | 36 (1 per 8 of the 288 excitatory cells served) | tau_int, ref_int, inhibitory, **rest -65 mV** (the D4b rule; no tonic rest) | EC (0.20, 2.5, as EC to DG basket cells); EC5 and event cells (0.20, **16**, the D4b feedback weight) | EC5 and event cells (0.30, 3.0, as CA3i to CA3) |
>    | Event cells (unchanged population) | 9 x 20 | unchanged | external drive unchanged; EC5(G) (1.0, 7.94); ECi (0.30, 3.0) | set 2 to ens(G), unchanged, plastic as now |
>
>    - Counts, ESTIMATE: about 53,900 added and 2,160 removed, against 843,492 now (+6.1%).
>    - The random CA3 to CA1r draw and the in-register ens(G) to CA1r(G) synapses are separate synapses; a pair may
>      have both (as D4's overlap rule allowed). An ensemble cell that belongs to two groups projects into both
>      registers.
>    - Random draws: every route connection and the initial membrane values of the new cells come from a separate
>      generator, numpy default_rng([circuit seed, 14]), in this order: CA1r inputs, CA1r outputs, EC5 inputs, EC5
>      outputs, ECi inputs, ECi outputs, each in W.GROUPS order where grouped. The circuit generator (self.rng) makes
>      exactly D13's draws for D13's wiring, ensembles and initial values. (Changed from the draft, which drew from
>      the circuit RNG after the existing wiring: that would shift every later draw and make check (b)
>      meaningless.)
>    - Plasticity: none. Every route synapse has plastic = 0 and is outside sets 1 to 4. Section 7's plasticity list
>      is unchanged. Pair STDP, caps, sum conservation, lived-time decay and set 4 never touch a route synapse.
> 4. Derivations, fixed before any run (readout plan sections 4.2 to 4.4; nothing was fitted to D10, D12 or A0c data):
>    - w31 = 0.015 x 13,059 / 1.2 / 12 x 0.68 mV = 9.3 mV. The terms are:
>      - the assembly fraction (12 of 800);
>      - the Schaffer synapses per CA1 cell, the reported-bouton count (Bezaire and Soltesz 2013);
>      - the synapses per connection (Sorra and Harris 1993);
>      - the 12 in-register model synapses;
>      - the model jump with the integral of a 131 uV, 19.5 ms half-width unitary EPSP (Sayer, Friedlander and
>        Redman 1990).
>
>      The low end of the 9.3 to 20.3 mV range is chosen because an ensemble volley without the cue's EC drive must
>      leave CA1 silent (Csicsvari et al. 2000; Bittner et al. 2015; Brun et al. 2002).
>    - Relay weight 7.94 mV = 15 / (12 x 0.1575): a fully synchronous in-register volley just reaches threshold
>      (Chrobak and Buzsaki 1996; Pouille and Scanziani 2001). No unitary data exist for CA1 to EC5 or EC5 to
>      superficial synapses, so this is a declared modelling choice.
>    - ECi reuses declared values only: the D4b rule (rest -65 mV, 16 mV feedback, p 0.20), the EC to DG-basket
>      feed-forward (p 0.20, 2.5 mV) and the CA3i to CA3 output (p 0.30, 3.0 mV). Rozov et al. 2020 support local
>      fast-spiking cells receiving the output.
>    - Declared modelling choices: the in-register map, the register size 12, the place input to EC5, the ECi count,
>      and the reuse of 16 mV at an in-degree of about 58 (D4b chose 16 mV for an in-degree of 160).
> 5. Readouts.
>    - Test 1's event-group readout (and every readout D11 licenses through arm A) is unchanged in definition: the
>      group's mean rate over the last 300 ms of a 500 ms cue, above the 99th percentile of its state's own 100-cue
>      baseline. It is now fed by the route: EC5(G) is the only fixed path from CA3 activity to the event cells.
>    - Test 2 is untouched. CA1r is a separate slice ("ca1r"). It is not part of test 2's 400-cell CA1 read vector or
>      the CA1 templates, and D11's no-answer rule is unchanged. Tests 3, 4 and 8b read CA3 and are unchanged.
>    - Probe records add report-only fields: ca1r, ec5 and eci counts.
> 6. Test 7, G1 and G2 apply to the new layers with no exemption:
>    - CA1r and EC5 as excitatory layers (mean rate 0.05 to 20 Hz; no 1 s window above 50 Hz mean; no layer fully
>      silent through a visit window with its input on). The 1 s window record is extended from 4 to 6 excitatory
>      layers: a code change in RouteCircuit.run, inert with the switch off.
>    - ECi as interneurons (1 to 60 Hz).
>    - G2's "at most 1% of CA3 above 100 Hz in a 300 ms read" is unchanged; 1% is 8 cells and one ensemble is 12.
> 7. Build checks, before D15 and before any D10 run on this version. All on world 1, circuit seed 101, PC, one
>    process, Below Normal, AION2 and Unreal closed. No recall is read; no truth label is joined to any probe.
>    Outputs go to results/d14_checks/ marked "build check, not a result". The checks run in the order (a), (b),
>    (c) with the loop and after-discharge probes, then (d) with their lived parts. The first stopping failure ends
>    the sequence.
>
>    - **(a) Switch off reproduces D13 bit for bit.** Seed 101, main condition, lived days 1 to 4 with RouteCircuit
>      and "route" false. Every end-of-day state hash equals the D13b re-smoke's seed-101 hashes, which themselves
>      equal the D13 smoke (code 92b81d3). The synapse arrays (pre, post, w0, kind, plastic) and the cell count equal
>      D13Circuit's. Failure: a harness fault (the switch is not inert). Stop, fix the code behaviour-identically,
>      rerun (a). Nothing is read or tuned.
>    - **(b) Plasticity off reproduces D13's plasticity-off state outside the new groups.** Seed 101, plasticity-off
>      condition, lived days 1 to 5, frozen at L 5 as D6g, switch on. Must hold exactly:
>      - (b1) every synapse whose pre and post are both outside CA1r, EC5 and ECi equals D13Circuit's (pre, post, w0,
>        kind, plastic, order), except the 2,160 removed in item 2. ev_ca3 is identical;
>      - (b2) the initial V of every old cell equals D13's;
>      - (b3) at the freeze every plastic weight equals w0, set 4 is at 3.0 mV, alpha is 0 and theta is 0 (D13's
>        plasticity-off invariants);
>      - (b4) the sha256 of the old-cell weight vector at the freeze equals that of D13's plasticity-off freeze for
>        the same seed and world.
>
>      Spike trains outside the new groups are not identical, by construction (the new cells draw kernel noise and
>      feed CA1i, the event cells and, through set 2, the ensembles). Their differences are reported against the
>      seed-101 world-1 plasticity-off days 1 to 5 of the D10 run (D13 with plasticity off is bit identical to D4b,
>      TUNING_LOG 2026-10-31): per-cue CA3 fraction, CA1 active fraction, CA1i, event-cell rates.
>
>      Failure of (b1) to (b4): a harness fault (the new code touched old wiring, old state or plasticity). Stop,
>      fix, rerun (b). Nothing is read or tuned.
>    - **(c) Turn-on with a driven ensemble.**
>      - Setup: on (b)'s frozen state, for each group G two place cues (places drawn by default_rng(14014 + seed)
>        among places with a CA1 template, fixed before the run).
>      - Each cue is 500 ms of place input plus an external Poisson drive to the 12 cells of ens(G), through the
>        kernel's existing per-cell drive (one 80 mV jump per drive event, about one spike each).
>      - Drive levels per cell: 0, 3, 5, 7.5, 9, 11 and 15 Hz, nominally 0 to 180 ensemble spikes/s. The realized
>        ensemble rate is measured, not assumed.
>      - Each level runs twice: loop cut (group G's set-2 synapses disabled for the cue, restored and hash-checked
>        after) and loop intact.
>      - Also: 18 event cues with no place input at the 11 Hz level; 10 no-cue windows; the state's 100-cue
>        baseline.
>      - Read: group G's spikes in the last 300 ms; hit = above the state's 99th percentile (strict >).
>      - Declared limits:
>        - (c1) at drive 0, hit <= 0.10;
>        - (c2) the turn-on (the realized loop-cut ensemble rate at which the hit first reaches 0.80, linear between
>          levels) lies in 40 to 180 spikes/s;
>        - (c3) event cues without place input at the 11 Hz level give hit <= 0.10 (the conjunction rule).
>      - Prediction (open loop, readout plan section 5; ESTIMATE): hit 0.00 at 36/s, 0.04 at 60/s, 0.66 at 90/s,
>        0.83 at 110/s, 1.00 at 130/s and above. Turn-on 100 to 120/s (central 110; the ECi brake can only raise it).
>        P(c1 to c3 all hold) about 0.85.
>      - The predicted turn-on itself is scored hit or miss; it is not the gate. The gate is the 40 to 180 band:
>        below 40 the route would fire within about 6 times the unplanted level (7/s); above 180 no planted or
>        BTSP-sized level of D15 could reach it.
>      - Failure of (c1), (c2) or (c3): the route does not behave as derived. Stop. D15 is not run. Reported as the
>        D14 build result. Nothing is tuned; any changed value is a new deviation.
>    - **Loop check: the excitatory loop (event cells, set 2, ens(G), CA1r(G), EC5(G), event cells) stays bounded.**
>      - Data: the loop-intact cues of (c), including their 1 s tails, and the lived windows of (d).
>      - Declared limits:
>        - (L1) in every 300 ms read window, at most 8 CA3 cells (1% of CA3, G2) above 100 Hz;
>        - (L2) at every drive level of (c), ensemble spikes with the loop intact at most 2.0 times the loop-cut
>          value at the same drive;
>        - (L3) test 7's 1 s item: no 1 s window above 50 Hz mean in any excitatory layer, CA1r and EC5 included;
>        - (L4) in lived event windows of (d), no CA3 cell above 100 Hz averaged over the window, and at most 8 such
>          cells in any window.
>      - Prediction: amplification 1.0 to 1.3 at or below 90/s. Above the turn-on the draft's mean-field iteration
>        ran away without the brake. The brake is weak at turn-on (ECi about 12 mV of drive against a 15 mV gap).
>        My ESTIMATE is P(L1 to L4 hold) 0.4 to 0.6: this is the likeliest failure of D14.
>      - Failure: the loop is not bounded. Stop. D15 is not run. Reported. The only next step named in advance is the
>        cholinergic encoding gate (Hasselmo and Schnell 1994), which needs its own entry, its own test 7 check and
>        an in vivo level that is not yet known.
>    - **After-discharge check: activity stops after the cue ends.**
>      - Probe form: in the 300 to 1,000 ms after each loop-intact cue of (c) ends (place input at rest, drive off),
>        each of ens(G), group G's event cells, CA1r(G) and EC5(G) must fire at most max(2 x its rate in the state's
>        no-cue windows, 1 Hz per cell).
>      - Lived form, (d): in the first 1 s of each simulated window that follows a window with events (D3 slots,
>        event cells off), the event cells and the ensembles of the previous window's groups must fire at most
>        max(2 x the same cells' rate in the first 1 s of windows that follow event-free windows, 1 Hz per cell).
>      - Declared time: 300 ms, one read window. Prediction: pass (P about 0.85), because when place input ends,
>        CA1r and EC5 lose their EC conjunction and the loop breaks within tens of ms.
>      - Failure: the route sustains itself after the cue. Stop. D15 is not run. Reported. Same named next step as the
>        loop check.
>    - **(d) Rates of the new groups inside test 7.** Seed 101, main condition (plasticity on, set 4 as D13), lived
>      days 1 and 2, switch on.
>      - Test 7 day rates for every layer, new ones included, and per guard place cue the CA1r, EC5 and ECi counts.
>        Test 7's silent-layer item applies in visit windows.
>      - Reported beside D13 days 1 and 2 (same seed): CA3 per-cue fraction (G1), CA1 active fraction on guard cues,
>        CA1i rate, event-cell rates, set-2 fraction at 0.75 cap or above.
>      - Predictions (ESTIMATE): CA1r 0.5 to 1.0 Hz (as CA1, 0.66 to 0.73 Hz in D4b); EC5 0.02 to 0.2 Hz,
>        P(under 0.05 Hz on a day) about 0.5; ECi 0.5 to 5 Hz, P(under 1 Hz on a day) about 0.4; CA1i 10 to 12 Hz;
>        CA1 active fraction 0 to 2 points lower than D13; event-cell rates within 10% of D13.
>      - Meaning of a failure:
>        - a ceiling breach (excitatory above 20 Hz, interneurons above 60 Hz, a 1 s window above 50 Hz, a new layer
>          fully silent through a visit window with its input on): stop; D15 is not run; reported;
>        - a floor miss (EC5 under 0.05 Hz, ECi under 1 Hz on a day): recorded as a test 7 failure of version D14,
>          no exemption (owner decision b). It is not a stop for D15, which gates nothing and asks a different
>          question. The record states that any learning run on this version fails test 7 unless a later deviation
>          changes the cause. Nothing is tuned; a tonic ECi rest is excluded by the owner's decision.
> 8. Predicted D10 outcome on this version, written before any run (options plan 3.5): arm A at the D10 cap plant
>    passes on seeds 101 to 105 (per seed 1.00, 1.00, 0.95, 1.00, 0.75; mean 0.94), and P(pass) is about 0.76 to 0.89
>    on fresh seeds, conditional on the loop check. Arm B fails as before (no CA3 completion). Arm C passes as before.
>    A2 and A3 pass. D14 runs no D10. The D10 run on this version uses seeds 101 to 110 (D10 item 8), because D14's
>    checks and D15 have seen seed 101 to 105 data on world 1.
> 9. D11. A new version needs its own D10 pass before any recall score. Two consequences:
>    - D15's record is not a D10 record. It is written to results/reach_check/<V>/reach_record.json, never to
>      d10_record.json, and carries "report-only; licenses nothing (D11)";
>    - the scorer blocker of TUNING_LOG (score.py takes V from D11.version() only) must be fixed before any score on
>      this version: V is taken from the run files and must equal the D10 record's V. This is a harness fix, not a
>      rule change.
> 10. Order: this entry, D15 and a TUNING_LOG entry with item 7's and D15's predictions, committed before any code.
>     Then the code (new files only), the checks of item 7 in their order, then D15. The neuro-auditor reviews the
>     check record before D15 starts and the D15 record before any statement.
>
> Cost (show the arithmetic; PC 0.485 wall s per simulated s (D13, measured) x 1.06 (route synapses, ESTIMATE)):
> - (a): about 440 simulated s;
> - (b): 540 s;
> - (c) with the loop and after-discharge probes: 50 (baseline) + 7 levels x 18 cues x 1.5 s x 2 (loop cut, intact)
>   = 378 + 18 x 1.5 = 27 + 10 x 0.5 = 5, total 460 s;
> - (d): about 220 s.
>
> Total 1,660 simulated s x 0.485 x 1.06 = 853 s, about 14 min on one PC process. Money 0. Peak RAM under 0.7 GB.

### What changed against the section-9 draft, and why
| Draft | D14 | Reason |
|---|---|---|
| Built on D4b | Built on D13 80c1c1fa | Owner; D13 is the stable version (48-day decision PASS) |
| Route draws from the circuit RNG after the existing wiring | Separate generator default_rng([seed, 14]) | Keeps D13's wiring and initial state outside the new groups bit identical (check b) |
| Checks (a) day rates, (b) after-discharge, (c) 1% of CA3, (d) CA1 fraction | (a) switch off, (b) plasticity off, (c) turn-on, (d) rates, plus loop and after-discharge | Owner's list; the draft's items are kept inside the new ones (its (c) is L1, its (d) is reported in (d)) |
| Floors: "needs a decision" | Floor miss recorded as a test 7 failure, no exemption, not a stop for D15 | Owner decision (b), D13 Why |
| 1 s window record covers 4 layers | 6 layers | Test 7 applies to CA1r and EC5 |

## 2. D15: exact text, ready to commit

> ## D15 (2026-10-31, before any code or run of it; report-only extension of D10; licenses nothing under D11 and gates nothing): planted reach check of BTSP-sized set-1 associations through the D14 route
>
> Why: the options plan (audits/2026-10-31_readable_recall_options_plan.md, sections 3.3 to 3.7) estimates which set-1
> association sizes a BTSP rule would leave (Milstein et al. 2021, eLife 10:e73046, equation 1 with the fitted
> means; Bittner et al. 2017, Science 357:1033). The owner's next choice is between a departures path (BTSP on set 1,
> cap 3 x w0) and a scale path (S10c, BTSP on set 3). This check measures, before any BTSP code exists, whether
> associations of those sizes are read by the event-group readout through D14's route. Owner, 2026-10-31, verbatim:
> "the planted reach check as a declared, report-only D10 extension (S1 plants at 1.46, 1.61, 2.02, 2.41 w0; seeds
> 101 to 105; predictions from plan 3.4 written first)". It scores the detection of hand-planted weight patterns, not
> recall of anything lived, and it makes no claim about memory.
>
> 1. Circuit and state. Version D14 (item 1 of D14; hash recorded at build), run only after D14's build checks
>    passed their stop rules (a floor miss under D14 (d) does not block D15, D14 item 7). World 1. Circuit seeds 101
>    to 105. Plasticity-off condition, lived days 1 to 5, frozen at L 5 as D10 item 1 (the runner's w = w0, set 4 at
>    3.0 mV, alpha 0 and theta 0 checks hold, else harness fault). G1 is computed and reported, and does not stop D15.
> 2. Levels. One planted state per (round, level). Only the S1 synapses of D10 item 3 (EC(P) to ens(G), about 108)
>    are set to level x w0. S3f, S3b and set 2 stay at w0. The levels and what each stands for (options plan 3.3):
>
>    | Level (x w0) | mV | Stands for |
>    |---|---|---|
>    | 1.46 | 6.57 | cap 2, one plateau, aged 2 lived days |
>    | 1.61 | 7.25 | cap 2, one plateau, fresh |
>    | 2.02 | 9.09 | cap 3, aged 2 lived days |
>    | 2.41 | 10.85 | cap 3, fresh |
>
>    - Weight-sum compensation as D10 item 2. For each planted ensemble cell, the unplanted, unprotected set-1 inputs
>      are scaled by one common factor so its set-1 sum equals its target. The over-target fallback is as D10, and
>      its count is reported (expected 0).
>    - Levels 2.02 and 2.41 are above this version's w_max (2 x w0 = 9.0 mV). With plasticity off the cap acts on
>      nothing. Test 7's and G1's weight items ("in [0, w_max]", "at most 20% at w_max") are evaluated and reported,
>      and the planted synapses above w_max (about 108 per state, about 0.05% of the plastic weights) are listed as
>      this check's declared exception. They are not a fault.
>    - The plant checks of D10 item 3 hold, with "at its declared value" meaning level x w0: sums within 1e-9, the
>      control synapses at w0, set 2 at w0, the state hash before and after every probe. A failed plant check is a
>      harness fault that stops the run.
> 3. Pairs. D10 item 4 unchanged (choose_pairs, default_rng(30030 + circuit seed), 3 rounds, all six draws including
>    Q and Q'), so the (P, G, P', G') of each round equal those of the D10 run wherever the template sets are equal.
>    Q and Q' are drawn and not used. The control pair's S1 synapses stay at w0 and are excluded from compensation.
> 4. States and cues per round, weight-restored, plasticity off, 500 ms cue, last 300 ms read:
>    - four planted states (one per level) and one L0 state (w = w0, checked equal; L0 is the same weights for every
>      level);
>    - in each state: its own 100-cue baseline, the 24 place cues, the no-cue window and the 12 repeat cues (G2 by
>      D6f with A0b item 2: learned-role band for the planted states, loss-expected band for L0), and arm A's 10 cues
>      of P and 10 of P';
>    - in each planted state also 10 loop-cut cues of P (group G's set-2 synapses disabled for the cue, restored and
>      hash-checked), which give the open-loop ensemble rate and open-loop hit;
>    - mapping: 3 cues per round for each of P and P', recorded only (the S1-only plant needs no assembly).
> 5. Readout. Arm A as D10 item 6 through the route:
>    - planted hit = cue P read for group G above the state's 99th percentile (strict >);
>    - control false = cue P' read for G';
>    - cross false = cue P read for G', and cue P' read for G.
>
>    A round-level counts only if G2 passes in its planted state and in the round's L0 state. Rounds that fail G2 are
>    reported, not dropped silently.
> 6. Reported per level (each seed: 3 rounds x 10 cues = 30; pooled: 150), every item report-only:
>    - planted hit (mean over seeds, per seed, Clopper-Pearson 95% interval on the pooled 150), control false, cross
>      false, L0 hit;
>    - the D10-style A1 to A3 rule evaluated as written in D10 item 7 (mean >= 0.80 and >= 4 of 5 seeds; false <=
>      0.10; L0 <= 0.10, drop >= 0.70, exact McNemar p < 0.05 over 150 pairs), labelled "D10-style rule, report-only,
>      not a D10 verdict";
>    - ensemble spikes per cue, loop intact and loop cut, in spikes/s;
>    - the open-loop hit;
>    - CA1r(G), EC5(G), event-group spikes and the ECi rate per cue;
>    - the state's 99th-percentile value;
>    - D11 item 4 liveness per state;
>    - G2 per state, including the 1% item;
>    - the hit as a function of the measured open-loop ensemble rate, pooled over levels, against D14 check (c)'s
>      turn-on curve.
> 7. Predictions, written before any run (options plan 3.4 and 3.5; ESTIMATES; open-loop ensemble rates
>    interpolated between the measured anchors 0.54 Hz per cell at w0 and 14.1 Hz at the D10 cap plant, 170
>    spikes/s, range 74 to 271/s over 15 rounds; route hit from the Siegert route table):
>
>    | Level | Open-loop ensemble spikes/s | Planted hit (per cue, mean) | P(D10-style A1 rule holds) | Control and cross false | L0 hit |
>    |---|---|---|---|---|---|
>    | 1.46 | about 82 | about 0.50 | 0.00 | <= 0.02 | about 0.01 |
>    | 1.61 | about 106 | about 0.80 | 0.09 | <= 0.02 | about 0.01 |
>    | 2.02 | about 170 (S3 at w0 here, so up to about 5% below the D10 plant) | about 0.94; per seed about 1.00, 1.00, 0.95, 1.00, 0.75 | 0.89 | <= 0.02 | about 0.01 |
>    | 2.41 | about 236 | about 1.00 | about 1.0 | <= 0.02 | about 0.01 |
>
>    - Direction of the loop: with the loop intact the ensemble rate and the hit can only be at or above the
>      open-loop values (set-2 feedback). The ECi brake acts on the event cells and EC5 and can lower the hit. The
>      table predicts the loop-cut cues. The intact cues are predicted at least as high at 1.61 and above.
>    - G2's 1% item: predicted to hold at 1.46 and 1.61. At 2.02 and 2.41 its outcome is whatever D14's loop check
>      found at those rates (not predicted independently).
>    - Each prediction is scored hit or miss by the neuro-auditor (a hit = the measured mean inside about +/- 0.15 of
>      the predicted hit, and the open-loop rate inside +/- 30%). Nothing is tuned in response.
> 8. Status. Report-only. It passes, fails or licenses nothing under D11. It is not a D10 record and cannot stand in
>    for one. It gates nothing: the owner's choice in item 9 is informed by it, not decided by it. Only integrity
>    stops it (plant checks, state hashes, version refusal). Wording: "detected" or "not detected" for a planted
>    pattern. Never "recall", "remembers", "retrieval" or "readable recall", and never cited as evidence that the
>    readout is alive on D14 (that needs D14's own D10 run, seeds 101 to 110).
> 9. What each outcome means for the owner's choice (stated before the run):
>
>    | Outcome (open-loop and intact, G2 holding) | Meaning | Leans to |
>    |---|---|---|
>    | As predicted: 2.02 and 2.41 at about 0.9 or more, 1.61 near 0.8, 1.46 near 0.5; false and L0 quiet | The route reads a BTSP-sized set-1 change if the cap is 3. At cap 2 a fresh change is marginal and an aged one unreadable. The remaining risks are learning-side (set-4 erosion of 30 to 70%, which would pull 2.02 toward the 1.6 level; plateau rate; similar-pair and route-neighbour false recall) | Departures path (cap 3 x w0), with the erosion check of plan 3.6.1 as its first watch item |
>    | Also 1.46 at 0.8 or more | Turn-on lower than predicted; cap 2 might be enough | Departures path without departure (a); departures (b) and (c) remain |
>    | 2.41 read, 2.02 not | Only a fresh cap-3 change is read; any erosion makes lived pairs unreadable | Scale path, or departures only after the set-4 erosion is resolved by its own deviation |
>    | Not even 2.41 read (or not by the D10-style rule) | No BTSP-sized set-1 association is readable through this route at D13 size | Scale path, or a route redesign; the departures path is closed as designed |
>    | Read, but control or cross false above 0.10, or L0 not removing it | The route is not selective at these drives | Neither path until a selectivity cause is found and declared |
>    | G2's 1% item fails at the higher levels (loop) | Readable only through a runaway, which fails G2 in every later run | Neither path until a brake deviation (the named cholinergic gate) passes D14's loop check again |
>
> 10. Where, time and cost. PC, at most two processes, Below Normal, AION2 not running, Unreal closed, no model calls,
>     money 0.
>     - Per seed:
>       - lived 540 simulated s;
>       - mapping 3 rounds x 2 places x 3 cues x 0.5 s = 9 s;
>       - planted states 12 x (68.5 G2 + 10 arm A + 5 loop cut) = 1,002 s;
>       - L0 states 3 x (68.5 + 10) = 235.5 s;
>       - total 1,786.5 s.
>     - Five seeds: 8,932.5 simulated s x 0.485 wall s per simulated s (D13, PC, measured) x 1.06 (route synapses,
>       ESTIMATE) = 4,592 s, about 77 min on one process. On two processes (3 and 2 seeds): 3 x 1,786.5 x 0.514 =
>       2,755 s, about 46 min, at about 1.4 GB.
>     - The options plan's 64 min had no L0 states and no loop-cut cues.
>     - Outputs go to results/reach_check/<V>/ with sha256 logged. Every table carries "Stage A0. Mechanism only,
>       synthetic data. Not a Stage A result." and "D15, report-only; licenses nothing (D11)".
> 11. Code. New files only (for example a0/reach_check.py subclassing the D10 runner logic for the route version).
>     D10's frozen file a0/positive_control.py is imported, not edited. Its plant() sets planted synapses to wcap, so
>     D15 needs a level-valued plant with the same compensation and checks.

## 3. S10c: first steps for the owner's decision (outline, not a declaration)

S10c means CA3 x 10: 8,000 pyramidal cells and 1,000 interneurons (1:8 as D4b, feedback-driven by the D4b rule),
120-cell ensembles (1.5%), and EC, DG, CA1 and the event cells unchanged. Basis: learning plan section 3.

### 3.1 Timing pilot
- **Prerequisite (code, PC, free).** Chunked connection drawing and a chunked or sparse sleep spike record. Today's
  _connect draws a dense float64 matrix per block (512 MB for CA3 to CA3 at 8,000), and the sleep record is 80,000
  steps x 8,000 = 640 MB per sleep. The change must be behaviour-identical, checked by state hash on D13 seed 101
  days 1 to 2 (about 220 simulated s x 0.485 = 107 s).
- **What.** World 1, circuit seed 101, lived day 1 (about 96 simulated s, sleep included), two conditions (plasticity
  on with set 4 at gain 0 as on D13's day 1, and plasticity off), at S10c size with D14's route at its present
  register.
  - Weights compensated per connection by K_old / K_new, which keeps D13-like activity, so the synaptic event rate
    per step is representative.
  - Measured: wall s per simulated s, build time, peak RSS during build and during sleep.
  - Labelled "timing only, not a result"; no rate is judged.
- **What it decides.** The real speed factor, which today lies between the cell ratio (x 2.80, giving 1.71 wall s
  per simulated s) and the synapse ratio (x 15.40, giving 9.40) on the cloud. It also sets the test 9 numbers of 3.4.
- **Cost.**
  - neura-1 (0.2452 EUR/h): each process takes 96 x 1.71 to 9.40 = 164 to 902 s, both in parallel, plus build, plus
    about 24 min of setup and sync (A0b measured). That is a session of about 0.45 to 0.65 h, or 0.11 to 0.16 EUR.
  - PC: free, about 3 to 15 min, 2.2 to 3.7 GB per process, under the PC rules.
  - Recommended: PC, because it has the fastest measured rate (0.485 against the cloud's 0.61). The neura-1 rate is
    then inferred by the measured ratio 0.61 / 0.485 = 1.26.

### 3.2 Re-tune scope (TESTS_DECLARED section 3: world 1, days 1 to 38 only; new frozen file and hash)
- **The decisive choice.** S10c's case in the options plan (section 5) is that set-3 BTSP at K 800 adds about
  61 x 0.0087 x 1 x 5 = 2.65 mV per ensemble cell at cap 2 (5.3 mV at cap 3). That holds only with the recurrent
  weight kept at 1 mV. With the compensation w x 1/10 it becomes 0.27 mV, back to useless.
  - The same holds for CA3 to CA1. At K 800, 9 mV is the biological equivalent (9.3 to 20.3 mV) and gives every CA1
    cell 12 ensemble inputs, but it also gives about 24 mV of whole-CA3 place drive, which saturates CA1.
  - So S10c must keep the unitary excitatory weights near biology and re-balance inhibition. That is a new balanced
    regime, not a scale-up of D13.
- **Must be re-derived:**
  - CA3 inhibition: the CA3i count (1,000 at 1:8, or fewer to fit a cell limit), p_ca3_ca3i and w_ca3_ca3i. At 8,000
    the in-degree is 1,600, so D4b's in-degree compensation behind 16 mV no longer applies. A value inside Miles
    1990's 1 to 4 mV becomes possible, which is biologically better.
  - p_ca3i_ca3 and w_ca3i_ca3, the start value of set 4, and set 4's bounds. The rule itself carries over: own set
    points, eta at 2.05% of start, ceiling 5 x start.
  - CA1 inhibition (CA1i count and weights) against the 10 x CA3 drive.
  - EV_ENS = 120, with the set-2 count about 16,200. p_ev_ca3 0.75 carries over (15 inputs per ensemble cell).
  - The route, at a 120-cell ensemble. In-register w31 = 0.015 x 13,059 / 1.2 / 120 x 0.68 = 0.93 mV per synapse.
    At K 800 the random Schaffer wiring already delivers the convergence that the in-register CA3 to CA1r map stood
    in for. Whether CA1r keeps an in-register map, how large the register is, and the relay weights
    15 / (n x 0.1575) are re-derived, with the loop and after-discharge checks rerun at scale.
  - The D10 plant counts (S1 about 120 x 9 = 1,080 synapses per pair) and the G2 1% item (80 cells).
  - Flagged, NOT VERIFIED here: DG to CA3 keeps 20 inputs per CA3 cell, so each granule cell's out-degree rises from
    10 to 100 against roughly 11 to 18 in the rat (Amaral 1990, as cited in the plan). Keep p, or keep out-degree
    with a re-derived weight.
- **Carry over unchanged:**
  - the encoder and EC;
  - DG, DGi and CA1 sizes and their EC inputs;
  - the cell constants (tau, refractory, rests, noise);
  - pair STDP (a_plus, a_minus, the taus, w_max_factor), sum conservation, lived-time decay tau, D3 sequences, the
    event drive, sleep parameters;
  - the set-4 rule's form and r0 window;
  - every readout definition and every test threshold (thresholds are fractions, so 5% of CA3 is 400 cells).
- **Cost, ESTIMATE.**
  - Grid stage: 24 to 48 two-day runs x 220 simulated s = 5,280 to 10,560 simulated s, x 1.71 to 9.40 = 9,029 to
    99,264 process s. On 7 to 12 workers (RAM bound) that is about 0.3 to 3.9 h of wall time, 0.15 to 1.1 EUR with
    setup.
  - D4b's own tuning took about a day of runs (TUNING_LOG), and D5's scale-up ran away under online STDP. A second
    grid is plausible.

### 3.3 Cell-limit amendment to TESTS_DECLARED section 7 (as D5a)
- D5a raised the limit to 12,000 for the D5 circuit only, as a cost choice, not a biological one. S10c needs its own
  entry.
- Count:
  - 12,594 without the route;
  - 12,846 with D14's route at the present register (+252);
  - about 15,024 if the register grows to 120 per group (CA1r 1,080, EC5 1,080, ECi 270).
- Proposal: declare the limit after the route re-derivation fixes the register, as "at most the declared S10c count
  rounded up to the next 500" (13,000 or 15,500). Poisson inputs stay outside the count, as D5a. Alternative: CA3i at
  1:10 (800 cells) to fit 13,000, but that changes D4b's ratio and must be weighed in the re-tune, not chosen to fit
  a number.

### 3.4 Test 9 amendment (2 h and 2 GB per 48-day run on one core)
- Expected:
  - time: 7,142 simulated s (D13, measured) x 1.06 (route) = 7,571 s, x 1.71 to 9.40 = 12,946 to 71,167 s, so 3.6 to
    19.8 h on one cloud core;
  - RAM: 2.25 to 3.70 GB per process.
  - Both fail test 9 as frozen.
- Two options for the owner:
  - (i) D5a's rule: test 9 stays frozen, and S10c reports a test 9 failure;
  - (ii) an S10c-only amendment declared after the pilot and before any S10c learning run:
    - time limit = ceil(1.2 x the measured wall s per simulated s x 7,571 s / 3,600) h;
    - RAM limit = 1.25 x the measured peak RSS, rounded up to 0.5 GB;
    - hard ceilings of 20 h and 4 GB, above which S10c is reported as failing test 9 and the owner decides whether
      to continue.
- My recommendation: (ii) with the ceilings, because the pilot makes the limit a measurement rather than a guess,
  and the original 2 h was a cost choice for 6,000 cells.

### 3.5 What S10c needs before any learning run, in order
1. Its scale deviation, the cell-limit amendment and the test 9 amendment, declared and approved.
2. The chunked-build code, behaviour-identical on D13 by hash (PC, free).
3. The timing pilot (3.1).
4. Re-tune on world 1 days 1 to 38 (3.2), with a new frozen parameter file and hash. It includes the re-derived route
   and D14's build checks (a) to (d), the loop check and the after-discharge check at scale: about 1,660 simulated s
   x 1.71 to 9.40, 0.8 to 4.3 h, 0.2 to 1.06 EUR.
5. A 48-day decision run on world 1, seed 101 (D13 item 4 analogue, test 7 with G2's 1% = 80 cells): 3.6 to 19.8 h,
   0.88 to 4.85 EUR if the server runs for it alone.
6. D10 on the S10c version, seeds 101 to 110, all arms (D11). Per seed about 1,566 simulated s x 1.71 to 9.40 = 2,678
   to 14,720 s. That is one round on 10 workers if RAM allows (7 to 12 fit in 28 GB), 0.74 to 4.1 h plus setup, 0.24
   to 1.1 EUR. Arm B (CA3 completion) is the arm scale is expected to help (recurrent SNR 2.6 to 8.2).
7. Only then: a BTSP deviation at set 3 (Li et al. 2024 as the site), with its build checks and smoke, and optionally
   a set-3 analogue of D15.

Total before any S10c learning run, adding the ranges of items 2 to 6: pilot 0.11 to 0.16 + re-tune 0.15 to 1.1 +
checks 0.2 to 1.06 + decision 0.88 to 4.85 + D10 0.24 to 1.1 = **1.6 to 8.3 EUR**, and about 1 to 3 days of elapsed
time. Compare the departures path: about 4.5 h PC + 1.0 to 1.7 h neura-1, **0.25 to 0.42 EUR** to its first scoreable
lived answer (options plan 3.8).

## 4. Confirmed, inferred, estimated
- **Confirmed by reading:**
  - D14 is the next free number (no D14 in any .md or .py file);
  - D13's version files and parameter file;
  - the kernel's per-cell external drive works for any cell index (circuit.py, ev_drive);
  - D2/D4 return synapses are built without random draws;
  - _connect draws a dense matrix per block;
  - events drive whole visit windows (run.py _visit);
  - positive_control.plant() sets planted synapses to wcap;
  - the scorer blocker in TUNING_LOG.
- **Inferred:**
  - that a separate generator leaves D13's wiring and initial values bit identical (true if the new cells are
    appended after the existing indices and self.rng is not called for them);
  - that spike-level identity outside the new groups is impossible once the route is on.
- **Estimated:**
  - every rate, hit probability and turn-on figure (Siegert and interpolation, readout and options plans);
  - the loop and after-discharge probabilities;
  - the synapse count;
  - every S10c time and cost (the speed factor is unknown until the pilot).

## 5. What is right already
- The route was held until the learning side and D13 were stable, rather than tuned to see a trace far below any
  biological detection level.
- D10's measured planted ensemble spikes (170/s) give the reach check a measured anchor, not only arithmetic.
- The owner's interneuron rule (feedback-driven, no exemption) removes the one shortcut that would otherwise tempt a
  floor fix.

_Stage A0 follow-up. Mechanism only, synthetic data. Not a Stage A result and not progress on test 7._
