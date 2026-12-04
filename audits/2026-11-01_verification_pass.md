# Verification pass, 2026-11-01 (web, text only)

Scope: 12 items from the caller. Skipped as instructed: Luboeinski 2021 dissertation, Tsao Moser Moser 2013, Priestley 2022,
Insausti and Amaral 2012, Lakhani 2024.

Method: Europe PMC REST (search, fullTextXML), NCBI E-utilities efetch (db=pmc), bioRxiv API and JATS XML, arXiv, OpenAlex
(OA lookup only), publisher figure images (Springer, Frontiers), one author-hosted PDF (people.bu.edu, Komorowski 2013) and
one lab-hosted PDF (oxcns.org, Treves and Rolls 1992). No email or personal data was sent anywhere (no Unpaywall, no
email-requiring API). No .env file or secret was read. PMC web pages returned a reCAPTCHA page; jneurosci.org, Wiley,
cell.com and the Bocconi repository returned 403 or a bot page. Those are marked PAYWALLED (blocked) and were not worked
around.

Tags: PRINTED = quoted, with location. DERIVED = my arithmetic, shown. NOT FOUND = not in what I read. Read level is given
per row (abstract, full text, figure, supplement).

## 1. Table

| # | Paper (DOI; PMID) | Claim as used in the project | What is printed | Status | Location and read level |
|---|---|---|---|---|---|
| 1 | Kopsick JD, Kilgore JA, Adam GC, Ascoli GA 2024, J Comput Neurosci 52:303-321 (10.1007/s10827-024-00881-3; 39285088; PMC11470887) | "floor: assemblies under 150 do worse" (d36_final sources, d36a); in-degree 1,884 and perisomatic 47.7 (DEVIATIONS D24a) | PRINTED: "there was a stable range of assembly sizes between 150 and 600 where reconstruction accuracy improved with more training; the best performance occurred for an assembly size of 275 (0.33% of the total network size). Assembly sizes smaller than 150 with additional training performed worse due to pattern interference". Also PRINTED: "smaller sized assemblies performed best with fewer presentations (40 sets)"; with 70 and 97.5% degraded cues "smaller assembly sizes (100 and 150) performed best"; "assemblies with fewer than 100 cells reach a critical point during training" (75 at 95 sets, 50 at 65 sets); cause: "smaller assemblies have a higher learning rate (parameter A in Table 4)" (Table 4: A 0.298 at size 50 down to 0.023 at 600). Network: "84,053 neurons and 176 million connections". Fig 1a: PC 75,377; PC to PC probability 0.025; AAC 1,482, BC CCK+ 168, BC 115, each to PC 0.027. Sizes tested 50 to 600 from gamma 0.067 to 0.8%. Fig 3d: "Input to 138 PCs (50% pattern degradation) in each assembly". Own-assembly inputs per member: NOT printed. DERIVED: in-degree 75,377 x 0.025 = 1,884; perisomatic (1,482 + 168 + 115) x 0.027 = 1,765 x 0.027 = 47.7; own-assembly recurrent inputs per member (N - 1) x 0.025 = 149 x 0.025 = 3.7 (size 150), 274 x 0.025 = 6.9 (275), 599 x 0.025 = 15.0 (600); cue-driven inputs at 50% cue for 275: 138 x 0.025 = 3.5 | CORRECTED (qualify) | Results "Can robust cell assembly retrieval occur...", Discussion, Table 4, Fig 1a (image read), Fig 3 legend; full text (Europe PMC XML) |
| 2a | Amaral DG, Ishizuka N, Claiborne B 1990, Prog Brain Res 83:1-11 (10.1016/s0079-6123(08)61237-6; 2203093) | primary source of "3,750 PP synapses per CA3 cell" | Abstract only: a quantitative review of rat hippocampal neurons and circuits. No number in the abstract. Chapter not online | PAYWALLED (number NOT FOUND in primary) | abstract (Europe PMC) |
| 2b | Treves A, Rolls ET 1992, Hippocampus 2:189-199 (10.1002/hipo.450020209; 1308182) | "up to 3,750 PP synapses per CA3 cell (citing Amaral 1990)" | PRINTED: "it has been calculated that each CA3 pyramidal cell may receive up to 3750 PP synapses in the rat (Amaral et al., 1990), possibly from as many different cells in entorhinal cortex. The largest number of synapses (about 12,000) ... axon collaterals"; "(The numbers of synapses cited have been estimated for the rat by Amaral et al. (1990)...)"; Fig 2: "Perforant path < 3750 synapses; Recurrent collaterals < 12000; Mossy fibers 46". Basis: "average extent of dendritic arborization in ... stratum lacunosum/moleculare". No LEC/MEC split printed | VERIFIED (full text) | p. 190 text and Fig 2 (p. 191); lab-hosted PDF oxcns.org |
| 2c | Rolls ET 2013, Front Cell Neurosci 7:98 (10.3389/fncel.2013.00098; 23805074; PMC3691555) | same number | PRINTED: "direct pp inputs also from layer 2 of the entorhinal cortex onto each CA3 cell, in the rat of the order of 4·10^3"; "fewer feedforward (pp) synaptic connections onto CA3 neurons (3600) than recurrent ... (12,000 in the rat; see Figure 2)"; Fig 2 legend "After Treves and Rolls, 1992; Rolls and Treves, 1998" | VERIFIED, with a discrepancy: 3,600 here vs 3,750 in Treves and Rolls 1992 | full text (Europe PMC XML) |
| 3 | Deshmukh SS, Knierim JJ 2011, Front Behav Neurosci 5:69 (10.3389/fnbeh.2011.00069; 22065409; PMC3203372) | LEC object cells, "peak rates only in figures", used qualitatively | Text: no rate values; rate maps carry "peak firing rate (pk) in Hz". Fig 3B, the 28 LEC units with information > 0.4 bits/spike in session 1, pk (Hz): 5.5, 4.3, 4.1, 4.7, 1.4, 3.5, 1.1, 1.3, 1.0, 9.5, 4.0, 2.2, 7.6, 8.0, 0.5, 2.0, 1.2, 0.5, 3.4, 5.1, 14.9, 1.7, 10.9, 1.1, 2.0, 2.5, 3.7, 1.9. Fig 5A object-responsive LEC unit 1: 1.65 to 5.95 Hz over 6 sessions; unit 2: 4.65 to 8.27 Hz. Fig 5D: object responsive LEC 26/61, MEC 6/44. In-field mean rates: NOT printed. DERIVED from Fig 3B: range 0.5 to 14.9 Hz; median of 28 = (2.5 + 3.4) / 2 = 2.95 Hz (14th and 15th sorted values) | VERIFIED (figure numbers now read); in-field rate NOT FOUND | Fig 3B, Fig 5A, 5D (images read); full text |
| 4 | Li Y, Briguglio JJ, Romani S, Magee JC 2024, Cell 187:6804-6819.e21 (10.1016/j.cell.2024.09.041; 39454575; no PMC); preprint 10.1101/2023.05.30.542781 | 14 of 185 CA3 cells with natural plateaus; per-lap rate "not derivable" (B1 L2) | Preprint supplement (media-1, 46 pp) PRINTED: Fig S2 legend "(averages from 5-48 trials) for all 46 PCs recorded from CA3"; Methods "5-10 trials before the plateau trials were averaged as a 'before' trace. 5-10 trials after the plateau were also averaged"; Fig S3 "n=14 cells", ADP "205±37 ms", "39.2±4.1 mV"; induction "usually 5 laps"; lap "~187 cm". Recording length for all 185 cells and any per-lap plateau rate: NOT FOUND. DERIVED bounds (assume the 5 to 48 lap range of the 46 PF cells holds for all 185): 0.076 / 48 = 0.0016 to 0.076 / 5 = 0.015 cells-with-natural-plateau per cell per lap; cells with a natural plateau were held at least 5 + 1 + 5 = 11 laps | NOT FOUND (per-lap rate); lap range PRINTED in preprint supplement; Cell version and its supplement PAYWALLED (cell.com blocked) | preprint supplement Methods, Figs S2, S3 |
| 5 | Grienberger C, Magee JC 2022, Nature 611:554-562 (10.1038/s41586-022-05378-6; 36323779; PMC9668747) | laps per session 56 to 140 (for 0.0014 to 0.0045 per cell per lap) | PRINTED: "Individual recording sessions lasted between 45 and 60 min, with one recording session per day" (Methods); Fig 2d legend "session divided into four sections of 14–35 laps"; "mean laps before onset: 22.6 ± 0.7". Total laps per session: not printed as a number. DERIVED: 4 x 14 = 56 to 4 x 35 = 140 laps; 0.20 / 140 = 0.0014, 0.25 / 56 = 0.0045 | VERIFIED (as DERIVED; label it so) | Methods, Fig 2b,d; full text |
| 6 | Kuhlman SJ, Olivas ND, Tring E, Ikrar T, Xu X, Trachtenberg JT 2013, Nature 501:543-546 (10.1038/nature12485; 23975100; PMC3962838) | "excitatory rates fall, then recover within 24 h through a rapid transient fall in PV firing"; tau_O1 = 1 lived day (D35) | PRINTED: "evoked firing rates of binocular excitatory neurons in primary visual cortex immediately drop by half when vision is restricted to one eye, but gradually return to normal over the following 24 hours"; open eye after 1d MD "MD=2.9±0.4Hz, Control=1.5±0.4Hz"; "Binocular=3.5±0.6Hz, Tamhane corrected P=0.834"; PV open-eye responses "reduced by 42% ... Control: 16.2±2.0Hz, MD: 9.5±0.9 Hz"; "When MD was extended to 3 days ... the strength of PV responses evoked by ipsilateral eye stimulation returned to normal (Fig. S3)"; mouse, P28 critical period. Time points measured: control and 1 d MD (PYR); 1 d and 3 d (PV). No intermediate time points, no time constant | CORRECTED (qualify) | Abstract, Results Figs 1-2, Fig S3 text; full text (NCBI efetch, author manuscript) |
| 7 | Fourcaud N, Brunel N 2002, Neural Comput 14:2057-2110 (10.1162/089976602320264015; 12184844) | theta_eff = theta + sigma (alpha/2) sqrt(tau_s/tau_m), alpha = sqrt(2) abs(zeta(1/2)); valid for small tau_s/tau_m | Abstract PRINTED: expansion "when both the amplitude of the modulation is small compared to the background firing rate and the synaptic time constant is small compared to the membrane time constant". Full text not reachable. Secondary, Schuecker, Diesmann, Helias (arXiv 1411.0432v8) PRINTED: "α = √2|ζ(1/2)|"; boundary shift to first order in k; "agreement with direct simulations up to k = √0.1"; the stationary shift "was already found by Kłosek and Hagan [23] and Fourcaud and Brunel [27]". DERIVED: alpha = 1.4142 x 1.4604 = 2.0653 | PAYWALLED (FB 2002); formula VERIFIED-R via Schuecker (full text); range VERIFIED-R (tested to tau_s/tau_m = 0.1) | FB abstract; Schuecker Sec. III and Fig 3 |
| 8 | Cannon J, Miller P 2017, J Math Neurosci 7:1 (10.1186/s13408-017-0043-7; 28097513; PMC5264207). Not J Neurosci | two integral controllers must share one set point or wind-up; equal targets give a history-set split | PRINTED (constant input, f_x(r) = r, f_g(r) = r^2): "if r_x ≠ r_g, there are no fixed points with g>0"; one ordering "g increases and x decreases without bound ... 'controller wind-up'", the other "g goes to zero"; r_x = r_g: "a one-parameter set of fixed points"; "homeostasis has no unique fixed point, so the neuron could reach a set point with any synaptic strength ... depending on initial conditions". With noisy input: stable set point "if and only if r_g > r_x", mean r_x, variance r_g^2 - r_x^2. General Theorem 2: fixed point stable if (dmu/da dnu/db - dmu/db dnu/da)(f_b''(mu*)/f_b'(mu*) - f_a''(mu*)/f_a'(mu*)) > 0, given each controller alone is negative feedback and f'' constant locally | VERIFIED, with a consequence to add | Sec. 2 (motivating example, Fig 1), Theorem 2 eq. 10; full text |
| 9 | Toyoizumi T, Kaneko M, Stryker MP, Miller KD 2014, Neuron 84:497-510 (10.1016/j.neuron.2014.09.036; 25374364; PMC4223656) | "4 to 8 day fits"; open- or closed-loop NOT VERIFIED (D34) | PRINTED: Eq 6 "τH dH/dt = H(1 − y/y0)"; Fig 4 legend "Parameters used: θ = 0.6, y0 = 1, ρmax = 1, ρmin = 0.6, Tρ = 0.2 days and TH = 8.0 days"; "TH was 40 times longer than Tρ"; Eq 9 "τh dh/dt = −h + F(Htarget)", "We take the time constant of homeostatic plasticity to be Th = 4 days"; closed-loop model output: "The open-eye response accordingly was unchanged for the first 4 days but was potentiated by about 30% after 7 days of MD". Both values are chosen model parameters ("Parameters used", "We take"), not statistical fits and not measured recovery times | CORRECTED: open-loop equation constants, not closed-loop; not "fits" | Results (Eqs 6, 9), Fig 4 and 5 legends; full text |
| 10a | Hartman KN, Pal SK, Burrone J, Murthy VN 2006, Nat Neurosci 9:642-649 (10.1038/nn1677; 16582905) | against cell autonomy of inhibitory homeostasis | Abstract PRINTED: "hyperpolarizing or abolishing spike activity in single neurons did not alter GABAergic synaptic inputs"; "GABAergic synapses are regulated by the level of activity in surrounding neurons". Rat hippocampal cultures, developing | VERIFIED (abstract); full text PAYWALLED | abstract |
| 10b | Joseph A, Turrigiano GG 2017, J Neurosci 37:6778-6785 (10.1523/JNEUROSCI.0618-17.2017; 28592691; PMC5508258) | inhibitory scaling not sensed through the cell-autonomous CaMKIV path | Abstract PRINTED: "these cell-autonomous manipulations had no impact on inhibitory quantal amplitude"; "inhibitory synaptic scaling is sensed and regulated through an independent control mechanism"; Significance: "synaptic inhibition is unaffected by changes in firing or CaMKIV signaling in individual neurons"; "circuit-level mechanisms that adjust inhibition". Rat neocortical cultures | VERIFIED (abstract; claim can be stated more strongly); full text PAYWALLED (PMC body not served) | abstract and significance statement |
| 11a | Gjorgjieva J, Evers JF, Eglen SJ 2016, J Neurosci 36:3722-3734 (10.1523/JNEUROSCI.2511-15.2016; 27030758; PMC4812132) | homeostatic rule robust where Hebbian fails; stability conditions NOT VERIFIED | Preprint full text (bioRxiv 10.1101/033548, v1) PRINTED: "τr ṙi(t) = −ri(t), where ri(t)→ri(t) + 1 when Ei(t) crosses threshold"; "The time constant τr was chosen to be much longer than the timescale of neuronal dynamics"; θ(r) = (r/r0)^p, "r0 = 2.0", "p > 1 (here, p = 1.5)"; φ = r − (r/r0)^p; excitatory weights + ξφ, inhibitory weights − ξφ on the same postsynaptic population; "ξ was a small positive number ... (e.g. 0.001)"; "weights stabilize to maintain the target level". No analytic stability condition printed. DERIVED: φ = 0 at r = r0^(p/(p−1)) = 2^3 = 8 (for p = 1.5), positive below, negative above | VERIFIED (rule and the conditions it relies on: slow ξ, τr >> neural time, p > 1); analytic condition NOT FOUND; J Neurosci version PAYWALLED (blocked) | preprint Methods Eqs 13-19, Results; full text of preprint |
| 11b | O'Leary T, Wyllie DJA 2011, J Physiol 589:4811-4826 (10.1113/jphysiol.2011.210179; 21825033) | control-theory statements on integral control and oscillation | Abstract only: a review of "control theory" for neuronal homeostasis. Wiley and PMC bodies not served | PAYWALLED (stability statements NOT FOUND) | abstract |
| 12a | Komorowski RW et al. 2013, J Neurosci 33:8079-8087 (10.1523/JNEUROSCI.5458-12.2013; 23637197; PMC3667351) | CA3 median peak 7.0 Hz in object sampling, dorsal group of a ventral-focused paper (Table 1) | PRINTED Table 1 "Peak and average firing rates during object sampling", median (range): Learning dorsal peak "7.0 (2.0–36.0)", middle "8.2 (2.0–23.0)", ventral "4.6 (2.0–27.0)"; Overtraining dorsal "6.9 (2.0–29.9)", middle "6.3 (3.0–29.0)", ventral "7.0 (3.0–31.0)"; average rate Learning dorsal "0.60 (0.11–12.60)". Rates "did not differ across DV levels". Inclusion: principal cells with mean rate under 10 Hz per session | VERIFIED (full text) | Table 1 and Results; author-hosted PDF |
| 12b | Keene CS et al. 2016, J Neurosci 36:3660-3675 (10.1523/JNEUROSCI.4368-15.2016; 27030753; PMC4812128) | LEC 2.08 Hz in sampling; MEC 3.07 Hz; 14.6% identity-selective | Abstract: no rates. Full text blocked. Europe PMC full-text index: query EXT_ID:27030753 AND "2.08" returns 1 hit; "14.6" 1 hit; "3.07" 1 hit; "2.08 Hz" and "3.07 Hz" 0 hits (so the numbers occur in the body but their wording and context were not seen) | PAYWALLED; numbers present in the indexed body, context NOT VERIFIED (stays VERIFIED-R) | abstract; index hit counts only |

## 2. Corrections the project's entries need

1. Kopsick 2024 (d36_final sources row, d36a floor paragraph, a1_gap_literature): replace "assemblies under 150 do worse" with
   the printed condition: under 150 did worse "with additional training" (65 and 95 presentation sets) because of pattern
   interference; at 40 sets smaller assemblies did best, and with 70 to 97.5% degraded cues 100 and 150 did best. The cause
   is the paper's own learning-rate scaling (Table 4, A rises as size falls) plus over-training, so the floor is
   model-protocol specific, not a biological floor. Keep 150 to 600 as the "stable range" and 275 (0.33%) as best. Add the
   DERIVED own-assembly inputs: 3.7 (150), 6.9 (275), 15.0 (600) recurrent inputs per member at p = 0.025. Tag 1,884 and
   47.7 as DERIVED from Fig 1a (75,377 x 0.025; 1,765 x 0.027), not printed.
2. 3,750 PP synapses (D36 K row, R0 table, d36_final sources): upgrade Treves and Rolls 1992 to VERIFIED (full text, p. 190,
   Fig 2). State it is an upper bound ("up to", "<") from dendritic extent in s. lacunosum-moleculare, rat, and counts
   synapses, possibly from as many EC cells. Add that Rolls 2013 prints 3,600 (and "of the order of 4·10^3") citing the same
   lineage, so the K range should carry 3,600 to 3,750 or note the discrepancy. Amaral 1990 itself: PAYWALLED, number not
   seen in the primary. No LEC/MEC share is printed in either secondary source; the LEC share stays ASSUMPTION.
3. Deshmukh and Knierim 2011: the "rates NOT VERIFIED" note can now carry figure numbers: Fig 3B LEC spatially informative
   units pk 0.5 to 14.9 Hz, median 2.95 Hz (DERIVED, n = 28); Fig 5A object-responsive LEC units pk 1.65 to 8.27 Hz. These
   are rate-map peaks of selected cells, not in-field means. In-field rate stays NOT FOUND.
4. Li et al. 2024: replace "per-lap rate not derivable" with: preprint supplement prints 5 to 48 trials per recording for the
   46 PF cells; DERIVED bound 0.0016 to 0.015 per cell per lap for natural plateaus (0.076 / 48 to 0.076 / 5), under the
   assumption that the 46-cell lap range holds for all 185. Cell version supplement still unread (PAYWALLED, site blocked).
5. Grienberger and Magee 2022: label "56 to 140 laps per session" as DERIVED (4 sections of 14 to 35 laps, Fig 2d), not
   printed. Session length 45 to 60 min is PRINTED.
6. Kuhlman 2013 (D35 tau_O1 = 1 lived day; stability_package_design row 94): change "NOT VERIFIED" to VERIFIED (full text)
   for the description, and qualify the use. What recovers is the open-eye evoked firing of L2/3 excitatory neurons (to the
   binocular level), measured at one time point (1 d); 24 h is an upper bound on completion, not a time constant. If the
   recovery is first order and "returned to normal" means at least 90% done by 24 h, tau is at most 24 / ln(10) = 24 / 2.30
   = 10.4 h (DERIVED, assumption stated); tau = 24 h would leave 1 − e^(−1) = 63% recovered at 24 h. The PV fall is
   transient: open-eye PV responses were back to normal at 3 d MD. Mouse V1, P28 critical period, PV firing, not I to E
   synapses (already noted).
7. Fourcaud and Brunel 2002: keep "formula VERIFIED-R via Schuecker et al." and "FB 2002 full text NOT read (PAYWALLED)".
   Validity: first order in k = sqrt(tau_s/tau_m); simulations agree to tau_s/tau_m = 0.1. The project's 0.25 to 0.4 is
   outside the tested range, as r1_check_research already says. No change beyond the PAYWALLED tag.
8. Cannon and Miller 2017: journal is J Math Neurosci 7:1 (r1_check_research row 13 already has this; fix any "J Neurosci"
   mention). Add the consequence for the package: Theorem 2 needs the two controllers to integrate different functions of
   rate (different f''/f'). If O1 and scaling both integrate ln r with one shared set point, f''/f' is −1/r for both, the
   Theorem 2 product is 0, and the pair has a neutral direction (a line of fixed points, E/I split set by history), which
   matches the existing "equal targets: the E/I split is set by history" note. A tie-break rule for the split is therefore
   required, as D33 states. Wind-up under constant input happens for any unequal targets, not only "misordered" ones; with
   noisy input and f_g = r^2, f_x = r, it is stable only if r_g > r_x.
9. Toyoizumi 2014 (D34 tau_rec paragraph; D33 A1 row "Toyoizumi 2014 fits"): replace "fits" with "chosen model
   parameters". T_H = 8.0 d is the open-loop constant of the integral rule tau_H dH/dt = H(1 − y/y0) (Fig 4); T_h = 4 d is
   the time constant of a first-order lag on the delayed factor h (Eq 9, Fig 5). Neither is a closed-loop recovery time. The
   model's closed-loop output is open-eye potentiation starting after about 4 d and about 30% at 7 d. So the D34 decision to
   keep them as a source note and anchor tau_rec on measured recovery (Turrigiano, Hengen, Keck) stands; the open question
   can be closed as "open-loop".
10. Hartman 2006 and Joseph and Turrigiano 2017: both VERIFIED at abstract level. Joseph and Turrigiano can be stated more
    strongly than "not sensed through CaMKIV": its abstract says inhibition is "unaffected by changes in firing ... in
    individual neurons" and points to circuit-level control. Both are culture studies (rat hippocampal; rat neocortical).
    Full texts PAYWALLED.
11. Gjorgjieva 2016: add the rule (preprint): single postsynaptic activity trace r with tau_r much longer than neural time,
    target crossing at r = r0^(p/(p−1)), excitatory and inhibitory weights driven by the same error with opposite signs,
    slow step xi = 0.001. No analytic stability condition is printed; stability is shown by simulation. Note this is one
    shared set point for E and I weights on a cell, consistent with the Cannon and Miller reading. O'Leary and Wyllie 2011:
    still abstract only (PAYWALLED); no stability statement can be cited from it.
12. Komorowski 2013: upgrade 7.0 Hz to VERIFIED (full text, Table 1): median peak in object sampling, dorsal CA3, learning
    session, range 2.0 to 36.0 Hz; overtraining dorsal 6.9 Hz; median average rate 0.60 Hz. Keene 2016: stays VERIFIED-R;
    Europe PMC full-text index confirms the strings "2.08", "3.07" and "14.6" occur in the body, but their context was not
    read (PAYWALLED).

## 3. Identifiers checked (Europe PMC records)

| Paper | Journal, vol:pages | DOI | PMID | PMCID |
|---|---|---|---|---|
| Kopsick et al. 2024 | J Comput Neurosci 52:303-321 | 10.1007/s10827-024-00881-3 | 39285088 | PMC11470887 |
| Amaral, Ishizuka, Claiborne 1990 | Prog Brain Res 83:1-11 | 10.1016/s0079-6123(08)61237-6 | 2203093 | none |
| Treves and Rolls 1992 | Hippocampus 2:189-199 | 10.1002/hipo.450020209 | 1308182 | none |
| Rolls 2013 | Front Cell Neurosci 7:98 | 10.3389/fncel.2013.00098 | 23805074 | PMC3691555 |
| Deshmukh and Knierim 2011 | Front Behav Neurosci 5:69 | 10.3389/fnbeh.2011.00069 | 22065409 | PMC3203372 |
| Li et al. 2024 | Cell 187:6804-6819.e21 | 10.1016/j.cell.2024.09.041 | 39454575 | none |
| Grienberger and Magee 2022 | Nature 611:554-562 | 10.1038/s41586-022-05378-6 | 36323779 | PMC9668747 |
| Kuhlman et al. 2013 | Nature 501:543-546 | 10.1038/nature12485 | 23975100 | PMC3962838 |
| Fourcaud and Brunel 2002 | Neural Comput 14:2057-2110 | 10.1162/089976602320264015 | 12184844 | none |
| Cannon and Miller 2017 | J Math Neurosci 7:1 | 10.1186/s13408-017-0043-7 | 28097513 | PMC5264207 |
| Toyoizumi et al. 2014 | Neuron 84:497-510 | 10.1016/j.neuron.2014.09.036 | 25374364 | PMC4223656 |
| Hartman et al. 2006 | Nat Neurosci 9:642-649 | 10.1038/nn1677 | 16582905 | none |
| Joseph and Turrigiano 2017 | J Neurosci 37:6778-6785 | 10.1523/JNEUROSCI.0618-17.2017 | 28592691 | PMC5508258 |
| Gjorgjieva, Evers, Eglen 2016 | J Neurosci 36:3722-3734 | 10.1523/JNEUROSCI.2511-15.2016 | 27030758 | PMC4812132 |
| O'Leary and Wyllie 2011 | J Physiol 589:4811-4826 | 10.1113/jphysiol.2011.210179 | 21825033 | none in Europe PMC (OpenAlex lists PMC3224876) |
| Komorowski et al. 2013 | J Neurosci 33:8079-8087 | 10.1523/JNEUROSCI.5458-12.2013 | 23637197 | PMC3667351 |
| Keene et al. 2016 | J Neurosci 36:3660-3675 | 10.1523/JNEUROSCI.4368-15.2016 | 27030753 | PMC4812128 |

Secondary sources read: Li et al. bioRxiv 10.1101/2023.05.30.542781 v1 supplement (media-1); Gjorgjieva et al. bioRxiv
10.1101/033548 v1; Schuecker, Diesmann, Helias, arXiv 1411.0432v8.
