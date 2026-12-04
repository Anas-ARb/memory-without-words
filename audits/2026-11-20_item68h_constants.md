# Item 68h: the TO VERIFY constants of the taught-cortex design (Item 68g), checked against the papers' own pages

Written 2026-11-20 10:30 PC clock. Reading only, 0 EUR. A Sonnet research agent read the pages on the web only: no downloads, no accounts, no emails. The page reader returns text; equations and tables shown as images cannot be read. **No value is guessed. The design and every declared line are unchanged.**
Papers: P1 Liao 2024 (PMC11583836); P2 selective inhibition in CA3 (bioRxiv 2024.08.16.608240); P3 bioRxiv 10.64898/2025.12.09.693276 (Dutta, sleep-modulated disinhibition); P4 arXiv 2604.20679.

| Constant (Item 68g) | Value found | Where | Status |
|---|---|---|---|
| E-E STDP amplitude, time constant, bounds (P1) | none in the text; equations garbled; only a Fig S2 legend example "tau = 50" with no units | Methods "Training phase", Eq 7 and 8; Fig S2 legend | STILL UNREADABLE (Supplementary PDF not downloaded; Ecker 2022 not read) |
| E-E STDP (P2) | A+/- = 0.2 nS, tau+/- = 62.5 ms, peak conductance q in [0, 3 nS] (symmetric STDP on q, cited to Mishra 2016) | Sec 4.4 | VERIFIED as text; the update equation is an image; the E-E assignment is inferred from the citation |
| BCM learning rate eta_B and threshold time constant (P4) | not stated (Eq 2 symbolic) | Sec 2, Eq 2 | NOT STATED in the paper; no code linked |
| ACh-gated Hebbian rate (P4) | eta_Hebb reduced "from 5e-3 to 1e-3" (Intervention 4); base value not labelled | Sec 3 | VERIFIED (only these numbers) |
| I-to-E learning rate and target rate rho0 (P1) | none; no rate-target rule is described | Methods Eq 7 and 8 | NOT STATED |
| I-to-E rule form (P1): **correction** | the same symmetric STDP is used "at both excitatory and inhibitory synapses, with different values of tau_E, tau_I"; the "about 3 ms" in Item 68g was a misreading and is withdrawn | Methods "Training phase" | VERIFIED (form); tau_I value STILL UNREADABLE |
| Inhibitory plasticity strength needed (P1) | replay abolished when the inhibitory plasticity weight is at or below 50% of the Fig 1 value | Fig S5 legend | VERIFIED |
| Minimum inhibition scale l_f per region (P3) | described ("the minimum scaling value reached during slow-wave sleep", region-specific); no numbers | Methods; Table 1 | STILL UNREADABLE (Table 1 image) |
| Triplet STDP constants (P3) | names only ("pair-based / triplet-based depression amplitude") | Methods | STILL UNREADABLE (equation images) |
| Sleep duration, replay counts (P3) | potassium drop "at 100 s" (Fig 2a); 200 s runs (Fig 4a); counts only in a log-scale bar plot | Fig 2 and 4 legends | STILL UNREADABLE |
| P2 global inhibition accuracy | "retrieval performance under global inhibition was approximately 60%" | Sec 2.5.1, Fig 8D | VERIFIED |
| P2 completion | "the model retrieved either input G or E in 80% of the trials" (a cue similar to both, 0.5 each; not labelled "50% overlap") | Sec 2.4, Fig 6 | VERIFIED (condition reworded) |
| P2 selective inhibition "about 90%" | not found; text says only performance "remained consistent regardless of disparities in input strength" | Sec 2.5 | STILL UNREADABLE: treat as UNCONFIRMED |
| P2 heterosynaptic E-to-I rule (rates, bounds) | not in the readable text; Sec 3.3 says "there is not yet sufficient evidence to support the presence of heterosynaptic plasticity at these connections" | Sec 3.3; Tables 2 and 3 | STILL UNREADABLE |

## What this means for Item 68g (reported, not changed)
- Only one constant set in the design is VERIFIED as text: P2's E-E STDP (0.2 nS, 62.5 ms, cap 3 nS). The BCM, I-to-E and P3 sleep constants are not stated or not readable; using them would be a CHOICE, not a sourced value.
- Item 68g's "about 3 ms" for the I-to-E window is withdrawn (misread); P1's I-to-E rule is the same symmetric STDP with its own tau_I.
- Reachable next sources, if the owner wants the numbers: P1's supplementary PDF and the soltesz-lab ca3_biophysical repository (biophysical model only), P3's full PDF, P2's PMC page (blocked by a CAPTCHA for the reader). Opening a PDF is a download; downloads need the owner's approval.
