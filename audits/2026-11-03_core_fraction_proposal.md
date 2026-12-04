# Core-fraction proposal (owner 2026-11-03): proposal only, not declared, not built

Inputs: `audits/2026-11-03_engram_salience_literature.md` (F1297 to F1317), `audits/2026-11-03_q6b_result.md`, `audits/2026-11-03_scale_proposal.md` (corrected). Pre-build: `a0/core_fraction_prebuild.py` -> `results/core_fraction_prebuild.json`.

## 1. What the literature says (tags as in the fact library)

- **Real CA3 engram:** 3.11% of all CA3 at 3 h and 3.54% at 24 h after one-trial fear conditioning, against 0.84% and 1.13% in home cage (Cupolillo 2025, F1300, F1301, VERIFIED); about 5% after correcting for tag capture (DERIVED). Denny 2014's 4.04% / 1.63% are a share of recall-active cells, not of CA3 (F1297).
- **Engram = both kinds of cell, in two roles** (Li 2024, F1302, VERIFIED): plateau cells (14 of 185 = 7.6% of CA3 cells) form the stable recurrent core; active-only cells (46 of 185 with fields = 24.9%) feed it and help start recall. Activity tags (c-Fos, Arc) mark both; the tagged 3 to 5% is closer to the plateau share.
- **Salience** (ratios of cells joining; no per-lap in vivo plateau number exists, F1317 NOT FOUND):
  - CA3: shock gives 6.6x more tagged CA3 cells than context alone (Denny, F1299, VERIFIED). Fear conditioning against home cage gives 3.7x (3 h) and 3.1x (24 h) (Cupolillo, DERIVED from F1300 and F1301).
  - CA1: about 2x place-cell density near reward (Grienberger 2022, F1304), 1.86x with locus coeruleus fibre activation (Kaufman 2020, F1307, DERIVED ratio), 48% vs 25% of new fields at the reward end (Krishnan 2022, F1309) (all VERIFIED).
- **Real CA3 active per room:** probability 0.07 (85% of cells, binomial fit) to 0.14 (mean) (Alme 2014, F1052, VERIFIED); about 18% by Arc (F0577).

## 2. What caps the model core now (model side)

| Term | Value | Basis |
|---|---|---|
| Event ensemble e (cells an event reaches) | 1.5% of CA3 (12 at 800, 120 at S10c) | **model choice** (D4 design, F0342, F0561); no biological source |
| Eligible share q | 0.144 = 0.6 x 0.24 | DERIVED from CA1 numbers (Priestley BTSP-like share 0.6, F0015; Sheffield 0.24) (F0103, F0214) |
| Per-window hazard | 0.145 (survival 0.858 per own-event window) | DERIVED from Priestley's CA1 novel-track tau 6.4 laps (F0093) |
| One plateau per cell per (memory, place) | | D36a rule |
| **Core cap (any number of exposures)** | **e x q = 0.22% of CA3** | |

- **Against Li's 7.6% plateau share:** the D36a pool can never exceed 0.22% per memory and place, and even the whole event ensemble (1.5%) is 5 times below Li's 7.6%. After one exposure it gives 0.031%, about 245 times below.
- **Target for 15 own-core inputs at N 8,000:** core 3.3% of CA3 at p 5.7%, or 4.7% at p 4% (Q6c connectivity). This matches Cupolillo's 3 to 5%.

## 3. The two levers, pre-build check

Core after n exposures: c(n) = e x min(1, g q) x (1 - 0.858^n). The salience gain g multiplies the eligible share, so g times more cells join per exposure. That is the form the measured ratios take (MODEL-ASSUMPTION).

Own-core inputs per core cell at N 8,000, p 5.7% (p 4% in brackets), after 1 / 3 / 5 exposures:

| Ensemble e | Gain g (class) | After 1 | After 3 | After 5 | Core cap | Share of CA3 in an ensemble / in 2 or more | False-recall proxy (= e) |
|---|---|---|---|---|---|---|---|
| 1.5% (now) | 1 (any) | 0.1 | 0.4 | 0.5 (0.4) | 0.22% | 12.7% / 0.8% | 1.5% |
| 1.5% | 6.6 | 0.9 | 2.4 | 3.5 (2.4) | 1.43% | 12.7% / 0.8% | 1.5% |
| 7% | 1 (neutral: talk) | 0.7 | 1.7 | 2.5 (1.7) | 1.0% | 48% / 13% | 7% |
| 7% | 2 (reward-like: meal, sale) | 1.3 | 3.4 | 4.9 (3.5) | 2.0% | 48% / 13% | 7% |
| 7% | 3.7 (aversive, Cupolillo) | 2.4 | 6.3 | 9.1 (6.4) | 3.7% | 48% / 13% | 7% |
| **7%** | **6.6 (aversive, Denny: bite, danger)** | **4.3** | **11.2** | **16.2 (11.4)** | **6.7%** | 48% / 13% | 7% |
| 10% | 6.6 | 6.2 | 16.0 | 23.2 (16.3) | 9.5% | 61% / 23% | 10% |
| 14% | 6.6 | 8.6 | 22.4 | 32.5 (22.8) | 13.3% | 74% / 37% | 14% |
| 18% | 3.7 | 6.2 | 16.1 | 23.4 (16.4) | 9.6% | 83% / 50% | 18% |

- **(a) Event reach alone does not reach the line.** At g 1 the cap is e x 0.144; even at e 18% (the top of the real active range) neutral memories give 6.3 inputs after 5 exposures. Every e at or above 10% puts the false-recall proxy at or over the owner's 10% limit, and most of CA3 into two or more ensembles.
- **(b) Salience alone does not reach it either.** At e 1.5%, even g 6.6 caps the core at 1.43% (3.5 inputs).
- **Together they reach it.** At e 7% (Alme's binomial 0.07, F1052) with Denny's 6.6x for aversive events: 16.2 inputs after 5 exposures (p 5.7%). The core cap is 6.7%, close to Li's 7.6% plateau share. The false-recall proxy is 7% and 13% of CA3 sits in two or more ensembles. Reward-like events (g 2) and neutral talk stay below the line, so they form weaker memories. With p 4% the same choice gives 11.4 and fails; p 5.7% is needed.
- **Sensitivity:** with Cupolillo's 3.7x instead of 6.6x, aversive memories reach 9.1 inputs. The size of g decides the outcome, and only ratios, not per-lap numbers, ground it.

## 4. Proposal (to declare if accepted)

1. **Event reach e = 7% of CA3** (EV_ENS 12 to 56 at 800 cells, 120 to 560 at S10c; Alme 2014 binomial lambda 0.07, F1052). The per-ensemble-cell event drive is held (p_ev_ca3 per pair unchanged). The readout line is rescaled so a full ensemble drives CA1r(G) as now: w_ens_ca1r x 120/560, and w_ca3_ev = 40 / EV_ENS as built.
2. **Salience gain on eligibility, by event class (MODEL-ASSUMPTION, sized from measured ratios):** bite and danger g 6.6 (Denny 2014 CA3, F1299); meal and sale g 2.0 (CA1 reward and dopamine, F1304, F1307, F1309); talk g 1. q' = min(1, g q). The hazard (Priestley) is unchanged.
3. **With Q6c** (set-3 p 5.7%, 2.98 mV, declared) and Q6b on (built).
4. **Not changed:** q, h, the one-plateau rule, N 8,000.

For the game characters: dangerous and painful things are remembered from a few exposures; meals, trades and talk fade unless repeated. That is a salience-weighted memory without per-scenario rules: one rule (gain on joining) with class values from the literature.

## 5. Risks and checks

- **Activity:** when an event is on, about 7% of CA3 is driven, against 1.5% now. That is within Alme's real per-room range, but the model's per-300-ms active share is already high (12% against a real 3.4%, sweep pass 1). Check: T1 in band, H1 to H6, CA3/CA3i rates, P7 runaway, on 800 cells, then S10c.
- **Runaway:** a larger recurrent core with Q6b on. The P7 and peak 1-s rules stay gated.
- **False recall:** the labelled line gives memory B's readers about e (7%) of A's drive. Measured with the B1R rule; the owner's limit is 10%.
- **Exposures:** most (memory, place) pairs in the 4-day world meet their event only a few times. Recall is scored per memory against its own exposure count, with only memories at 3 or more exposures counted for the 80% rule.

## 6. Predictions (Claude, for the record if declared)

| ID | Prediction | P |
|---|---|---|
| C1 | Aversive memories (g 6.6) with 3 or more exposures: next-day place-cue recall in at least 80% | 0.3 |
| C2 | Neutral (talk) memories: no next-day recall above the B1R rule | 0.8 |
| C3 | No runaway on 4 seeds (P7 and peak 1-s rule) | 0.6 |
| C4 | False recall under 10% of rows | 0.5 |
| C5 | T1 in band (5 to 7 Hz) with the drive held | 0.5 |

## 7. Cost

- Build and 800-cell checks on the PC (memory checked first; about 15 min, 0 EUR).
- One S10c T1-S check plus a 4-seed R6a wave on neura-1: 8 jobs, the proposal against a g 1 control arm, about 0.8 h x 0.2452 = about 0.2 EUR (cap 2 EUR).
- New version hash. The D41 r_on recalibration may be needed if T1 leaves its band; that would add about one T1-S job (about 0.03 EUR).
