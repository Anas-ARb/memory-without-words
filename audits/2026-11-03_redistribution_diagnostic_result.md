# Redistribution diagnostic: result (2026-11-03, report only)

Design and reasons: `audits/2026-11-03_redistribution_diagnostic_proposal.md`. Run: neura-1, commit 8202841, 8 jobs in one wave, job time 1,418 to 1,474 s each (about 24 min), server 0.48 h x 0.2452 = about 0.12 EUR, deleted 09:16. ON is option A's files (same seeds, same version). Evaluation `a0/frz_eval.py`, `results/frz_eval.json`. All freeze checks passed (B: no new plateau cells on any day, set-1 weights only moved toward w0, at most 0.70 mV; F: every weight equal to its day-2 start value). HN1 row checks passed on all 8 jobs.

## Result in one line

**Continued set-1 BTSP (with its sum normalisation) causes both the redistribution and the cue fading. The schedule alone does not, and neither does the forgetting decay.** This is the proposal's "B and F both flat" outcome.

## Numbers (seeds 115 / 116 / 117 / 118)

| Measure | Arm | Day 2 | Day 3 | Day 4 | Against hc-3 / target |
|---|---|---|---|---|---|
| p95/p5 (whole-session) | ON | 23.8 to 24.8 | 25.3 to 91.4 | 83.3 to 85.8 | days 3-4 OUT (hc-3 max 58.1) |
| | B | 20.3 to 24.2 | 12.5 to 29.0 | 11.6 to 29.0 | **IN** |
| | F | 19.8 to 24.8 | 7.7 to 28.5 | 11.8 to 29.6 | **IN** |
| Top 1% spike share | ON | 0.142 to 0.152 | 0.193 to 0.235 | 0.145 to 0.153 | |
| | B | 0.103 to 0.115 | 0.123 to 0.145 | 0.057 to 0.076 | |
| | F | 0.105 to 0.115 | 0.107 to 0.147 | 0.065 to 0.079 | |
| Ensemble/other | ON | 1.13 to 1.17 | 1.56 to 1.65 | 1.90 to 2.00 | |
| | B | 1.06 to 1.11 | 1.06 to 1.11 | 1.03 to 1.06 | |
| | F | 1.07 to 1.16 | 1.08 to 1.13 | 1.07 to 1.11 | |
| Cue mean | ON | 0.105 to 0.112 | 0.091 to 0.100 | 0.091 to 0.099 | fades |
| | B | 0.112 to 0.121 | 0.111 to 0.118 | 0.113 to 0.119 | holds |
| | F | 0.101 to 0.120 | 0.106 to 0.122 | 0.113 to 0.116 | holds |
| Gate (c) passes | ON 0 of 4; B 2 of 4; F 2 of 4 | | | | |

- Set 1 in ON (seed 115, w over w_start p5/p50/p95): 1.0/1.0/1.0 on day 1, then the p5 falls to 0.973, 0.940, 0.927 on days 2, 3, 4. A growing tail of depressed set-1 synapses (more than 5% of them) builds with continued BTSP; the p95 stays at 1.0. In B and F set 1 stays at 1.0/1.0/1.0.
- **The event-heavy day 3 does not concentrate a fixed network:** F's day-3 top 1% share is 0.107 to 0.147, against 0.193 to 0.235 in ON.
- **B and F are alike:** the decay of the day-1 weights adds nothing visible.
- **Single-day CA3 rate bumps happen in the frozen arms too:** F 116 day 3 0.580 Hz (+38% on day 2), F 115 day 4 0.486, F 118 day 3 0.490, B 117 day 4 0.483. So the plus or minus 20 to 30% day drifts seen in option A are not plasticity; they are day-level network variability. On a bump day the spread narrows (p95/p5 7.7 to 12.5), as the earlier HN1 reading said: the whole population comes up.

## Predictions

| ID | Prediction | P | Observed | Score |
|---|---|---|---|---|
| R1 (Claude) | F day-3 top 1% share at least 0.20 on all 4 | 0.6 | 0.107 to 0.147 | **MISSED** |
| Owner-added (as Claude's) | F shows the day-3 jump (same test) | 0.65 | as R1 | **MISSED** |
| R2 (Claude) | B day-4 ensemble/other at most 1.4 on all 4 | 0.55 | 1.03 to 1.06 | **MATCHED** |
| Owner-added (as Claude's) | B day-4 ensemble/other at most 1.4 on all 4 | 0.5 | as R2 | **MATCHED** |
| R3 (Claude) | F day-4 ensemble/other within 0.1 of its day 2 on all 4 | 0.6 | differences -0.05 to +0.02 | **MATCHED** |
| R4 (Claude) | B gate (c) passes on at least 2 of 4 | 0.3 | 2 of 4 (117, 118) | **MATCHED** |

- **The miss (R1):** I read the day-3 jump as a schedule effect because day 3 has events on 10 of 12 visits. That was wrong: on a fixed network the event-heavy day does not concentrate activity. The jump needs BTSP acting on day 2 and 3's events.

## What it means (declared outcome table)

- **Decision path (from the proposal):** design a bound on BTSP from the literature, declared before any build, together with Q6b. Candidates the literature supports and the model lacks: plateau probability falling with familiarity (Priestley 2022: about 60% first exposure, under 40% over 3 days [corrected 2026-11-03: that figure is the share of new fields classed BTSP-like (Fig. 5E), not a plateau or new-field probability; Priestley measures new fields accumulating exponentially over trials, tau 3.9 (familiar) to 6.4 (novel) trials]) and inhibition-gated competition for plateaus (Rolotti 2022). The rule itself already has Milstein's soft cap and weight-dependent depression.
- **Caveat 1 (owner check):** B froze BTSP and the sum normalisation together. A flat B points at BTSP plus its normalisation, not BTSP alone. The growing depressed tail of set-1 weights fits either the depression term of the BTSP rule or the normalisation scaling down non-potentiated synapses; this run cannot split them.
- **Caveat 2:** the gate (c) passes in B and F (2 of 4 each) are about cue means holding steady (0.11 to 0.12), not improving; the gate needs day 4 at or above day 2, so day-level noise decides pass or fail there.
- **Caveat 3:** 4 seeds, one world. The separation is large against the seed spread (day-4 ensemble/other 1.90 to 2.00 in ON against 1.03 to 1.11 in B and F, no overlap).

## Arm N: BTSP on, sum normalisation off from day 2 (owner 2026-11-03; neura-1 commit 851139b's code, 4 jobs 3,346 to 3,560 s)

| Measure (seeds 115 to 118) | ON | N | B | F |
|---|---|---|---|---|
| Day-4 ensemble/other | 1.90 to 2.00 | **2.76 to 2.97** | 1.03 to 1.06 | 1.07 to 1.11 |
| p95/p5, day 4 | 83 to 86 | **131 to 138** (OUT, hc-3 max 58.1) | 11.6 to 29.0 | 11.8 to 29.6 |
| Top 1% share, day 3 | 0.19 to 0.24 | 0.23 to 0.25 | 0.12 to 0.15 | 0.11 to 0.15 |
| Day-4 cue mean | 0.091 to 0.099 | **0.084 to 0.088** | 0.113 to 0.119 | 0.113 to 0.116 |
| Gate (c) | 0 of 4 | 0 of 4 | 2 of 4 | 2 of 4 |
| CA3 peak 1-s rate, days 2 to 4 | 0.64 to 0.69 Hz | 0.64 to 0.69 Hz | | |
| Set 1 (w / w_start) p5/p50/p95, day 4 | 0.93 / 1.00 / 1.00 | 1.00 / 1.00 / 1.001 | 1.0 / 1.0 / 1.0 | 1.0 / 1.0 / 1.0 |
| Set-1 per-cell sum / target p5/p50/p95, day 4 | held at 1 by the normalisation | 1.00 / 1.00 / 1.079 | | |

- **Reading (by the owner's table): N is like ON, and worse.** BTSP itself drives the redistribution and the cue erosion. The sum normalisation is not the cause; it works as a partial brake: with it off, concentration and erosion are larger.
- **What the normalisation did in ON:** the depressed tail of set-1 weights in ON (p5 falling to 0.93) is the normalisation scaling down the other synapses of cells whose sums BTSP raised. In N there is no such tail (p5 stays 1.0), and the top 5% of cells end day 4 with set-1 sums 7.9% above target.
- **No unbounded growth:** CA3 peak 1-s rates stay at 0.64 to 0.69 Hz on every day; the set-1 per-synapse p95 rises only to 1.001 (the potentiation sits on fewer than 5% of synapses).
- **Decision (owner's table, "N like ON"):** fix BTSP itself, with plateau probability falling with familiarity (Priestley 2022) or plateau competition (Rolotti 2022); the sum normalisation is not the fix. Its strength (rate 0.5 per window) is still unsupported by the literature (`audits/2026-11-03_sum_normalisation_literature.md`), so it stays a separate open item.

| Prediction (Claude) | P | Observed | Score |
|---|---|---|---|
| N keeps day-4 cue mean at or above 0.105 on at least 3 of 4 | 0.55 | 0 of 4 (0.084 to 0.088) | **MISSED** |
| N keeps day-4 ensemble/other at or below 1.4 on all 4 | 0.5 | 2.76 to 2.97 | **MISSED** |
| Set-1 p5 stays at or above 0.97 in N | 0.6 | 1.00 every day | **MATCHED** |

- **Harness fault found:** the "new plateau cells" counter (from the runner's schedule log) reads 0 in N, although BTSP clearly fired (set-1 sums rose with the normalisation off; nothing else can raise them). The counter does not see this base's plateaus. B's freeze is still shown by its weights check (every set-1 weight moved only toward w0; set 1 stayed at 1.0), so B and F stand. The counter must be fixed (count plateaus from the circuit's per-window plateau count) before it is used as a check again.
