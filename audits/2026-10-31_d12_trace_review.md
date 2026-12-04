# D12 trace measure: neuro-auditor review of the output (2026-10-31)

Stage A0. Mechanism only, synthetic data. Not a Stage A result. Exploratory, post hoc (DEVIATIONS.md D12).

Reviewed read-only: DEVIATIONS.md D12 (commit 39d7f43), a0/trace_measure.py and a0/test_trace_measure.py (commit
287daf5), results/a0b_trace/ (json, md, sha256), results/positive_control_logs/d12_run.log, and the 50 A0b main and
plastoff files in D:\PP\cell-place-memory\results\a0b_cloud\results\a0b\. Not opened: results/positive_control/ and
its D10 logs, anything in sealed/, world 1, shuffle, evoff1. No run, no code edit, no state-changing git command.

## Verdict

The output is sound and may be stated. The script that ran is the committed one, it read exactly the 50 declared
files, no pair was excluded, no fault occurred, and I reproduced T, the exact p, the main-only and control-only
parts, d_z, the per-world values, leave-one-world-out and the item counts from the raw files with my own code. The
item-9 rule that applies is the first sentence (p < 0.05, interval excludes 0, T > 0), and the script chose it. The
result is a small, consistent relative difference in CA3 ensemble activation; it is not recall, it did not reach the
event cells, and in absolute terms the main runs sit below the control for every class (section 6).

## Findings by severity

| Severity | Item | Finding |
|---|---|---|
| none (blocking) | 1 to 5 | No integrity, data, arithmetic or wording fault. |
| caveat, must be carried | 6 | In absolute terms main is below control in every class (main T02 0.75 < control N 1.28). T is a relative sparing of recent true ensembles, not activation above an unlearned baseline. Any citation must not paraphrase it as "more than without plasticity". |
| caveat | 6 | The count measure a carries it; the summed-spike version s has an interval that includes 0 ([-0.034, 0.711]). The result depends on the chosen readout of the CA3 vector. |
| caveat | 6 | Told vs N is descriptive and its interval includes 0 ([-0.056, 0.308]): no age gradient is shown. |
| caveat | 6 | p is about circuit seeds within these 5 synthetic worlds; the world level allows no test (best p 2/32). |
| minor, no effect here | 1 | identity() skips a0.world and the world seed when a field is absent, and the 24-probe check uses a dict keyed by place (duplicates would be hidden). Both are moot: all 50 files carry the fields with the right values and exactly 24 intact place probes at one time equal to the freeze time (checked). |

## 1. The script that ran is the committed one, and it matches D12

- Order: D12 committed 39d7f43; script committed 287daf5 at 05:07:10 +0300; output folder created 05:07:39,
  outputs written 05:07:54 (wall 15.8 s). The computation follows both commits.
- Hash: the log prints `a0/trace_measure.py sha256 (LF) 88d5b7e0...4f84`; `git show 287daf5:a0/trace_measure.py`
  and the working file both hash to 88d5b7e0fa557d71cfbe8c9195b40a5e86603d5aeac9f991a7087e4443e75f84, and
  `git diff 287daf5 -- a0/ cpm/` is empty. The test file hashes (LF) to 8de6e462...acb5 as in the commit message.
  The json records the same script hash. trace_measure.sha256 matches both output files.
- Item by item:
  - 1 (data, exclusions, fault): the 50 names are built from the declared worlds, seeds and conditions; sealed/ is
    refused; status, L, fallback, ensembles and probe times exclude; identity mismatch raises HarnessFault (exit 3).
  - 2 (items, classes): intact place probes 0 to 23 x 9 groups minus (home, sleep) via tests.unscored; truth() and
    _age_days() at the probe's t; T02 is 0 <= age <= 2, the tests.t1 "0-2" edges; Told is age > 2; N is no
    occurrence at or before t. World rebuilt with check_hash (D6h item 9).
  - 3 (value): a = ensemble cells with >= 1 spike in the probe's ca3 vector; s and any as declared; a cell in two
    ensembles counts in both (per item).
  - 4, 5 (statistic): Delta = mean d over T02 minus mean d over N, equal item weights; T = mean over worlds of seed
    means.
  - 6 (test): exact two-sided sign-flip, all 2^25 = 33,554,432 vectors, 32 chunks of 2^20; the tolerance on the
    comparison is 1e-12 relative and cannot change the count here.
  - 7 (interval): hierarchical bootstrap, 10,000, default_rng(20261031), worlds then seeds then T02 and N items,
    main and control kept together.
  - 8 and 9: see sections 4 and 5. 10: banner on every table, Below Normal, AION2 check, written once.
- Builder's reading, ruled: accepted. D12 item 1 lists the differences that exclude a pair (status, L and fallback,
  ensembles, freeze-time probe times). "Identity mismatch" is naturally the identifying fields: a file whose world,
  circuit seed or condition does not match its name or its partner. Because both files are checked against the
  same (world, seed) from the name, a mismatch with the partner is caught by the same test. This is a faithful
  reading, and in this run nothing triggered either path.

## 2. The run read exactly the declared 50 files

- The log lists 50 sha256 lines, w12 to w22, s101 to s105, main and plastoff, nothing else; I re-hashed all 50
  files and every hash equals the logged one.
- Each file's hash is printed from its bytes before json.loads (read_logged), as declared.
- Excluded: none. No trace_measure_FAULT.txt exists. Exit 0.
- My checks on the raw files: every file status complete, same L in each pair, no fallback, identical ev_ensembles
  (9 x 12 cells), exactly 24 intact place probes at a single time equal to a0.freeze.t, identical between main and
  control; a0.world, seed, circuit_seed and cond_name all match the file name.

## 3. Recomputed independently

My own code (truth and ages built directly from world["moments"], not via the script) gives:

| Quantity | Script | Mine |
|---|---|---|
| T (cells) | 0.3396 | 0.33957 |
| T / 12 | 0.0283 | 0.02830 |
| exact p | 162 / 2^25 = 4.828e-06 | 162 / 2^25 = 4.828e-06 (meet-in-the-middle count) |
| main only, T02 minus N | 0.3150 | 0.31502 |
| control only, T02 minus N | -0.0246 | -0.02455 |
| d_z | 1.2465 | 1.24652 (mean 0.3396, SD 0.2724) |
| pairs with Delta > 0 | 20 / 25 | 20 / 25 |
| world values 12, 14, 18, 19, 22 | 0.384, 0.359, 0.218, 0.488, 0.249 | same |
| leave one world out | 0.329, 0.335, 0.370, 0.302, 0.362 | same |
| item counts per pair (T02/Told/N) | 27/10/178, 21/10/184, 17/10/188, 20/13/182, 18/10/187 | same, each sums to 215 |
| bootstrap 95% of T | [0.174, 0.506] | [0.182, 0.505] (own resampler, other seed, 4,000) |
| bootstrap main only | [0.184, 0.450] | [0.187, 0.450] |
| bootstrap control only | [-0.222, 0.166] | [-0.215, 0.157] |

The class means behind the diagnosis also reproduce (world-weighted): main T02 0.754, main N 0.439, control T02
1.254, control N 1.279.

## 4. Every item-8 quantity is present

T in cells and /12 with interval and p; main-only and control-only with intervals; d_z; pairs used (25) and with
Delta > 0 (20); worlds positive (5 of 5) with the per-world values in the json (world_values); leave-one-world-out
for each world (all positive, 0.302 to 0.370); item counts and Delta per pair; descriptive s, any, Told vs N (a, s,
any) and the event-group rate, intervals only; the MDE line. Nothing is missing. Note: the md table gives the count
of positive worlds; the per-world values are only in the json. Cite them from the json or this review.

## 5. Wording

- Rule: p = 4.8e-06 < 0.05, interval [0.174, 0.506] excludes 0, T > 0, so item 9's first sentence applies. The
  script chose it and filled it to the template exactly.
- Banned words: the only hit in md and json is "recall" inside "not recall", which is part of the declared
  sentence itself and negates. "recalled", "remembers", "retrieval", "memory of the event", "partial or weak
  recall", "learned what happened where" and "significant" are absent.

The sentence the project may write, verbatim:

> Exploratory, post hoc: in A0b, a place cue at the freeze activated more cells of the CA3 ensembles of events that
> happened at that place in the last 0 to 2 lived days than of ensembles of events never there, relative to the
> plasticity-off control (T = 0.340 of 12 cells, 95% interval [0.174, 0.506], exact sign-flip p = 4.828e-06, 25
> pairs, 5 worlds). The fixed readouts did not carry this difference to the event cells or to CA1. It is a weak
> stored bias in CA3, not recall, and it passes no A0 test.

Recommended context, which the project may add after it (descriptive, no new claim): "In absolute terms the main
runs activated fewer ensemble cells than the control in every class (main 0.75 at true pairs aged 0 to 2 days and
0.44 at never-true pairs; control 1.25 and 1.28), so the difference is a smaller loss at recent true pairs, not
activity above the control."

## 6. Confounds and what this can and cannot mean

- Exploratory, post hoc. The measure, the 0 to 2 day class and the count readout a were chosen after the pooled
  means were seen. The paired test shows that the pooled 0.34 survives correct pairing and clustering (as plan
  10.2 foresaw); it does not show that a measure chosen blind would have found it. The s version, a natural
  alternative readout, has an interval that includes 0.
- Not recall. Nothing downstream changed: the event-group rate difference is -0.003 Hz [-0.012, 0.006], and the
  A0b verdict (no recall in either direction, readouts silent) stands untouched. A bias of 0.34 of 12 cells (2.8%
  of an ensemble) is far below what would drive a completion; in a real hippocampus this would be at most a
  subthreshold trace, not an expressed memory.
- Relation to the earlier finding (main true pairs 0.75 below control never-true 1.28). Both are true at once.
  Plasticity in the main runs lowered place-cued ensemble activity overall, by about 0.84 cells at never-true pairs
  and about 0.50 at recent true pairs. T is the difference between those two losses. The measure cannot tell
  whether this is a specific potentiation riding on a general depression, or simply a smaller depression for
  ensembles co-active at that place recently. It must not be described as the cue driving true ensembles above an
  unlearned baseline.
- Is it place-event specific? Two descriptive checks I made on the same files (unregistered, no p, not to be
  reported as results; they test a confound, not the claim): the main-minus-control T02-minus-N difference within
  the same place is 0.38 (positive in 24 of 25 pairs), and within the same event group 0.52 (24 of 25). Total CA3
  activity at recently visited places is lower in main than in control (-7.9 active cells relative to other
  places). So the difference is not explained by recently visited places being generally more excitable, nor by
  frequent events' ensembles being generally more excitable; it behaves like a place-and-event conjunction, which
  is what the sentence states.
- What the control does and does not remove. Identical ensembles, cue times and item geometry mean the control
  removes every structural confound (ensemble overlap with place-driven cells, class sizes, schedule). It does not
  localise the change: the plasticity-off run differs in all plastic weights, so "in CA3" means expressed in CA3
  spikes, not stored at a named synapse (input to CA3 or recurrent).
- No age gradient. Told vs N is 0.13 [-0.06, 0.31], descriptive; no forgetting curve or recency effect is shown
  beyond the 0 to 2 day class.
- Scope of the p value. The sign-flip treats the 25 (world, seed) pairs as exchangeable units; seeds within a world
  share that world's schedule, so p speaks to circuit-seed variation in these 5 synthetic worlds. The world level
  is 5 of 5 positive with leave-one-out all positive, which is descriptive (best possible world-level p 0.0625).
- Never pooled with world 1, never counted toward A0-1a to A0-1f, A0-2a, D10 or D11, never cited as evidence that a
  readout is alive (D12 item 9). Nothing in the output does so.

## What was done right

Declaration before code, code before data, hashes logged before parsing, exclusion and fault paths tested on
synthetic data (13 of 13), exact enumeration instead of Monte Carlo, the control-only part reported beside the main
part, and the wording chosen by rule with the numbers filled in mechanically.
