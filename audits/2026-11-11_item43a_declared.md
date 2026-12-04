# Item 43a: GC lateral-inhibition grid on the untrained circuit (neura-1, log-only, cap 1 EUR). Declared before running

Written 2026-11-11 19:15 (PC clock), before any grid point was simulated. Approved in OWNER_QUEUE ("ITEM 43 APPROVED"). Tool: a0/dg_li.py (new file; no shipped file edited).

## What is varied (one construction parameter)
- **K multiplies `w_dg_dgi`**, the granule cell to DG basket cell weight: the GC leg of the GC to basket to GC loop.
  - Base 8.0 (cpm/circuit.py), p 0.1, 80 basket cells; L1 does not override it, and the build log records the value.
  - The basket to GC weight (12.0, p 0.3) is NOT changed, because it also carries the EC feedforward inhibition (EC to DGI 2.5). Scaling the GC leg changes the lateral (feedback) loop only.
- **Grid K = 1, 1.5, 2.5, 4** (w_dg_dgi 8, 12, 20, 32). K = 1 is the reference.
- **Event drive:** stays as shipped (w_ev_dg 4.5, 2,250 per group). Nothing else changes.
- **Flag-off identity:** K = 1 builds the 42a reference circuit. Its GC, CA3 and EA arrays must equal results/dg42_cloud .../*_w4.5.npz bit for bit in all 9 jobs. This is stronger than the 1% check, because it covers every visit.
  - It also proves that the added theta-bin counting (bins=True) does not change any spike.
  - If any job differs, the grid is not scored and the item stops as a problem.

## Method (as 42a, plus 3 additions)
- **Unchanged from 42a:** the Item 38 L1 runner (a0/dg_grid.py build path), 9 jobs (world 1001 seeds 119, 125 to 128; world 1170 seeds 116, 117, 119, 120), and each job's 53 or 49 lived visits of days 1 to 5. The circuit is untrained, with plasticity off and every probe state-restored. Event addressability is probed exactly as in 42a.
- **New 1, CA3 per-pattern active fraction:** for each visit, the fraction of CA3 cells with at least 1 spike in a whole 300 ms theta bin (the model's own D4b bin), averaged over the visit's bins. Pattern = the CA3 population vector of one theta cycle.
  - Reported with the product (fraction x recurrent in-degree 0.057 x 8,000 = 456) against Kamijo 2026 (collapse above about 20 to 40).
  - **Caveat, stated now:** the untrained circuit has no stored patterns. This is the coding level of a theta-cycle pattern, the nearest measure to Kamijo's "active fraction of a pattern". The count per stored engram belongs to 43b, on trained runs.
- **New 2, DGI rate (Hz)**, to show whether the basket cells saturate as K grows.
- **New 3, DG-silenced probe, at K = 1 only:** every visit is run again with the DG to CA3 mossy synapses switched off (`c.lesion("dg")`), and CA3 counts are recorded.
  - Measures: CA3 r for same-event-different-place (SEDP) pairs, and its different-event-different-place (DEDP) baseline, with the DG silenced against intact.
  - With the DG silenced, the DG grid cannot change CA3, so this is run once (declared as a saving).
  - **Reading declared now:** if, with the DG silenced, CA3 SEDP r stays above its DEDP baseline by more than 2 SE AND within 0.10 of the intact value, then CA3's event keying comes from the direct event and EC inputs, not the DG. The lever is then the direct path, not the DG.

## Lines per point (mean +- SE over 9 jobs; 2 SE rules)
- **D1_43:** mean GC active fraction per lived window in 2 to 6% on the untrained probe. This is the review's line ("D1 <= 6% to leave room"); 2% is the biology floor of D1.
- **D5_43:** unrelated-pair Jaccard minus chance not above 0 by more than 2 SE, OR at most half the K = 1 value.
- **Kept lines:** D2 (with D2b), D3, D4, D6, D8 control behaves, and EA (ratio - 2 SE >= 0.5 and share - 2 SE >= 0.5), exactly as 42a.
- **Reported, not in the gate:** D1 to D7 (Item 41 form), SEDP GC r, GC and DGI rates, and the CA3 fractions.
- **43b gate for a point:** D1_43 AND D5_43 AND D2, D2b, D3, D4, D6, D8, EA.
- **Best point:** among K > 1 points passing the gate, the SMALLEST K (the smallest change; conservative). If none passes: report, the DG line closes for good (review rule), and next is 44b after 44a.

## Cost and time (server; PC not used: the review asks for the server, and DD2 runs on the PC)
- **Per run:** 42a measured about 1,240 s wall on a 12-wide cpx62 (20.7 min).
  - K = 1 adds 53 visit probes: about 313 s of the 530 s simulated, so x 1.59 = about 33 min.
- **Wave:** 9 x 33 + 27 x 20.7 = 297 + 559 = 856 slot-min / 12 slots = about 71 min (K = 1 runs first), plus about 15 min setup and smoke.
  - About 1.45 h x 0.2452 EUR/h = **about 0.36 EUR**.
  - Deadline 180 min = 0.74 EUR. The watchdog hard limit is deadline + 20 min = 0.82 EUR. Cap 1 EUR: IN in every case.
- **Gate on the server, before the wave:** world guard; then a 2-visit smoke at K = 1 that has no traceback, keep_match true, and gc and ca3 equal to the first 2 visits of 42a's L1_119_w4.5 arrays.
- One cpx62. Item 44a's CA2 server smoke waits until this server is down (one server at a time).
- Running scripts are not edited once launched. PC runs are stopped by process id and checked (42a fix).

## Predictions (Brier after the run)

| # | Prediction | P |
|---|---|---|
| 1 | K = 1 is bit-identical to 42a R in all 9 jobs | 0.95 |
| 2 | D1 falls with K: K = 4 below K = 1 by more than 2 SE | 0.75 |
| 3 | Some point reaches D1_43 (2 to 6%) | 0.25 |
| 4 | Some K > 1 point passes D5_43 | 0.35 |
| 5 | EA passes at every point | 0.60 |
| 6 | DGI rate at K = 4 is at least 2 x K = 1 (no saturation) | 0.50 |
| 7 | DG silenced: CA3 SEDP r stays above DEDP by > 2 SE and within 0.10 of intact (CA3 event keying is direct) | 0.70 |
| 8 | Some K > 1 point passes the 43b gate | 0.20 |
| 9 | D2b and D4 pass at every point | 0.80 |

- **Why 3 and 8 are low:** a 16 to 12% density with 80 basket cells may saturate the loop. In 42a, a weaker event drive made the DG denser through this same loop, which says the loop is active, but its ceiling is unknown.
- **Why 7 is high:** in 42a, CA3 SEDP r stayed 0.42 while the GC SEDP r fell from 0.54 to 0.26.

## Note 19:24 (before any result): cap enforcement
- jobkit's progress-aware limit printed "money cap 03:16 (2.0 EUR)", its default, which is above this item's 1 EUR cap.
- The agent enforces 1 EUR itself: 1.0 / 0.2452 = 4.08 h from the 19:17 launch, so the server is brought down by 23:15 at the latest, whatever its state.
- The declaration's first line was corrected from 19:30 to 19:15. The file was written before the 19:17 launch; 19:30 was a typing error.
