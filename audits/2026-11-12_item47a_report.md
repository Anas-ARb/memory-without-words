# Item 47a report: which gate condition blocks the missed cells' cue-to-rest raises

Written 2026-11-12 (PC clock, see AGENT_LOG). Declared before the wave in audits/2026-11-12_item47a_declared.md (commit 46b5fd5; amendment before the wave, commit f4e198a).
- Scorer: a0/score47a.py. Output: audits/scores/2026-11-12/score47a.json.
- Run: neura-1, commit f4e198a, reference L1 args with NEURA_DGT_LOG, world 1001, seeds 119, 125, 126.

## Named: C2, the group argmax K6 (IN by the rule)

| Missed B cells, blocked A->B checks (3 seeds, mean +- SE) | Any-failure share | Mean - 2 SE | Sole-failure share | Eligible (> 50%) |
|---|---|---|---|---|
| C1 top-5% DG tag | 0.101 +- 0.029 | 0.044 | 0.001 | no |
| **C2 group argmax K6** | **0.920 +- 0.018** | **0.884** | **0.493 +- 0.028** | **yes** |
| C3 engram tag (1 day) | 0.482 +- 0.023 | 0.435 | 0.071 | no |

- **Per seed, C2 any-failure share:** missed 0.910 / 0.895 / 0.955, recalled 0.837 / 0.822 / 0.926. Missed is higher in 3 of 3 seeds.
- **Beside it, recalled B cells:** C1 0.118, C2 0.862 +- 0.032, C3 0.508. Sole C2 is 0.465.
- **Beside it, all blocked checks:** about 1.19 M per seed. Almost all fail several conditions: C1 0.943, C2 0.995, C3 0.954; sole shares are all <= 0.01.
- **Block size:** missed cells have 1,555 +- 99 blocked A->B checks per seed (summed over tests); recalled cells have 3,284 +- 228.
  - Missed cells are slightly fewer than half of B (recalled 0.53), so per cell they get about half as many hit windows. That means they plateau less often for their memory's group at the cue cells' windows.
  - That part is not a gate condition. It is stated as a limit of the attribution: the gate decides about the hits a cell gets, not how many it gets.

## Checks
- **Identity:** the 1% flag-on run is bit-identical to the reference (33 of 33 files, attempts 3 and 4).
- **Recorder:** the in-wave check at 20 min was clean on all 3 jobs (11 windows; 367,611 / 381,993 / 368,696 checks logged; ok only where C3 holds).
- **Reproduction:** keep files are identical to the 45c reference on all 3 seeds. The gate counts equal the reference run files (windows 38; passed 10,692 / 13,202 / 11,336).

## What it means for 47b (pre-approved)
- C2 is the condition. On missed cells it fails in 92% of blocked cue-to-rest checks, and it is the ONLY failure in 49% of them. Those 49% are the raises that relaxing C2 alone could unblock. C3 (the engram tag) is the second blocker (48% any, 7% sole) and stays.
- This matches the earlier K5 vs K6 result (recruited 0.78 vs 0.61; Items 25, 26): the argmax trades recall for precision. 47b relaxes it only for same-memory pairs, as approved.

## Cost and time
- 47a total: attempt 1 0.03 (reaped during setup) + attempt 3 0.04 (gate stop, gate-rule error) + attempt 4 0.25 (1.03 h x 0.2452) = **0.32 EUR**, cap 0.40, IN.
- Wall time: declared 76 min; attempt 4 took 62 min of server time, IN.
- **Spend: TODAY (12 Nov since 00:00) 1.30 + 0.45 + 0.78 + 0.32 = 2.85 EUR. CUMULATIVE since 11 Nov: about 15.50 EUR.**

## Brier (7 predictions)

| # | Prediction | P | o | (P - o)^2 |
|---|---|---|---|---|
| 1 | 1% check bit-identical first time | 0.85 | 1 | 0.0225 |
| 2 | Recall reproduces the 45c reference exactly | 0.90 | 1 | 0.0100 |
| 3 | A condition is named | 0.65 | 1 | 0.1225 |
| 4 | Named = C2 | 0.40 | 1 | 0.3600 |
| 5 | Named = C1 | 0.15 | 0 | 0.0225 |
| 6 | Named = C3 | 0.10 | 0 | 0.0100 |
| 7 | Missed share higher than recalled for the named condition | 0.75 | 1 | 0.0625 |

- Sum 0.61 / 7 = **Brier 0.087**.
- **Owned mistake:** my first gate demanded a log from a 1% run, which can never have a gate window. That cost 0.04 EUR. It is fixed with a declared amendment and an in-wave check.

NEXT (now, pre-approved): Item 47b declaration. Relax C2 only for raises whose pre and post cells are both in the same visit's engram. 3 seeds, cap 0.40, collapse tripwire.
