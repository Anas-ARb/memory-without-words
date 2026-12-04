# CA2 design note (after Item 42a, 0 EUR, no run, nothing built)

Written 2026-11-11 (PC clock), before any CA2 code or number exists in the model. Sources:
- audits/2026-11-11_ca2_biology_research.md (Sonnet agent, about 75 sourced rows, existing facts cited by id);
- audits/2026-11-11_ca2_models_research.md (Sonnet agent, 23 queries).

Both agents read the web only: no downloads, no emails, the owner's identifier never sent. One fetch tool saved a PDF to its own folder on its own; the agent deleted it (reported).
Numbers marked ABSTRACT-ONLY or read through a page summary are re-read before any one of them sets a constant (fact-library rule).

## 1. The honest starting point
- **No working CA2 network model was found** (0 spiking or rate network models with CA2 as a region, 23 queries).
  - The only real model is Sun et al. 2014 (eLife), one CA2 cell plus one CA1 cell in NEURON, with no inhibition, plasticity or network.
  - Hippocampome 2.0 lists 5 CA2 cell types, but has no CA2 simulation.
  - So the "3 working examples first" rule cannot be met for CA2 itself. The build would rest on slice and in vivo numbers plus the nearest CA3 network templates (Kopsick, Ecker 2022, Hummos 2014). That is stated as a risk, not hidden.
- **The literature does not support CA2 as the fix for the place-blind memory cores** (the CA1 close-out, Item 38; the event-keyed CA3 cores, Items 41 and 42a).
  - CA2 is the LEAST context-specific region: its change over 6 h already exceeds a context change, and its same-shape correlation is about 0.35 by 18 h (Mankin 2015; F0884, F1103).
  - Silencing CA2 degrades CA1 time cells but largely spares CA1 place cells (MacDonald and Tonegawa 2021).
  - What CA2 does carry: a drifting time signal, social and novel-item identity (remaps for a social or novel stimulus where CA1 does not; Alexander 2016, F0811), and ripple leading (CA2 cells fire 18 to 33 ms before CA1; Oliva 2016).
- **So the stage's aim, stated before any build:** add CA2 as the time and identity channel between EC and CA1, with its known input asymmetry, and check that it behaves like CA2 without breaking CA3 or CA1. It is not expected to fix the place-blind cores. A place-specificity gain is measured as a side line, with a low prior.

## 2. What CA2 would add (construction, Python parameters, flag off by default, bit-identical when off)

| Part | Biology (source in the research files) | Model choice (MODEL-ASSUMPTION where marked) |
|---|---|---|
| CA2 pyramidal cells | count not found with the agent's queries; CA3 incl. CA2 about 0.33e6 per hemisphere in rat (F0006, F1751); CA2 width 300 to 405 um vs a much longer CA3 | 800 cells = 10% of L1 CA3 (8,000), the resource ledger's placeholder. MODEL-ASSUMPTION |
| CA2 interneurons (PV) | PV density in s. pyramidale 24.1e3/mm^3 in CA2 vs 9e3 in CA3, about 2.7x (Botcher 2014) | 2.7x the CA3 interneuron-to-pyramid ratio; feedforward driven by the CA3 input |
| EC layer II to CA2 (distal) | strong: unitary distal EPSP 9.4 mV CA2 vs 1.9 mV CA1 (5 to 6x), source EC layer II (Chevaleyre and Siegelbaum 2010; Sun 2014; Kohara 2014); LEC about 1.5 to 2x MEC; LTP present (162.5 to 194.3%) | main drive; place AND event inputs (LEC carries the events here); plastic with the existing EC rule |
| CA3 to CA2 (Schaffer) | weak and inhibition-dominated: EPSP/IPSP ratio below 1, PSP about 5x smaller after feedforward inhibition; no LTP (108.9% vs 153.5% CA1; RGS14 block) | weak, NOT plastic, with feedforward inhibition through CA2 PV cells; PV-to-CA2 iLTD (DPDPE to 77.7%; F0746) only as a later option |
| DG to CA2 | small: -66 pA vs -939 pA at CA3 in the same slice (about 7%), spikes in 22% of cells on 1 pulse (Kohara 2014) | 7% of the mossy fibre weight onto CA3, sparse; or left out in the first build (simpler, declared) |
| CA2 to CA1 | deep sublayer, about 2.5x the CA3 current there; p about 5%, release 0.4 to 0.6 | onto the CA1 cells as one group (the model has no CA1 sublayers), p 0.05 |
| CA2 to CA3 | back-projection; chronic CA2 shutdown raises CA3 excitability (Boehringer 2017; F0810) | weak, onto CA3 interneurons and pyramids, so that a CA2 lesion raises CA3 excitability; first build may leave it out (declared) |
| CA2 recurrents | probability not found with these queries | none in the first build (declared) |
| Drift | time change faster than CA1 | from EC-to-CA2 plasticity plus EC input drift; no extra drift term is added. If CA2 does not drift, that is a reported failure, not something tuned in |

- Plan for the first build: EC to CA2, CA3 to CA2 with feedforward inhibition, CA2 to CA1. DG to CA2, CA2 to CA3 and CA2 recurrents are left out; each is a later declared step.
- Flag `--ca2` (default off): when off, no CA2 cells are built and every random draw is unchanged. That is checked by the 1% bit-identity check before any server run (standing rule).

## 3. CA2 checklist (lines declared before any CA2 outcome)
Run on L1 5-day jobs, the same 9 seeds, mean +- SE over jobs, 2 SE rules. Each line is IN or OUT.

| # | Line | Target (source) |
|---|---|---|
| C1 | CA2 mean rate above CA1 and above CA3 in wake | Mankin 2015, Oliva 2016 |
| C2 | Drift: same-place CA2 correlation day n to n+1 below CA1's by more than 2 SE | Mankin 2015 (CA2 changes most over time) |
| C3 | Time over context: within CA2, (same place, next day) r is below (other place, same day) r + 0.1 | Mankin 2015 (6 h change exceeds context change); the + 0.1 margin is a MODEL-ASSUMPTION |
| C4 | CA3 input is weak: with the EC input to CA2 silenced (probe), CA2 rate falls by at least 70% | inhibition-dominated Schaffer input |
| C5 | CA2 silencing spares CA1 place: CA1 place lines of Item 38 within 2 SE with CA2 lesioned | MacDonald and Tonegawa 2021 |
| C6 | Event identity: a new event at a known place changes CA2 more than CA1 (population r drop CA2 > CA1 by > 2 SE) | Alexander 2016 (novel item or social stimulus remaps CA2, not CA1) |
| C7 | Replay lead: in sleep replay events with both active, CA2 first-spike times lead CA1 (median lead > 0, 2 SE) | Oliva 2016 (18 to 33 ms) |
| K | No harm: CA3 lines 1 to 5 and the DG lines unchanged within 2 SE of the reference (CA2 off) | review rule for any new stage |

- **Pass for the CA2 stage:** at least 5 of C1 to C7, AND K holds.
- **Side line, reported only:** CA1 wrong-place score r_B_Q against r_B (35c scorer) with CA2 on against off. Prior low; see section 1.

## 4. The first test (proposal, needs the reviewer: it is a model change)
- **Step 0, PC, 0 EUR:**
  - Build the `--ca2` flag in a0 (new file, nothing shipped edited) and do the 1% bit-identity check with the flag off.
  - Run a 1-day smoke with it on: CA2 fires, no traceback, PC memory is checked first (rule: at least 4 GB free, AION2 not running).
- **Step 1, neura-1, cap 2 EUR:** an L1 5-day wave, 9 seeds x 2 arms (CA2 on, reference) = 18 jobs.
  - The 12-job rule gives 2 rounds; the lesion probes for C4 and C5 run after the lived run, in the same job.
- **Cost:** Item 38 ran 18 jobs plus 2 gates in 4.33 h = 1.06 EUR. CA2 adds 800 + about 270 cells to about 11,000, so about +10% time.
  - 4.33 x 1.10 = 4.8 h x 0.2452 = **about 1.17 EUR** (cap 2 EUR, IN).
  - Deadline 6 h = 1.47 EUR.

## 5. Predictions (before any build; Brier after the wave)

| # | Prediction | P |
|---|---|---|
| 1 | The flag-off build is bit-identical at 1% | 0.90 |
| 2 | C1 passes (CA2 rate highest) | 0.60 |
| 3 | C2 passes (CA2 drifts faster than CA1) | 0.35 |
| 4 | C4 passes (CA3 input weak) | 0.70 |
| 5 | C5 passes (CA1 place spared by a CA2 lesion) | 0.65 |
| 6 | C7 passes (CA2 leads CA1 in replay) | 0.30 |
| 7 | K holds (no harm to CA3 and DG lines) | 0.75 |
| 8 | The CA2 stage passes (at least 5 of 7 plus K) | 0.20 |
| 9 | Side line: CA1 r_B_Q falls below r_B by > 2 SE with CA2 on | 0.10 |

- **Why 3 and 6 are low:** the model has no EC input drift and no ripple generator. CA2 drift would come only from EC-to-CA2 plasticity, and the replay order is set by CA3.

## 6. Open points for the reviewer
1. CA2 is a model change, so the build needs approval. The reviewer's standing rule ("no model or kernel change") blocks it as an auto item.
2. Is a CA2 stage still the right next stage, given section 1 (it is not expected to fix the place-blind cores)?
   - The alternative the data point to is the GC lateral-inhibition grid (Item 42a report; reviewer note point 2), log-only, 0 to 0.3 EUR.
3. Cell count: 10% of CA3 is a placeholder. A sourced CA2 count was not found with the agent's queries.
4. Not read, and the only 2 places a CA2 parameter set might still come from: Mankin PhD thesis chapter 3 (a CA2 and CA1 context-inheritance model; PDF too large to read) and the Hippocampome CA2 neuron pages (truncated).
