# Item 45b: CA3 selective (learned) inhibition, design note (0 EUR, nothing built, nothing run)

Written 2026-11-11 23:14 (PC clock; first typed as 2026-11-12 00:05, an estimate, corrected). Approved in OWNER_QUEUE ("ITEM 45 APPROVED"). Research:
- audits/2026-11-11_ca3_selective_inhibition_research.md (Kim and Kim 2025, PMC12244581);
- audits/2026-11-11_ca3_recurrent_inhibition_research.md (10 models).

**No run before 44b finishes (one server at a time).**

## 1. Where we are
- **Recall:** CA3 recruited about 0.54 against an oracle of about 0.79; strict precision about 0.93 (Item 38 L1).
- **No longer the lever:** the DG is closed (Items 42a and 43a). CA3 event keying comes from the direct inputs (43a DG-silenced probe).
- **Our CA3 inhibition today:**
  - CA3 to CA3i: p 0.20, w 16, fixed.
  - CA3i to CA3: p 0.30, w 3.0 base, 6.0 in L1 (x 2.0), fixed and uniform. 1,000 CA3i cells for 8,000 CA3 cells (cpm/circuit.py lines 49 to 50, 132 to 133).
  - So every engram is inhibited by the same pool, in proportion to total CA3 activity.

## 2. What the literature gives (honest reading)
- **Kim and Kim 2025 (VERIFIED in Methods and Results, about half of the full text read):**
  - **Network:** 2,400 E / 120 I. p 0.25 for E to E, E to I and I to E.
  - **Plasticity:** one potentiation-only symmetric STDP (A 0.2 nS, tau 62.5 ms, q in [0, 3] nS) on E to E AND E to I. I to E is fixed. No normalisation.
  - **Engrams:** about 10 E cells, about 0.4% coding.
  - **Result:** winner selection about 90% vs about 60% (equal cues), and about 70% vs about 30% (overlap 0.1), against "global" inhibition with E to I plasticity off.
  - **Caveats:**
    - The control is not strength-matched uniform inhibition.
    - The metric is which engram wins, not the fraction of an engram recruited.
    - Winners fire at 80 to 120 Hz (the authors call this non-physiological).
- **Other working models (Kopsick 2024, Ecker 2022, Roudi and Latham 2007):** fixed I to E is the norm, and none ran a uniform-inhibition recall ablation.
- **Reading for us:**
  - Selective inhibition is a lever on **competition** (fewer false cells, the right engram wins), more than on **recruitment**.
  - Our main gap is recruitment (0.54). So the honest expectation is: precision and false_strict may improve; recruited is uncertain.

## 3. Mechanism proposed (flag `--ca3-sel`, off = bit-identical, a new a0 file, nothing shipped edited)
**Plastic path:** CA3 to CA3i (E to I), as Kim and Kim. CA3i to CA3 stays fixed and uniform, as in every working model found.

**Two ways to build it:**

| Option | How | For | Against |
|---|---|---|---|
| A: kernel STDP | Mark the CA3 to CA3i synapses with a plastic code at construction, so the existing kernel pair rule acts on them | the rule runs on spike timing, as in the paper | The kernel rule is asymmetric with depression, not Kim's symmetric potentiation-only rule. The kernel's homeostatic scaling acts per (post, set), and a new set index may be out of range: this needs a kernel check and maybe a kernel change (not allowed without approval) |
| **B: between windows (recommended)** | After each lived plastic window, in Python: dw = eta x (pre count > 0) x (post count > 0) x (w_max - w), for CA3 to CA3i only, potentiation-only, bounded [w0, 6 x w0] (Kim 0.5 to 3 nS = x 6) | No kernel change. Exact flag-off identity. It is the co-activity form of a symmetric potentiation-only rule | Window co-activity instead of 62.5 ms timing: a coarser rule (MODEL-ASSUMPTION). eta is not in a source |

- **Normalisation (MODEL-ASSUMPTION, declared as an option, not chosen yet):** Kim has none. Without it, every CA3i cell may saturate toward everything active over 5 days, which gives back uniform inhibition. A per-CA3i sum conservation (as the CA1 cons sub-flag of Item 38) is the candidate guard.
- **eta:** chosen before the wave from the expected dW. Standing rule (reused constants checked first): compute the per-window co-activity rates from a reference run's keep files, and pick eta so a cell pair co-active in every window of one memory reaches about half of w_max by day 5.

## 4. Lines (declared before any run; mean +- SE over 9 seeds, 2 SE rules)

| # | Line | Target |
|---|---|---|
| S1 | E to I weights become selective: for each memory core, CA3i cells driven by that core have mean w above other CA3i cells by > 2 SE | mechanism works |
| S2 | False cells fall: false_strict on minus off < 0 by > 2 SE | the Kim effect (competition) |
| S3 | Strict precision does not fall: on minus off >= -2 SE, and on >= 0.90 | no harm to the store |
| S4 | Recruited rises: on minus off > 0 by > 2 SE | the main goal (CA3 recall) |
| S5 | CA3i rates stay physiological: day 5 CA3i rate within 0.5 to 2 x off, and no CA3i cell above 100 Hz | no runaway |
| K | DG and CA1 lines unchanged within 2 SE (DG rate, CA1 rate, Item 38 CA1 key numbers) | review rule |

- **Pass:** S1, S2, S3, S5 and K. S4 is the target, reported on its own, so a pure precision gain is visible as a separate result.

## 5. First test (proposal; needs the reviewer: it is a model change, Python only)
- **Step 0, 0 EUR:**
  - Build Option B in a0/ca3sel.py. Check 1% flag-off identity (server smoke), and eta from expected dW on the 44b reference keep files.
- **Step 1, neura-1:** an L1 5-day wave, 9 seeds x 2 arms, 18 jobs, 9 at once, 2 rounds. The reference arm can be reused from 44b only if the commit and arguments match bit for bit; otherwise it is rerun.
  - **Cost:** 2 x 125 min + 30 min = 4.67 h x 0.2452 = **about 1.14 EUR** (cap 2).
  - Reusing the 44b reference: 1 round of 9 = 2.6 h = **about 0.64 EUR**.

## 6. Predictions (before any build; Brier after the wave)

| # | Prediction | P |
|---|---|---|
| 1 | Flag-off identity at 1% | 0.90 |
| 2 | S1 (weights become selective) | 0.65 |
| 3 | S2 (false cells fall) | 0.35 |
| 4 | S3 (precision kept) | 0.75 |
| 5 | S4 (recruited rises by > 2 SE) | 0.20 |
| 6 | S5 (CA3i physiological) | 0.70 |
| 7 | K holds | 0.65 |

- **Why 5 is low:** selective inhibition mainly helps the right engram win. Our cores are recruited at 0.54, so the loss may be weak recurrent drive, not competition. Ecker 2022 needed E to E scale >= 0.9 for replay, and that lever (the CA3 recurrent weight scale) is listed below as an alternative.

## 7. Open points for the reviewer
1. Option B (between windows, no kernel change) or Option A (kernel STDP; needs a kernel check and maybe approval)?
2. Normalisation on or off in the first test?
3. Alternative from the research, cheaper and log-only: sweep the CA3 recurrent weight scale (0.9 to 1.5 x) on a trained 44b reference state. Recall probes only, restored, no new learning. It targets recruitment directly.
   - It needs a saved trained state; the 44b keep files hold the cores, not the full weights.
   - The cost depends on that, so it is not proposed with a number.
4. Order: the note's priority (44b, then 45 first test) is kept. Nothing is built before the reviewer answers.
