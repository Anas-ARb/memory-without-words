# Write/recall switching in CA3 models: literature (2026-11-07), topic B of three

Literature only. No code changed, no run started, no design and no recommendation. No email or contact detail sent to any service (generic client name "lit-reader/1.0", no Unpaywall, no mailto). Tags: VERIFIED (read in full text, place given), ABSTRACT-ONLY, FIGURE-READ, DERIVED, NOT FOUND. All numbers still need the Opus check.

Sources read in full this session: Hasselmo, Wyble, Wallenstein 1996 (BU PDF, www.bu.edu/hasselmo/HasselmoWybleWallenstein.pdf, 282 KB, text extracted); Hasselmo, Anderson, Bower 1990/91 NIPS (proceedings.neurips.cc PDF, Fig 4 rendered and looked at); Hasselmo, Bodelon, Wyble 2002 (author HTML copy, people.bu.edu); Hummos 2014 (PMC9121438, NCBI efetch XML text). Abstract only: Hasselmo and Schnell 1994, Hasselmo, Schnell, Barkai 1995, Hasselmo 1992, Barkai 1994, Hasselmo and Wyble 1997, Meeter 2004, Kremin and Hasselmo 2007 (PMC front matter). Kremin and Hasselmo 2007 full text could not be read (see Unreachable).

**Bar.** Counts only if (1) a write/recall switch (lowered recurrent transmission or recurrent plasticity during encoding) is stated AND (2) the effect on other stored memories (interference, old pattern recalled during learning, wiring of old cells onto the new one) was measured with the switch on against off, or at several levels.

## Plain count

**6 papers meet the bar. Fewer than 3 with counted cells of other memories: 0.**

| # | Paper | Basis | Spiking | Size | Numbers on the effect |
|---|---|---|---|---|---|
| 1 | Hasselmo, Anderson, Bower 1991 | full text + Fig 4 looked at | no, rate units | 10 units, 10 patterns | yes, performance vs c (below) |
| 2 | Hasselmo, Wyble, Wallenstein 1996 | full text | no for Figs 3, 4 (rate); Fig 5 biophysical CA3 shows completion only | CA3: 10 excitatory + 2 inhibitory + 1 ACh unit (Fig 4 legend) | Fig 3 sweep: P >= 0.8 band; Fig 4 qualitative |
| 3 | Barkai, Bergman, Horwitz, Hasselmo 1994 | abstract | biophysical cells (spiking not stated in abstract) | 240 pyramidal + 58 + 58 | none in abstract |
| 4 | Hasselmo, Anderson, Bower 1992 | abstract | no (same piriform model) | not in abstract | none |
| 5 | Hasselmo and Wyble 1997 | abstract | not stated ("simplified simulations of neurons") | not in abstract | none; proactive interference predicted |
| 6 | Hasselmo, Bodelon, Wyble 2002 | author HTML | no, analytic equation | not applicable | phase sweep (Fig 4), no values read |

Of these, spiking: 0 confirmed (Barkai 1994 probable, abstract does not say). With cells of other memories counted on against off: 0. Papers read that state a switch but do NOT meet the bar: Hummos 2014 (spiking, 527 cells, one stored pattern, so no other memory exists), Hasselmo, Schnell, Barkai 1995 (abstract: level sets how far activity follows new input against stored representations; no on/off against other memories stated), Kunec 2005 (abstract only, no on/off), Meeter 2004 (abstract: ACh mode shift by novelty signal; no interference measure stated), Hasselmo and Schnell 1994 and Kremin and Hasselmo 2007 (slice physiology, no network).

## Comparison table (our model first)

| Model | Spiking, size | What is suppressed, percent | Duration | Effect on interference, on against off (values) | Tag |
|---|---|---|---|---|---|
| **Ours (a0)** | yes; CA3 8,000 E, recurrent p about 0.057, cores 219 to 358 | nothing: no write/recall switch (task statement) | n/a | about 80% of strong inputs onto false cells were raised in other memories' visits (task statement) | task statement |
| Hasselmo, Anderson, Bower 1991 (NIPS 3, Sec 3, Fig 4) | no, 10 units, 10 patterns | recurrent weights and learning rate both x (1-c); c 0 to 0.9, so up to 90% lowered | constant per run (c fixed; Fig 3 time axis to 4.5x10^5 steps) | performance rho (output separation / input separation, max over time): c 0: 1.29; 0.1: 1.13; 0.2: 1.20; 0.3: 1.41; 0.4: 1.42; 0.5: 1.33; 0.6: 1.37; 0.7: 1.41; 0.8: 1.52; 0.9: 1.67 (error bars small, kind not stated) | FIGURE-READ (read twice) |
| Hasselmo, Wyble, Wallenstein 1996, Fig 3 | no, CA3 to CA1 Schaffer model, overlapping random patterns, size NOT FOUND in text read | suppression of Schaffer transmission in s. rad (CR) and s. l-m (CL), each 0.0 to 1.0 | not stated | P (normalised dot products) >= 0.8 only with CR 0.575 to 0.8 and CL 0.0 to 0.425; CR <= 0.5: "interference during learning", CA1 responds to all CA3 patterns with broad activity, "low performance values" (value not given); CR > 0.8: too little CA1 activity for the switch back; CL >= 0.6: EC too weak | VERIFIED (legend) |
| Hasselmo, Wyble, Wallenstein 1996, Fig 4 | no, rate CA3, 10 E + 2 I + 1 ACh unit; patterns of 4 active lines each sharing 2 | recurrent (feedback) transmission, "set at low values" vs "strong cholinergic modulation"; percent not given | switch is the ACh unit: default high, lowered only "when a match is obtained" (text, CA3 section) | A, ACh 0: pattern 2 "eventually the network settles to the previously stored pattern 1". B, strong ACh: pattern 2 stored, degraded 2 evokes only 2 | VERIFIED (legend and text), qualitative |
| Barkai 1994 | biophysical, 240 + 58 + 58 | intrinsic fibre transmission suppressed during learning, adaptation also; percent not in abstract | during learning | without: old patterns' recall interferes, exponential growth of excitatory synapses, no accurate recall; with: effective recall | ABSTRACT-ONLY |
| Hasselmo 1992 | no | intrinsic fibre transmission during learning | during learning | "greatly enhanced"; "prevents previously stored patterns from interfering with the storage of new patterns"; excitability alone: faster learning, faster decay of performance | ABSTRACT-ONLY |
| Hasselmo and Wyble 1997 | not stated | ACh effects removed (blockade) | n/a | encoding of new patterns impaired, recall of earlier patterns spared; in CA3 blocks strengthening of recurrent connections; paired-associate simulation predicts "greatly enhance proactive interference due to retrieval of previously encoded associations during storage of new associations" | ABSTRACT-ONLY |
| Hasselmo, Bodelon, Wyble 2002 | no, analytic | CA3 transmission weak (and CA3 LTP strong) in the encoding phase of theta; amplitude X, Fig 4 drawn for X = K = 1; percent NOT FOUND | one theta cycle, 100 to 300 ms (text) | performance M (retrieval of correct vs incorrect old association) maximal with CA3 transmission 180 degrees out of phase with LTP and EC in phase; values NOT READ (graph) | VERIFIED text, FIGURE not read |
| Hummos 2014 (PMC9121438) | yes, 527 cells (CA3 63 pyramidal) | ACh high: EC to CA3 -50%, CA3 recurrent -85%, mossy fibre +49% | ACh fixed per experiment; text gives onset time constant 1 to 2 s (cites Hasselmo and Fehlau 2001) | one stored pattern only; probes' CA3 output correlation to pattern 1 lower at high ACh than low ACh (10 networks); no second memory, so wiring of old cells onto a new one not tested | VERIFIED (text) |
| Kremin and Hasselmo 2007 | slice, rat CA3 | carbachol, s. rad (recurrent) vs s. l-m (PP); numbers F0430 (1 uM 16.6/31.7 ... 100 uM 37.7/49.1; first is SLM, second SR) | perfusion; time not read | abstract: "significantly greater suppression in SR than in SLM at low concentrations", not significant at higher | ABSTRACT-ONLY; F0430 numbers not reconfirmed |

## Questions asked

**How much recurrent strength is lowered while encoding.** Hasselmo 1991: up to 90% (c 0.9), swept in steps of 0.1. Hummos 2014: 85% at the recurrent synapses, 50% at EC to CA3, from slice data cited from Hasselmo et al 1995 (VERIFIED text). Slice values for the same synapse class: Hasselmo and Schnell 1994 (CA1): 89.1 +- 3.0% s. rad against 40.1 +- 4.1% s. l-m at 100 uM (abstract; the 1996 PDF gives one slice: 90.7% against 46.0%, "recovered after 20 min of wash", Fig 3B legend; the unit symbol is lost in the PDF text, so I take 100 uM from the 1994 abstract). Hasselmo, Wyble, Wallenstein 1996 models: CR 0.575 to 0.8 best (that is 57.5 to 80% on the Schaffer synapse), CL up to 0.425. The 2002, 1992, 1994 (Barkai) and 1997 papers: percent NOT FOUND in what I could read.

**For how long.** Hasselmo 1991: constant for the whole run. Hasselmo 1996: default state is high ACh; lowered "only when a match is obtained" (CA1 activity feedback to the medial septum); alternative named in the same paper: phasic GABA-B/ACh on the theta time scale, which they say needs checking because ACh effects may be too slow (Cole and Nicoll 1994, as cited). Hasselmo 2002: one theta phase, cycle 100 to 300 ms. Hummos: constant per experiment, onset 1 to 2 s. Meeter 2004 (abstract): ACh fluctuates smoothly "on a time scale of seconds" despite theta-locked septal firing.

**Does it stop old memories' cells being wired onto the new one, tested on against off, with numbers.** Numbers exist only as a performance score: Hasselmo 1991 (table above) and the Hasselmo 1996 Fig 3 band. Counts of old-memory cells wired onto the new memory: NOT FOUND in any of the six. Non-monotonic result worth stating: in the 1991 model weak suppression is worse than none (c 0.1: 1.13 against c 0: 1.29, DERIVED 1.13 - 1.29 = -0.16), while c 0.9 gives 1.67 (+0.38 against c 0, DERIVED 1.67 - 1.29). The 1996 Fig 3 shows the same sign of problem on the other side: CR > 0.8 gives too little CA1 activity for the retrieval phase to work.

**Hasselmo 1991 Fig 4, confirm.** Rendered page 51 of the NIPS PDF and looked at it: c 0: about 1.29; 0.1: about 1.13; 0.9: about 1.67. Matches the earlier read (F1674), all ten points agree within the eye precision (also 0.2 about 1.20, 0.3 about 1.41, 0.4 about 1.42, 0.5 about 1.33, 0.6 about 1.37, 0.7 about 1.41, 0.8 about 1.52). Axis 1.1 to 1.7. Error bars drawn, small, kind not stated. Runs per point: the text says "many tests", number not given. FIGURE-READ, confirmed.

## Could a write mode act as a gate on which cells fire near a plateau, in a spiking model at our scale? What the papers show

- Papers show the principle as stated and tested for rate, analytic or small biophysical networks: lowering recurrent transmission while a new pattern is learned reduces interference from stored patterns (1991 numbers, 1996 Fig 3 and Fig 4, 1992 and 1994 abstracts). The 1996 text states why: with it off, "retrieval of the previous association takes place due to spread of activity along previously strengthened connections", and Hebbian change then strengthens an extra undesired connection (Fig 2 legend). That is the same mechanism as the 80% finding in the task statement, in the words of the paper.
- Papers do not show it for cells near a plateau, in a spiking network of 8,000 cells, or with counted cells of other memories. The largest network with a stated on/off test is 240 pyramidal cells (Barkai 1994, abstract). The spiking CA3 model with a stated ACh switch and 527 cells (Hummos) has one stored pattern. Spiking CA3 models that gate encoding (Kim and Kim 2025, Bush 2010) are covered in audits/2026-11-07_encoding_gating_dg_literature.md and never test the gate off (F1683, F1682).
- Papers show a cost: too much suppression stops recall or encoding (1996 Fig 3 CR > 0.8, CL >= 0.6; Hummos: low ACh favours completion, high ACh separation), and the 1991 sweep shows weak suppression can do worse than none.
- Papers show the switch is driven by a signal (CA1 match, 1996; novelty from dentate, Meeter 2004 abstract), not set by hand; whether a hand-set switch behaves the same is not tested in what I read.

## Unreachable

- Kremin and Hasselmo 2007 full text: PMC page returns a verification screen, Europe PMC full text HTTP 500 and PDF render 403, efetch returns front matter only. F0430 numbers (tagged VERIFIED earlier via a page-reading tool) not reconfirmed.
- Barkai 1994, Hasselmo 1992, Hasselmo and Wyble 1997, Kunec 2005, Hasselmo, Schnell, Barkai 1995, Meeter 2004 full texts (publisher paywall; not retried beyond Europe PMC abstracts).
- Hasselmo, Bodelon, Wyble 2002 Fig 4 values (image, not read).
- OpenAlex and Semantic Scholar not used this session (Europe PMC, Crossref, NCBI efetch worked). The 1996 paper's CA1 network size and trial counts are in text I did not locate.

## Searches (all run this session unless marked "earlier audit")

| # | Engine | Query | Result |
|---|---|---|---|
| 1 | Crossref | query.bibliographic = Encoding and retrieval of episodic memories cholinergic GABAergic Hasselmo Wyble Wallenstein | 3 items, DOI found |
| 2 | web | Hasselmo Wyble Wallenstein 1996 Encoding and retrieval of episodic memories ... pdf | abstract pages only |
| 3 | web | Kremin Hasselmo 2007 cholinergic suppression ... laminar selectivity | PMC2175389 found |
| 4 | Europe PMC | AUTH:"Hasselmo ME" AND TITLE:"episodic memories" | 1 hit, PMID 9034856 |
| 5 | NCBI efetch | pubmed 9034856 (abstract) | read |
| 6 | NCBI efetch | pmc PMC2175389 | front matter only |
| 7 | NCBI efetch | pmc PMC9121438 | full text read |
| 8 | Europe PMC | fullTextXML PMC2175389; PMC9121438 | HTTP 500 both |
| 9 | web | Hasselmo Wyble Wallenstein ... bu.edu pdf (two queries) | found www.bu.edu/hasselmo/HasselmoWybleWallenstein.pdf |
| 10 | fetch | BU PDF; BusseyChapter PDF (review, no numbers used) | 200 |
| 11 | fetch | PMC2175389 pdf, europepmc ptpmcrender, WebFetch PMC page | verification screen / 403 |
| 12 | fetch | papers.nips.cc 1990 listing, NIPS PDF | Fig 4 rendered |
| 13 | Europe PMC | EXT_ID:8207494 | abstract read |
| 14 | Europe PMC | TITLE:"Dynamics of learning and recall at excitatory recurrent synapses" | 1, abstract read |
| 15 | Europe PMC | TITLE:"Suppression of synaptic transmission may allow combination of associative feedback..." | 1, neocortex, not used |
| 16 | Europe PMC | TITLE:"Hippocampal" AND AUTH:"Hasselmo ME" AND TITLE:"Scopolamine" AND TITLE:"free recall" | 0 |
| 17 | Europe PMC | (acetylcholine/cholinergic in title) AND (interference/encoding/storage in title) AND (spiking/integrate-and-fire/biophysical in abstract) AND (CA3/recurrent in abstract) | 1 (Palma, Grossberg, Versace 2012, cortical not hippocampal, not opened) |
| 18 | Europe PMC | ABSTRACT cholinergic/acetylcholine AND recurrent AND (proactive interference OR previously stored) AND (model OR simulation) | 2 (Hasselmo and Wyble 1997; Hasselmo, Schnell, Barkai 1995) |
| 19 | Europe PMC | AUTH:"Hasselmo ME" AND TITLE:"acetylcholine" AND TITLE:"associative memory" | 0 |
| 20 | Europe PMC | TITLE novelty detection AND storage AND recall AND (mode OR hippocamp*) | 1 (Meeter 2004) |
| 21 | Europe PMC | encoding AND retrieval in title, theta, CA3 or hippocamp*, abstract interference or overlapping | 0 |
| 22 | Europe PMC | ABSTRACT cholinergic AND CA3 AND spiking AND (attractor OR pattern completion) AND model | 1 (Menschik and Finkel 1998, not opened, earlier audit near miss) |
| 23 | Europe PMC | (acetylcholine/cholinergic) AND recurrent AND (memory/CA3/attractor) AND (model/network/simulation), all in title | 0 |
| 24 | Europe PMC | EXT_ID:15318331; EXT_ID:9475612; Barkai 1994 title; Hasselmo 1992 title (one each) | abstracts read |
| 25 | fetch | people.bu.edu/hasselmo/HasselmoBodelonWyble.html | read text, images not read |
| 26 | earlier audit | 39 searches, listed in audits/2026-11-07_encoding_gating_dg_literature.md | not repeated |
