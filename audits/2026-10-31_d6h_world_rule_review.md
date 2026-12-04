# D6h world-selection rule: neuro-auditor review (2026-10-31)

Scope: draft D6h (uncommitted, end of DEVIATIONS.md), D6b, D6g, D7, TUNING_LOG.md last two entries, a0/count_step.json,
a0/count_items.py, cpm/world.py (build and _design), cpm/tests.py (Stage A scorer rows), TESTS_DECLARED.md, plan
sections 2.1, 2.2, 3.2 and 5.3. Read only; no run, no world built, no git state changed.

## Verdict

Sound in substance, not ready to commit as written. The rule picks worlds only from the generator and the world
schedule; nothing the circuit does can reach the choice. Seven text changes are needed before commit (section 5):
three are required for correctness (what D6h supersedes, the Stage A counts defined exactly, no replacement after
selection), four close gaps (a hard seed limit with a stop, reproducibility record, when Stage A is drawn, eligibility
of A0-rejected seeds).

## 1. Outcome-driven selection and hidden bias

Confirmed free of outcome-driven selection. Inputs to the choice: cpm/world.py build (deterministic in the seed, no
circuit) and schedule counts (a0/count_items.py reads world["moments"] and world["items"] only). The only circuit run so
far is world 1 (D4b day-1 replication and the timing pilot, probe records dropped, no recall; TUNING_LOG build record),
and world 1 is excluded from both stages. The owner's rule was set after seeing world 11's day-5 counts and the validity
of seeds 12 to 40, but neither carries any circuit outcome, and the rule ("first five in seed order") is the plain
continuation, not one picked to land on a favoured seed.

Hidden bias, judged by direction:
- Validity. The rejections were all on the high side of the pair target (0.838, 0.870, 0.838 against 0.80 +/- 0.03).
  Accepted worlds have every similar pair inside 0.77 to 0.83 and every other pair at or below 0.30, which is exactly
  the world TESTS_DECLARED 1.1 declares. Relative to the declared world class there is no bias; relative to "whatever
  the generator emits" there is a selection on layout geometry (layouts where the bisection reaches target). This
  touches tests 3b, 6b and 8a (similarity) far more than test 1, 2 or 4. It does not make recall easier than declared.
- Item minimums. true_0_2 >= 15 and never_true >= 100 add rows, they do not make rows easier. lure_cases >= 10 keeps
  worlds with more never-true rows at a place whose similar twin had the event: these are the hardest never-true rows
  for false recall (A0-1b) and for 6b. If anything this leans against an easy pass. world 9's rejection (29 of 30
  t5c_daily items) is a design-capacity limit, unrelated to recall.
- Paired contrasts (A0-1c, 1d, L0, L2, 4b) compare learned and control on the same worlds and seeds, so a world filter
  cannot create them. Absolute thresholds (A0-1a, 2a, 4a) are claimed for the accepted population only.

What A0 and Stage A may claim: results hold for "worlds the frozen generator accepts that also meet the declared
minimums", with the number of seeds tried, the number rejected and each reason printed beside every table, and the
achieved designed overlaps of each chosen world reported. Not for "random synthetic worlds" in general.

## 2. Rule 4: Stage A minimums at Stage A's test times

The reading is right in intent (day-5 counts mean nothing for a 48-day test with held-out days 39 to 48) but the
citation is wrong. TESTS_DECLARED.md defines no numeric item minimums of the plan 2.1 kind for Stage A. Its only Stage A
counts are the designed items of 1.1 (at least 30 per arm for tests 5, 5c, 5b, and 30 new one-shot pairs for test 6,
">= 30 associations per world" in test 6), and cpm/world.py _design already enforces them by raising (world 9), so they
are part of rule 1. The minimum-count and "fewer than 4 pairs at 0.70" rules of 1.2 are Stage C only. So the Stage A
minimums are new: the A0 values of plan 2.1, applied by D6h itself at Stage A's probe times. The text must say that and
define each count against the frozen Stage A scorer (cpm/tests.py with D7), or the count code will fix the meaning after
the fact. The probe times in the frozen code: place cues at the end of each held-out day 39 to 48 (recall_by_place,
lures), event cues on days 38 to 48 (cpm/run.py line 313), tests 3, 4, 8a and 8b at days 38 and 48.

Expectation: at these times the Stage A minimums will rarely bind except perhaps lures, so Stage A will in practice be
close to "first five valid seeds". That is acceptable; it should not be presented as a stronger filter than it is.

## 3. The earlier validity-only build of seeds 12 to 40

Compromises nothing. It ran the same deterministic rule 1 that D6h would run, with no counts and no circuit; it tells
which seeds are valid and nothing about recall. One point to state: world 11's day-5 counts were seen. If world 11 is
eligible for Stage A (it is under the owner's wording, since A0 does not use it), that is schedule knowledge only, no
tuning and no recall, which TESTS_DECLARED 3 ("never looked at during tuning") allows. Say so in the text.

## 4. Missing from the text

a. D6h supersedes more than D6b: TESTS_DECLARED.md 1.1 ("Worlds 2 to 6 are test worlds") and 3 ("Stage A results are
   on worlds 2 to 6"), plan 2.2 ("Worlds 7 to 11") and 5.3 step 1, D6g items 19 and 20 ("worlds 7 to 11"), and plan 2.1's
   "If short: not testable" column (D6h turns a short count into a rejected world, so the "not testable in 2 or more of
   5 worlds" rule can no longer fire from counts).
b. No replacement after selection: today plan 3.2 says a world with 2 or more early-stopped seeds fails A0; nothing in
   D6h forbids swapping it for the next seed. This is the one place outcome could enter.
c. Hard upper seed limit and what happens below five. Arithmetic: validity 17 of 29 = 0.59; count pass among valid
   worlds seen so far 1 of 2 (world 1 yes, world 11 no, lures), so about 0.59 x 0.5 = 0.29 per seed and 5 / 0.29 = 17
   seeds expected. With a limit of seed 200 even a pass rate of 0.05 gives an expected 9.5 passes in 190 seeds.
d. Reproducibility: the build is float bisection on numpy; a different numpy on the cloud server can flip a seed's
   validity or change its schedule. Record the commit, file hashes, versions, and a hash of each chosen world, checked
   before every run.
e. When Stage A is drawn: TESTS_DECLARED 3 says tuning ends with a frozen parameter file "before any test world is
   generated". Rule 4's "drawn after" must mean after the Stage A parameter file sha256 is logged, not right after A0's
   draw (the Stage A circuit may change after A0).
f. Build failures other than ValueError: build also has an assert ("graph rule"); a0/count_items.py catches only
   ValueError, so an AssertionError would crash the count. Rule 1 should name both as invalid.
g. Every failing reason recorded, not only the first; rule 6 should require it before any circuit run, the world-1
   pipeline included (plan 5.3 orders the count step before it).

## 5. Exact text changes

1. Heading: replace "supersedes D6b's \"worlds 7 to 11\"" with "supersedes D6b's \"worlds 7 to 11\", TESTS_DECLARED.md
   1.1 and 3 \"worlds 2 to 6\", plan 2.2 and 5.3 \"worlds 7 to 11\", D6g items 19 and 20, and plan 2.1's \"If short\"
   column for world choice".
2. Rule 1: "Validity: cpm/world.py build(seed) returns without raising (ValueError or AssertionError, its own rules,
   unchanged); the designed item counts of TESTS_DECLARED 1.1 are part of this rule."
3. Rule 4, replace the clause after the semicolon with: "for Stage A the same minimum values (they are new for Stage A;
   TESTS_DECLARED.md has no such minimums) are counted on the rows the frozen Stage A scorer (cpm/tests.py with D7)
   scores, and must hold at every probe time: true pairs aged 0 to 2 days >= 15 and never-true pairs >= 100 at the end
   of each held-out day 39 to 48; one-shot items >= 8; event groups with a true place aged 0 to 14 days >= 6 at each
   event-cue day 38 to 48; places visited (dwell >= 2 lived minutes) >= 18 by day 38 and by day 48; lure cases >= 10 at
   the end of each held-out day 39 to 48. Stage A is drawn only after the Stage A parameter file's sha256 is logged
   (TESTS_DECLARED 3). Seeds rejected for A0 (11 included) are eligible for Stage A; their A0 counts were schedule
   only."
4. New rule 7: "No chosen world is replaced after selection for any reason (G1, G2, stop rule, not shown, result).
   A harness fault reruns the same world and seed."
5. New rule 8: "Hard limit: seeds above 200 are never tried for either stage. If fewer than five pass by seed 200, the
   stage stops and is reported to the owner; no minimum is loosened, no partial set is run, and the generator changes
   only by a new deviation."
6. New rule 9: "Recorded in TUNING_LOG.md with the choice: the repository commit, sha256 of cpm/world.py,
   cpm/encoder.py and the counting script, the Python and numpy versions, and per chosen world a sha256 of its built
   places, moments and items; every run checks the world hash before it starts, the cloud included."
7. Rule 6: replace "before any A0 circuit runs" with "before any further circuit run, the world-1 pipeline included;
   every rejected seed lists every failing rule and count, not only the first."
   Add one sentence to rule 5: "World 11's day-5 counts (TUNING_LOG) are schedule only and were seen; no recall exists
   on any world but the sealed world-1 file."

Also in the A0 and Stage A reports (not D6h text, but declare it here): every table prints the seeds tried, rejected
with reasons, and the achieved designed overlaps per chosen world, and claims are scoped to accepted worlds.

Code note for the builder (no change made here): a0/count_items.py refuses worlds 2 to 6 and counts at day 5 only;
the Stage A count needs its own path at the times of change 3, declared under D6h before it runs.
