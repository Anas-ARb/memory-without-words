# What drives model CA3 at a place, and second hc-3 sessions (2026-11-03, report only)

## Item 2: model CA3 inputs (A36 base, seed 115; `a0/ca3_drive.py`, `results/ca3_drive.json`)

Connections into CA3 (`cpm/circuit.py` lines 129 to 133; D36a eligibility inputs in `cpm/circuit_d36.py`). S10c sizes: EC 1,284, DG 1,600 (not scaled with CA3), CA3 8,000, CA3i 1,000. Weights are the mV jump per spike (tau_e 5 ms; set 1's 4.5 mV jump gives about 0.73 mV peak, F0132).

| Input to a CA3 cell | In-degree (mean +- SD) | Weight (mV jump) | Activity at a place |
|---|---|---|---|
| EC (set 1, perforant path) | 193 +- 13 | 4.5 | 60 of 1,284 EC cells at 40 Hz (4.7%), the rest 0.5 Hz; about 9 active inputs per CA3 cell |
| DG mossy fibres | 20 +- 4 | 25 | 3.3% of DG cells active (at least 1 spike in 300 ms); DG layer 0.12 to 0.16 Hz |
| CA3 recurrent (set 3, static) | 799 +- 27 | 1.7 | 12% of CA3 active |
| CA3i (inhibitory) | 120 +- 10 | 3.0 | CA3i 20 to 24 Hz during the cue (tonic) |
| Event-eligibility (A36 only) | 34 on average (ensemble cells only) | 1.85 | event windows only |

**What sets the 12.4% active / 1.36 spikes (day-1 guard probes, 24 places):**

| Active EC inputs of the cell at the place | 4 or fewer | 6 | 8 | 10 | 12 | 14 | 16 | 18 |
|---|---|---|---|---|---|---|---|---|
| P(CA3 cell fires in the 300 ms read) | 0% | 0.3% | 1.7% | 7.9% | 27% | 61% | 89% | 98% |

- **The model's CA3 place activity is EC coincidence:** each cell gets a binomial count of active EC inputs (mean 9 of 193), and the 12% active share is the upper tail of that count (about 12 or more). Activity is broad (many cells near threshold) and weak (about one spike per cue), as measured.
- **DG barely shapes it:** 48% of CA3 cells receive at least one active mossy input at a place, and that lifts P(fire) only from 8.4% to 15.7%. With a 25 mV jump (about 4 mV peak at tau_e 5 ms, scaling F0132's 4.5 to 0.73) and DG at about 0.15 Hz, the mossy fibre is not a detonator here (real single-bouton uEPSP 9.6 mV and strong facilitation, F0462).
- **Inhibition is tonic:** CA3i fires about 22 Hz throughout the cue, a uniform brake rather than place-specific feedforward inhibition.

## Item 3: second hc-3 CA3 linear-track sessions (metadata; nothing downloaded; `a0/hc3_find_sessions.py`)

| Session (top directory) | Animal | CA3 pyramidal cells in top directory | Task | Duration | File size |
|---|---|---|---|---|---|
| ec013.932 (ec013.53) | ec013 (same animal, other day and electrode placement) | 43 | linear | 1,470 s | 545 MB |
| vvp01 2006-4-18_13-06-01 (vvp01-4-18) | vvp01 (other animal) | 40 | linearOne | 825 s | 568 MB |
| ec016.1047 (ec016.59) | ec016 (other animal) | 41 | linear | 1,898 s | 839 MB |
| gor01 2006-6-7_11-26-53 (gor01-6-7) | gor01 (other animal) | 67 | linearOne | 2,692 s | 2.26 GB |
| ec013.965 (ec013.55) | ec013 | 36 | linear | 1,446 s | 483 MB |

- **Recommendation:** vvp01 2006-4-18_13-06-01 (568 MB, other animal) and ec016.1047 (839 MB, other animal), so the real numbers rest on three animals. The gor01 and vvp01 sessions are named by date and may differ in file layout (to check against the description before analysis). Waiting for the owner before any download.
