# Combined check of the open lines, Part 1 (reference, 0 EUR, PC only). Declared before scoring

Written 2026-11-12 06:53 (PC clock), while Item 45d runs on the server. Approved order (OWNER_QUEUE): after 45c and 45d, "the combined check of the open lines (CA3 7, 8, 9; CA1 line 4; DG D1, D5, D7)". Part 1 does not depend on 45d.
- If a 45d arm passes, Part 2 re-scores these lines on that arm (an addendum, declared before scoring).
- If no arm passes, Part 1 is the whole check.

## What "everything learned" means here (fact, checked today)
- **Every mechanism tried since the reference was fixed failed its stage and is OFF:** DG K (43a), CA2 (44b), CA3 selective inhibition (45c). 45d is pending.
- **The reference has not changed:** the 44b reference (commit 878c0ef) and the 45c reference (commit 87be80a) are bit-identical, 277 of 277 files on L1 s119 and L1w s116 (a0.bitid_cmp, 0 EUR).
- So the combined check measures every open line on one fixed reference: the 45c reference outputs, 9 seeds (world 1001 seeds 119, 125, 126, 127, 128; world 1170 seeds 116, 117, 119, 120).
  - Folder: results/ca3sel_45c_cloud/results/ca3sel_45c/ref_*.
  - Arguments: the L1 arm (`--kind r6a --trigger d36a --cap 12 --days 5 --rp --iltd --tc s3 --pc1 --cue30 --dg-e3 --dg-gate hard:p5:g6 --dg-instruct core:1.7 --w-ca3i-ca3 6.0 --cf g66d50`).

## Lines (definitions unchanged; the scorers already in the repo)

| Line | Rule (source) | Scorer | Data |
|---|---|---|---|
| CA3 7 (add) | mean rec_later >= 0.5 AND abs(mean gap) <= 0.10 (audits/2026-11-09_item27_declared.md; a0/add_split2.py) | `python -m a0.add_split2` | 9 ref seeds; world 1001 and world 1170 each reported |
| CA3 8 (update on recall) | closed as a documented trade-off (Item 33b). It needs recall-plateau dose arms; not re-run | carried | Item 33b |
| CA3 9 (second world) | world 1170: recruited >= 0.5 AND strict >= 0.90 (a0/mg12_eval.py, drive 0.75) | a0.k44 reference values | 4 L1w ref seeds |
| CA1 line 4 | r_B L1 above g1 by > 2 SE (plus lesion, wrong place, stability) | **carried from Item 35c (L1 without CA1 learning): r_B 0.485 vs g1 0.516, FAIL** | not re-run (see below) |
| DG D1 | median per-visit GC active fraction in 2 to 10% (audits/dg_design_note.md) | `python -m a0.dg_sep` | world 1001 ref seeds |
| DG D5 | unrelated-pair GC Jaccard <= chance + 2 SE | a0.dg_sep | world 1001 ref seeds |
| DG D7 | D1 to D5 also on world 1170 | a0.dg_sep | world 1170 ref seeds |

- **CA1 line 4 is not re-run (conservative on money, stated):**
  - The CA1 recorder needs 18 recorder jobs: L1 plus g1, NEURA_CA1REC=lesion, about 2 x 51 + 25 = 127 min = 0.52 EUR.
  - The reference has not changed since Item 35c's arguments, and no CA1 mechanism passed. The expected result is the Item 35c result again.
  - **Stated:** I have NOT checked that Item 35c's job arguments are bit-identical to today's reference. If the reviewer wants it re-measured, it is a 0.52 EUR item.
- **dg_sep reads folders named L1_* or L1w_*.** The reference keep files (*_keep.npz and *_keep.json) are copied, unchanged, into a staging folder with those names. No other change.

## Predictions (Brier after scoring)

| # | Prediction | P |
|---|---|---|
| 1 | CA3 7 passes | 0.05 |
| 2 | CA3 7 gap within 2 SE of the Item 31 value (0.150) | 0.60 |
| 3 | CA3 9 passes (world 1170 recruited >= 0.5) | 0.10 |
| 4 | DG D1 passes | 0.05 |
| 5 | DG D5 passes | 0.05 |
| 6 | DG D7 passes | 0.05 |
| 7 | Every Part 1 line that was open stays open | 0.85 |

- **Why:** nothing that passed was added, and the reference is bit-identical. The question Part 1 answers is whether any line moved through the reference arguments added after it was last measured (DG e3, DG gate, DG instruct, CA3i to CA3 x 2).
- **Cost:** 0 EUR (PC; the scorers read keep files, under 1 GB of memory).
