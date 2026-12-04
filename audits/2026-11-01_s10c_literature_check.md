# S10c literature check: section 0 NOT VERIFIED rows of the D24 draft (2026-11-01)

Text only. Checks the NOT VERIFIED rows of audits/2026-11-01_s10c_declarations.md section 0 against the papers, as
required by D24 item 2 before D24 is committed. No run, no code. Every number below was read in the paper itself
(full text where it could be opened, PubMed abstract otherwise); where a number was not found, that is said.

Sources were reached through PubMed E-utilities, Europe PMC REST, PMC HTML, Crossref, OpenAlex, the publisher's figure
server, the IST Austria repository (Guzman author manuscript), and one course-page copy each of the Guzman 2016
published PDF and its supplement and of Brunel 2000. No email address or personal data was sent anywhere.

## How the model converts weights to PSP peaks (checked against cpm/circuit.py defaults)

The model is current-based LIF with exponential synaptic currents. The peak of a unitary PSP is w times the peak of
the normalised difference-of-exponentials kernel, tau_s / (tau_m - tau_s) x (exp(-t*/tau_m) - exp(-t*/tau_s)), at
t* = ln(tau_m / tau_s) x tau_m x tau_s / (tau_m - tau_s). With tau_pyr 20, tau_int 10, tau_e 5, tau_i 8 ms (SHOWN,
cpm/circuit.py line 44 to 45):

| Synapse | tau_m, tau_s (ms) | Peak per unit w | Used in the declarations as |
|---|---|---|---|
| E to pyramidal | 20, 5 | 0.1575 (t* 9.2 ms) | "0.1575 x w" (Sayer reading, w_relay) |
| E to interneuron | 10, 5 | 0.250 (t* 6.9 ms) | "model peak 0.25 x w" (Miles reading) |
| I to pyramidal | 20, 8 | 0.217 (t* 12.2 ms) | w 3.0 = 0.65 mV IPSP |
| I to interneuron | 10, 8 | 0.328 | not used in the declarations |

So the declarations' three factors are internally consistent. One caveat applies to every IPSP comparison below:
in a current-based model the IPSP does not depend on membrane potential, while a real IPSP scales with the driving
force (V minus E_GABA). A real IPSP amplitude must therefore be read at its stated membrane potential.

## 1. Kopsick, Kilgore, Adam, Ascoli 2024, J Comput Neurosci 52:303 (PMC11470887; full text read)

Author list check: the fourth-author list in the paper is Kopsick, Kilgore, Adam, Ascoli (no "Adeyemi"); PIECES
row 24 has it right.

The 2024 paper states that its neuron types, population sizes, connection probabilities and synaptic signalling
"were developed and validated in prior work (Kopsick et al., 2023)" (Methods, "Full-scale CA3 SNN"). The 2024 values
are printed only in Fig. 1a (counts and probabilities) and Table 2 (synapse parameters). The 2023 paper (Kopsick,
Tecuatl, Moradi, ... Krichmar, Ascoli 2023, Cognit Comput 15:1190, PMC10473858, author manuscript, read) prints
them in Tables 1, 3 and 4. **The two papers differ**, so both are given.

Species and preparation: a model of the mouse CA3. Parameters come from Hippocampome.org (Izhikevich neurons;
Tsodyks-Markram synapses whose conductances were normalised from in vitro rodent data; connection probabilities from
rat axon-dendrite overlap scaled to mouse). CARLsim, RK4 at 0.2 ms; delay 1 ms (2024).

**Network size per cell type**

| Type | 2024 (Fig. 1a; total 84,053, matching the text) | 2023 (Table 1; local total 89,226) |
|---|---|---|
| Pyramidal (PC) | 75,377 | 74,366 |
| Axo-axonic (AAC) | 1,482 (also in the 2024 Methods text) | 1,909 |
| Basket (PV, BC) | 115 | 515 |
| Basket CCK+ | 168 | 665 |
| Bistratified | 2,281 | 4,631 |
| Ivy | 1,459 | 2,334 |
| MFA ORDEN | 562 | 1,526 |
| QuadD-LM | 2,609 | 3,280 |

The 2024 counts were read from the full-resolution Fig. 1a (2055 x 1124 px, publisher server); they sum exactly to
the 84,053 stated in the text.

**Connection probabilities and the in-degrees they imply** (in-degree = p x presynaptic count; my arithmetic)

| Connection | 2024 p (Fig. 1a) | 2024 in-degree | 2023 p (Table 3) | 2023 in-degree |
|---|---|---|---|---|
| PC to PC | 0.025 | 1,884 | 0.025 | 1,859 |
| PC to BC | 0.020 | 1,508 | 0.020 | 1,487 (the paper's own example: 74,366 x 515 x 0.02 = 765,970 synapses) |
| PC to AAC | 0.015 | 1,131 | 0.015 | 1,115 |
| PC to BC CCK+ | 0.017 | 1,281 | 0.017 | 1,264 |
| AAC to PC | 0.027 | 40.0 | 0.150 | 286 |
| BC to PC | 0.027 | 3.1 | 0.150 | 77 |
| BC CCK+ to PC | 0.027 | 4.5 | 0.150 | 100 |
| Perisomatic total to PC | | 47.7 | | 463 |
| QuadD-LM / Bistratified / Ivy / MFA to PC | 0.072 / 0.014 / 0.014 / 0.006 | 188 / 32 / 20 / 3.4 | 0.119 / 0.028 / 0.072 / 0.042 | 390 / 130 / 168 / 64 |
| All interneurons to PC | | about 291 | | about 1,215 |

Interneuron-to-interneuron probabilities are identical between the two papers; only the counts and the
interneuron-to-PC probabilities changed. The 2024 text does not explain the change.

**Synaptic weights** (Tsodyks-Markram g; the tables print no unit, the 2024 Methods give the PC-PC value in nS: "mean
(0.5531 nS), standard deviation (0.1201 ns), minimum (0.3372 nS), and maximum (0.8971 nS)"; g "reflects the total
somatic effect of all synapses corresponding to connected neuron pairs", i.e. it is unitary)

| Connection | 2024 Table 2: g, tau_d (ms), U | 2023 Table 4: g, tau_d (ms), U |
|---|---|---|
| PC to PC | 0.55, 7.55, 0.27 | 0.30, 10.22, 0.28 |
| PC to AAC | 0.70, 4.92, 0.20 | 0.65, 4.92, 0.26 |
| PC to BC | 0.88, 3.97, 0.22 | 1.70, 3.97, 0.12 |
| PC to BC CCK+ | 0.64, 4.29, 0.20 | 0.85, 4.29, 0.20 |
| AAC to PC | 1.40, 7.62, 0.24 | 2.71, 7.62, 0.13 |
| BC to PC | 1.18, 7.64, 0.23 | 2.28, 7.64, 0.13 |
| BC CCK+ to PC | 0.98, 9.10, 0.15 | 1.89, 9.10, 0.08 |

No PSP amplitude in mV is reported in either paper. The conductances act on Izhikevich cells with different
capacitances (PC C 102 in 2024 Table 1, 366 in 2023 Table 2; BC C 45) and with STP, so they cannot be converted to
our mV jumps without simulating their cells. Only ratios are usable, and only loosely: in 2024, BC to PC g over PC to
PC g is 2.1 and PC to BC over PC to PC is 1.6. Assembly STDP raises PC-PC weights well above these starting values
(Table 4, e.g. assembly 275: 12.07 and 21.82 in the two unlabelled maximum-weight columns).

**Bearing on D24:**
- CA3 to CA3i in-degree levels (K 320, 480, 640, 960): Kopsick's full-scale PC to BC in-degree is about 1,500 (PC to
  AAC about 1,130), above all four levels. The declared basis was ca3net's 800 at 8,000 PCs; Kopsick's network has
  9.4 times as many PCs, so a larger in-degree is expected there. Not a contradiction of the basis; the levels sit
  between ca3net (800) and half of Kopsick's value.
- CA3i to CA3 in-degree (K 30, 45): Kopsick 2024 perisomatic in-degree 47.7 (AAC dominated); Kopsick 2023 gives 463.
  Level 2 (45) is close to the 2024 value; both levels lie far under the 2023 value. The two versions of the same
  model disagree by a factor of 10, so Kopsick does not pin this number.
- CA3 to CA3 in-degree: Kopsick about 1,880 at p 0.025 against our K 800 at p 0.10 (carried).

## 2. Guzman, Schlogl, Frotscher, Jonas 2016, Science 353:1117 (PMID 27609885; full text read)

Read in three copies: the IST Austria repository author manuscript (research-explorer.ista.ac.at record 1350), the
published PDF, and the supplement. The numbers agree across copies.

- Species and preparation: rat, acute slices, 15 to 31 days old Wistar rats of either sex; up to eight simultaneous
  whole-cell recordings from CA3b pyramidal cells; recordings at about 22 °C (19 to 24) or about 34 °C (33 to 36).
- **Connection probability: 0.92%** (146 connections in 15,930 pairs tested; p. 1117 to 1118; Fig. 2). It did not
  change significantly with intersomatic distance up to 400 um (Fig. 2A). Electrical coupling in 1 of 15,930.
  Similar at P15 to 18 and P19 to 31 (fig. S4C).
- **Unitary EPSP:** peak amplitude **0.56 ± 0.01 mV (n = 40) at about 22 °C**; latency 2.3 ms; 20 to 80% rise 4.0
  ms; decay time constant 80.1 ± 6.2 ms; failures 37 ± 3% (p. 1117; Table S1). At about 34 °C: **0.27 ± 0.1 mV
  (n = 5)**, decay 54.4 ms, failures 55%. The "± 0.01" is printed so in both the manuscript and the published
  version (it looks like a misprint for 0.1, but it is what the paper says). Resting potential 68.2 mV
  (negative; printed without sign in Table S1), action potential threshold 36.1 mV (same).
- **Distribution:** shown only as a box plot in Fig. 1F (median, quartiles); no range or SD is printed in the text
  or Table S1. No numeric distribution found.
- Unitary EPSC 17.3 ± 2.0 pA (n = 39) at 22 °C; modelled peak conductance 0.54 ± 0.12 nS, decay 6.71 ms (Fig. 4).
  One or two putative contacts per connection (58% one, 42% two; n = 12).
- Their "real-size" model is a binary network of 330,000 units, p 1%, clipped Hebbian learning, global threshold and
  linear global inhibition (supplement); it is not spiking and gives no weights in mV. 330,000 x 0.01 = 3,300 inputs
  per cell (my arithmetic).

**Bearing on D24:** w_ca3_ca3 1.0 is carried ("not compensated"). Its unitary peak is 0.1575 mV. That is 0.28 of
Guzman's 22 °C mean and 0.58 of the 34 °C mean (n = 5). Matching Guzman would need w 3.6 (0.56 mV) or w 1.7
(0.27 mV). So the carried value lies **below** the measured range. Also, real CA3 EPSPs decay with 54 to 80 ms
against the model's 20 ms membrane, so each real EPSP delivers more charge than the model's at equal peak. The real
in-degree is higher too: Guzman's model uses 3,300 and Kopsick has about 1,880, against our 800. So "near biology" for
w_ca3_ca3 1.0 is not supported by this paper. Per D24 item 8, a carried value is never changed in a grid, so this is
a finding for the neuro-auditor, not a silent replacement (see the final table).

## 3. Basket (PV) cell to CA3 pyramidal unitary IPSP, for "0.65 mV IPSP kept at w 3.0"

**Buhl, Cobb, Halasy, Somogyi 1995, Eur J Neurosci 7:1989 (PMID 8528474; abstract read; full text not open)**
- Rat hippocampal slices, CA1 **and** CA3 pooled; intracellular (sharp, biocytin-filled) paired recordings; basket
  cells identified by their synaptic target profile (n = 14 cells; 282 contacts, 48.2% somatic, 45.0% proximal
  dendritic).
- **Unitary IPSP 450 ± 238 uV (mean ± SD, n = 24) at an average membrane potential of -57.8 ± 4.6 mV**; 10 to 90%
  rise 4.6 ms; half-amplitude duration 31.6 ms; decay tau 32.4 ms; reversal extrapolated to -74.9 ± 6.0 mV (n = 5);
  mean conductance 0.95 ± 0.29 nS (0.52 to 1.16). Two pyramidal cells received 10 and 12 synapses from one basket
  cell (EM). Recording temperature is not in the abstract.
- The CA3-only subset is not separated in the abstract. Not found.

**Szabo, Holderith, Gulyas, Freund, Hajos 2010, Eur J Neurosci 31:2234 (PMC2916217; full text read)**
- Mouse CA3, paired recordings at room temperature; pyramidal cells voltage clamped at -65 mV with a CsCl 80 mM
  pipette (high chloride, so E_GABA near 0 mV and the currents are inward and inflated).
- uIPSC peak (including failures), Table 1: **FS (PV) basket 274.9 ± 84.7 pA (n = 17)**, axo-axonic 463.3 ± 61.8 pA
  (n = 18), CCK basket 107.1 ± 13.9 pA (n = 15).
- These cannot be turned into a physiological IPSP in mV (non-physiological chloride, voltage clamp). They give only
  the ranking AAC > PV basket > CCK basket in the CA3 of mouse.

**Miles, Toth, Gulyas, Hajos, Freund 1996, Neuron 16:815 (PMID 8607999; abstract read)**
- CA3 recordings; species not stated in the abstract. Perisomatic cells made 2 to 6
  terminals per pyramidal cell, dendritic cells 5 to 17. **No IPSP amplitude in the abstract.** Full text not read.

**Bearing on D24:** w 3.0 gives 0.65 mV. Buhl's pooled CA1/CA3 basket IPSP is 0.45 ± 0.24 mV at -57.8 mV, so 0.65
mV is 1.4 times the mean and inside one SD (mean ± 1 SD corresponds to w 1.0 to 3.2). Because the real IPSP shrinks
toward rest (driving force about 17 mV at -57.8 mV, about 10 mV at the model's -65 mV rest if E_GABA is -75 mV; my
arithmetic from Buhl's reversal), the model's fixed 0.65 mV is on the strong side near rest and about right near
threshold (-50 mV). Supported, with that caveat.

## 4. Balanced-state scaling

**van Vreeswijk and Sompolinsky 1996, Science 274:1724 (PMID 8939866)**
- Abstract read: balance "emerges naturally in large networks of excitatory and inhibitory neuronal populations that
  are sparsely connected by relatively strong synapses"; chaotic dynamics; linear population response; fast
  tracking. The network is of binary neurons (Brunel 2000, p. 183, describes it so).
- **The 1/sqrt(K) scaling is not in the abstract.** The full text is paywalled, and the archived copy found (Stanford
  web archive) returned HTTP 403. So the statement "weights scale about as 1/sqrt(K)" remains NOT VERIFIED from this
  paper. Not found.

**Brunel 2000, J Comput Neurosci 8:183 (PMID 10809012; full text read)**
- LIF network, delta synapses: a spike gives a jump J (the "EPSP amplitude") of fixed size; tau 20 ms, theta 20 mV,
  V_r 10 mV, refractory 2 ms; N_E = 0.8 N; C_E = epsilon N_E, C_I = 0.25 C_E; external C_ext = C_E (p. 184 to 185).
- Mean input mu = C_E J tau (nu_ext + nu (1 - g gamma)); fluctuation sigma = J sqrt(C_E tau nu (1 + g^2 gamma))
  (Eqs. 4 to 5, p. 186).
- **Brunel does not scale J with 1/sqrt(C_E).** J is held fixed (simulations: J = 0.1 mV, C_E = 1,000, C_I = 250,
  D = 1.5 ms; Section 6, p. 194 to 195 and Fig. 8). Balance appears in the inhibition-dominated regime g > 4, where for
  large C_E "the only consistent way" is for the mean recurrent input to cancel the excess external drive, giving
  nu_0 = (nu_ext - nu_thr) / (g gamma - 1) (Eq. 24, p. 189 to 190), independent of J and C_E.
- So the declarations' row, which credits both papers with "weights scale about as 1/sqrt(K)", is **wrong for
  Brunel 2000**. Brunel instead supports the D24 approach: keep unitary J fixed and let inhibition dominate as C_E
  grows. His operating point (J 0.1 mV, C_E 1,000, tau 20 ms) is close to ours (0.1575 mV peak, K 800, tau 20 ms),
  though his J is a delta jump and ours a filtered peak.

## 5. Abstract re-checks (PubMed records read 2026-11-01)

- **Miles 1990, J Physiol 428:61 (PMID 2231426, PMC1181635):** confirmed. "EPSPs elicited by single pyramidal cell
  action potentials had a mean amplitude of 1-4 mV and a time to peak of 1.5-4 ms"; decay like the interneuron
  membrane; amplitude grew with hyperpolarisation; spike transmission probability up to 0.6. **Species: guinea pig**
  (title: "...of the guinea-pig in vitro"), slices, paired intracellular recordings. "Mean amplitude of 1-4 mV" reads
  as the range of per-connection means; n is not in the abstract. The PMC copy is a scan; not read.
- **Tukker et al. 2013, J Neurosci 33:6809 (PMID 23595740, PMC4473055):** confirmed and sharpened. Abstract: "24%
  synaptic input from a total of ~35,000" in stratum lacunosum moleculare. Full text Table 3: **34,810 ± 2,576
  synapses per basket cell**, from EM synapse densities (76 dendritic segments, 3 cells, 1,506 synapses) applied to
  reconstructed dendrites (5 cells), soma synapses added. Rat (anaesthetised, in vivo juxtacellular, plus anatomy),
  CA2/3 PV basket cells. These are synapses from all sources (CA3 collaterals, EC, others), not CA3 pyramidal inputs
  alone, and not presynaptic cell counts.
- **Sayer, Friedlander, Redman 1990, J Neurosci 10:826 (PMID 2319304, PMC6570142):** confirmed. 71 unitary EPSPs,
  peak 30 to 665 uV, mean 131 uV; rise 3.9 ± 1.8 ms; half-width 19.5 ± 8.0 ms (mean ± SD); one EPSP had a quantal
  step of 278 uV. Species is not in the abstract text; the MEDLINE MeSH terms give **guinea pigs**, slice. Full text
  (scan) not read.

## 6. Other spiking CA3 models near 8,000 pyramidal cells

None new was found in this pass that reports unitary weights in mV and an inhibition balance at about 8,000 PCs.
What was found:
- Kopsick 2023 and 2024: full scale (about 75,000 PCs), conductances only (section 1).
- Guzman 2016: 330,000 binary units; not spiking (section 2).
- Ecker et al. 2022 (already in PIECES row 6) remains the only recorded spiking CA3 model at 8,000 PCs.

## 7. Grid levels of D24 and what these numbers say

| D24 value (declaration's level) | Verdict | Source |
|---|---|---|
| p_ca3_ca3i, w_ca3_ca3i (0.08, 4) and (0.12, 4): "unitary 1, 1 mV" | supported (lower end of 1 to 4 mV) | Miles 1990 abstract (guinea pig) |
| (0.04, 8) and (0.06, 8): "unitary 2, 2 mV" | supported | Miles 1990 abstract |
| Their in-degrees K 320, 480, 640, 960 | supported against the declared basis (ca3net 800); all are below Kopsick's full-scale PC to BC 1,508 and PC to AAC 1,131, which belong to a network 9.4 times larger | Kopsick 2024 Fig. 1a; Ecker 2022 |
| p_ca3i_ca3 0.030 (K 30) and 0.045 (K 45), w 3.0 held | supported; level 2 is near Kopsick 2024's perisomatic 47.7; Kopsick 2023 (463) disagrees with its own 2024 version, so it pins nothing | Kopsick 2024 Fig. 1a; Kopsick 2023 Table 3 |
| w_ca3i_ca3 3.0 = "0.65 mV IPSP" (set-4 start, carried) | supported: inside 450 ± 238 uV at -57.8 mV; caveat that the real IPSP is smaller near rest | Buhl 1995 abstract (rat CA1 and CA3 pooled) |
| p_eci_out with w 3.0 "as CA3i to CA3 level 1" | supported on the same basis (EC interneurons not separately checked) | Buhl 1995 |
| w_ca3_ca1 0.9 ("Sayer's unitary reading", 0.83) | supported | Sayer 1990 abstract |
| w_ca3_ca1 2.85 (0.45 mV) | supported: inside the 30 to 665 uV range | Sayer 1990 |
| w_ca3_ca1 9.0 (1.42 mV) | outside the unitary range (largest single connection 665 uV = w 4.2); valid only as the convergence reading, as F6 already says | Sayer 1990 |
| w_ca1i_ca1 1.2 and 3.6 (0.26 and 0.78 mV peaks at factor 0.217) | no CA1i-specific number found; Buhl's pooled 450 ± 238 uV includes 0.26 and puts 0.78 just above one SD | Buhl 1995 (pooled) |
| w_ca3_ca3 1.0, p 0.10 (carried, "unitary excitatory weights held near biology") | outside range: measured unitary 0.56 mV at 22 °C (w 3.6) and 0.27 mV at 34 °C (w 1.7); the carried 0.1575 mV is below both. It is a carried value, so per D24 item 8 a change is a new deviation. Replace the "near biology" claim with the measured w 1.7 to 3.6 range, or declare it as a known departure | Guzman 2016 p. 1117 and Table S1 (rat CA3b slices) |
| Rationale for the second CA3i to CA3 level ("inhibition must grow with K") | supported by Brunel 2000 (fixed J, inhibition-dominated balance, Eq. 24). The section 0 row's claim that Brunel scales weights as 1/sqrt(K) is wrong; the van Vreeswijk and Sompolinsky part remains not verified | Brunel 2000 pp. 186, 189 to 190, 194 to 195 |
| DG out-degree (Amaral 1990, "11 to 18") | not checked (outside this task) | |

Supporting files read (scratchpad, not part of the repository): Kopsick 2024 and 2023 full text, Kopsick 2024
Fig. 1a at full resolution, Guzman 2016 manuscript, published PDF and supplement, Brunel 2000, Szabo 2010, Tukker
2013 full text, PubMed abstracts for the rest.
