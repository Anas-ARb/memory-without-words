# Speed 1 (owner 4 Dec: "Let us test the other ones ... if it was faster"): fast noise (ziggurat) vs the exact noise, plus a profile of where a lived day's time goes. Declared before any number

Written 2026-12-04 PC clock. Research and plan: audits/research/2026-12-04_speed_comparison.md. Earlier measurements: audits/2026-11-06_realtime_speed.md, audits/2026-11-06_noise_and_python.md.

## Brain-way lines
1. Region: none. This changes how the simulator draws each cell's per-step Gaussian noise, not any brain part.
2. Separate module: yes, the existing switch `--noise zig` (a0/fast_normal.py: ziggurat on xoshiro256++); the default path is unchanged.
3. If missing (switch off): the exact numpy normal stream, as in every result so far.
4. Not 100%: the noise stays Gaussian per cell per step; recall stays imperfect and is measured, not forced.
5. Connections, not scripts: no connection, rule or parameter changes; only the random generator.

## Design (one cpx62, 7 jobs at once)
- Reference R: the saved Item 67e runs (working design: L1 + two-feature gate, 5 lived days), seeds (1170, 117), (1170, 119), (1001, 128).
- Arm Z: the same command with `--noise zig` (fast noise), same three seeds.
- Arm N: the same command with `--noise-seed 1` (exact normal method, a different noise stream, same wiring), same three seeds. N measures how much results move from changing the noise stream alone, so it sets the yardstick for Z.
- Profile P: one lived day of the same command (exact noise, seed 117, world 1170, `--days 1`) under Python's cProfile, to find what the non-kernel half of a lived day is. Diagnostic, no line.
- Z and N run side by side on the same server, so their speed comparison is fair.

## Pre-launch gate (clean export, 1% scale, on the server)
- Flag-off L1 at 1% bit-identical to the 47b 1% reference (only world_dir may differ).
- 1% smokes with `--noise zig` and with `--noise-seed 1`: no traceback.

## Lines (declared now)
- **S speed:** mean over the 3 seeds of wall_s(Z) / wall_s(N) <= 0.80 (whole job, from each run's own wall_s).
- **E equivalence:** for each of 4 metrics (48-trial gated recall, strict precision, G2 bite, G2 danger, computed exactly as in the Item 67e scorer), D_Z = mean over seeds of |Z - R| and D_N = mean over seeds of |N - R|. The metric passes if D_Z <= max(1.5 x D_N, floor), floor 0.01 for recall and strict, 0.05 for G2. **E holds if all 4 pass.**
- **Q rates:** CA3 and CA3i mean rates on lived day 5 (job log day lines): |Z - N| / N <= 5% on 3 of 3 seeds for both.
- **Adoption rule (declared now):** if S, E and Q all hold, the owner may adopt `--noise zig` for new waves. Then every later comparison is made against runs with the same noise (a new reference), never mixed with exact-noise runs, and the report and PDF say so. If E or Q fails, the exact noise stays and nothing changes.
- Limits stated now: 3 seeds give a coarse equivalence check (not a formal TOST); a pass means "no larger than a change of noise stream" on these metrics, not identity.

## Predictions
| # | Prediction | P |
|---|---|---|
| 1 | S holds (ratio <= 0.80) | 0.75 |
| 2 | ratio <= 0.70 | 0.45 |
| 3 | E holds | 0.55 |
| 4 | Q holds | 0.75 |
| 5 | Profile: more than 30% of the profiled day's time is outside the compiled kernel calls | 0.60 |

## Time and cost
Item 67e (5 jobs, same command, 5 days) took 1.57 h on a host about 1.38x slower than usual, so about 1.15 h on a normal host. Expected: N jobs 1.15 to 1.6 h (Z faster), profile job about 15 to 25 min in parallel, boot + venv + gate about 10 min: 1.3 to 1.8 h x 0.2452 = 0.32 to 0.44 EUR. Cap **0.70 EUR** (JOB_CAP_EUR). Envelope (owner 4 Dec: 2.0, hard stop 1.80): 0.62 used (0.58 + two verify runs about 0.04), + at most 0.70 = 1.32.

Scorer a0/score_speed1.py (numpy only, written before the data, runs on the server).
