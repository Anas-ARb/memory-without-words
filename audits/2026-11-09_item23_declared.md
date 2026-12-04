# Item 23: 4-seed numbers for the DG-core reference arm (22b) and the best no-oracle DG gate (21c). Declared before running (2026-11-09 11:40 PC clock)

Approved by the review assistant at 11:35 (OWNER_QUEUE.md): one server wave, cpx62, cap 2 EUR, the usual server rules (clean-export preflight, keepalive and tar copy, Hetzner list empty before and after). No new levers. **[MODEL-ASSUMPTION: LEC-like event input; mossy drive selects the plateau cells; for 23b also a day-long engram priming trace after a plateau.]**

## Arms (g66d50, cap 12, TC s3, cue30, PC1, RP, iLTD, `--dg-e3 --dg-instruct core:1.7 --w-ca3i-ca3 4.5`, world 1001, 5 days, exact stream)

| Arm | Gate | Seeds this wave | Seeds already run |
|---|---|---|---|
| 23a = 22b (DG-core reference) | `--memory-gate` (oracle) | 115, 118 | 116 (PC), 117 (neura-1) |
| 23b = 21c (best no-oracle gate) | `--dg-gate hard:p5` | 116, 117, 118 | 115 (neura-1) |

- 5 jobs in parallel on one cpx62 (16 vCPU, 32 GB; about 1.5 GB per job, so about 7.5 GB in all). No new code; commit c13d311 already holds every flag used.
- **Time and cost:** the two previous 2-job waves ran 58 min each, server up to down. With 5 jobs in parallel on 16 vCPU, allow 10 min boot, 45 min jobs and 5 min copy: about 60 min = 1.0 h x 0.2452 = about 0.25 EUR. Today's total would go from 2.45 to about 2.70.

## Lines (x 0.75, f 0.5; as Items 20 to 22)

- recruited >= 0.5 and strict >= 0.9; G1 and G2 <= 1.25 x IL; CA3 per day within 2 x D50; no traceback.
- **Reported:** 4-seed means and SD (115 to 118) for both arms, N-of-8 for G1 and G2, false strict, and G2 beside the gate result (the reviewer's 06:50 note).

## Predictions

| Prediction | P |
|---|---|
| 23a 4-seed mean strict >= 0.9 | 0.55 |
| 23a G2 IN on at least 6 of 8 | 0.50 |
| 23a recruited mean >= 0.5 | 0.95 |
| 23b 4-seed mean strict >= 0.9 | 0.03 |
| 23b 4-seed mean strict within 0.70 to 0.80 | 0.65 |
| 23b false strict mean > 20 | 0.95 |
| Gap in mean strict (23a minus 23b) >= 0.10 | 0.85 |

## Result (2026-11-09 12:40 PC clock; neura-1 11:33 to 12:34, 1.00 h, about 0.25 EUR; 5 of 5 jobs, 0 tracebacks; results/i23_cloud/results/i23, results/i23_cloud/score23.json)

### Summary

- **23a, the DG-core reference arm (DG cores 1.7 + CA3i x 1.5, oracle gate), passes recall over 4 seeds:**
  - recruited 0.785 (SD 0.016), strict 0.914 (SD 0.012), adjusted 0.979 (SD 0.007), all IN;
  - false strict 21.2; G1 8 of 8; CA3 at most 1.03 x D50.
  - **It fails G2 on 2 of 8** (seed 117: 2.42; seed 118: 1.27).
  - Against the schedule-core arm D50 (0.511 / 0.923 over 8 seeds), recall is much higher at the same precision.
- **23b, the best no-oracle DG gate (same cores, DG tag top 5% plus engram tag, hard), fails:**
  - recruited 0.754 (SD 0.032), strict 0.746 (SD 0.015), adjusted 0.940, false strict 84.1;
  - G1 8 of 8, G2 3 of 8, CA3 at most 1.08 x D50.
- **The oracle-to-DG-gate gap is 0.168 in mean strict** (0.914 vs 0.746), about 11 x the seed SD, and 63 more false strict cells (21.2 vs 84.1). The noise is small, so this gap is real.

### Table (x 0.75, f 0.5)

| Arm / seed | 115 | 116 | 117 | 118 | Mean (SD) |
|---|---|---|---|---|---|
| 23a recruited | 0.799 | 0.764 | 0.797 | 0.780 | 0.785 (0.016) |
| 23a strict | 0.900 | 0.909 | 0.927 | 0.919 | **0.914 (0.012) IN** |
| 23a G2 | 0.91 0.84 | 1.22 0.95 | 0.96 **2.42** | 1.03 **1.27** | 6 of 8 OUT |
| 23b recruited | 0.764 | 0.720 | 0.737 | 0.794 | 0.754 (0.032) |
| 23b strict | 0.741 | 0.727 | 0.756 | 0.761 | **0.746 (0.015) OUT** |
| 23b false strict | 85.5 | 88.75 | 81.25 | 81.0 | 84.1 (3.7) |
| 23b G2 | 0.78 **1.31** | **1.49 1.29** | 1.01 **2.19** | 1.03 **1.88** | 3 of 8 OUT |

### Brier

| Prediction | P | Outcome | (P - o)^2 |
|---|---|---|---|
| 23a 4-seed mean strict >= 0.9 | 0.55 | 1 (0.914) | 0.2025 |
| 23a G2 IN on at least 6 of 8 | 0.50 | 1 (6) | 0.2500 |
| 23a recruited mean >= 0.5 | 0.95 | 1 | 0.0025 |
| 23b 4-seed mean strict >= 0.9 | 0.03 | 0 | 0.0009 |
| 23b mean strict within 0.70 to 0.80 | 0.65 | 1 (0.746) | 0.1225 |
| 23b false strict mean > 20 | 0.95 | 1 | 0.0025 |
| Gap 23a minus 23b >= 0.10 | 0.85 | 1 (0.168) | 0.0225 |

Mean = 0.6034 / 7 = 0.086.

Status page: audits/2026-11-09_ca3_stage_status.md.
