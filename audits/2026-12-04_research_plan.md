# Plan after the 4 Dec research (Gemini search + Sonnet verification): for the owner's approval. Nothing run, nothing spent

Written 2026-12-04 PC clock. State at start: Item 71 Stage 2 done 23 Nov, agent idle, no server (HANDOFF.md top block).
Research: 6 questions to Gemini (Antigravity CLI `agy`, read-only), answers in `audits/research/2026-12-04_gemini/`. Gemini read search snippets only, so 12 key sources were opened and checked by a Sonnet reader (`audits/research/2026-12-04_gemini/verification.md`). Only CONFIRMED numbers are used below.

## 1. What is new and usable (verified)
| Source | What it gives us | Status |
|---|---|---|
| Kania, Confavreux, Vogels 2026 bioRxiv 10.64898/2026.09.15.751748 "Ingrams for engrams" | Symmetric Hebbian iSTDP at I-to-E AND I-to-I makes assembly-specific inhibitory groups ("ingrams"); without I-to-I, overlapping engrams are not separated. eta 1e-2, tau_STDP 20 ms, rho0_E 3 Hz, rho0_I 10 Hz; 8,000 E + 2,000 I; assembly 784 E (9.8%) + 196 I | CONFIRMED (Methods) |
| Cohen, ..., Lengyel 2026 bioRxiv 10.64898/2026.09.17.752025 | CA3 stable recall needs inhibition-dominated recurrence + elevated excitability + activation exponent n = 1.19 (49 cells in vivo + 133 re-analysed) | CONFIRMED |
| Musset, Fukai 2026 bioRxiv 10.64898/2026.01.18.700234 | Bounded CA3 replay: TORO cells release PCs from CCK basket inhibition (start); short-term depression at TORO-to-CCKBC ends it (U 0.09, tau_rec 700 ms; tight variant U 0.02, 4,400 ms). 8,000 PC, 150 PVBC, 160 CCKBC, 50 TORO; ~200 ms refractory | CONFIRMED (event durations not seen) |
| Cano, Kempter 2026 PLOS CB e1013844 | Assembly replay needs R + F > U (recurrent + feedforward drive); recurrence amplifies weak feedforward pulses; tau_m 20 ms; M = 500 per assembly | CONFIRMED (no upper "runaway" bound seen) |
| Ecker 2022 eLife 71850 (already in facts) | Bounded SWRs + replay from symmetric STDP + spike-frequency adaptation, without strong PC-PC depression | in facts |
| Mallory, Widloski, Foster 2025 Science 387:541 | Replay avoids the just-run path for ~3 s; attractor model with neuronal fatigue gives that | CONFIRMED (abstract level) |
| Brunswick, ..., Kwapis 2026 bioRxiv 10.64898/2026.06.22.733721 | Memory update in old mice fails when the original engram is under-reactivated; chemogenetic boost of the original engram rescues | CONFIRMED in substance; overlap % not seen; caveat: in young mice silencing the original engram did NOT block updating |
| Zheng, ..., Tank 2026 Nat Neurosci | CA3 connectome: 1,815 PCs, 229 interneurons, >55,000 mossy fibres; mossy feedforward inhibition is structured, not uniform | CONFIRMED (the "2.4x" number not seen: not used) |
| Robinson, ..., Fernandez-Ruiz 2026 Neuron 114:226 | Only a minority (~10 to 20%) of sleep SWRs carry reactivation; SWR rate 0.43 to 0.52 Hz depending on condition | CONFIRMED from preprint (Gemini's reading was partly wrong) |
| Haga 2026; Corradetti 2026 arXiv | Momentum/oscillatory attractor replay; detailed CA3 Hopfield extension (N = 256, marginal stats) | exist; ideas only, not anchors |
| "Loss of plasticity ... homeostatic compression" (OpenReview) | | NOT FOUND: not used |

## 2. What this changes versus what we already tried
- **Kim and Kim 2025 selective inhibition** was set aside on 4 Nov because it needs engrams under 1% of CA3; ours are 3 to 5%. **Kania 2026 works at 9.8% assemblies**, so the "too sparse" objection does not apply to it.
- **Vogels iSTDP** was in the base as per-cell homeostasis at CA3i-to-CA3 only (D13) and removed (D45, 2 Nov). Kania's point is different: plasticity at I-to-I as well, so inhibitory cells group per memory. We never had I-to-I plasticity.
- **Rest replay** failed four ways (69 to 69d) using inhibition changes and Tsodyks-Markram on CA3 synapses (P3 constants facilitated). **Our CA3 cells have no spike-frequency adaptation** (none in `cpm/`). Ecker 2022 and Mallory 2025 both bound replay with adaptation/fatigue; Musset 2026 ends events with depression at a specific inhibitory synapse, not at CA3-CA3.
- **Updating:** our gate makes a recall state; nothing makes an encoding state when a known place shows new content. Brunswick 2026 points to reactivating the old engram during the update; the classic theory (Hasselmo 2002, SPEAR) and the 2026 reviews point to lowering CA3 recurrent gain while new input arrives.

## 3. Proposed plan (each step is a separate declared item with lines, predictions, Brier, five brain-way lines; nothing starts without approval)

**Step 0 (0 EUR, PC light scorers on saved files only; about 1 to 2 h agent time).**
- 0a. Where do the day-10 wrong cells come from? Using the saved day-10 Item 71 files (they hold the full recurrent weights `w_s3` and `w_start`) and the day-5 files of the same seeds (67e/68A): count of potentiated synapses, strong cross-memory synapses, and whether the extra day-10 wrong cells are other memories' core cells. This tells us whether erosion is excitatory weight growth (points to step 2A) or something else.
- 0b. Add the verified facts above to `facts/facts.csv` with fact ids.

**Step 1 (cloud, about 0.6 EUR; the reviewer's open item (i)).** Day-10 IL reference: IL arm for 10 days, 3 seeds, one cpx62. Without it G2 at day 10 cannot be read, and every 10-day test below needs it. Arithmetic: 3 jobs about 2.2 to 2.5 h on one server x 0.2452 EUR/h = 0.54 to 0.61 EUR; cap 0.70.

**Step 2A (first model change; precision erosion). Assembly-specific inhibition by I-to-E + I-to-I iSTDP (Kania 2026).**
- Build as a switch (default off), constants from Kania (eta 1e-2, tau 20 ms, rho0_E 3 Hz, rho0_I 10 Hz), scaled to our units with the reused-constants check first. Needs I-to-I synapses in CA3i (to be checked in the code; if missing, they are part of the build).
- Test: 10-day runs, 3 seeds, arm on vs off. Lines (to declare): day-10 strict >= 0.86 on 3 of 3 with the switch on; recall not lower than off by more than 0.03; G2 <= 1.25 against the day-10 IL reference.
- Cost: like Item 71 Stage 2 (6 jobs of 10 days, 2.60 h job time x 0.2452 = 0.64 EUR); cap 0.85.

**Step 2B (second; replay without runaway). Spike-frequency adaptation in CA3 pyramidal cells (Ecker 2022; Mallory 2025), then if needed STD at a CCK-like brake (Musset 2026).**
- First a cheap rest-only test on saved day-5 states on the cloud (rung style of Item 69): does a rest bout give bounded events (no 100% bins) that replay stored cores? Cost about 0.1 to 0.2 EUR.
- If yes, the replays feed the gap filler (Item 70: the filler works with 3 to 4 replays, but lived days give 0 to 1). That is the route to the recall bar.

**Step 2C (third; updating). An encoding state on mismatch:** when a known place shows new content, lower CA3 recurrent gain and boost the reactivated old core's excitability for the visit (Hasselmo 2002; Brunswick 2026). Reuses the Item 71 harness (`a0/m2.py`). Cost about 0.65 EUR (6 jobs, 10 days).

**Order and money.** Recommended: Step 0 now (free), then Step 1, then 2A, 2B, 2C one at a time, each reported before the next. Total if all run: 0.6 + 0.85 + 0.2 + 0.65 = about 2.3 EUR plus possible repeats. The 23 Nov envelope (1.50, 0.98 spent) does not cover this; a new envelope is the owner's decision. CUMULATIVE so far about 21.60 EUR; TODAY 0.

## 4. Owner decisions needed
1. Approve Step 0 (free) now?
2. Approve Step 1 (cap 0.70 EUR)?
3. Order of 2A / 2B / 2C (recommended A, B, C) and a money envelope for them (about 2 EUR).
