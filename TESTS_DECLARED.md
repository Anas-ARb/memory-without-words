# Cell Place Memory: declared tests and pass thresholds

Status: FROZEN (2026-10-29), approved by the owner (draft 2 plus the daily rehearsal arm, test 5c). Draft 2 takes in every required change of the
neuro-auditor's review (audits/2026-10-29_tests_review.md) and optional changes 1, 2 and 3. Once the owner approves,
this file is committed before the first real run and never edited; any later change is a numbered deviation in
DEVIATIONS.md with date and reason, and results are reported against this text.

## 0. The claim and the stages

Claim: a small network of spiking cells learns "what happened where" from lived experience, recalls it from a cue,
forgets sensibly and stays stable over many lived days, with memory stored only as synapse strengths (no text, no
vectors, no language model inside the memory).

- **Stage A: synthetic lived world.** Every Stage A table and plot carries the label "mechanism only, synthetic data".
  Stage A is not the proof.
- **Stage B (game side, in parallel):** place id, position and events per lived moment for every character, from one
  continuous run of 20+ lived days with no slot restores, off the frozen study build.
- **Stage C (the proof):** the same circuit, the same frozen parameter file (no retuning between A and C) and these
  tests on the Stage B data, plus the word-memory baseline (mind/danger_places.py) for test 2. Only Stage C counts.

## 1. Data

### 1.1 Stage A world (fixed rules, fixed seeds)
- 24 places in a connected neighbour graph (2 to 4 neighbours each). Place input is built by the encoder of section 1.3
  from each place's features. The world has 6 pairs of similar places at input overlap 0.80 (cosine of the input rate
  vectors), plus one graded set of 4 places whose overlaps with a reference place are 0.95, 0.80, 0.60 and 0.40 (for
  the sweep in test 3). All other pairs overlap by at most 0.30.
- 48 lived days. Seeded routine: sleep at home (about 22:00 to 06:00), work, meals, errands along graph paths. Each
  visit has a dwell time from the routine. Events by place-specific probabilities per visit: bite, sale, meal, sleep,
  talk (with one of 4 named persons, each tied to places), danger. Rules and probabilities are fixed in world.py before
  the first run.
- Held-out days: days 39 to 48. From day 39 the world adds at least 3 new place-event pairs per day that never occurred
  before (one-shot pairs, each experienced once).
- Designed items for tests 5, 5c and 6, per world: at least 30 rehearsed and 30 unrehearsed associations (test 5), 30 daily-rehearsed and 30 matched unrehearsed (test 5c), at least
  30 associations in each interference arm (test 5b), and at least 30 new associations for test 6.
- Seeds: world seed 1 is the only tuning world. Worlds 2 to 6 are test worlds, generated once and never looked at during
  tuning. Circuit seeds are separate from world seeds: each test world is run with circuit seeds 101 to 105 for the
  main condition; controls and lesions use circuit seed 101.

### 1.2 Stage C data
The Stage B export in the same format (moment: lived time, place id, position, neighbours, events). No player text.
- **Visits** are cut from continuous movement by the dwell rule: a visit is a stay of at least 2 lived minutes within one
  place id; shorter passes are not presented. Time while the game is off is lived time that passes with no input
  (decay applies, nothing is presented).
- The last 20% of lived days are held out for tests 1, 2, 4 and 6. Test 5 in Stage C uses all days, with rehearsal only
  through declared re-cues (20 days cannot hold 14 forgetting days after a 4-day hold-out).
- Run with circuit seeds 101 to 105 on the one data set, plus a bootstrap over items (10,000 resamples) for intervals.
- Minimum counts: test 6 needs 30 new associations (pooled over all days if the hold-out has fewer). A test whose
  minimum count is not met is reported "not testable", never as a pass.
- If fewer than 4 place pairs reach input overlap 0.70 or more, tests 3, 6b (lures) and 8a are "not testable".
- Chance levels use the real number of places N, not 24.

### 1.3 Place input encoder (fixed now, used in A and C)
Each place's input pattern is built from its features only: kind (one-hot block), position (a 2-D grid of tuned cells,
Gaussian tuning, width 30 m), and neighbours (a block of cells shared with each neighbour). The same encoder code and
constants are used for synthetic and real places. Encoder constants are part of the frozen parameter file.

## 2. Time (rule 3: all time is lived time)
The circuit is simulated (0.25 ms step) only while something is lived:
- each visit is presented as place input for a window of 1 + log2(1 + dwell minutes) simulated s (2 s for a 1-minute
  stay, about 6.9 s for an hour), and events during the visit drive their event cells inside that window;
- each sleep period runs 20 simulated s of offline activity with place input off (section 5, test 6).
Between windows nothing is simulated; synaptic decay over the gap is applied in closed form from the lived time that
passed, with the same law the simulated windows use. The report gives simulated seconds and lived seconds separately.

**Probes do not learn:** before every test cue the full weight state is snapshotted and restored after it, so probes
never rehearse. Rehearsal happens only through the declared re-cues of tests 5 and 5c, which run with plasticity on.

## 3. Tuning protocol
- Parameters may be tuned only on world seed 1, days 1 to 38. Tuning ends with a frozen parameter file (sha256 in the
  report) before any test world is generated.
- Stage A results are on worlds 2 to 6 (held-out days 39 to 48 unless a test says otherwise).
- **A Stage A test passes only if its threshold holds in at least 4 of the 5 test worlds and on the mean over all 5.**
  Stage C: the threshold must hold on the mean over the 5 circuit seeds and the bootstrap 95% interval must not cross
  the threshold's failing side. All worlds and seeds are reported, failures included.

## 4. Readouts (fixed)
- **Recall of an event group:** after a 500 ms cue, the group's mean rate over the last 300 ms. "Recalled" means above
  the 99th percentile of a baseline of 100 cues of random place-like input (matched to real place input in rate and in
  fraction of active cells), drawn in the same network state.
- **Place readout:** the CA1 rate vector over the last 300 ms of a cue, compared with each place's CA1 template (mean
  CA1 vector over that place's visits on its latest visited day); decoded place = highest Pearson correlation.
- **Pattern overlap:** cosine of two CA3 rate vectors (300 ms windows).
- **Truth:** an event is true at a place if the world log has it there; its age is lived days since the last time it
  happened there.
- **Measurement days:** tests 3, 4, 8a and 8b at the end of day 38 and day 48 (both reported; the pass uses day 48).

## 5. Tests and thresholds

| # | Test | Measure | Pass threshold |
|---|---|---|---|
| 1 | Place to event | Cue each place at the end of each held-out day; hit rate on true pairs by age bin (0 to 2, 3 to 7, 8 to 14 days); false recall on pairs never true | hit rate >= 0.80 in the 0 to 2 day bin; hit rate falls with age (bin means in order); false recall <= 0.10 |
| 1b | One-shot pairs | Next-day hit rate of the held-out pairs experienced once | >= 0.60 |
| 2 | Event to place | Cue each event group; decoded place correct if true for that event (age 0 to 14 days) | accuracy >= 0.70 AND >= chance + 0.40 (chance = true places / N). Stage C adds the word-memory baseline (reported, no threshold) |
| 3 | Separation | (a) reliability: two visits to the same place; (b) each similar pair at input overlap 0.80; (c) sweep at input overlap 0.95, 0.80, 0.60, 0.40 | (a) same-place CA3 overlap >= 0.80; (b) mean similar-pair CA3 overlap <= 0.50 and below the same-place overlap in every pair; (c) reported as a curve: CA3 overlap above input overlap at 0.95 (completion side) and below it at 0.60 (separation side). Note: an untrained sparse DG separates without learning; (b) is about the trained circuit and is compared with the plasticity-off control |
| 4 | Completion | Cue with a random half of a trained place's input cells; correlation of the CA3 pattern with the full-cue pattern | mean r >= 0.80, exceeding the half cue's input correlation (about 0.71) by >= 0.10; and higher than the same measure on never-visited places by >= 0.10 |
| 5 | Forgetting | 30 rehearsed associations (re-cued every 2 lived days, plasticity on) and 30 unrehearsed, followed for 14 lived days from their last experience; strength = recall rate relative to its first probe | unrehearsed fall by >= 30%; rehearsed keep >= 90% (or rise); they differ at day 14 by >= 0.30. The curve's shape (power vs exponential fit) is reported |
| 5c | Daily rehearsal (owner 2026-10-29) | 30 associations cued once every lived day with learning ON during the cue, against 30 matched unrehearsed associations (same age, same number of experiences, same event types, same places' similarity class); both followed for 14 lived days; recall by the weight-restored probe of section 2 | rehearsed minus unrehearsed recall >= 0.20 at day 7 AND >= 0.30 at day 14, each McNemar p < 0.05 |
| 5b | Interference | Two arms of 30 associations of equal age: many vs few later events at the same place | the heavy-interference arm loses more: difference >= 0.15 at day 14, McNemar p < 0.05 |
| 6 | Sleep | Next-day recall (test 1 hit rate) of each day's new associations under three conditions on the same world and seeds: sleep replay; no sleep; dose-matched awake re-presentation (the same plasticity time as replay, the day's places in random order) | sleep minus no-sleep >= 0.10 AND sleep minus dose-matched >= 0.05, each McNemar p < 0.05 over >= 30 associations per world (paired, alpha 0.05, power 0.8 gives a smallest detectable effect of about d = 0.53); sleep raises false recall by at most 0.05 |
| 6a | Replay is real | During sleep, place sequences decoded from CA3 (no day log fed in) compared with the day's route | route match above the 95th percentile of 1,000 shuffles of the same places |
| 6b | Lures | After an event at place A, cue its similar place A' (never had the event) | lure false recall <= 0.25 |
| 7 | Stability | Every lived day: excitatory cells of each layer, interneurons separately, active fractions, weights | excitatory mean rate within 0.05 to 20 Hz (DG within 0.02 to 2 Hz); active fraction per place cue 2 to 10% in DG and 5 to 30% in CA3; interneurons 1 to 60 Hz; no layer fully silent through a cue window with its input on; no 1 s window above 50 Hz mean in any excitatory layer; all weights in [0, w_max]; at most 20% of plastic weights at w_max (weights at 0 are not a failure). Holds on all 48 days of all test worlds |
| 8a | Lesion: dentate gyrus removed (perforant path to CA3 kept; acute, measured within the same day, no homeostasis) | Tests 3b and 6b repeated | mean similar-pair CA3 overlap rises by >= 0.20 and ends above 0.60; lure false recall rises by >= 0.15 |
| 8b | Lesion: CA3 recurrent synapses removed (acute) | Test 4 repeated | mean r drops by >= 0.15 and ends at or below 0.71 |
| 8c | Lesion: event-to-CA3 plasticity off from day 39 | Test 1 on pairs formed after day 39; test 3a | new-pair hit rate <= false recall + 0.10 (no new event memory) while test 3a still passes (place code kept) |
| 9 | Cost | Peak resident RAM; simulated s per wall s on one CPU core; wall time | peak RAM <= 2 GB; one 48-day world, one condition, one circuit seed in <= 2 h wall on one core (the cap is per run; controls and lesions are separate runs). Also reported on the cloud server |

### 5.1 Controls that must fail (each on worlds 2 to 6, circuit seed 101)
| Control | Expected |
|---|---|
| Plasticity off from day 1 | tests 1, 1b, 2, 4 (trained vs novel) and 5 fail |
| Place labels shuffled (event frequencies kept) | tests 1 and 2 at chance: hit rate minus false recall <= 0.10; accuracy <= chance + 0.10 |
| Event base-rate predictor (non-spiking: predicts each event by its overall frequency) | reported for tests 1 and 2; the circuit must beat it by >= 0.20 on test 1's 0 to 2 day hit rate at equal false recall |
| Decaying count table (non-spiking reference, optional 5) | reported, no threshold |

If a control passes where it must fail, the matching test is reported as not shown, whatever its own result.

### 5.2 Reported without a threshold
- "Who": cue a place, read which person's talk group re-fires, against the log.
- Order: for two events at one place, which is more recent (recall strength order vs truth).
- Drift: the same place's CA3 pattern on day d vs d + 7.

## 6. What is reported for every test
The threshold, the value per world (Stage A) or per seed with bootstrap interval (Stage C), the mean, pass, fail or not
testable, a plot where it helps (forgetting and interference curves, overlap sweep, lesion before and after, rates per
day, replay match against shuffles), and for every failure the likely reason.

## 7. Circuit limits (fixed, from the owner's brief)
2,000 to 6,000 cells: place input (standing for entorhinal input), dentate gyrus (sparse), CA3 (recurrent), CA1
(output), event cells (one small group per event type and person). LIF or AdEx cells, 0.25 ms step. Learning on
place-to-CA3, event-to-CA3 and CA3 recurrent synapses only, with weight bounds and homeostasis. CPU only, single process,
no network calls, no secrets; requirements file and Dockerfile. Same code for every character.

## 8. Cost estimate (arithmetic, before building)
Visits: about 25 per day with a mean window of about 3 s = 75 s; sleep 20 s; probes about 17 s (24 place cues x 0.5 s +
10 cues for the baseline refresh x 0.5 s). Total about 112 simulated s per day x 48 days = 5,376 simulated s =
21.5 M steps of 0.25 ms. To fit 2 h (7,200 s) the circuit must run at >= 0.75 simulated s per wall s, about 0.33 ms
per step for up to 6,000 cells with CA3 plasticity. That rules out a plain Python loop; the build uses a compiled
engine (Brian2 C++ standalone or a Numba kernel) and reports its measured speed.
