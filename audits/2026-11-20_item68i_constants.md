# Item 68i: constants from the approved PDFs (owner 20 Nov 10:34: "1 yes do it")

Written 2026-11-20 10:37 PC clock. 0 EUR. Files are untrusted: text extracted read-only with PyMuPDF (python -I, script outside the folder); nothing in them run.

## Downloads (exactly the two approved; source = each paper's own page)
| File | Source | Size | Result |
|---|---|---|---|
| P1 Liao 2024 supplement: NIHMS2029440-supplement-supplementary_material.pdf | https://pmc.ncbi.nlm.nih.gov/articles/instance/11583836/bin/NIHMS2029440-supplement-supplementary_material.pdf | 1,817 bytes received | **NOT obtained.** PMC returned a "Preparing to download" proof-of-work bot-check page, not the PDF. Passing it would be a CAPTCHA-type bypass (not allowed); the page was deleted, no retry. |
| P3 full PDF: P3_bioRxiv_2025.12.09.693276v1.pdf | https://www.biorxiv.org/content/10.64898/2025.12.09.693276v1.full.pdf | 6,943,790 bytes (6.9 MB, under 25 MB), 49 pages, sha256 83afba50e26ceb32... | Obtained; saved D:\Papers\Brain\item68i\ |

## P3 (Dutta, bioRxiv 2025, version posted 17 Dec 2025): VERIFIED from Table 1 text (pages 27 to 28) and Methods equations
| Constant | Value | Where |
|---|---|---|
| Triplet STDP (E-E), pair depression A2- | 7.0e-3 | Table 1; Eq 25 |
| Triplet depression A3- | 2.3e-4 | Table 1; Eq 25 |
| Pair potentiation A2+ | 5.0e-10 | Table 1; Eq 26 |
| Triplet potentiation A3+ | 6.2e-3 | Table 1; Eq 26 |
| Trace time constants tau_fast_pre / tau_fast_post / tau_slow_pre / tau_slow_post | 16.8 / 33.7 / 101 / 125 ms | Table 1; Eq 27 |
| Learning-rate gate (plasticity only when pre and post rates well above baseline): c_eta, s_eta, k_eta | 16, 10, 0.5 (rates as 1 s traces) | Table 1; Eq 28 |
| Inhibitory plasticity, proportional to the E-E change: E-to-I a, I-to-E b | 1, 0.05 | Table 1 |
| Assembly-specific interneuron: c (post to ASIN), d (ASIN to own assembly, /N), f (ASIN to other assemblies, /N) | 0.07, 0.0088, 0.0352 | Table 1; Eqs 31 to 33 |
| Minimum inhibition scale in sleep l_f: MEC / DG / CA3 / CA1 / cortex (CR) / background | 0.1 / 0.4 / **0.3** / 0.1 / **0.3** / 0.3 | Table 1; Eq 34 |
| Disinhibition sigmoid s_f, k_f | 25 per mM, 3.275 mM | Table 1; Eq 34 |
| Sleep onset | [K+] buffer 3.5 -> 3.0 mM at 100 s | Fig 2a caption |
| Synapse decay tau_ex / tau_inh | 4 / 8 ms | Table 1 |
| Short-term plasticity U, tau_f, tau_d | 0.2, 1500 ms, 20 ms | Table 1 |
- Arithmetic from Eq 34 (CA3, l_f 0.3): awake [K+] 3.5: f_I = 0.3 + 0.7 / (1 + exp(-25 x 0.225)) = 0.3 + 0.7 / 1.0036 = **0.998**; sleep [K+] 3.0: f_I = 0.3 + 0.7 / (1 + exp(6.875)) = 0.3 + 0.7 / 969 = **0.301**. So sleep scales CA3 inhibition (I to E and I to I) to about 0.30 of waking.
- STILL UNREADABLE in P3: total sleep duration (not stated; transition at 100 s, Fig 4a runs 200 s) and the replay counts (Fig 2h is a log-scale bar plot, an image).
- Note: P3's inhibitory plasticity is not a separate Hebbian I-to-E rule; inhibitory weights change in proportion to the E-E change (a = 1, b = 0.05; ASIN constants c, d, f).

## P1 (Liao 2024): STILL UNREADABLE
- tau_E, tau_I, STDP amplitudes (E-E and inhibitory), inhibitory learning rate, target rate: supplement not obtained (bot check). P1 text gives only the rule forms.

## Appendix: Item 68g constants table, updated (design and lines unchanged)
| Item 68g constant | Status now |
|---|---|
| E-E STDP | P3 triplet STDP fully VERIFIED (above); P2 pair STDP (0.2 nS, 62.5 ms, cap 3 nS) VERIFIED as text (Item 68h). Item 69 must pick one: a CHOICE between two sourced sets, declared before any run. |
| BCM eta and threshold time constant (P4) | NOT STATED; P3's rate-gated learning rate (Eq 28) is a sourced alternative runaway guard |
| I-to-E plasticity (P1) | P1 values STILL UNREADABLE; P3's proportional rule (a 1, b 0.05, c 0.07, d 0.0088, f 0.0352) VERIFIED |
| Rest inhibition factor (CA3) | P3 l_f(CA3) = 0.3 -> sleep factor about 0.30 (VERIFIED) |
| Cortex inhibition in sleep | P3 l_f(CR) = 0.3 (VERIFIED) |
| Replay noise 0.1 Hz | P1 (READ, Item 68g) |
| Rest length | not stated in P3; P1 used 10 s; CHOICE |

TODAY (20 Nov) 0.27 EUR, CUMULATIVE about 20.04 EUR (unchanged).
