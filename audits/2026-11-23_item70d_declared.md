# Item 70D (owner 23 Nov: "(a) New-seed wave, cap", cap "1.50 EUR: seeds + Item 71"): the Item 68 A run on 4 further seeds, then Items 70B/70C offline on 9 seeds. Declared before any run

Written 2026-11-23 PC clock. Scripts a0/i70d_cloud.sh, neura-cloud/run_i70d.sh (copies of the Item 68 A pair with the seed list changed; diff in the commit). Item 71's longer lived run is separate and waits for the reviewer's sizing.

## Brain-way lines
1. Region: CA3/CA1 recall (two-feature gate) feeding the cortex-like gap filler. 2. Separate module: the filler; the circuit and gate unchanged. 3. If missing: strong memories stay at gated recall. 4. Not 100%: only re-presented memories are filled. 5. No script: counts from lived visits.

## Seeds (changed from the question's "new seeds", stated before any run)
- The guard G2 needs each seed's own IL reference run (a0/score47c.py RUNS). Brand-new seeds have none, so each would need a second job. Instead: the 4 seeds that already have their references but have never run the gate or the filler: **w1001 s119, s125, s126; w1170 s116**. (s119 on w1001 is the smoke reference seed of every pre-launch gate since Item 47b; s125, s126, s116 were reference seeds of earlier waves; none was used to set the gate or filler.) With the 5 Item 68 A seeds that makes 9.

## Run
- One cpx62, 4 jobs at once, one round: exactly the Item 68 A command (wave 3 flags, two-feature gate --rgate --G 1.25 --gate-pct 0.60 --gate-window 40 --gate-warmup 10 --gate-f1 1.25, --save-replay), 5 lived days. Pre-launch gate as Item 68 A (clean export 1% smokes; flag-off L1 bit-identical to 47b's 1% reference). Tripwire only recruited < 0.40 on the first finished job. PC preflight from a clean export first.
- Cost: Item 68 A took 1.10 h x 0.2452 = 0.27 EUR for 5 jobs; 4 jobs about 1.0 to 1.3 h = 0.25 to 0.32 EUR. **Wave cap 0.40 EUR** (of the owner's 1.50; the rest kept for Item 71). Server deleted and the Hetzner list checked.

## Offline after the run (0 EUR): a0/score70b.py and a0/score70c.py on the 9 seeds (seed list extended, method unchanged)
- Robustness lines (reviewer's 70C proposal, applied to 9 seeds): pass = gain >= +0.12 on >= 80% (8 of 9) AND strict >= 0.86 on >= 80% (8 of 9); stop = strict < 0.86 on > 40% (4 or more of 9) -> the filler needs a precision fix before any in-circuit use. G2 reported (18 values, line 1.25). Ordinary memories and the k >= 3 rule reported as in 70C.

## Predictions
| # | Prediction | P |
|---|---|---|
| 1 | the wave finishes inside 0.40 EUR, no tripwire | 0.85 |
| 2 | on the 4 further seeds: gain >= +0.12 on >= 3 of 4 | 0.65 |
| 3 | on the 4 further seeds: strict >= 0.86 on >= 3 of 4 | 0.60 |
| 4 | robustness pass on 9 seeds | 0.35 |
| 5 | robustness stop on 9 seeds | 0.20 |
| 6 | G2 within 1.25 on all 18 | 0.65 |

TODAY (23 Nov) 0 before this wave, CUMULATIVE about 20.62 EUR.
