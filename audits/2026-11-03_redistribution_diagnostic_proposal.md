# Diagnostic (approved by the owner 2026-11-03): separate set-1 BTSP from the schedule in the day-3/4 redistribution

Declared diagnostic under D45 (base-only, longer than 2 days), report only. Literature step: `audits/2026-11-03_redistribution_literature.md`.

## Why this run

**The problem.** Over four lived days, the model's CA3 activity piles onto fewer and fewer cells, and the stored cue memories fade.
- By days 3 and 4, the fastest 5% of cells fire 85 to 92 times faster than the slowest 5% (p95/p5). In real CA3 recordings (CRCNS hc-3, 28 sessions) that ratio has a median of 16.8 and a maximum of 58.1. The model is OUT.
- The top 1% of cells carry 22 to 27% of all spikes on day 3, up from 9 to 11% on day 1.
- Ensemble cells fire about twice as fast as other cells by day 4 (1.1 on day 1).
- The cue memory fades: on all 12 seeds of the D47 base, the day-4 cue mean is below day 2 (gate (c) fails 12 of 12).
- Real tissue does not do this. Karlsson and Frank 2008 found the CA3 population rate flat at about 0.3 Hz over 5 to 6 days, with the active fraction steady at 29 to 31% and the peak-rate distribution changing only slightly.

**Why only BTSP or the schedule can cause it in the D47 base.** Almost everything that could move rates is switched off or inactive:
- Sets 2, 3 and 4 are static: their weights are checked after every run call and never move.
- The excitability rule does nothing: theta is 0.0 on every day and seed.
- What is left: set-1 BTSP (with its sum normalisation, part of the same rule), the slow forgetting decay that pulls weights back toward their starting values (time constant 6 days), and the schedule itself. The schedule is not even: world day 3 has events on 10 of its 12 visits, against 3 to 5 on the other days, and day 3 is where the concentration jumps.

**Why each needs a different fix.**
- If BTSP drives it, the plasticity rule needs a bound. The rule already has Milstein's soft cap and weight-dependent depression, so the candidates are what real cells add: plateau probability that falls as places become familiar (Priestley 2022: about 60% on the first exposure, under 40% over 3 days [corrected 2026-11-03: that figure is the share of new fields classed BTSP-like (Fig. 5E), not a plateau or new-field probability; Priestley measures new fields accumulating exponentially over trials, tau 3.9 (familiar) to 6.4 (novel) trials]), and inhibition-gated competition for plateaus (Rolotti 2022). That is a model change.
- If the schedule drives it, the model is not broken: an event-heavy day pushes spikes onto ensemble cells. The fix is in the test (balance the event load across days, or judge the gate on comparable days), not in the model.
- If the forgetting decay drives it, the decay rule is the target.

**How arms B and F separate them.** Both arms start from the same day-1 network as the control (option A's existing runs, same seeds 115 to 118, same code version).
- **B** stops BTSP from day 2: no new plateaus, no sum normalisation. Only the slow decay still moves weights. Note: the sum normalisation (the base weight sum conservation, no D-number of its own) runs after every plastic run call, not only after plateaus, so B freezes BTSP and the sum normalisation together. A flat B points at BTSP plus its normalisation, not at BTSP alone.
- **F** stops every weight change from day 2. Whatever F still shows comes from the schedule alone, acting on a fixed network.
- So: ON minus B is what continued BTSP adds; B minus F is what the decay adds; F is the schedule.

**Cost and reversibility.**
- 8 jobs (2 arms x 4 seeds) in one neura-1 wave, the same shape as option A: 1.13 h x 0.2452 EUR/h = about 0.28 EUR, inside the 2 EUR cap.
- Fully reversible: harness only. The model code and its version hash (fb12afd2) are unchanged, no parameter file changes, nothing is adopted. Outputs go to a new folder. Every frozen day is checked (F: every weight equal to its day-1 value; B: no new plateau cells and every set-1 weight moving only toward its starting value); a failed check stops the job.

**What each outcome leads to.**
- **B and F both stay flat:** continued BTSP causes the redistribution. Decision: design a bound on BTSP from the literature (familiarity-dependent plateau probability, plateau competition), declared before any build, together with Q6b from Li 2024.
- **B rises like ON, F stays flat:** the decay of the day-1 weights causes it. Decision: re-examine the forgetting rule.
- **B and F both rise like ON:** the schedule causes it. Decision: no model fix; rebalance the event load in the test world or restate gate (c) for comparable days, and check whether real CA3 concentrates on event-heavy days.
- **F shows the day-3 jump but B does not show the day-4 ratio climb:** two causes. Decision: treat the day-3 jump as schedule and the ratio climb as BTSP, separately.

## What the existing data already say (no run; option A seeds 115 to 122, SHOWN)

- **Day-scale rules left in the D47 base:** set-1 BTSP (plateau-gated) and the forgetting decay of plastic weights (tau_forget 6 days). Excitability homeostasis does not act: theta is 0.0 on every day and seed. Sets 2, 3 and 4 are static.
- **The schedule is not uniform.** World 1, visits of at least the minimum dwell, and how many carry an event:

| Day | Visits | With events | New places | CA3 cells silent in all visit bins | Top 1% spike share | Ensemble/other |
|---|---|---|---|---|---|---|
| 1 | 12 | 3 | 11 | 0.01 | 0.09 to 0.11 | 1.09 to 1.13 |
| 2 | 11 | 4 | 4 | 0.03 | 0.14 to 0.18 | 1.13 to 1.18 |
| 3 | 12 | **10** | 2 | **0.26 to 0.31** | 0.22 to 0.27 | 1.56 to 1.70 |
| 4 | 10 | 5 | 2 | 0.18 to 0.20 | 0.17 to 0.18 | 1.90 to 2.06 |

- **Reading (MINE, to be tested):** two things are mixed. The day-3 jump in concentration and silent cells lines up with the event-heavy day 3 (event drive puts spikes on ensemble cells), and it partly relaxes on day 4. The ensemble/other ratio rises on every day, including day 4 with fewer events, which looks like accumulation (BTSP).

## Design

Same R6a form as option A (D47 base, `a0/d47.py job --kind r6a`, 4 days, HN1 on), seeds 115 to 118, with two harness-only arms (model and version hash unchanged):

| Arm | From the start of day 2 | Tests |
|---|---|---|
| ON (control) | nothing (option A's existing files for 115 to 118, same version fb12afd2, reused) | |
| B: BTSP frozen | `c.trig_off = True` (no new plateaus, so no new BTSP); forgetting decay still runs | Is the rise in ensemble/other and concentration driven by continued BTSP? |
| F: all frozen | `c.trig_off = True` and the decay call made a no-op, so every weight is fixed after day 1 | What the schedule alone does to a fixed network |

- **Harness:** a `freeze` option on the d45 job harness, applied in the existing `_live_day` spy at day 2, recorded in the job JSON; a check that set-1 weights do not move after day 1 in F (and move only by decay in B).
- **Outputs per arm and day:** the same rows as option A plus HN1 spread (p95/p5, log10 SD, share under 0.1 Hz, top 1% share), ensemble/other, cue means, set-1 distribution.
- **Seeds:** 4 per arm is enough. The effect is large against the seed spread: day-4 ensemble/other 1.90 to 2.06 in ON against 1.13 to 1.18 on day 2; top 1% share 0.22 to 0.27 against 0.14 to 0.18 (8 seeds, SHOWN). Paired by seed against ON.

## Time and cost

- 8 jobs (2 arms x 4 seeds), one neura-1 wave, the same shape as option A: measured 68 min job time, 1.13 h server time (boot, setup, smoke, fetch included).
- Cost: 1.13 h x 0.2452 EUR/h = about 0.28 EUR. Cap 2 EUR.
- PC alternative: option A's jobs took about 60 min each on the server under 8-way load; on the PC, 8 jobs one or two at a time is several hours, so the server is preferred under the 15-minute rule.
- Build: about 30 min of harness code plus a 1% smoke on the PC (about 2 min).

## Predictions (MINE, on record if approved)

| ID | Prediction | P |
|---|---|---|
| R1 | F still shows the day-3 jump: top 1% share on day 3 at least 0.20 on all 4 seeds | 0.6 |
| R2 | B: day-4 ensemble/other at most 1.4 on all 4 seeds (the day-by-day rise needs continued BTSP) | 0.55 |
| R3 | F: day-4 ensemble/other within 0.1 of its own day 2 on all 4 seeds | 0.6 |
| R4 | B: gate (c) passes on at least 2 of 4 (day-4 cue mean at or above day 2 when BTSP stops moving set 1) | 0.3 |

## What each outcome would mean

| Outcome | Meaning | Next |
|---|---|---|
| B flat (ens/other and spread stay near day 2), F flat | The redistribution is continued BTSP accumulation | Bound BTSP by the literature (weight dependence, depotentiation, plateau probability falling with familiarity), declared as Q6b-type item |
| B rises like ON, F flat | B differs from F only by the forgetting decay, so the decay of the day-1 BTSP weights drives the rise (uneven relaxation back toward w_start) | Check the decay path against BTSP-stamped weights |
| B rises like ON, F rises like ON | The schedule drives it (event-heavy day 3 on a fixed network) | Test the schedule: event load per day in the world, and whether real CA3 shows rate concentration on event-heavy days |
| Day-3 jump in F but no day-4 ens/other rise in B | Two mechanisms: schedule gives the day-3 jump, BTSP gives the ratio climb | Treat separately |

- **Gate (c):** with BTSP frozen, the cue memory can only lose (decay) or be crowded (schedule), so B and F also show how much of the gate (c) loss is BTSP itself.
