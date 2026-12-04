# B1R ET scale: real CA3 rates (item 1) and the pre-build expectation (item 2), 2026-11-03

## 1. Real CA3 in-field rates, hc-3 session ec013.978 (report only; `a0/hc3_ca3_fields.py`, `results/hc3/ca3_fields_ec013.978.json`, data_stats S0093 to S0102)

hc-3 description (v0.9) read first: spike times `.res.N` at 20 kHz, clusters `.clu.N` (0 and 1 dropped), position `.whl` at 39.0625 Hz (two LEDs). Session ec013.978: linear track, 1,357 s (584 s running), familiarity 10 in the metadata; top directory ec013.56 has 50 CA3 pyramidal cells (metadata), all with spikes. Only `.res`, `.clu`, `.whl`, `.xml` were extracted (into `data/crcns_hc3/ec013.978_x/`). Definitions are in the script (MINE): 50 bins, running above 2% of the track length per second, field = contiguous bins at or above 20% of the peak, at least 1 Hz peak and 3 bins.

| Quantity (one session, 50 CA3 pyramidal cells) | Value | Model |
|---|---|---|
| Share with a field on the track | 0.40 (20 of 50) | |
| In-field peak, field cells: median / p90 | 2.7 / 18.6 Hz (4 cells above 13 Hz: 36.7, 19.1, 18.6, 13.4) | |
| Peak, all CA3 pyramidal cells: median | 0.54 Hz | |
| In-field mean, field cells: median / p90 | 1.9 / 11.5 Hz (2.2 Hz with bins at or above 50% of the peak) | |
| Share active per running 300 ms window (at least 1 spike) | 3.4% (p10 / p50 / p90 0 / 2 / 6%) | 12.4% at a place cue |
| Spikes per active cell per 300 ms | 2.6 | 1.36 (about 4.5 Hz) |

- **Against Mizuseki 2012 (linear track, in-field 7.1 Hz, peak 12.4 Hz, VERIFIED F0035, F0036):** this session's median field cell is much weaker (peak 2.7, in-field mean 1.9 Hz); the 12 to 13 Hz peak matches its strongest cells (p90 18.6; 4 of 20 field cells at or above 13 Hz). One session, one animal, and my field criteria; Mizuseki's place-field criteria and pooling over sessions are likely stricter, so the comparison is indicative.
- **Model against real (review (c)):** the model's CA3 is broader and weaker at a place (12.4% active, 1.36 spikes per 300 ms) than this session (3.4% active, 2.6 spikes). Real CA3 is sparser with stronger active cells.

## 2. Declaration (not built): set-5 ET full-scale 12.4 Hz

- **Change:** `btsp_et_full_hz` for set 5 only = 12.4 Hz (Mizuseki 2012 linear-track CA3 peak in-field rate, VERIFIED, F0036; cross-check: this session's strong field cells 13 to 37 Hz, p90 18.6). Set 1 keeps 40 Hz. Everything else in B1R unchanged. A model change: new version hash.
- **Expected weight change per plateau (`a0/b1r_scale_check.py`, `results/b1r/scale_check.json`; Poisson input at rate r over a 5.8 s window, plateau at the middle, the B1R integration, 200 draws):**

| Input rate | 0.4 Hz (model background) | 1 Hz | 2 Hz | 3 Hz | 4.5 Hz (model place-active) | 7 Hz (real in-field mean, Mizuseki) | 12.4 Hz |
|---|---|---|---|---|---|---|---|
| W, 40 Hz scale (as run) | 1.00 | 1.00 | 1.00 | 1.00 | 0.97 | 0.97 | 1.29 |
| W, 12.4 Hz scale | 1.00 | 0.99 | 1.03 | 1.13 | 1.37 | 1.64 | 1.78 |

  - So with 12.4 Hz: potentiation at the place (3 Hz and up), none in the background (0.4 Hz gives 0.998). The 40 Hz table reproduces the B1R run (no change, slight depression at 4 to 7 Hz).
- **Model rates during visit windows (A36 seed 115, templates):** mean 0.47 Hz; share of CA3 cells at or above 1 / 3 / 4.5 / 10 Hz at a place: 13% / 4.0% / 2.0% / 0.25%.
- **False recall estimate:** of the cells potentiated at a place (at or above 3 Hz there), 7% (mean; p90 11%, max 51%) are also at or above 3 Hz at another place. So the potentiated set rarely carries over.
- **Expected CA1r drive (DERIVED, rough; ignores inhibition and the EC input):** now about 8.1 mV per 20 ms at any place; after one plateau, about 9.0 at the memory's place and 8.2 elsewhere, against about 15 mV to threshold. **One plateau with this scale is not expected to make CA1r fire from the place cue**: only about 4% of CA3 cells (about 32 of a CA1r cell's 800 inputs) reach the potentiation range, at W about 1.1 to 1.4.
- **Reading:** the scale fix makes learning place-specific, but the model's sparse strong CA3 activity at a place (and the one-plateau-per-cell rule) leaves the drive gain small. The rerun as declared is expected to show weight changes at the place but little or no reader recall.

## Predictions on record

- **Owner-supplied (Claude's, for the rerun):** recall at the memory's place in at least 50% of rows, P 0.45; false recall under 20%, P 0.6; recall still present with the core silenced, P 0.7.
- **Claude's computed expectation (this check), added for the record:** set-5 W at the place above 1.1 for at least 3% of synapses onto plateau cells, P 0.8; recall under 20% of rows, P 0.7 (in tension with the owner-supplied 0.45 for recall at or above 50%).
- **Before building:** the owner decides whether to run it as declared (measures the weight change; low cost), or to first address the drive gap (the model's CA3 place-active share and rate against the real sparser, stronger pattern, item (c)).
