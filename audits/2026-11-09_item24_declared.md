# Item 24: where the no-oracle gate leaks (24a), and a label-free group-argmax gate (24b). Declared before looking (2026-11-09 12:55 PC clock)

Approved by the review assistant at 12:50 (OWNER_QUEUE.md). Log-only first: Python, PC, 0 EUR, no run. **[MODEL-ASSUMPTION: LEC-like event input (each granule cell gets one event group, Item 17b E3); mossy drive selects the plateau cells.]**

## Data

- **23b runs:** DG cores 1.7 + CA3i x 1.5 + DG-tag gate hard:p5, seeds 115 to 118. Their raised synapses are the raises the gate let through, so the wrong raises present are the leaks.
- **Unbiased check:** the 19b core-OFF run (seed 115, same DG cores at 1.7, no gate, no CA3i), where every raise is present.
- **Raises and groups:** as `a0/dg_tag3.load` (strong = w > 1.5 x w_start; right = q in the same memory-place's DG core before window n; the 14a source groups).
- **Group drive per visit:** for each visit and each event group g of that visit, drive_g(c) = number of active granule cells of group g that project to CA3 cell c.
  - Active granule cells come from the visit's DG spike counts.
  - The granule-to-group map is rebuilt from the circuit's own draw (rng [seed, 38], k = 1; `cpm/circuit_d36.py` `_add_ev_dg`).
  - Check before use: the logged DG cores (grp["dg_cells"]) must sit at the top of drive_g for their own group (median rank within the top 10%). If not, stop.

## 24a: leak sources (each wrong raise q -> p for p's plateau of group g at window n goes to the first class that fits)

1. **Other group, same window:** q gets more drive from another event group g' of the same visit than from g.
2. **Shared:** q is in the DG cores of two or more memory-places.
3. **Never driven:** q is never in the top 5% of any group's drive in any visit.
4. **Other.**

## 24b: group-argmax gate

- In each visit, a CA3 cell's group is the argmax of drive_g over the visit's event groups. A tie, or a maximum below K active inputs, gives no group. K is swept over 1, 2, 3, 4.
- A raise q -> p for p's plateau of group g at window n passes if q's group is g in some visit of memory (g, P) at or before n, AND the engram tag holds (q plateaued within 1 day), as in 23b.
- **Scored as 19c and 19d** (block of wrong raises, kept of right raises), in two forms:
  - alone (argmax plus engram) on core-OFF;
  - combined with the 23b DG tag on the 23b runs (are the leaks blocked, and are the passed right raises kept?).
- **Target:** block >= 0.90 and kept >= 0.9 on core-OFF, and on the 23b runs a further block >= 0.8 of the leaks with kept >= 0.9.
- If it passes the log, one 5-day server wave on seeds 115 to 118 follows, declared before launch (cap 2 EUR, same lines as 23b). If it fails: report which leak source remains, and stop (24c).

## Predictions

| Prediction | P |
|---|---|
| The group-map check passes (DG cores at the top of their own group's drive) | 0.85 |
| 24a: class 1 (other group, same window) is the largest share of leaks | 0.55 |
| 24a: class 2 (shared) is more than 25% of leaks | 0.35 |
| 24b on core-OFF: some K gives block >= 0.90 and kept >= 0.9 | 0.25 |
| 24b on the 23b runs: some K blocks >= 0.8 of the leaks with kept >= 0.9 | 0.30 |

## Result (2026-11-09 13:10 PC clock; log-only, about 2 s per run, 0 EUR; a0/dg_tag5.py; results/<run>/dg_tag5.json, exploratory K in dg_tag5_explore.json)

### Summary

- **The group-map check passes on all 5 runs.** 99.5 to 99.8% of the logged DG cores sit in the top 10% of their own group's drive (median top share 0.003). So the rebuilt granule-to-group map is the one the runs used.
- **24a, where the 23b gate leaks (seeds 115 to 118):** most leaks are cells driven mainly by another event group of the same window, 63 to 73% (2,248 to 2,567 leaked raises per seed, against 5,439 to 6,151 right raises).
  - Shared cells (in two or more memory-places' DG cores) are 14 to 23%.
  - "Never driven" cells are 0%.
  - Other is 13 to 14%.
  - On the gate-OFF run (core-OFF), the split is 36% same window, 31% shared, 3% never driven and 31% other.
- **24b, the group-argmax gate, FAILS at the declared K (1 to 4):**
  - Core-OFF, argmax plus engram alone: the best is K = 4, block 0.879 / kept 0.960 (line 0.90 / 0.9).
  - On top of the 23b DG tag, gated runs: at K = 4 it blocks 0.72 to 0.76 of the leaks (line 0.8), with kept 0.89 to 0.92.
  - Block rises with K, and kept does not change for K 1 to 4.
- **Exploratory, outside the declaration (labelled, not a pass): K = 5 is a knife edge.**
  - Core-OFF: 0.955 / 0.948.
  - Gated: leak block 0.818 / 0.851 / 0.812 / 0.816, with kept 0.911 / 0.887 / 0.878 / 0.916 (2 of 4 seeds meet both lines).
  - At K = 6, kept falls to 0.63 to 0.82; at K = 8, to 0.05 to 0.14.
  - So a usable K window exists but is about one granule input wide.
- **Note:** kept on the gated runs is 0.89 to 0.92 even at K = 1. This is not the argmax: the log rebuilds the 23b DG tag from whole-visit counts, while the run used the 6 s probe (the stand-in difference already noted in Item 20).

### Tables

24a leak classes (gated runs, share of wrong raises):

| Seed | Other group, same window | Shared | Never driven | Other | Wrong / right raises |
|---|---|---|---|---|---|
| 115 | 0.725 | 0.143 | 0 | 0.132 | 2,567 / 5,771 |
| 116 | 0.706 | 0.166 | 0 | 0.128 | 2,324 / 5,439 |
| 117 | 0.627 | 0.230 | 0 | 0.144 | 2,317 / 6,151 |
| 118 | 0.680 | 0.188 | 0 | 0.132 | 2,248 / 5,975 |
| core-OFF (no gate) | 0.355 | 0.310 | 0.025 | 0.309 | 30,713 / 6,917 |

24b block / kept by K (K 5 and up exploratory):

| K | core-OFF | gated 115 | gated 116 | gated 117 | gated 118 |
|---|---|---|---|---|---|
| 1 | 0.450 / 0.961 | 0.508 / 0.913 | 0.514 / 0.892 | 0.530 / 0.889 | 0.557 / 0.919 |
| 2 | 0.595 / 0.961 | 0.539 / 0.913 | 0.578 / 0.892 | 0.555 / 0.889 | 0.581 / 0.919 |
| 3 | 0.755 / 0.961 | 0.628 / 0.913 | 0.659 / 0.892 | 0.637 / 0.889 | 0.652 / 0.919 |
| 4 | **0.879 / 0.960** | 0.721 / 0.913 | 0.763 / 0.891 | 0.720 / 0.889 | 0.727 / 0.919 |
| 5 (expl.) | 0.955 / 0.948 | 0.818 / 0.911 | 0.851 / 0.887 | 0.812 / 0.878 | 0.816 / 0.916 |
| 6 (expl.) | 0.987 / 0.765 | 0.914 / 0.794 | 0.941 / 0.671 | 0.922 / 0.629 | 0.907 / 0.822 |
| 8 (expl.) | 1.000 / 0.111 | 0.999 / 0.129 | 1.000 / 0.071 | 1.000 / 0.050 | 0.997 / 0.141 |

### Brier

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| The group-map check passes | 0.85 | 1 | 0.0225 |
| 24a: class 1 is the largest share of leaks | 0.55 | 1 (63 to 73%) | 0.2025 |
| 24a: class 2 (shared) is more than 25% of leaks | 0.35 | 0 (14 to 23%) | 0.1225 |
| 24b on core-OFF: some K gives 0.90 / 0.9 | 0.25 | 0 (best 0.879 at K 4) | 0.0625 |
| 24b on the 23b runs: some K blocks >= 0.8 with kept >= 0.9 | 0.30 | 0 (best 0.76 at K 4) | 0.0900 |

Mean = 0.50 / 5 = 0.100.

### 24c: what remains (stop here; the owner decides)

- **Remaining leak source:** cells inside the current window that two event groups drive about equally.
  - At K <= 4, these pass because a weak argmax still names g.
  - Shared cells (14 to 23%) cannot be separated by any per-window rule, because they truly belong to two memories.
- **Option for the reviewer (not started):** an online group-argmax gate at K = 5 (one flag in a0/dgt.py; the per-group drive is already computed in a0/dgi.py), on seeds 115 to 118, as one server wave of 4 jobs, about 0.25 EUR.
  - This is a near-line test chosen after looking, so it would need the 2 extra seeds and the cliff at K = 6 stated up front.
