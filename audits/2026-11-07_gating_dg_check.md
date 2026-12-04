# Check of the gating / DG literature audit (2026-11-07)

Target: audits/2026-11-07_encoding_gating_dg_literature.md and facts F1673 to F1695. Read-only except this file and those facts rows. No email or contact detail sent anywhere (generic client name). FIGURE-READ values are read by eye, low precision.

Sources read by me: Hasselmo, Anderson, Bower 1990/91 NIPS PDF (downloaded from proceedings.neurips.cc, Fig 4 rendered); Europe PMC abstracts of Hasselmo 1992, Barkai 1994, Hasselmo 1995, Hasselmo and Wyble 1997, Kunec 2005, Hasselmo 2002, Treves and Rolls 1992, O'Reilly and McClelland 1994, Finnegan and Becker 2015, Cendron 2026; Hasselmo, Bodelon, Wyble 2002 author HTML copy (people.bu.edu); Kim and Kim 2025 full text (facts/papers/text); Bush 2010 PMC2895637; Hummos 2014 PMC9121438; Hasselmo 2025 PMC12700495; Kamijo 2026 bioRxiv text; Chua and Tan 2017 arXiv PDF text; Myers and Scharfman 2011 PMC2976779.

## Per claim

| Fact | Claim (short) | What the source says (place) | Verdict | Tag |
|---|---|---|---|---|
| F1673 | N 10, M 10, dense, all units active, (1-c) on weights and learning | N = 10, M = 10, r 2, h .3, T 10 (Sec 3.4); (1-c) on B_ij and on dW (Sec 3). Inputs A = max{0, Gaussian} then normalised (Sec 3.1): rectified, so not all units active; mu, sigma not given | CORRECTED | VERIFIED |
| F1674 | Performance rises with c; Fig 4 values not read | Fig 4 (p. 51) read: c 0: 1.29, 0.1: 1.13, 0.2: 1.20, 0.3: 1.41, 0.4: 1.42, 0.5: 1.33, 0.6: 1.37, 0.7: 1.41, 0.8: 1.52, 0.9: 1.67. Not monotonic: weak suppression (0.1, 0.2) is below no suppression. 0.9 vs 0: +0.38 (DERIVED). Runs per point not stated | CORRECTED | FIGURE-READ |
| F1675 | Hasselmo 1992: greatly enhanced; prevents interference; excitability alone more interference decay | Abstract points 3 to 5, word for word | CONFIRMED | ABSTRACT-ONLY |
| F1676 | Barkai 1994: 240 + 58 + 58; overlapping patterns; runaway; suppression prevents it; "compartmental, spiking" | Abstract points 1, 3, 4 confirm all but the cell type: abstract says "realistic biophysical simulation", six intrinsic and three synaptic currents; "compartmental" and "spiking" not stated. Full text: publisher 403, Semantic Scholar openAccessPdf CLOSED | OVERSTATED (note) | ABSTRACT-ONLY |
| F1677 | Hasselmo 2002: Fig 6, no theta gives similar old and new strength | Read the author HTML myself. Fig 6 is a "Schematic representation", not a result. The quantified contrast is Fig 4: analytic performance (eq 14) vs phase of CA3 input and EC input relative to LTP; best with CA3 input 180 degrees out of phase with LTP (Fig 4 legend; values not read). Synapses are CA3 to CA1, not CA3 recurrent | CORRECTED | VERIFIED (author HTML) |
| F1678 | Hasselmo 2025 "massive interference" quote | PMC12700495, quote exact | CONFIRMED | VERIFIED |
| F1679 | Hasselmo and Wyble 1997: encoding impaired, old recall spared, "not spiking" | Abstract confirms effects; "not spiking" not stated ("simplified simulations of neurons"); the proactive-interference prediction is in the 1997 abstract itself | OVERSTATED (note) | ABSTRACT-ONLY |
| F1680 | Hasselmo 1995 quote; "rate-type"; audit table: "level varied" | Quote exact; rate-type and a swept level are not in the abstract | OVERSTATED (note) | ABSTRACT-ONLY |
| F1681 | Kunec 2005 | Abstract as stated; no on/off of the phase split | CONFIRMED | ABSTRACT-ONLY |
| F1682 | Bush 2010 Phi | Methods "Neuromodulation and Recall": Phi = 1 at learning, lower at recall, weights x 1/Phi, dW x Phi, theta inhibition ceased; never removed | CONFIRMED | VERIFIED |
| F1683 | Kim and Kim states the gate, never tests it off | p. 3: "we silence CA3's direct PP input, Rc (except for inhibitory connections), Schaffer collateral ... This prevents interference from previously learned memories". Off-tests in the paper: direct PP at retrieval (Fig 7), selective inhibition (Fig 11D); never the encoding gate. Discussion calls the gating "a modeling abstraction" | CONFIRMED | VERIFIED |
| F1684 | Kim Fig 11: 105 trials, 30 theta cycles, competition from A | Fig 11 text and legend, exact | CONFIRMED | VERIFIED |
| F1685 | Kim DG: 1,000 patterns, >85% fully separated, GCL 800/400 | p. 8 and Table 2 | CONFIRMED | VERIFIED |
| F1686 | Hummos: 50%, 85%, 49%; 10 EC cells, 5 x 500 ms; one pattern | Methods and Results text | CONFIRMED | VERIFIED |
| F1687 | Kamijo: DG 0.22 to 0.26, CA3 0.11 to 0.23, recall 0.975 to 0.51 (CRC 90); inhibition-recruiting DG 0.22 to 0.08, recall 0.97 to 1.0; k-WTA 1.0 | Results 3.6, lines 205 to 221, exact | CONFIRMED | VERIFIED (preprint) |
| F1688 | Kamijo capacity / boundary numbers | Results 3.3, 3.5, exact. Added context: across the collapse the CA3 active fraction stays at 0.11 while recall falls 1.0 to 0.24, so collapse is not driven by CA3 fraction alone | CONFIRMED | VERIFIED (preprint) |
| F1689 | Chua: 0.76 vs 0.51 last 40 of 200; "chance 0.5"; CA3-overlap switch values in Table 1 | 0.76 / 0.51 and batch values exact (p. 10 to 12). But: NG also lowers DG threshold during encoding (confound); 0.5 = engram and off-engram counts equal (SNR formula), not chance; the CA3-overlap switch values are in the text (Fig 8, 32 EC, NG, 40 memories: none 0.99, EC only 0.90, CA3 overlap only 0.95, all 0.84); Table 1 is NG vs no NG at 40 memories and counts off-engram CA3 cells | CORRECTED | VERIFIED |
| F1690 | Recurrent plasticity co-activates overlapping engrams, worse than FF | Discussion wording yes; Results say "on par"; Table 1 FF+REC minus FF at 96/160 EC: 0.00 to -0.01 | OVERSTATED | VERIFIED |
| F1691 | Myers: "about 4 EC" per CA3 cell; threshold sweep; N > 10 fails | Methods: six EC inputs per CA3 cell. Sweep is Appendix 2, Fig 8: near 0 or >= 1 loses CA3 separation; CA3 activity level little changed by threshold (Fig 8B). Fig 8 legend (DG separation falls as threshold rises) disagrees with the appendix text (loss at both ends) | CORRECTED | VERIFIED (figures not read) |
| F1692 | Cendron abstract | Abstract exact | CONFIRMED | ABSTRACT-ONLY |
| F1693 | Treves and Rolls 1992 | Abstract exact | CONFIRMED | ABSTRACT-ONLY |
| F1694 | O'Reilly and McClelland 1994 | Abstract points 1 to 3 | CONFIRMED | ABSTRACT-ONLY |
| F1695 | Finnegan and Becker 2015 | Abstract quote exact | CONFIRMED | ABSTRACT-ONLY |

Counts: CONFIRMED 14, CORRECTED 5 (F1673, F1674, F1677, F1689, F1691), OVERSTATED 4 (F1676, F1679, F1680, F1690), UNVERIFIABLE 0 rows (but the on vs off sizes of Barkai 1994, Hasselmo 1992 / 1995 / 1997 and Kunec 2005 stay unreachable: abstract only).

## Recount against the bar (rule stated AND other-memory effect tested on vs off or at two levels)

Applied with one standard: abstract-level evidence counts if the abstract states the on/off comparison (as the audit did for Barkai).

**Topic A, encoding gate: 4 (audit said 3).**

| Example | Basis | Spiking | Memories share cells | Note |
|---|---|---|---|---|
| Hasselmo, Anderson, Bower 1991/92 | full text (1991) + abstract (1992) | no, rate units | yes (rectified Gaussian, dense) | c = 0 vs c > 0 is a sweep; effect not monotonic (Fig 4) |
| Barkai 1994 | abstract | biophysical cells; spiking not stated in abstract | yes, "multiple overlapping patterns" | no numbers |
| Hasselmo, Bodelon, Wyble 2002 | author HTML | no, analytic | old and new association share the CA1 food population | basis is Fig 4 analytic phase sweep, not Fig 6 (schematic); CA3 to CA1 synapses |
| Hasselmo and Wyble 1997 (added) | abstract | not stated | item and context populations | blockade predicts more proactive interference from retrieval during storage; the audit had it as a near miss only for being abstract-only, same as Barkai |

Spiking among them: 0 confirmed (Barkai probable, not stated). With counted other-memory cells: 0.

**Topic B, DG sparsity or strength: 4 (audit said 3).**

| Example | Basis | Spiking | Memories share cells | Note |
|---|---|---|---|---|
| Kamijo 2026 | preprint full text | yes (Brian2) | not reported | recall only; boundary insensitive to input overlap |
| Chua and Tan 2017 | arXiv full text | yes (NEST) | yes, random 100-cell CA3 engrams (pre-set, not learned) | DG disjoint+excitable vs reused; confounded with threshold and weight deletion |
| Myers and Scharfman 2011 | full text | no, binary threshold units | yes (random patterns, Hamming overlap) | threshold sweep in Appendix 2 |
| Cendron 2026 (added) | abstract | yes | not stated | neurogenesis level varied, CA3 separation measured; same abstract standard as Barkai; no numbers |

With counted off-memory cells on vs off: 1 partial, not 0. Chua Table 1 (40 memories, NG vs no NG) counts CA3 cells firing outside the engram ("noise"): e.g. 32 EC, FF+REC: engram 96 vs 85, off-engram 21 vs 21; 96 EC, FF: 54/18 vs 34/15. Disjoint DG raised engram cells, it did not lower off-engram cells. Off-engram cells are not split by which other memory they belong to.

## Other audit-text corrections

- Topic A table, Hasselmo 1991 "performance rises with c": wrong for c 0.1 and 0.2.
- Topic A per-mechanism table, Hasselmo 1995 "level varied": not supported by the abstract.
- Chua row "disjoint-block SNR values (Table 1) not extracted": the values are in the text (above), Table 1 holds other data.
- Myers row: EC inputs per CA3 cell are 6.

## Unreachable

Barkai 1994 full text (publisher 403, no open copy found); Hasselmo 1992, 1995 (PMC scan, abstract only), Hasselmo and Wyble 1997, Kunec 2005 full texts not retried beyond the earlier audit; Hasselmo 2002 Fig 4 values (image); Myers Fig 8 values; Cendron full text.
