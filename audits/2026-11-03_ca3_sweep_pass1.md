# CA3 sparse/strong sweep, pass 1 result (2026-11-03, report only, PC, 0 EUR)

Protocol and levers: DEVIATIONS (CA3 sparse/strong sweep). A36 base, S10c, seed 115; D39 T1-S protocol (nursery, S1 plastic, day 2 plasticity off, measured). Each arm about 8.5 min on the PC (2 at a time). Files `results/sweep_ca3/<arm>.json`.

| Arm | Layer mean (Hz) | At or above 3 Hz | At or above 7 Hz | Active per 300 ms | Spikes per active cell | CA3 day log10 SD | CA3i log10 SD | T1 (Hz) | Own places at 15 mV | Other places |
|---|---|---|---|---|---|---|---|---|---|---|
| control | 0.55 | 4.8% | 0.97% | 11.9% | 1.34 | 0.43 | 0.04 | 5.76 (IN) | 12.5% | 0% |
| H1 (1.0 / 1.5 mV, offset -0.23) | 0.50 | 4.5% | 0.95% | 10.1% | 1.36 | 0.51 | 0.07 | 5.91 (IN) | 0% | 0% |
| H2 (2.0 / 3.0 mV, offset -0.85) | 0.43 | 4.0% | 1.06% | 8.4% | 1.44 | 0.62 | 0.19 | 5.76 (IN) | 0% | 0% |
| P1a (p 0.05, 8 mV) | 0.50 | 4.3% | 0.86% | 10.7% | 1.31 | 0.45 | 0.05 | 5.48 (IN) | 0% | 0% |
| P1b (p 0.1, 16 mV) | 0.38 | 3.1% | 0.62% | 8.3% | 1.30 | 0.46 | 0.05 | 5.47 (IN) | 0% | 0% |
| P1c (p 0.2, 16 mV) | 0.24 | 1.7% | 0.25% | 5.1% | 1.23 | 0.46 | 0.05 | 4.18 (OUT) | 0% | 0% |

- **Targets:** at least 1.5% at 7 Hz or more with the layer mean in 0.4 to 0.6 Hz (real hc-3 1.6%); CA3 log10 SD 0.41 to 0.44; CA3i 0.45 to 0.56; share active per 300 ms 3.4% with 2.6 spikes (hc-3).
- **P1 (DG to CA3i drive):** scales the whole distribution down; the tail falls with the mean (P1c: mean 0.24, 7 Hz or more 0.25%). As predicted from DG's weak, untargeted drive.
- **H (excitability spread):** much weaker than the pre-build estimate. At 2 mV the 7 Hz-or-more share moves from 0.97% to 1.06% (estimate about 2 times), while the CA3 spread overshoots hc-3 (0.62) and CA3i reaches only 0.19. Spikes per active cell rise a little (1.34 to 1.44) and the active share falls (11.9% to 8.4%), the right direction but small.
- **H1 to H6:** every arm fails one H1 item, the event-cell layer rate on day 2 (0.015 to 0.03 Hz against 0.05), the control too: a property of this protocol's plasticity-off day, not of the levers. P1c also fails an H3 item (14 cues below 5%).
- **CA1r-drive table:** the control's 12.5% own places at 15 mV (3 of 24) is noise-level; no lever arm gives any.
- **Pre-build check, scored:** P1 direction right; H's size overestimated about 2-fold (the proxy used only the mean rate per EC count and ignored the variance and the inhibition that also responds).

## Predictions (pass 1 only)

| Prediction | P | Observed | Score |
|---|---|---|---|
| P1 alone reaches at least 1.5% at 7 Hz or more, mean 0.4 to 0.6 (owner-supplied) | 0.3 | best P1 with the mean in range: 0.86% | **MISSED** |
| H alone does (owner-supplied) | 0.5 | best: 1.06% (H2, mean 0.43) | **MISSED** |
| P1 + H does (owner-supplied) | 0.55 | not run (pass 2 stopped) | open |
| T1 in 5 to 7 Hz in the best arm (owner-supplied) | 0.45 | best arm by the tail is H2: T1 5.76 | MATCHED (provisional, pass 2 open) |
| Claude's earlier: P1 alone at least 1.5% with the mean held | 0.4 | 0.86% | **MISSED** |

## Pass 2 stopped

Pass 2 (P1a + H2; P1b and P1c with mean-holding offsets +0.7 and +1.6 mV) was stopped at 15:07 by Claude Code because the PC was critically low on memory; the two running jobs were orphaned and then ended by Claude (no results). Free memory afterwards: 9.0 of 31.8 GB, most of it in use by other programs. Not restarted (waits for the owner).
