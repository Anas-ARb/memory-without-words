# Item 69b Rung 1 report: the feedback-calibrated rest reaches the declared band on both seeds and both variants, but gives NO bursts and NO replay (largest bin 4.5 to 5.2% of CA3; burst > 10%). LINE NOT met. A flaw in my declared rule: the band starts at 4%, below the 10% burst size, so adaptation stopped before bursts could form

Written 2026-11-20 20:35 PC clock. Declaration audits/2026-11-20_item69b_rung1_declared.md (708fe05, amendment for the cloud before any number); script a0/rest69_rung1.py. Scores audits/scores/2026-11-20/rung1_s117.json, rung1_s119.json.

## Cost
- Item 69b cloud (states): 1.17 h = 0.29 EUR (17:44). Rung 1 cloud (owner: "Run it on the cloud"): neura-1, 19:21 to 20:34, job time 1.18 h x 0.2452 = **0.29 EUR**; server deleted 20:34:39; Hetzner list checked empty. The rebuilt runs equal Item 68 A (274 arrays, both seeds).
- **Item 69: 0.29 + 0.29 = 0.58 EUR of 0.70. TODAY (20 Nov): 0.27 + 0.29 + 0.29 = 0.85 EUR. CUMULATIVE: about 19.77 + 0.85 = 20.62 EUR.**

## Results (day-5 trained states; cores bite 228 / 247, danger 309 / 287 cells)
| seed | variant | adaptation (steps; final inhibition scale; excitability shift) | largest bin share at the stop | measured 5 x 20 s: bins > 10% / > 30% | bin share median / 99% / max | bite / danger replay bins |
|---|---|---|---|---|---|---|
| s117 | A kicks | 4; 0.154; +1.5 mV | 0.046 | 0 / 0 | 0.017 / 0.032 / 0.052 | 0 / 0 |
| s117 | B synaptic | 3; 0.192; +1.0 mV | 0.041 | 0 / 0 | 0.024 / 0.044 / 0.048 | 0 / 0 |
| s119 | A kicks | 5; 0.123; +2.0 mV | 0.041 | 0 / 0 | 0.017 / 0.017 / 0.048 | 0 / 0 |
| s119 | B synaptic | 3; 0.192; +1.0 mV | 0.045 | 0 / 0 | 0.014 / 0.021 / 0.045 | 0 / 0 |
- No burst on any seed or variant, so no memory ignites, no core share, no neutral memory. No runaway.
- **LINE (>= 4 burst bins replaying bite and danger, both dev seeds, some variant): NOT met.**

## The flaw in my declared rule (stated, not changed)
- The reviewer's target band was 4% to 30% for the largest bin, with the burst threshold at 10%. My rule stopped adapting as soon as the largest bin entered the band (>= 4%). Every run entered it at 4.1 to 4.6%, after 3 to 5 small steps, and stayed far below 10%. So the declared rule could not produce a 10% burst once it was in band. The fair reading of this rung is therefore narrower: a trained CA3 at 0.12 to 0.19 of its inhibition and 1 to 2 mV more excitable stays asynchronous at about 2 to 5% per 100 ms. It does not test whether a lower setting would burst, and whether bursts would carry cores.
- Not done after seeing this: no other band or stop rule was run (that would be a change after results). A band starting at 10% (the burst size) would be a new declared item.

## Predictions (Brier)
| # | Prediction | P | Outcome | Brier |
|---|---|---|---|---|
| 1 | A reaches the band on both seeds | 0.55 | 1 | 0.2025 |
| 2 | B reaches the band on both seeds | 0.45 | 1 | 0.3025 |
| 3 | line met by some variant | 0.25 | 0 | 0.0625 |
| 4 | bursts mostly one large core | 0.60 | no bursts: not scored | |
Mean of 1 to 3: (0.2025 + 0.3025 + 0.0625) / 3 = 0.189.

## Reading rule (reviewer's)
- "No variant gives core bursts -> report; the reviewer moves to Rung 2 (CA3 rest-plasticity consolidation) as a new declared item." Applied. A re-run of Rung 1 with the band floor at the burst size (10%) is the other option; both are the reviewer's and owner's to choose. Item 69 has 0.12 EUR left of 0.70; the day-5 states are on the PC (D:\PP\cell-place-memory-a0\results\i69b_cloud), so PC runs cost 0 EUR when memory allows.
