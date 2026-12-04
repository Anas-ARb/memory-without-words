# Check of three literature audits (DG clamp, write/recall switch, allocation size), 2026-11-07

Adversarial number check, F1721 to F1760. Read-only except this file and facts.csv. No code, no run, no design. Sources re-opened this session: Aguiar 2006 thesis (PDF, p. 126 rendered and read by eye), Myers and Scharfman 2011 (NCBI efetch PMC2976779), Chua and Tan 2017 (arXiv PDF), Kamijo 2026 (local text of the preprint downloaded earlier today), Hasselmo, Wyble, Wallenstein 1996 (BU PDF), Hasselmo, Anderson, Bower 1991 (NeurIPS PDF, p. 51 rendered), Hummos 2014 (PMC9121438), Gastaldi 2021 (PMC8754331), Treves and Rolls 1991 (oxcns.org PDF 154), Rolls 2013 (PMC3812781), Tsodyks and Feigelman 1988 (abstract, verbatim, via OpenAlex). Our DG: cpm/circuit.py, cpm/circuit_s10c.py, cpm/circuit_d36.py, a0/pkg.py, results/ca3_drive.json, results/our_ca3_settings.json. Generic client name, no email sent, no .env read.

## Most important correction: our DG is not a detonator

cpm/circuit.py adds the weight w to the synaptic current Ie (decay tau_e 5 ms), and V integrates Ie / tau_m (tau_m 20 ms). The weight is not a jump in V. The docstring "weight = mV jump per spike" is misleading. Peak unitary PSP, kernel update order, dt 0.25 ms: 25 x 0.162 = **4.06 mV** (DERIVED; a0/pkg.py psp_constants gives the same 0.162 per unit). The same kernel line is in circuit_d21 and circuit_d36.

Corrected description (DERIVED/code):

- DG 1,600 granule cells + 80 basket cells; CA3 8,000 E + 1,000 I (set by n_ca3 in the S10c/D36 builds; cpm/circuit.py POP default is 800). DG:CA3 = 1,600/8,000 = 0.20.
- DG to CA3: p 0.0125, so in-degree 1,600 x 0.0125 = 20 (measured 19.98, sd 4.38). Weight 25 gives a 4.06 mV peak PSP against a 15 mV gap from rest (-65) to threshold (-50). From rest a cell needs 15 / 4.06 = 3.7, so about **4 coincident DG spikes**, not one.
- DG active 0.0325. This is the fraction of granule cells with at least 1 spike in a 300 ms day-1 probe, averaged over 24 places (range 0.0225 to 0.0425). It is inside the declared 2 to 10% (TESTS_DECLARED.md test 7). Mean active DG inputs per CA3 cell: 20 x 0.0325 = 0.65. Poisson P(at least 1) = 0.478 (measured 0.480). P(at least 4) = 0.0045 (DERIVED, assumes independent inputs).
- Effect: P(CA3 fires) is 0.157 with at least one active DG input and 0.084 without (24 places; ranges 0.117 to 0.198 and 0.063 to 0.109). So DG nudges EC-driven cells; it does not force a pattern. That puts us on Aguiar's side ("a single active mossy fibre should not cause spiking"), not on the Myers and Scharfman "teaching input" side. The audit stated the opposite.
- Config caveat: the DG activity and P(fire) numbers come from the A36 base (ca3_drive.json, seed 115, 2026-11-03; CA3 recurrent in-degree 799.4 at 1.7). The recurrent 455.7 at 2.98 comes from a different build (our_ca3_settings.json, CF g66 + Q6c). The audit row mixed the two builds. The DG wiring (20 at 25) is the same in both.

## Per-claim verdicts

| # | Claim | Source location | Verdict | Tag |
|---|---|---|---|---|
| A1 | Aguiar Fig 8.2: 0.16 vs 0.36 at input 0.6, 0.33 vs 0.61 at 0.8 | thesis p. 126 (pdf p. 144) | CONFIRMED (my read: 0.16/0.36, 0.33/0.61; 0.2: 0.02/0.11) | FIGURE-READ |
| A2 | "0.9: 0.56 vs 0.74" | same | CORRECTED: there is no point at 0.90. The 0.88 point is 0.56 vs 0.74 and the 0.92 point is 0.67 vs 0.71, so the gap narrows near 1 | FIGURE-READ |
| A3 | "overlap roughly halves in mid range" | same | CONFIRMED, with a caveat: error bars are about +-0.05 to 0.1 with DG, and the without-DG curve is also below identity | FIGURE-READ |
| A4 | 16 MF per CA3 cell, DG 1%, CA3 200, DG 1000, EC 250 | Table 8.1 p. 121, Table 8.4 p. 124 | CONFIRMED | VERIFIED |
| A5 | 70% get no active MF, 5% get 2 or more | p. 124 | CONFIRMED as printed, but the thesis is internally inconsistent: 16 x 1% gives binomial 85% and 1.1% (DERIVED) | VERIFIED + DERIVED |
| A6 | MF removed at recall: no impairment | Sec 8.4, p. 139 | CONFIRMED | VERIFIED |
| A7 | Myers and Scharfman: MF gain >= 5 (and MF-to-INT <= 1) for CA3 separation | Appendix 2, Fig 11A-3/B-3 text | CONFIRMED | VERIFIED |
| A8 | Recurrents off in storage, MF off in recall | Methods ("training" mode) | CONFIRMED. In each trial the pattern is first presented in recall mode, then in training mode | VERIFIED |
| A9 | Capacity 10 to 20; t(9) 27.05 and 224.73 | Results, Storage Capacity | CONFIRMED ("somewhere between 10 and 20") | VERIFIED |
| A10 | GC 1000, CA3 300, 3 to 4 MF per cell, GC threshold 0.75, CA3 threshold 0.5, gain 10 / 0.1, about 10% GC and about 30% CA3 active | Methods, Discussion | CONFIRMED. The paper also prints "about 4 perforant path inputs" beside "six entorhinal inputs" (internal) | VERIFIED |
| A11 | Chua and Tan: 80 of 3,200 DG cells per memory | Simulation settings | CONFIRMED (2.5%) | VERIFIED |
| A12 | SNR 0.76 vs 0.51 (last 40 of 200); batches 0.54 to 0.51 | Results | CONFIRMED. SNR = (signal - noise + |Nenc|)/(2|Nenc|), so 0.51 means near-equal engram and off-engram counts | VERIFIED |
| A13 | Noise switch 0.99 / 0.90 / 0.95 / 0.84 and "CA3 overlap costs 0.04" | Effect of noise section | Values CONFIRMED. The 0.04 is OVERSTATED: each value is the maximum over a 3 x 3 learning-rate grid, and switching CA3 noise off also shrinks engrams from 100 to 80 disjoint cells | VERIFIED; the derived 0.04 is confounded |
| A14 | Kamijo: DG 0.22 to 0.26, CA3 0.11 to 0.23, recall 0.975 to 0.51 at C_RC 90; basket variant 0.22 to 0.08, recall 0.97 to 1.0 | preprint lines 206 to 218 | CONFIRMED. "Insensitive to input overlap" refers to the runaway boundary, not to the DG effect | VERIFIED (preprint) |
| A15 | Our DG description (one spike fires a CA3 cell, 25 mV per spike) | cpm/circuit.py kernel | CORRECTED (see above) | DERIVED/code |
| B1 | HWW 1996 Fig 3: P >= 0.8 only for CR 0.575 to 0.8, CL 0 to 0.425 | Fig 3 legend | CONFIRMED. This is Schaffer (CA3 to CA1) suppression, not recurrent | VERIFIED |
| B2 | HWW Fig 4: CA3 with 10 E + 2 I (+1 ACh); patterns of 4 lines sharing 2 | Fig 4 legend | CONFIRMED | VERIFIED |
| B3 | HWW slice 90.7% vs 46.0% | Fig 3B legend | CONFIRMED | VERIFIED |
| B4 | Hasselmo 1991 Fig 4: 1.29, 1.13, 1.20, 1.41, 1.42, 1.33, 1.37, 1.41, 1.52, 1.67 | NIPS 3 p. 51 | CONFIRMED (my read matches within about 0.01; 0.3 and 0.7 about 1.42). Weights and learning rate both scale by (1 - c), c 0 to 0.9 | FIGURE-READ |
| B5 | Hummos: recurrent -85%, EC -50%, MF +49%; onset 1 to 2 s; ACh fixed per experiment | Methods | CONFIRMED (the percentages are values cited from Hasselmo 1995, Kremin 2007 and Vogt 2001) | VERIFIED |
| B6 | Hummos 527 cells, CA3 63 pyramidal | Methods | CONFIRMED: 384 + 32 + 32 + 63 + 8 + 8 = 527 (DERIVED; EC not counted) | DERIVED |
| B7 | "6 papers meet the bar" | audit count | OVERSTATED (recount below) | |
| C1 | Gastaldi c_max 22% | Results, Fig 1E | CONFIRMED (b_hat 100, h0_hat 0.25, alpha 0) | VERIFIED |
| C2 | c_max 50% with J0 0.5, c_min 5% | Fig 3 legend and text | CONFIRMED, but OVERSTATED as an inhibition effect: Fig 3 uses b_hat 500 and h0_hat 0, so more than inhibition differs from the 22% case | VERIFIED |
| C3 | Coding level 0.2% in simulations; data 0.23%; data c 4 to 5% | Results | CONFIRMED | VERIFIED |
| C4 | J0 0.7 to 1.2, period 625 ms, tau_theta 1.125 s, T 3.75 ms; D_theta not printed | Fig 4/5 captions, eq 11 | CONFIRMED. The supplement's T = 0.015 does not equal 3.75/25 = 0.15 (inconsistency inside the paper) | VERIFIED |
| C5 | N 10,000 / 20,000 / 100,000; 200 cells with 8 shared; 2400 of 100,000; d 0.8 | Results, Fig 8 caption | CONFIRMED | VERIFIED |
| C6 | Treves and Rolls 1991: alpha_c proportional to (a ln(1/a))^-1 | Abstract point 2 (OCR) | CONFIRMED | VERIFIED |
| C7 | Rat CA3 example 36,000 (alpha_c about 3, C 12,000) | Discussion end | CONFIRMED; Rolls 2013 prints the same 36,000 for C_RC 12,000 and a 0.02 | VERIFIED |
| C8 | a ln(1/a) = 0.0985 (219), 0.1176 (281), 0.1390 (358), 0.1861 (560); ratio 1.9; n^2/N 6.0 / 9.9 / 16.0 / 39.2 | redone | CONFIRMED (0.0985, 0.1176, 0.1390, 0.1861; 1.89; 6.00, 9.87, 16.02, 39.20) | DERIVED |
| C9 | Tsodyks and Feigelman: alpha_c ~ (p abs(ln p))^-1 at p << 1 | abstract | CONFIRMED, now verbatim (OpenAlex abstract) | ABSTRACT-ONLY |
| C10 | Rolls 2013: 46 MF, dilution 0.000046, optimum 35 to 50 | PMC3812781 | CONFIRMED | VERIFIED |

Totals (34 rows, 32 above plus D1 and D2): CONFIRMED 27 (including 3 with an added caveat: A3, A5, C4), CORRECTED 2 (A2, A15), OVERSTATED 4 (A13, B7, C2, D1 below), UNVERIFIABLE 1 (D2 below).

- D1 (DG audit count): "3 meet the bar fully". OVERSTATED: Chua and Tan compare two ways of choosing DG cells (fresh blocks against reused random cells, with a threshold confound). They do not compare DG against no DG, or weak against strong DG.
- D2: anything the three audits list as ABSTRACT-ONLY or not opened stays UNVERIFIABLE here: Barkai 1994, Hasselmo 1992, Hasselmo and Wyble 1997, Meeter 2004, Kremin 2007 full text, Rolls 2010, O'Reilly 1994, Shrivastava 2024, the Tsodyks full text, the Myers figure values, the Gastaldi Fig 2B and 5E values, and the Hasselmo 2002 Fig 4 values.

## Recount per topic

| Topic | Audit said | Recount |
|---|---|---|
| A, DG clamp (bar: DG with vs without, or weak vs strong, and CA3 overlap or false recall) | 3 full, 1 partial | **2 full** (Aguiar, FIGURE-READ; Myers and Scharfman, non-spiking, figure values not read). **2 partial** (Chua and Tan: DG allocation rule, not DG presence or strength; Kamijo: read from recall). Spiking with counted other-memory cells: 0 |
| B, write/recall switch (bar: switch, plus effect on other memories at on/off or several levels) | 6 | **3 checked in full text**: Hasselmo 1991 (numbers), HWW 1996 (Fig 4, CA3 recurrent, qualitative; the numeric Fig 3 band is Schaffer, not recurrent), Hasselmo 2002 (figure values not read). **3 on abstracts only** (Barkai 1994, Hasselmo 1992, Hasselmo and Wyble 1997; the last is a predicted effect). With numbers on recurrent suppression: 1. Spiking: 0 |
| C, allocation size (bar: a number on how interference depends on coding level or sharing) | 3 | **3**: Gastaldi (VERIFIED), Treves and Rolls 1991 (VERIFIED), Tsodyks and Feigelman (ABSTRACT-ONLY, now verbatim) |

## Unreachable

- Kamijo: the bioRxiv API returned "no posts found" and the PDF fetch returned HTML. I used a local text downloaded earlier in this session.
- No full text this session for Barkai 1994, Hasselmo 1992, Hasselmo and Wyble 1997, Tsodyks and Feigelman 1988, or Kremin 2007.
- Figure values not read: Myers Figs 8 and 11, Gastaldi Figs 2B and 5E, Hasselmo 2002 Fig 4.

## facts.csv changes (F1721 to F1760 only)

- Value or note changed: F1759 (PSP 4.06 mV, not 25 mV; config sources), F1748 (0.88, not 0.9), F1749 (70%/5% inconsistency), F1756 (maximum over grid, engram 100 to 80 confound), F1723 (22% vs 50% parameter sets differ), F1724 (T 0.015 vs 0.15), F1729 (abstract now verbatim), F1742 (recount 3 + 3), F1744 (4 vs 6 PP inputs).
- checked_by of all 40 rows: "check pending (Opus)" replaced by "Opus check 2026-11-07 (audits/2026-11-07_dg_switch_alloc_check.md)".
