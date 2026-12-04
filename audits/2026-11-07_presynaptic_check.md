# Presynaptic selection check: audit 2026-11-07_presynaptic_selection_literature.md, F1635 to F1656, F0014 (2026-11-07)

Adversarial check against primary text. No model code, no runs, no design. No email or personal detail sent to any service (generic client name, no Unpaywall, no .env or secrets file opened). Read in full text: Li 2024, Wu and Maass 2025, Luboeinski dissertation (local); Yang arXiv v1 (fetched PDF); Li and Roxin, Manz, Gastaldi, Zenke, Tome, Auer, Brandalise (Europe PMC XML, targeted reads). Line numbers refer to a0/q6b.py.

## Summary

- **Verdicts (43 claims): 19 CONFIRMED, 15 CORRECTED, 6 OVERSTATED, 3 UNVERIFIABLE.**
- **Recount: 0 of 6 varied which active presynaptic cells a plateau or burst may strengthen. 4 of 6 varied or compared a plasticity term and measured cross-memory weights or overlap (Wu and Maass, Li 2024, Yang, Luboeinski and Tetzlaff).** The audit said 6 meet the bar, 3 with an isolating manipulation of the selection rule.
- **Question 6: REFUTED for Li 2024.** The rule we borrow has exactly this case by design, and measures it at pattern level (Figs 7A, S9H to S9J). The audit's "no counterpart" is wrong for that paper. No spiking example has it.
- **Our code:** the FO data come from the binary branch: any input with 3 or more spikes near a plateau is set to W = 1; ET x PT and q+ are not used; the audit's first row describes the other branch.

## 1. Claims

Pages for Li are Cell 187; e3 and e4 are STAR Methods. Tag is what the claim should carry now.

| # | Claim (audit or fact) | What the source says | Verdict | Tag |
|---|---|---|---|---|
| 1 | Li: potentiation within about 2 s (F1635, F0014) | STAR Methods Binary model, p. e4: "within ~2 s of each other". Results before "Inputs involved": depolarisation near the plateau "(+- 2 s)" (byte 0xB1 checked) | CONFIRMED; F0014 raised to VERIFIED | VERIFIED |
| 2 | Li: depotentiation at 2 to 4 s | p. e4: offset "from ~2 s to ~4 s". In Eq 1 this is the adjacent-bin term, needs W high, either order (Figs 6C, S9A) | CONFIRMED | VERIFIED |
| 3 | Li: ET and PT tau 0.67 s, plateau 300 ms, q+ slope 0.1, midpoint 0.25 (F1636) | p. e3 to e4, Schematic BTSP model; potentiation only; w0 0.1; Fig S1 legend prints 0.5 s schematic, 1 s CA1 | CONFIRMED | VERIFIED |
| 4 | Li rule is binary; "the rule we use" (audit row 2) | Three forms: Vm data are graded; schematic is graded and potentiation only; binary Eq 1 is a simplification "to gain a deeper understanding" of storage (p. e4); Eq 6 is continuous. We use a hybrid (section 5) | OVERSTATED | VERIFIED |
| 5 | Presynaptic selection is activity only (F1638, audit 3.1) | qpre is "activity or plateau" (p. e4). Rise or fall also depends on W and the adjacent bin (Eq 1). No threshold, no memory label. Plateau cells become reciprocal, active-only cells give feedforward input only (Figs 6D, S9B) | CORRECTED | VERIFIED |
| 6 | "Inputs must be active" is a finding (F1638 prep in vivo + model) | Result of a simulation in which silenced inputs have zero ET, so it holds by construction; text says it "supports the notion" | CORRECTED, prep = model | VERIFIED |
| 7 | 70% of inputs silenced (F1638) | Results: "reduced by 70%". STAR Methods p. e4: "two out of every three inputs" | CORRECTED, both printed | VERIFIED |
| 8 | Region and synapse; any CA3 to CA3? (F1637, F1656) | Mouse, in vivo, CA3 pyramidal cells, whole-cell somatic Vm, plateaus by current injection. CA3 to CA3 is inferred by pathway: delta Vm at the light site, CA3 inhibition 0.99 +- 0.49 mV (n 7) vs control 4.57 +- 1.29 (n 5), p 0.01; DG 4.17 +- 1.13, p 0.95; EC 5.38 +- 0.67, p 0.87. "We interpret these data". No recurrent synapse recorded, none labelled | CONFIRMED, interpretation stated in F1656 | VERIFIED |
| 9 | Applies to a recurrent synapse? | Only by that inference, and in the network model by assumption. CA3 light hyperpolarised the recorded cell about 7 mV; controls got similar current | CONFIRMED as inference | VERIFIED |
| 10 | Depolarisation "about 2 s" (F1637, audit table 4) | "(+- 2 s)", about 4 s wide | CORRECTED | VERIFIED |
| 11 | N 3000, fa = fp = 10 log N / N in Fig 7B (F1639) | STAR Methods, Network dynamics for storage capacity | CONFIRMED | VERIFIED |
| 12 | Li measures only capacity (audit table: "capacity vs autocorrelation") | Also Fig 7A (potentiation probability between adjacent patterns) and Figs S9H to S9J (confusion matrices, input pattern vs plateau pattern; BTSP jumps less than chance, same-time rule confuses adjacent patterns). Values not read | CORRECTED | FIGURE-READ not done |
| 13 | No ablation of the depotentiation term alone | None in main text. Methods S1 not obtainable (PubMed id without PMC record) | UNVERIFIABLE | NOT READ |
| 14 | In Li and Wu and Maass "other memories' items sit in separate time slots, so the window is never asked to separate simultaneous activity" (3.2) | Li: active and plateau sets are separate random sets in one bin (Fig 6F legend), and with c above 0 activity persists across bins | OVERSTATED for Li; holds for Wu and Maass | VERIFIED |
| 15 | Wu and Maass: LTP -3 to 2 s, LTD -6 to -3 and 2 to 4 s (F1640) | Results p. 3, Fig 1B, C. Taken from CA1 data (their ref 3), not CA3 | CONFIRMED | VERIFIED |
| 16 | 10 s window; 0.005 (F1640) | -6 to 4 s; rate 0.0005 per s x 10 s = 0.005 (Results) | CONFIRMED | VERIFIED |
| 17 | The window acts in the model | Timing is not simulated. Eq 1 flips each active connected input with probability 0.5; the windows only justify the 0.5 (Methods). Fig 1D, E are the exception (one neuron) | CORRECTED | VERIFIED |
| 18 | Up to 30% common 1's (F1641) | Fig 4A, B; 33% masked at recall | CONFIRMED | VERIFIED |
| 19 | 40% pair, repulsion p below 0.01 (F1642) | Fig 6B: fq 0.02, four times the default, one-sample t test, 20 trials. Below fq 0.005 no repulsion; LTD essential | CONFIRMED | VERIFIED |
| 20 | Shared cells "yes" (audit table) | Items share input bits only. Each memory neuron gets its plateau independently, so core overlap is chance, fq x fq. Ours share core cells in one recurrent population | OVERSTATED | VERIFIED |
| 21 | fq and LTD are "isolating manipulation of the selection rule" | fq is plateau probability, a postsynaptic variable. LTD removes weights afterwards. Every active connected input stays eligible | OVERSTATED | VERIFIED |
| 22 | Non-spiking, McCulloch-Pitts | Results "Setup" | CONFIRMED | VERIFIED |
| 23 | Yang: lambda 0.1 and 0.6; causal segregates, acausal fuses at 0.6 (F1646) | Sec II C, Fig 3 caption. Causal: pre before post potentiates, reverse depresses. Acausal: both orders potentiate near zero lag, depression at large lag (Lac terms) | CONFIRMED | VERIFIED |
| 24 | Both assemblies driven at once (audit) | Eq for IE: MA sA(t) + MB sB(t), one training period, not separate. Fig 2B raster not viewed | CONFIRMED | VERIFIED |
| 25 | Lambda definition DERIVED (F1645) | Printed. NE = 2 NX + NO gives (DERIVED) lambda 0.1 = 100 shared + 350 own = 22% of an assembly; lambda 0.6 = 600 + 100 = 86% | CORRECTED | VERIFIED |
| 26 | Yang strength A for selection (3.7) | "During training ... the between assembly weights remain small". The kernel decides fate after training, in spontaneous activity. Not selection at a learning event | OVERSTATED | VERIFIED |
| 27 | Kernel "values not read" | Table II: causal tau 20 ms, 15 and 30 ms in Figs 2, 3; acausal columns misaligned in extract | CORRECTED, causal only | VERIFIED |
| 28 | Luboeinski and Tetzlaff 2022: 1600 E, 400 I, assembly 150 (F1648, audit tables, 3.3) | Chapter 4: "2500 excitatory and 625 inhibitory"; "Each assembly comprises 600 neurons" | CORRECTED | VERIFIED |
| 29 | Their gate is the tag threshold | Chapter 4 adds a 40 Hz threshold: LTP "only if both pre- and postsynaptic firing rate cross this threshold" (Table 4.2). Closest in kind to our ET test; not varied | CORRECTED | VERIFIED |
| 30 | What was varied (2022) | Overlap paradigm (10% main, 15 and 20% in Table 4.3), learning order, LTD blocked, 8 h intermediate consolidation. Effect: "much of" the order effect vanishes | CONFIRMED | VERIFIED |
| 31 | What was varied (2021a, Commun Biol) | One assembly: inhibitory coupling, assembly size, intermediate recall; no overlap, does not meet the bar | CONFIRMED | VERIFIED |
| 32 | Journal version of Luboeinski 2022 | Dissertation copy only; journal not read | UNVERIFIABLE | NOT READ |
| 33 | Li and Roxin (F1644) | Fig 3D N 128, n 125, 200, 1000, P = D = 0.3; Fig 4 N 256, n 1500, M 60, s 0.1, Wmax 40; less interference at lower s (Fig 3C text) | CONFIRMED | VERIFIED |
| 34 | Manz (F1647) | N 120 Fig 2 row, merge or disconnect, 0.08 and 0.01 Hz | CONFIRMED | VERIFIED |
| 35 | Gastaldi c_max = 22% (F1649, 3.8) | 22% is printed, and with J0 = 0.5 "cmax = 50%" (Fig 3D) | CORRECTED | VERIFIED |
| 36 | Milstein depression "2 to 6 s before the plateau" (F1650, 3.2) | Bytes 0xB1: "between +-2 and +-6 s from the plateau", both sides | CORRECTED | VERIFIED |
| 37 | Auer: presynaptic homeostasis "named, not tested" (F1654, 3.9) | Discussion: "Numerical simulations based on either of these two variations suggest" the same qualitative dependence (S6 Appendix). Run; S6 not read | CORRECTED, strength D wrong | VERIFIED |
| 38 | F1651, F1652, F1653, F1655, F1656 | Text agrees. F1655 note widened: PPR1324156 is spiking, two-compartment CA1, not recurrent CA3; 6 more queries empty | CONFIRMED | as filed |
| 39 | Ours: 8,000 and 1,000; 82.0 vs 14.6%; 53.4 vs 45.4%; 0.585, 0.720 | FO tables and the working examples note | CONFIRMED | VERIFIED |
| 40 | Yu 2025 preprint, audit title only | Could not be located by author and topic queries | UNVERIFIABLE | NOT READ |
| 41 | Six papers meet the bar, 3 with an isolating manipulation of the selection rule | Section 2: 4 of 6 on a term and a cross-memory measure, 0 of 6 on the gate itself | OVERSTATED | DERIVED |
| 42 | No example has other memories' cells inside the window; 36.1% class has no counterpart | Section 3: Li 2024 has it by design | CORRECTED | DERIVED |
| 43 | Audit's first table row describes our rule | Section 5: FO ran the binary branch | CORRECTED | VERIFIED |


## 2. Recount of the six

A = a term limiting or removing presynaptic inputs was varied or compared. B = effect on other memories' cells or weights measured. C = the gate on which active cells a plateau or burst may strengthen was itself varied.

| Paper | A | B | C | Note |
|---|---|---|---|---|
| Li 2024 | comparison only (same-time rule) | yes, pattern level, values not read | no | rule form of the comparison in Methods S1, not read |
| Wu and Maass 2025 | yes, LTD part and probability | yes, trace overlap of a pair | no | shared input bits only; fq is postsynaptic |
| Li and Roxin 2023 | no, sparseness sweep; P and D in S3 Fig for SNR | yes, SNR per past environment | no | |
| Yang 2025 | yes, kernel | yes, WAB | no | after training, not at learning; no plateau |
| Manz 2023 | no; one cell's rate changed | qualitative | no | assemblies arise spontaneously |
| Luboeinski and Tetzlaff 2022 | yes, LTD blocked | yes, weights and activation by assembly | no | 40 Hz gate and tag threshold fixed |

**Count: A and B = 4 of 6. C = 0 of 6.** Spiking among the 4: Yang, Luboeinski and Tetzlaff. Audit's "3 isolating" stands only if LTD or a kernel counts as a selection rule; Li 2024 adds a fourth by comparison.

## 3. Question 6: cells of another memory firing inside a plateau or burst window

The search agent's "none" is **refuted for Li 2024**, confirmed for the others.

- **Li 2024: yes, by design, at pattern level.** Each bin has a random plateau set and a random active set, "sparse random uncorrelated" (Fig 6F legend). A plateau cell of pattern A can be an active cell in pattern B's bin, at about fa (DERIVED from independence, not stated). It is then potentiated onto B's plateau cells: "the assembly receives feedforward input from active neurons" (Fig S9B). With c above 0, cells of the previous pattern stay active (Fig 7). Measured: Figs 7A, S9H to S9J. Fig S10: "weights among the overlapping plateau and active units across the two patterns are depotentiated". This is the structural counterpart of our 36.1% class. **Limits:** not spiking; not counted per cell; values not read here; relief depends on the adjacent-bin term, which our code does not reproduce across visits (section 5).
- **Yang:** cells exclusive to A fire inside the STDP window of B cells during training, and WAB is measured. But no plateau or burst, tens of ms, and WAB stays small in training.
- **Wu and Maass, Li and Roxin, Manz:** only through shared members. Wu and Maass present one item per plateau draw.
- **Luboeinski and Tetzlaff:** assemblies 3 s apart; activity of older cells during later stimulation is not reported. LTD on older assemblies is measured.

## 4. What the audit should now say

- Row 1 of section 1 and the "What none of the six tests" paragraph: replace as in sections 2 and 3.
- Luboeinski row: 2500 E, 625 I, assembly 600; add the 40 Hz gate.
- 3.2: Milstein +-2 to +-6 s. 3.8: c_max 22% or 50%. 3.9: Auer ran it (S6 Appendix), strength not D.
- 3.7: Yang concerns stability after training.

The audit file itself was left unchanged (read-only except the two outputs).

## 5. Our code (a0/q6b.py) against the audit's first row

**FO ran the binary branch:** `a0/fcheck2.py` line 80 passes rp=True, cap=8, iltd, tc="s3"; `a0/d47.py` line 218 maps rp to q6b_rule "binary". Verdict on the row: **CORRECTED.**

| Audit row says | Code, as run for FO |
|---|---|
| ET x PT, graded q+ sigmoid | Lines 125 to 127: `Wn[pot] = 1.0`, `Wn[dep] = 0.0`. `best` (ET x PT) and q+ unused. Graded form was Q6b and CF only |
| W 0 to 1 | True, but cap 8: start W 1/8 = 0.125 and W 1 = 8 x w_start (lines 52, 60), not 0.25 and 4 x |
| Pre test: ET peak at or above 0.25 in onset - 2 s to end + 2 s, about 3 Hz | Right for a steady rate (0.25 x 12.4 = 3.1 Hz). One spike adds 1000 / 12.4 / 670 = 0.120, so 2 spikes peak at 0.24 and fail; 3 are needed, within about 0.57 s if even (x^2 + x + 1 = 2.076, x 0.652, gap 0.287 s, 2 gaps). ET tail lets spikes just before the window count |
| Depotentiation 2 to 4 s | Lines 119 to 120: `dep = (~pot) & (far >= THR)`, W to 0. Only if not potentiated, so near wins |
| per-cell normalisation and decay | Also TC s3 (30% capture, tau 42 d; others tau 1 d) and IL; RP repeated plateaus |

Differences from Li Eq 1 that the audit does not mention:
- **No activity threshold in Li.** 0.25 is ours (owner-declared).
- **Li depotentiates a high-W synapse with an adjacent-bin signal even if the input is also in the current bin.** Ours never does; a persistently active input stays at W 1.
- **Li's term runs across the pattern stream.** Ours sees one visit window, ET from 0 at its start. Other visits never enter, so activity in other visits cannot depotentiate.
- **Near window is not narrow within a visit.** World 1001: 538 visits, window 3.6 to 9.9 s, median 6.0 s. At 5.95 s with onset uniform on 0 to 5.65 s: mean min(onset, 2) = (2 + 2 x 3.65) / 5.65 = 1.65 s; near = 1.65 x 2 + 0.3 = 3.6 s = 60% of the visit (DERIVED).

## 6. Facts changed

15 rows in facts/facts.csv: F0014 (tag VERIFIED), F1636, F1637, F1638 (prep), F1639, F1640, F1641, F1645, F1646, F1648, F1649, F1650, F1654, F1655, F1656. Row count unchanged (1,656 plus header), 15 columns.

## 7. Not reached

Li 2024 Methods S1 (same-time rule, Markov details); figure values for Li 7A, 7B, S9, Wu and Maass, Yang Fig 7 (boundary), Luboeinski, all not viewed, so no FIGURE-READ value is given; Auer S6 Appendix; PRX Life version of Yang; journal version of Luboeinski and Tetzlaff; Yu 2025 preprint.
